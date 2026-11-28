"""Drugability weighting: a graded replacement for the 1.0 / 0.8 / 0.5 tractability multiplier.

Standalone and non-invasive: reads existing files, writes only to out/drugability/. It does NOT edit
merge.py or scores/. Run from the repo root:

    .venv/Scripts/python.exe src/drugability.py                # default floor 0.7
    .venv/Scripts/python.exe src/drugability.py --floor 0.4    # strong: multiplier range exceeds the whole top-100 score spread
    .venv/Scripts/python.exe src/drugability.py --no-direction # drop the curated direction flags

Idea: "most likely to succeed as interventions" = the target can be hit AND hitting it is a sane
thing to do. Per gene (Open Targets tractability labels, already cached in ref/opentargets):

    tier          best evidence over four routes (small molecule, antibody, other clinical modality,
                  PROTAC): approved/clinical > high-quality ligand/pocket > druggable family >
                  predicted-only. Antibody route requires an extracellular-reachable protein
                  (surface receptor or secreted ligand), same surface rule as 40_priors.py.
    class_factor  protein-family prior for the small-molecule and PROTAC routes only (GPCR/kinase/
                  protease/ion channel 1.0 ... transcription factor 0.6). Not applied to antibodies,
                  which only need the protein to be reachable.
    safety        essential / housekeeping machinery (proteasome, actin, polymerases...) is EXCLUDED
                  outright (multiplier 0): "tractable" but toxic. A soft penalty did not keep ACTB out. Optional ref/depmap_common_essentials.txt (one symbol per
                  line) extends this list if someone downloads it.
    direction     curated flags where inhibiting the gene is expected to worsen disease.

    drug_score      = tier * safety * direction                  in [0, 1]
    drug_multiplier = floor + (1 - floor) * drug_score           in [floor, 1]; no tractability -> 0

drug_multiplier REPLACES tract_multiplier (stacking both would double-penalise the same thing).
"""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import merge  # noqa: E402  (reuses build_ranking so the baseline is exactly the current pipeline)

SLIM = Path("ref/opentargets/targets_slim.json.gz")
OUT = Path("out/drugability")

SM_TIER = {"Approved Drug": 1.0, "Advanced Clinical": 0.95, "Phase 1 Clinical": 0.80,
           "High-Quality Ligand": 0.80, "High-Quality Pocket": 0.70, "Structure with Ligand": 0.65,
           "Med-Quality Pocket": 0.55, "Druggable Family": 0.50}
AB_CLIN = {"Approved Drug": 1.0, "Advanced Clinical": 0.95, "Phase 1 Clinical": 0.80}
OC_TIER = {"Approved Drug": 0.90, "Advanced Clinical": 0.85, "Phase 1 Clinical": 0.70}
PR_TIER = {"Advanced Clinical": 0.85, "Phase 1 Clinical": 0.70, "Small Molecule Binder": 0.45,
           "Literature": 0.35}
PR_WEAK = 0.20          # ubiquitination / half-life labels alone: 11k genes carry them, i.e. noise
AB_SURFACE_HIGH = 0.80  # TM/signal peptide + high-confidence membrane location
AB_SURFACE = 0.60       # surface-annotated, lower confidence
AB_SECRETED = 0.70      # soluble ligand: antibodies work well (TNF, IL-23, IL-12/23)
ESSENTIAL_RE = (r"^PSM[ABCD]\d+$|^ACT[BG]1?$|^TUB[AB]\w*$|^POLR\d\w*$|^EIF\d\w*$|^EEF\d\w*$|^CCT\d\w*$"
                r"|^CUL1$|^MCM\d$|^RAN$|^TOP2A$|^ATP1[AB]\d$|^HSP90\w+$|^SF3B\d$|^SNRP\w+$")
ESSENTIAL_FACTOR = 0.5
MULTI_ROUTE_BONUS = 0.05  # per extra independent route scoring >= 0.5, tier capped at 1.0

# class label substrings, checked in order -> best (max) factor wins
CLASS_FACTORS = [
    (("gpcr", "g protein-coupled", "protein kinase", "kinase", "protease", "ion channel", "membrane receptor",
      "nuclear receptor", "phosphatase", "transporter", "secreted protein", "cytokine"), 1.00),
    (("hydrolase", "transferase", "oxidoreductase", "lyase", "isomerase", "ligase", "enzyme"), 0.90),
    (("epigenetic", "reader", "writer", "eraser"), 0.80),
    (("transcription factor",), 0.60),
]
CLASS_DEFAULT = 0.75    # unclassified / adaptors / scaffolds

# CURATED EXCLUSION LIST, not a rule: four genes hand-checked from the top 20 where inhibition would
# plausibly worsen Crohn's or the gene is not a real target, one stated reason each (Avani's 7b review).
# Avani's ref/direction_flags.csv (order A5) is the fuller version and should replace this dict.
DIRECTION_FLAGS = {"CYLD": ("negative regulator of NF-kB; inhibition would worsen inflammation", 0.5),
                   "BCL2L11": ("pro-apoptotic BIM; 'ion channel' tractability is a ChEMBL artefact", 0.5),
                   "ERRFI1": ("EGFR feedback brake; inhibition de-represses EGFR", 0.7),
                   "KSR1": ("scaffold pseudokinase, no catalytic site to inhibit", 0.7)}


def surface_flags(t: dict) -> tuple[bool, bool, bool]:
    """(surface, high_conf, secreted); same membrane logic as 40_priors.clinical_and_tract."""
    locs = [l.lower().strip() for l in t["locs"]]
    mem = [l for l in locs if "cell membrane" in l or "plasma membrane" in l or l.startswith("membrane")]
    mem = [l for l in mem if not ("peripheral" in l and "cytoplasmic side" in l)]
    topo = any(k in l for l in mem for k in ("single-pass", "multi-pass", "gpi-anchor", "gpi-like"))
    labels = {lab for m, lab in t["tract"] if m == "AB"}
    sigp = "UniProt SigP or TMHMM" in labels
    surface = bool(mem) and (topo or sigp)
    high = surface and sigp and bool(labels & {"GO CC high conf", "UniProt loc high conf"})
    joined = " | ".join(locs)
    secreted = ("secreted" in joined or "extracellular" in joined
                or "secreted protein" in " | ".join(c.lower() for c in t["classes"]))
    return surface, high, secreted


def route_scores(t: dict) -> dict[str, float]:
    sm = max([SM_TIER[l] for m, l in t["tract"] if m == "SM" and l in SM_TIER], default=0.0)
    oc = max([OC_TIER[l] for m, l in t["tract"] if m == "OC" and l in OC_TIER], default=0.0)
    pr = max([PR_TIER[l] for m, l in t["tract"] if m == "PR" and l in PR_TIER], default=0.0)
    if pr == 0 and any(m == "PR" for m, _ in t["tract"]):
        pr = PR_WEAK
    surface, high, secreted = surface_flags(t)
    ab = max([AB_CLIN[l] for m, l in t["tract"] if m == "AB" and l in AB_CLIN], default=0.0)
    if surface:
        ab = max(ab, AB_SURFACE_HIGH if high else AB_SURFACE)
    elif secreted and any(m == "AB" for m, _ in t["tract"]):
        ab = max(ab, AB_SECRETED)
    return {"small_molecule": sm, "antibody": ab, "other_clinical": oc, "protac": pr}


def class_factor(classes: list[str]) -> float:
    text = [c.lower() for c in classes]
    best = 0.0
    for keys, f in CLASS_FACTORS:
        if any(k in c for c in text for k in keys):
            best = max(best, f)
    return best or CLASS_DEFAULT


def score_gene(t: dict) -> dict:
    cf = class_factor(t["classes"])
    routes = route_scores(t)
    # family prior only matters where the drug must bind a pocket (small molecule / degrader)
    routes = {r: v * (cf if r in ("small_molecule", "protac") else 1.0) for r, v in routes.items()}
    best_route, tier = max(routes.items(), key=lambda kv: kv[1])
    extra = sum(1 for r, v in routes.items() if r != best_route and v >= 0.5)
    tier = min(1.0, tier + MULTI_ROUTE_BONUS * extra) if tier > 0 else 0.0
    return {"best_route": best_route if tier > 0 else "none", "n_routes": int(tier > 0) + extra,
            "tier": round(tier, 3), "class_factor": cf}


def build_scores(floor: float, direction: bool) -> pd.DataFrame:
    targets = json.loads(gzip.decompress(SLIM.read_bytes()))["targets"]
    priors = pd.read_csv("scores/scores_priors.csv", usecols=["ensembl_id", "symbol", "tract_class"])
    rows = []
    for eid in priors.ensembl_id:
        t = targets.get(eid)
        rows.append({"ensembl_id": eid, **(score_gene(t) if t else
                     {"best_route": "none", "n_routes": 0, "tier": 0.0, "class_factor": 0.0})})
    df = priors.merge(pd.DataFrame(rows), on="ensembl_id", validate="one_to_one")
    flag = df.symbol.map(lambda s: DIRECTION_FLAGS.get(s, (None, 1.0))[1] if direction else 1.0)
    df["direction_factor"] = flag
    df["direction_note"] = df.symbol.map(lambda s: DIRECTION_FLAGS.get(s, ("", 1.0))[0] if direction else "")
    ess = set()
    f = Path("ref/depmap_common_essentials.txt")
    if f.exists():
        ess = set(f.read_text().split())
        print(f"[safety] {len(ess)} DepMap common essentials loaded")
    df["essential"] = (df.symbol.str.contains(ESSENTIAL_RE, regex=True) | df.symbol.isin(ess)).astype(int)
    df["safety_factor"] = np.where(df.essential == 1, ESSENTIAL_FACTOR, 1.0)
    df["drug_score"] = (df.tier * df.safety_factor * df.direction_factor).round(4)
    df["drug_multiplier"] = np.where(df.tier > 0, floor + (1 - floor) * df.drug_score, 0.0).round(4)
    df.loc[df.essential == 1, "drug_multiplier"] = 0.0  # essential/housekeeping: explicit exclusion, not a soft penalty
    return df


def rerank(drug: pd.DataFrame, floor: float, anchors: bool = True) -> tuple[pd.DataFrame, pd.DataFrame]:
    """(baseline, drug-weighted), both full rankings with a 'rank' column; same weights and filters."""
    base = merge.build_ranking(dict(merge.WEIGHTS), anchors=anchors)
    new = base.merge(drug[["ensembl_id", "best_route", "n_routes", "tier", "class_factor",
                           "safety_factor", "direction_factor", "drug_score", "drug_multiplier"]],
                     on="ensembl_id", validate="one_to_one")
    weighted = sum(new[c] * w for c, w in merge.WEIGHTS.items())
    soft = np.where(new.soft_downweighted == 1, merge.SOFT_FACTOR, 1.0)
    new["final_score_old"] = new.final_score
    new["final_score"] = weighted * new.drug_multiplier * soft
    new = new[new.drug_multiplier > 0].sort_values(["final_score", "symbol"], ascending=[False, True])
    new["rank_old"] = new["rank"]
    if anchors:  # same rule as merge.py variant B: IBD indication at phase >= 3 is forced into the top 100
        new["anchor"] = (new.score_clinical >= merge.ANCHOR_MIN_CLINICAL).astype(int)
        fill = new[new.anchor == 0].head(merge.TOP_N - int(new.anchor.sum())).index
        keep = new.index.isin(fill) | (new.anchor == 1).values
        new = pd.concat([new[keep], new[~keep]])
    new["rank"] = np.arange(1, len(new) + 1)
    return base, new.reset_index(drop=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--floor", type=float, default=0.7, help="multiplier for a drug_score of 0 (default 0.7; 0.4 acts as a filter, see docs)")
    ap.add_argument("--no-direction", action="store_true")
    ap.add_argument("--no-anchors", action="store_true", help="compare against the no-anchor pipeline instead of variant B")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)

    drug = build_scores(args.floor, direction=not args.no_direction)
    drug.to_csv(OUT / "drugability_scores.csv", index=False)
    print("\ndrug_multiplier distribution (all genes with tractability):")
    print(drug[drug.tier > 0].drug_multiplier.describe().round(3).to_string())
    print("\nbest route:", drug[drug.tier > 0].best_route.value_counts().to_dict())

    base, new = rerank(drug, args.floor, anchors=not args.no_anchors)
    top_old, top_new = base.head(100), new.head(100)
    new.to_csv(OUT / "ranking_full_drugweighted.csv", index=False)
    top_new[["rank", "symbol"]].rename(columns={"symbol": "gene"}).to_csv(OUT / "submission_drugweighted.csv", index=False)
    top_new.to_csv(OUT / "submission_drugweighted_annotated.csv", index=False)

    entered = sorted(set(top_new.symbol) - set(top_old.symbol))
    left = sorted(set(top_old.symbol) - set(top_new.symbol))
    print(f"\n=== top 100 vs baseline (variant B unless --no-anchors) ===\nenter ({len(entered)}): {entered}\nleave ({len(left)}): {left}")
    smoke = ["TNF", "TNFSF15", "ITGA4", "IL23A", "IL12B", "JAK1", "IL6ST", "OSMR", "IL11"]
    r_old = base.set_index("symbol")["rank"]
    r_new = new.set_index("symbol")["rank"]
    print("\nsmoke targets (rank old -> new):")
    for s in smoke + ["JAK2", "JAK3", "TYK2", "S1PR1", "ITGB7", "IL7R"]:
        print(f"  {s:8s} {r_old.get(s, 'n/a')!s:>6} -> {r_new.get(s, 'n/a')!s:>6}")
    print(f"smoke in top 100: {sum(s in set(top_old.symbol) for s in smoke)}/9 -> "
          f"{sum(s in set(top_new.symbol) for s in smoke)}/9")

    m = lambda d: d.merge(drug[["ensembl_id", "drug_score"]], on="ensembl_id", suffixes=("_x", ""))["drug_score"]
    print(f"\nmean drug_score of top 100: {m(top_old).mean():.3f} -> {top_new.drug_score.mean():.3f}")
    nov = lambda d: int((d.clin_max_phase == 0).sum())
    print(f"novel (phase 0) genes in top 100: {nov(top_old)} -> {nov(top_new)}")
    print("route mix top 100:", top_new.best_route.value_counts().to_dict())
    print("cell types top 100:", top_old.cell_type.value_counts().to_dict(), "->",
          top_new.cell_type.value_counts().to_dict())
    print("\nbiggest drops (old rank <= 100):")
    drops = new[(new.rank_old <= 100)].assign(delta=lambda d: d["rank"] - d.rank_old).nlargest(12, "delta")
    print(drops[["symbol", "rank_old", "rank", "tract_class", "best_route", "tier", "class_factor"]].to_string(index=False))
    print("\nbiggest climbs (new rank <= 100):")
    climbs = new[new["rank"] <= 100].assign(delta=lambda d: d.rank_old - d["rank"]).nlargest(12, "delta")
    print(climbs[["symbol", "rank_old", "rank", "tract_class", "best_route", "tier", "class_factor"]].to_string(index=False))
    print("\nnew top 25:")
    print(top_new.head(25)[["rank", "symbol", "cell_type", "best_route", "tier", "class_factor",
                            "drug_multiplier", "final_score"]].round(3).to_string(index=False))


if __name__ == "__main__":
    main()
