"""Packet C (Finn) â€” C3: in-silico knockout with the fine-tuned Geneformer, on Modal.

    modal run --detach src/60_insilico_ko.py::run_ko --n-genes 500    # A10G x2 (one per cell type)
    modal run --detach src/60_insilico_ko.py::run_ko --n-genes 2500   # extend (resumes)
    modal run src/60_insilico_ko.py::collect                          # writes scores/scores_perturbation.csv

Method (docs/packet_C_models.md, C3):
- Target cells: ~200 CD_inflamed cells per cell type from HELD-OUT test donors (never trained on).
- Healthy centroid: mean embedding of healthy cells from training donors, same cell type.
- Knockout = delete the gene's token from the cell's rank-ordered input (Geneformer-style deletion),
  re-embed with the fine-tuned model (mean of last hidden layer over tokens).
- shift = cosdist(orig, healthy_centroid) - cosdist(perturbed, healthy_centroid), mean over the cells
  that express the gene (token present in the 2,048-token input). Positive = towards healthy.
- Genes present in < MIN_CELLS target cells are not scored (score 0, shift NaN).
- Null: NULL_N random genes, expressed in >= MIN_CELLS target cells, not in the candidate list.
  null_z = (shift - mean_null) / sd_null; score = rank-normalise max(null_z, 0) onto (0,1].
- Results appended to the volume every 100 genes; reruns skip genes already done (resumable).
"""
import os

import modal

VOL_DIR = "/vol"
TOK_DIR = f"{VOL_DIR}/data/tokenized_gf6L"
SUBSET_PATH = f"{VOL_DIR}/data/subset_fibro_macro.h5ad"
RUN_DIR = f"{VOL_DIR}/runs/ft_gf6L"
KO_DIR = f"{VOL_DIR}/runs/ko_gf6L"
MODEL_NAME = "gf-6L-10M-i2048"
N_TARGET = 200
N_HEALTHY = 1500
MIN_CELLS = 20
NULL_N = 200
WRITE_EVERY = 100
BATCH = 64
SEED = 0
GROUPS = ["fibroblast", "macrophage"]

app = modal.App("biohack-c-ko")
vol = modal.Volume.from_name("biohack", create_if_missing=True)
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("git", "curl")
    .pip_install("helical", extra_index_url="https://download.pytorch.org/whl/cu128")
    .pip_install("scanpy", "scikit-learn")
    .env({"HF_HOME": f"{VOL_DIR}/hf_cache"})
    .add_local_file("ref/candidates_for_ko.txt", "/root/ref/candidates_for_ko.txt")
)


def load_candidates():
    with open("/root/ref/candidates_for_ko.txt") as f:
        return [l.strip() for l in f if l.strip()]


@app.function(image=image, volumes={VOL_DIR: vol}, gpu="A10G", timeout=3 * 3600, memory=32768)
def knockout(group: str, n_genes: int = 500, ckpt: str = "ckpt_last", tag: str = "",
              null_n: int = NULL_N):
    import time

    import numpy as np
    import pandas as pd
    import torch
    from datasets import load_from_disk
    from helical.models.geneformer import GeneformerConfig, GeneformerFineTuningModel

    ko_dir = KO_DIR + tag
    os.makedirs(ko_dir, exist_ok=True)
    out_path = f"{ko_dir}/{group}.csv"
    rng = np.random.default_rng(SEED)

    ds = load_from_disk(TOK_DIR)
    meta = pd.DataFrame({k: ds[k] for k in ("label", "donor", "cond", "grp")})
    split = pd.read_csv(f"{RUN_DIR}/split.csv").astype({"donor": str}).set_index("donor").split
    meta["split"] = meta.donor.map(split)

    tgt = np.where((meta.grp == group) & (meta.cond == "CD_inflamed") & (meta.split == "test"))[0]
    hlt = np.where((meta.grp == group) & (meta.cond == "Healthy") & (meta.split == "train"))[0]
    tgt = np.sort(rng.choice(tgt, min(N_TARGET, len(tgt)), replace=False))
    hlt = np.sort(rng.choice(hlt, min(N_HEALTHY, len(hlt)), replace=False))
    print(f"[{group}] target CD_inflamed test cells {len(tgt)} from "
          f"{meta.donor.iloc[tgt].nunique()} donors; healthy centroid cells {len(hlt)}")

    cfg = GeneformerConfig(model_name=MODEL_NAME, device="cuda", batch_size=BATCH)
    model = GeneformerFineTuningModel(cfg, "classification", output_size=2)
    model.load_model(f"{RUN_DIR}/{ckpt}")
    model.to("cuda")
    # helical overrides .train(), so nn.Module.eval() breaks; set eval on the inner modules.
    model.model.eval()
    model.fine_tuning_head.eval()
    bert = model.model.bert
    pad = model.pad_token_id
    tok = model.tk.gene_token_dict

    @torch.no_grad()
    def embed(seqs):
        """Mean last-hidden-state embedding (fp16) + classifier P(CD) for lists of token ids."""
        embs, probs = [], []
        for i in range(0, len(seqs), BATCH):
            chunk = seqs[i:i + BATCH]
            L = max(len(s) for s in chunk)
            ids = torch.full((len(chunk), L), pad, dtype=torch.long)
            for j, s in enumerate(chunk):
                ids[j, :len(s)] = torch.as_tensor(s)
            ids = ids.cuda()
            mask = (ids != pad).long()
            with torch.autocast("cuda", dtype=torch.float16):
                h = bert(input_ids=ids, attention_mask=mask).last_hidden_state
            m = mask.unsqueeze(-1).float()
            e = (h.float() * m).sum(1) / m.sum(1)
            embs.append(e)
            try:
                probs.append(torch.softmax(model.fine_tuning_head(e), dim=1)[:, 1])
            except Exception:  # noqa: BLE001
                probs.append(torch.full((len(chunk),), float("nan"), device="cuda"))
        return torch.cat(embs), torch.cat(probs)

    def cosdist(e, c):
        return 1 - torch.nn.functional.cosine_similarity(e, c.unsqueeze(0), dim=1)

    t_ids = [list(ds[int(i)]["input_ids"]) for i in tgt]
    h_ids = [list(ds[int(i)]["input_ids"]) for i in hlt]
    centroid = embed(h_ids)[0].mean(0)
    e0, p0 = embed(t_ids)
    d0 = cosdist(e0, centroid)
    print(f"[{group}] orig: mean P(CD) target {p0.nanmean().item():.3f}; "
          f"mean cosdist to healthy centroid {d0.mean().item():.4f}")

    # Sanity: our embedding + head should agree with helical's own get_outputs.
    ref = model.get_outputs(ds.select([int(i) for i in tgt[:48]]), silent=True)
    ref_p = torch.softmax(torch.as_tensor(ref), dim=1)[:, 1].numpy()
    r = np.corrcoef(ref_p, p0[:48].cpu().numpy())[0, 1]
    print(f"[{group}] sanity corr(helical get_outputs, our head) = {r:.3f}")

    present = [set(s) for s in t_ids]
    inv_tok = {v: k for k, v in tok.items()}
    counts = {}
    for s in present:
        for t in s:
            counts[t] = counts.get(t, 0) + 1

    cands = load_candidates()
    cand_set = set(cands)
    pool = sorted(inv_tok[t] for t, c in counts.items()
                  if c >= MIN_CELLS and t in inv_tok and inv_tok[t] not in cand_set
                  and str(inv_tok[t]).startswith("ENSG"))
    nulls = list(rng.choice(pool, min(null_n, len(pool)), replace=False))
    todo = [(g, 1) for g in nulls] + [(g, 0) for g in cands[:n_genes]]

    done = set()
    if os.path.exists(out_path):
        done = set(pd.read_csv(out_path).ensembl_id)
    todo = [(g, n) for g, n in todo if g not in done]
    print(f"[{group}] {len(done)} genes already done; {len(todo)} to do "
          f"(nulls first, then candidates 1..{n_genes})")

    rows, t_start = [], time.time()

    def flush():
        if not rows:
            return
        df = pd.DataFrame(rows)
        df.to_csv(out_path, mode="a", header=not os.path.exists(out_path), index=False)
        vol.commit()
        rows.clear()

    for k, (g, is_null) in enumerate(todo, 1):
        t = tok.get(g)
        cells = [] if t is None else [j for j, s in enumerate(present) if t in s]
        rec = {"ensembl_id": g, "is_null": is_null, "n_cells": len(cells), "in_vocab": t is not None,
               "shift": np.nan, "shift_sd": np.nan, "delta_p_cd": np.nan}
        if len(cells) >= MIN_CELLS:
            pert = [[x for x in t_ids[j] if x != t] for j in cells]
            e1, p1 = embed(pert)
            sh = (d0[cells] - cosdist(e1, centroid)).cpu().numpy()
            rec.update(shift=float(sh.mean()), shift_sd=float(sh.std()),
                       delta_p_cd=float((p0[cells] - p1).nanmean().item()))
        rows.append(rec)
        if k % WRITE_EVERY == 0:
            flush()
            el = time.time() - t_start
            print(f"[{group}] {k}/{len(todo)} genes, {el / 60:.1f} min, "
                  f"{el / k:.2f} s/gene, ETA {(len(todo) - k) * el / k / 60:.0f} min")
    flush()
    print(f"[{group}] finished {len(todo)} genes in {(time.time() - t_start) / 60:.1f} min")
    return group


@app.function(image=image, volumes={VOL_DIR: vol}, timeout=600, memory=16384)
def collect_remote():
    """Combine knockout results -> contract rows (one per candidate x cell type)."""
    import anndata as ad
    import numpy as np
    import pandas as pd

    vol.reload()
    var = ad.read_h5ad(SUBSET_PATH, backed="r").var
    sym = dict(zip(var["gene_ids"].astype(str), var.index.astype(str)))
    cands = load_candidates()
    out, summary = [], {}
    for group in GROUPS:
        p = f"{KO_DIR}/{group}.csv"
        if not os.path.exists(p):
            continue
        r = pd.read_csv(p).drop_duplicates("ensembl_id", keep="last")
        null = r[(r.is_null == 1) & r["shift"].notna()]["shift"]
        mu, sd = null.mean(), null.std()
        c = r[r.is_null == 0].set_index("ensembl_id")
        df = pd.DataFrame({"ensembl_id": cands})
        df = df[df.ensembl_id.isin(c.index)].copy()   # only genes actually run so far
        df["symbol"] = df.ensembl_id.map(sym)
        df["cell_type"] = group
        df["shift"] = df.ensembl_id.map(c["shift"])
        df["null_z"] = (df["shift"] - mu) / sd
        df["n_cells"] = df.ensembl_id.map(c["n_cells"]).astype(int)
        df["delta_p_cd"] = df.ensembl_id.map(c["delta_p_cd"])
        pos = df["null_z"].clip(lower=0).fillna(0)
        score = np.zeros(len(df))
        nz = pos > 0
        if nz.any():
            score[nz.values] = pos[nz].rank(method="average").values / nz.sum()
        df["score_perturbation"] = score
        out.append(df)
        summary[group] = {"n_null": int(len(null)), "null_mean": float(mu), "null_sd": float(sd),
                          "n_candidates_run": int(len(df)),
                          "n_scored": int(df["shift"].notna().sum()),
                          "n_z_gt_2": int((df["null_z"] > 2).sum())}
    res = pd.concat(out) if out else pd.DataFrame()
    return res.to_dict("records"), summary


@app.local_entrypoint()
def run_ko(n_genes: int = 500, ckpt: str = "ckpt_last"):
    for g in knockout.starmap([(grp, n_genes, ckpt) for grp in GROUPS]):
        print("done:", g)


@app.local_entrypoint()
def smoke(group: str = "fibroblast", ckpt: str = "ckpt_ep1"):
    """Tiny test run into a separate folder (doesn't touch the real results)."""
    knockout.remote(group, 20, ckpt, "_smoke", 20)


@app.local_entrypoint()
def collect():
    import json

    import pandas as pd

    records, summary = collect_remote.remote()
    df = pd.DataFrame(records)
    cols = ["ensembl_id", "symbol", "cell_type", "shift", "null_z", "score_perturbation",
            "n_cells", "delta_p_cd"]
    df["symbol"] = df["symbol"].fillna(df["ensembl_id"])
    os.makedirs("scores", exist_ok=True)
    df[cols].to_csv("scores/scores_perturbation.csv", index=False)
    os.makedirs("out", exist_ok=True)
    with open("out/ko_summary.json", "w") as f:
        json.dump(summary, f, indent=1)
    print(json.dumps(summary, indent=1))
    print(f"wrote scores/scores_perturbation.csv ({len(df)} rows)")
