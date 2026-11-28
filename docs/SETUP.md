# SETUP.md — give this one file to Claude Code

**Claude Code: set up this repo from this file, then stop.**

1. Create every file below at the exact path shown, with the content between the `~~~~` fences
   copied verbatim (inner ``` blocks are part of the content).
2. **Do not overwrite** existing `README.md`, `requirements.txt`, `src/00_recon.py` or
   `src/merge.py`. If `.gitignore` already exists, append any missing lines instead of replacing it.
   If any other target file already exists, show me a diff and ask before overwriting.
3. Create empty folders with a `.gitkeep`: `data/`, `scores/`, `out/`.
4. Run `python src/check_contract.py` with no argument and confirm it prints its usage text
   (proves it imports). Then `git add` the new files and show me `git status`. Don't commit.
5. Tell me in 3 lines what you created. Then delete this SETUP.md (its content now lives in the
   files it created).

Everything after this point is file content.

---

## File: `CLAUDE.md`

~~~~markdown
# CLAUDE.md — Imperial BioHack, Helical track (shared by all builders)

Claude Code: read this whole file first, then the packet file for the person you're working with
(ask them "Which packet are you — A, B or C?" if they haven't said). Stay inside that packet.

## The task in one paragraph
24h hackathon (closes **12:00 Sun 29 Nov**). From a curated single-cell RNA-seq atlas of
**Crohn's disease** (healthy / intermediate / diseased donors; focus cells = **fibroblasts and
macrophages**, monocytes also present) we submit a ranked CSV of **100 drug targets** + a
half-page rationale. Two submissions, best counts. Must beat a differential-expression (DE)
baseline already on the leaderboard.

Scoring (100): hit recovery vs a hidden list built from genetic/clinical/experimental evidence
(35 overlap + 15 ranking quality) · functional coverage of IBD biology (25) · rationale (25).

## Approach (settled — do not redesign)
Pseudobulk by cell type × sample → five scoring channels, each rank-normalised to 0–1 →
weighted sum → × tractability multiplier → top 100.

| Channel | Owner | Sub 1 (20:00 Sat) | Sub 2 (11:00 Sun) |
|---|---|---|---|
| Cell-type specificity | A (Zaki) | 0.20 | 0.15 |
| Disease specificity | A (Zaki) | 0.20 | 0.15 |
| Monotonic trend healthy→intermediate→diseased | A (Zaki) | 0.10 | 0.10 |
| Genetics (Open Targets + TWAS floor) | B (Avani) | 0.30 | 0.25 |
| Clinical precedence | B (Avani) | 0.20 | 0.15 |
| Geneformer in-silico knockout | C (Finn) | — | 0.20 |

Tractability multiplier (B): 1.0 membrane receptor / enzyme, 0.8 secreted, 0.5 other.
Genes with no tractability in any modality are dropped.

## People and packets
| Packet | Who | Owns | Hard deadlines |
|---|---|---|---|
| **A — Lead / Data** | Zaki | recon, gene map, pseudobulk, 3 expression scores, `src/merge.py`, submissions, rationale | expression scores 18:30 · Sub 1 20:00 · Sub 2 11:00 |
| **B — Priors** | Avani (leaves ~20:00) | Open Targets pull, genetics, clinical, tractability, TWAS list, blacklist | priors v1 18:00 · handover note before leaving |
| **C — Models** | Finn (overnight) | Helical/Geneformer fine-tune + in-silico knockout | go/no-go 21:30 · scores 01:00 · **hard abort 02:00** |

Packet files: `docs/packet_A_lead.md`, `docs/packet_B_priors.md`, `docs/packet_C_models.md`.

## Ground rules
1. **Only edit files your packet owns.** Everyone else hands over a CSV in `scores/`. Only A runs
   `src/merge.py` and only A submits. There is exactly one version of the answer.
2. **Canonical gene key = Ensembl gene ID** (`ENSG` + 11 digits, no version suffix like `.15`).
   Always carry `symbol` alongside. Every join asserts its match rate (see below).
3. **Validate before you push:** `python src/check_contract.py scores/<your_file>.csv`. It must
   print `OK`. A file that fails the checker does not get merged.
4. **Cache every external pull to `data/` on first success.** Never re-hit an API in a loop.
5. **Never fill missing values with mid-ranks.** No evidence = 0. Rank-normalise only non-zero
   values onto (0, 1].
6. Commit small and often: `git pull --rebase && git add <your files> && git commit && git push`.
7. `data/` is gitignored (atlas, caches). Small reference lists we must share go in `ref/`.
8. If something blocks you for 20+ minutes, tell Zaki in person. Don't silently re-plan.

## File contracts (authoritative — `src/check_contract.py` enforces these)

### `scores/scores_expression.csv` — owner A
One row per gene × focus cell type (`fibroblast`, `macrophage`).
```
ensembl_id,symbol,cell_type,pct_expressing,log2fc,pval,rho_trend,score_specificity,score_disease,score_trend
```
- `cell_type` ∈ {fibroblast, macrophage}. Scores in [0,1]. `pct_expressing` in [0,1].
- Genes expressed in <10% of target cells: keep the row, set all three scores to 0.

### `scores/scores_priors.csv` — owner B
One row per gene.
```
ensembl_id,symbol,gen_IBD,gen_CD,gen_UC,l2g_IBD,l2g_CD,l2g_UC,twas_hit,score_genetic,clin_max_phase,clin_ibd,score_clinical,tract_class,tract_multiplier
```
- `twas_hit`, `clin_ibd` ∈ {0,1}. `clin_max_phase` ∈ {0,0.5,1,2,3,4} (0.5 = early phase 1).
- `tract_class` ∈ {receptor_enzyme, secreted, other, none}; `tract_multiplier` ∈ {1.0, 0.8, 0.5, 0}.
- `score_genetic`, `score_clinical` in [0,1].

### `scores/blacklist.txt` + `scores/blacklist_counts.csv` — owner B
`blacklist.txt`: one Ensembl ID per line (hard removals).
`blacklist_counts.csv`: `class,pattern,n_removed` — goes verbatim into the rationale.
`ref/soft_downweight.txt`: Ensembl IDs that get × 0.85 (MSigDB hallmark IFN-α, IFN-γ,
inflammatory response, TNFα-via-NF-κB).

### `scores/scores_perturbation.csv` — owner C
```
ensembl_id,symbol,cell_type,shift,null_z,score_perturbation
```
Plus `out/model_report.md`: held-out-patient accuracy/AUROC, n genes perturbed, null method,
Spearman rho between perturbation ranking and the DE ranking.

### `out/submission.csv` — owner A
```
rank,gene
1,TNF
```
Exactly 100 rows, ranks 1–100, no duplicates. `out/submission_annotated.csv` carries every score
column + cell type (for the rationale and presentation; never submitted).

## Decisions already made (don't relitigate — reasons in `docs/decisions.md`)
- Atlas is **Crohn's only** → genetics = 0.7 × CD + 0.3 × IBD, **direct** associations (indirect
  IBD already contains CD evidence → double-count). UC pulled and kept as a column, not scored.
- Genetics is a score, not a filter. TWAS = floor inside genetics: max(OT score, 0.5 if TWAS hit).
- Known targets stay in (TNF, TNFSF15, ITGA4, ITGB7, IL23A, IL12B, JAK1–3, S1PR1, IL6ST, OSMR,
  IL11, IL7R). The smoke test needs several of these in the top 100.
- 10% expression filter zeros the expression scores; it does not drop the gene.
- No rank-slot quotas; pure weighted score + eye check.
- Monocytes are in the denominator of the specificity score. Monocyte-only markers must not crowd
  the top 100.
- External data is allowed (confirmed by Helical).

## Hard blacklist (B builds, A applies)
Prefixes: `RPL`, `RPS`, `MT-`, `HBA`, `HBB`, `HBD`, histones (`H1-`, `H2A`, `H2B`, `H3`, `H4`),
`IGH`, `IGK`, `IGL`, `HLA-`, `LINC`, suffix `-AS1`.

## Timeline (Sat → Sun)
| Time | Milestone | Who |
|---|---|---|
| 16:30 | Recon output committed to `docs/recon.md` | Zaki |
| 17:00 | `ref/ot_targets.csv` (Ensembl↔symbol reference) pushed | Avani |
| 18:00 | `scores_priors.csv` + blacklist v1 pushed | Avani |
| 18:30 | `scores_expression.csv` v1 pushed; candidate gene list to Finn | Zaki |
| 19:00 | Merge dry run + smoke test | Zaki |
| 19:30 | Pre-submission checklist; rationale v1 | Zaki (+ Avani checks) |
| **20:00** | **Submission 1** | Zaki |
| 20:00 | Avani writes `docs/handover_B.md`, leaves | Avani |
| 21:30 | Classifier go/no-go (held-out AUROC) | Finn |
| 01:00 | `scores_perturbation.csv` | Finn |
| **02:00** | **Hard abort for the model layer** | Finn |
| 07:00–09:30 | Ensemble, re-weight from Sub 1 score | Zaki |
| 10:30 | Rationale final | Zaki |
| **11:00** | **Submission 2** | Zaki |

## Join check (use everywhere)
```python
def assert_join(left, right, key="ensembl_id", min_rate=0.9, name=""):
    rate = left[key].isin(right[key]).mean()
    print(f"[join {name}] {rate:.1%} of left keys matched")
    assert rate >= min_rate, f"join {name} matched only {rate:.1%} — check gene IDs"
```
(For priors ⋈ expression the rate is naturally lower — most expressed genes have no genetic
evidence. There, check that ≥90% of genes with `score_genetic > 0` found a match.)

## Biology primer for non-biologists
https://claude.ai/artifact/7dGvggMeUbhgfEmnWZu2ia
~~~~

---

## File: `docs/START_HERE.md`

~~~~markdown
# Start here — paste one line into Claude Code on your machine

Everyone: `git pull`, open Claude Code in the repo root (it reads `CLAUDE.md` automatically),
then paste your line.

**A — Zaki (lead / data):**
> I'm Zaki, builder A. Read CLAUDE.md and docs/packet_A_lead.md. Start with A1 recon on the atlas at <path>, write docs/recon.md, and stop to show me before A3.

**B — Avani (priors, leaves ~20:00):**
> I'm Avani, builder B. Read CLAUDE.md and docs/packet_B_priors.md. Start with B1 (HGNC gene reference), then B2. Check the Open Targets schema with one small query before any bulk pull. Validate every output with src/check_contract.py.

**C — Finn (models, overnight):**
> I'm Finn, builder C. Read CLAUDE.md and docs/packet_C_models.md. Start with C1: install helical, confirm a GPU, and find Helical's Geneformer fine-tuning and in-silico perturbation notebooks. Wait for docs/recon.md before writing the data loader.

Checkpoints are in the CLAUDE.md timeline. If you're 20+ minutes behind a checkpoint, tell Zaki.
~~~~

---

## File: `docs/packet_A_lead.md`

~~~~markdown
# Packet A — Lead / Data (Zaki) — CRITICAL PATH

You own: `src/00_recon.py`, `src/10_gene_map.py`, `src/20_pseudobulk.py`,
`src/30_expression_scores.py`, `src/merge.py`, `out/`, `docs/recon.md`, the rationale.
Nothing else blocks Submission 1 except you. Protect 20:00 above everything.

## A1. Recon — by 16:30
Load with `sc.read_h5ad(path, backed="r")` and write `docs/recon.md` with:
1. `adata.shape`
2. `adata.obs.columns` and, for every column with < 60 unique values, its `value_counts()`
3. Which columns are: **cell type**, **disease state**, **donor/patient**, **sample** (a donor can
   have both a non-inflamed and an inflamed sample — check whether a sample/biopsy column exists)
4. Exact spelling of fibroblast, macrophage and monocyte labels; are there subtypes?
   Are T cells / epithelium present?
5. What the disease-state values are and how many donors/samples sit in each.
   Is "intermediate" non-inflamed tissue from patients, or mild disease?
6. `adata.var.head()` — symbols, Ensembl IDs, or both?
7. Raw counts or normalised? Check `adata.X[:5,:10]`, `adata.layers.keys()`, `adata.raw`.
   Raw counts are non-negative integers.

Commit `docs/recon.md` immediately; B and C read it. Then fill in the `COLS` dict at the top of
`src/20_pseudobulk.py` so no column name is ever typed twice.

Write `data/fibroblasts.h5ad`, `data/macrophages.h5ad` subsets (plus monocytes if it saves time).

## A2. Gene map — by 17:15
Input: atlas `var` + B's `ref/ot_targets.csv` (ensembl_id, symbol, synonyms).
Output: `data/gene_map.csv` — `atlas_gene, ensembl_id, symbol`.
- If the atlas already has Ensembl IDs, strip version suffixes and you're done.
- If symbols only: map approved symbol first, then synonyms; log unmapped count. Expect >90%
  of protein-coding genes to map.

## A3. Pseudobulk — by 17:45
- Unit = **cell type × sample** (sample = donor × tissue state; fall back to donor if no sample column).
- Sum **raw counts**, drop pseudobulk samples with < 10 cells, normalise to CPM, `log1p`.
- Keep per (cell type, gene): `pct_expressing` = fraction of that cell type's cells with count > 0.
- Save `data/pseudobulk_logcpm.parquet` (rows = samples, cols = genes) + `data/pseudobulk_meta.csv`.

## A4. Three expression scores — by 18:30
For each target cell type T ∈ {fibroblast, macrophage}:

**score_specificity** — healthy samples only. Mean CPM per cell type (average of per-sample CPM).
`spec = CPM_T / sum over ALL cell types` (monocytes included in the denominator).

**score_disease** — within T: diseased vs healthy samples.
`log2fc` = difference in mean log-CPM (convert to log2), `pval` = Mann–Whitney U across samples.
`raw = max(log2fc, 0) * -log10(pval)` (we rank up-regulated genes; drugs mostly inhibit).

**score_trend** — within T: Spearman rho between ordinal state (healthy 0, intermediate 1,
diseased 2) and per-sample log-CPM. `raw = max(rho, 0)`.

Then:
- Genes with `pct_expressing < 0.10` in T → all three scores = 0 (row kept).
- Rank-normalise each score's non-zero values to (0, 1]; zeros stay 0.
- Write `scores/scores_expression.csv` (contract in CLAUDE.md). Run
  `python src/check_contract.py scores/scores_expression.csv`.
- Send C the **candidate list**: top 2,500 genes by mean of the three scores, either cell type →
  `ref/candidates_for_ko.txt`.

Optional if ahead: monocyte→macrophage maturation axis (genes rising monocyte → macrophage within
diseased samples) as an extra column; not weighted in Sub 1.

## A5. Merge — dry run 19:00, final 19:45
`src/merge.py` already exists (blacklist + smoke test). Check its expected columns against
CLAUDE.md contracts at 18:00 and adapt the merge, not the contracts.
1. Join expression (gene × cell type) to priors (gene) on `ensembl_id`; assert join.
2. Apply `scores/blacklist.txt` (remove) and `ref/soft_downweight.txt` (× 0.85).
3. Drop `tract_class == none`. Weighted sum (CLAUDE.md weights) × `tract_multiplier`.
4. Per gene keep the max over cell types; record which cell type won.
5. Top 100 → `out/submission.csv` + `out/submission_annotated.csv`.

## A6. Pre-submission checklist (19:30) — Avani double-checks with you
- [ ] Exactly 100 rows, ranks 1–100, no gaps or duplicates
- [ ] Gene identifiers resolvable (symbols, no blanks)
- [ ] Smoke test: several of TNF, TNFSF15, ITGA4, IL23A, IL12B, JAK1, IL6ST, OSMR, IL11 present.
      None present → pipeline broken; check gene-ID join, then blacklist, then tractability.
- [ ] grep output for `RPL`, `RPS`, `MT-`, `IGH`, `HLA-` → nothing
- [ ] Top 20 read by eye; someone can say why each is there
- [ ] Both cell types represented (not 95% macrophage)
- [ ] Monocyte-only markers not crowding the list
- [ ] Some novel candidates below rank 50 (no clinical precedence)
- [ ] Rationale v1 saved to `out/rationale.md`
- [ ] Submit before 20:00, not at 19:59

## A7. After Sub 1
- Read the leaderboard score vs the DE baseline; note it in `docs/decisions.md`.
- 07:00: merge `scores_perturbation.csv` if C delivered sane output; otherwise re-weight the five
  channels and spend the morning on the rationale.
- Rationale structure: `docs/rationale_skeleton.md`. Final by 10:30, Sub 2 by 11:00.
~~~~

---

## File: `docs/packet_B_priors.md`

~~~~markdown
# Packet B — Priors (Avani, leaving ~20:00)

You own: `src/40_priors.py` (split into helpers if you like), `ref/ot_targets.csv`,
`ref/twas_devall2022.csv`, `ref/soft_downweight.txt`, `scores/scores_priors.csv`,
`scores/blacklist.txt`, `scores/blacklist_counts.csv`, `docs/handover_B.md`.

Your work does **not** need the atlas, so start now. Everything you pull is cached to `data/`
(gitignored); small derived lists go in `ref/` (committed).

API: Open Targets Platform GraphQL `https://api.platform.opentargets.org/api/v4/graphql` (no key).
**Before any bulk pull, run one small query and check the field names against the live schema**
(the playground at https://api.platform.opentargets.org/api/v4/graphql/browser helps). Field
names below describe what to get; the exact schema may differ.

## B1. Gene reference — by 17:00 (A is waiting on it)
Download the HGNC complete set (genenames.org → Downloads → "Complete HGNC dataset", TSV).
Write `ref/ot_targets.csv`: `ensembl_id, symbol, synonyms` (synonyms = alias + previous symbols,
`|`-separated). Protein-coding genes are enough. Commit and tell Zaki.

## B2. Genetics — by 17:45
For each disease, pull **direct** associations (`enableIndirect: false`), paginating until done:
- `EFO_0000384` Crohn's disease → `gen_CD`, `l2g_CD`
- `EFO_0003767` inflammatory bowel disease → `gen_IBD`, `l2g_IBD`
- `EFO_0000729` ulcerative colitis → `gen_UC`, `l2g_UC` (kept as a column, NOT scored)

Per gene: `gen_*` = datatype score `genetic_association`; `l2g_*` = datasource score
`gwas_credible_sets` (annotation only). Missing = 0. Cache raw JSON to
`data/opentargets_assoc_<efo>.json`.

Why direct: indirect IBD already contains Crohn's evidence, so 0.7×CD + 0.3×IBD would count it twice.

```
genetic_raw   = 0.7 * gen_CD + 0.3 * gen_IBD
genetic_raw   = max(genetic_raw, 0.5)  if twas_hit == 1
score_genetic = rank-normalise non-zero genetic_raw onto (0, 1]; zeros stay 0
```

## B3. TWAS list — timebox 45 min, by 18:00
Devall, Carreras-Torres et al., *J Crohn's Colitis* 2022;16(2):275–285 (PMC8864630).
Get the supplementary tables; extract genes significant for CD or IBD in any tissue/cell
category → `ref/twas_devall2022.csv` (`symbol, ensembl_id, trait, tissue`). Map via B1.
`twas_hit = 1` for those genes. If the supplement is unreachable after 45 min: set all
`twas_hit = 0`, note it in `docs/handover_B.md`, move on.

## B4. Clinical precedence — by 18:00
Query targets in batches of ~500 Ensembl IDs (protein-coding universe from B1). For each target,
get its known drugs / clinical candidates with indication and phase. Cache to `data/`.

```
clin_max_phase = max phase across all drugs/indications (4 = approved; 0 if none)
clin_ibd       = 1 if any indication is CD / UC / IBD
per drug-indication pair:
    w   = 1.0 if indication is CD/UC/IBD
          0.7 if indication is immune-mediated (therapeutic area EFO_0000540 immune system disease)
          0.4 otherwise
    val = (phase / 4) * w
score_clinical = max val over pairs   (already 0–1 and meaningful — do NOT rank-normalise)
```

## B5. Tractability multiplier — by 18:00
Same batched target query: tractability (modalities SM / AB / PR / OC, each label true/false),
target class, subcellular location.
```
none            -> no tractability label true in any modality       -> multiplier 0 (dropped)
receptor_enzyme -> target class is enzyme / kinase / protease / membrane receptor / GPCR /
                   ion channel / transporter / nuclear receptor,
                   OR located at plasma membrane AND antibody-tractable -> 1.0
secreted        -> located secreted / extracellular (and not the above)  -> 0.8
other           -> anything else with some tractability                  -> 0.5
```
Sanity check before pushing: TNF, IL23A, IL12B, IL11 must NOT be `none`; ITGA4, OSMR, IL6ST,
JAK1 should be `receptor_enzyme`. If any known target lands on `none`, fix the rule, not the gene.

## B6. Blacklist + soft down-weight — by 18:00
Hard blacklist (match on symbol, write Ensembl IDs to `scores/blacklist.txt`):
`RPL*`, `RPS*`, `MT-*`, `HBA*`, `HBB*`, `HBD`, `H1-*`, `H2A*`, `H2B*`, `H3*`, `H4*`, `IGH*`,
`IGK*`, `IGL*`, `HLA-*`, `LINC*`, `*-AS1`.
Careful: `H3*` and `H4*` must not catch real genes. Restrict histones to HGNC's histone gene
group, or check what matches before writing the list.
`scores/blacklist_counts.csv`: `class,pattern,n_removed`.

Soft down-weight (× 0.85, applied by A): MSigDB hallmark sets via
`gseapy.get_library("MSigDB_Hallmark_2020")` — "Interferon Alpha Response", "Interferon Gamma
Response", "Inflammatory Response", "TNF-alpha Signaling via NF-kB" → Ensembl IDs →
`ref/soft_downweight.txt`.

## B7. Write + validate — 18:00 hard
Assemble `scores/scores_priors.csv` (contract in CLAUDE.md), then:
```
python src/check_contract.py scores/scores_priors.csv
python src/check_contract.py scores/blacklist_counts.csv
```
Push and tell Zaki. A v1 at 18:00 with TWAS missing beats a perfect file at 19:00.

## B8. 18:00–20:00 — support Zaki
- Run the A6 pre-submission checklist with him at 19:30.
- Draft two rationale paragraphs into `out/rationale_B_notes.md`: (1) genetics: L2G, direct
  associations, CD weighting, TWAS floor, the bias caveat (L2G is trained partly on known drug
  targets); (2) genes excluded: classes + counts from `blacklist_counts.csv`, plus one biological
  exclusion with a reason.

## B9. Before you leave (~20:00)
`docs/handover_B.md`: what's done, cache file paths, anything half-finished, known issues
(e.g. "TWAS supplement unreachable", "3 known targets mapped to `other`").
~~~~

---

## File: `docs/packet_C_models.md`

~~~~markdown
# Packet C — Models (Finn, overnight) — OFF the critical path

You own: `src/50_finetune.py`, `src/60_insilico_ko.py`, `scores/scores_perturbation.csv`,
`out/model_report.md`. Submission 1 does not depend on you, so a broken model costs us upside,
not the score. **Hard abort 02:00**: if the output isn't sane by then, stop and say so.

The honest framing (it goes in the rationale): published benchmarks show these models often fail
to beat simple linear baselines on perturbation prediction (Ahlmann-Eltze et al., *Nat Methods*
2025). So we fine-tune rather than run zero-shot, give the model only 0.20 weight, and report how
much its ranking agrees with plain DE.

## C1. Now → 16:45: environment and GPU
- `pip install helical --extra-index-url https://download.pytorch.org/whl/cu128`
- Confirm a GPU: `nvidia-smi`, `torch.cuda.is_available()`. If there's a queue (Nebius credits),
  book time now and build scaffolding while you wait.
- The Helical MCP is not connected to our Claude sessions, so use the `helical` Python package.
  Start from Helical's own Geneformer fine-tuning and in-silico perturbation notebooks rather
  than writing the loops from scratch.
- Pick the smallest Geneformer variant that runs comfortably; speed beats size tonight.

## C2. 16:45 → 21:30: fine-tune a disease-state classifier
Wait for `docs/recon.md` (A, ~16:30) for column names and A's `data/gene_map.csv` (~17:15).
Geneformer tokenises **raw counts** keyed on **Ensembl IDs**.
- Cells: fibroblasts + macrophages only. Label = donor disease status, **healthy vs diseased**.
  Leave intermediate out of training; keep it for a sanity check afterwards.
- **Split by donor, never by cell** (`GroupShuffleSplit` on donor ID). Hold out ~20–25% of
  donors, with both classes in the test set. Random cell splits leak and look falsely good.
- Cap cells per donor per cell type (e.g. ≤ 300) so a few big donors don't dominate.
- Report held-out-donor accuracy and AUROC, per cell type.

**Go/no-go at 21:30** (tell Zaki):
| Held-out AUROC | Decision |
|---|---|
| ≥ 0.70 | Go to C3 |
| 0.60–0.70 | Go, flag as weak in the report |
| < 0.60 | Stop. Optional fallback: Tahoe-x1 gene embeddings for a centrality score if before midnight; otherwise drop the layer |

Bonus check: do intermediate-donor cells score between healthy and diseased? Note it in the report.

## C3. 21:30 → 01:00: in-silico knockout
Candidates: `ref/candidates_for_ko.txt` (A's top ~2,500). Order matters: run the top 500 first,
write results, then extend. A partial file on time beats a full file late.

For each target cell type, take ~200 **diseased** cells. For each candidate gene, in cells that
express it:
```
delete the gene from the cell's input -> re-embed
shift = dist(original, healthy_centroid) - dist(perturbed, healthy_centroid)
        (positive = deletion moves the cell towards healthy)
gene shift = mean over cells
```
Null: knock out ~200 random expressed genes not in the candidate list. Then
`null_z = (shift - mean_null) / sd_null` and
`score_perturbation` = rank-normalise `max(null_z, 0)` onto (0, 1], zeros stay 0.

Write `scores/scores_perturbation.csv` (contract in CLAUDE.md) and run
`python src/check_contract.py scores/scores_perturbation.csv`. Push.

## C4. By 01:30: `out/model_report.md`
- Model variant, cells/donors used, split, held-out AUROC per cell type
- Number of genes perturbed, null method, how many genes have null_z > 2
- **Spearman rho between `score_perturbation` and `score_disease`** (from A's file) per cell type
- Top 15 genes by perturbation score, with a one-line sanity read
- Anything that broke

If rho is very high (> 0.8), the model mostly recapitulates DE. Say so plainly; that's an
honest, useful finding.

## C5. Hand back
Message Zaki when the file is pushed. Sleep shift per the team plan. If you're the only one up
at 02:00 and it isn't working, stop: a clean "we tried, it didn't separate the states" sentence
in the rationale is worth more than a broken channel.
~~~~

---

## File: `docs/decisions.md`

~~~~markdown
# Decisions log (Sat 28 Nov)

1. **Genetics = 0.7 × CD + 0.3 × IBD, direct associations.** Atlas is Crohn's only (confirmed
   15:59). UC (EFO_0000729) is pulled and kept as a column, not scored. Indirect IBD already
   includes Crohn's evidence, so combining indirect scores would double-count.
2. **Genetics is a score, not a filter.** A hard filter kills novel candidates and the
   functional-coverage score. Capped at 0.30 because L2G is trained partly on known drug
   targets (good for hit recovery, biased against novelty).
3. **TWAS = floor inside genetics:** max(OT score, 0.5 if TWAS hit). Source: Devall,
   Carreras-Torres et al., J Crohn's Colitis 2022;16(2):275. TWAS on its own over-calls
   neighbouring co-regulated genes and uses bulk tissue (Wainberg et al., Nat Genet 2019), so it
   rescues genes rather than leading.
4. **10% expression filter zeros the expression scores; it doesn't drop the gene.** Otherwise
   low-abundance cytokines (TNF, IL23A, IL12B) vanish.
5. **No rank-slot quotas.** Pure weighted score; the checklist catches a bad shape.
6. **Tractability multiplier** 1.0 receptor/enzyme, 0.8 secreted, 0.5 other; no tractability → drop.
7. **Sparse channels:** no evidence = 0, never a mid-rank.
8. **External data allowed** (Helical, 15:54).
9. **Foundation model at 0.20, fine-tuned, not zero-shot**, with the model-vs-DE rank
   correlation reported (Ahlmann-Eltze et al., Nat Methods 2025).
10. **Known targets stay in.** Hidden list draws on clinical evidence.

## Citation corrections for the rationale
- The TWAS paper's first author is **Devall**, not Carreras-Torres. Abstract: 78 novel genes by
  compartment (19 immune, 25 epithelial, 22 mesenchymal). Verify the build plan's
  "39 novel genes" figure before quoting it.
- Kedzierska et al. (Genome Biology 2025) tested zero-shot cell embeddings, not perturbation.
  Cite Ahlmann-Eltze for the perturbation claim.

## Worked-example candidate
IL6ST / OSM–OSMR (fibroblast–macrophage circuit). Source paper (Immunai/AstraZeneca, bioRxiv
2026.02.06.699999): IL6ST knockout in fibroblasts (+OSM) was anti-fibrotic; in macrophages it
*increased* inflammation. Same gene, opposite effect by cell type: the case for cell-type
resolution. Backup: PTGIR in macrophages.

## Open
- Hidden list: approved vs novel targets? Unanswered; assuming approved targets count.
- CSV format: get a Helical scientist to eyeball it before Sub 1.
- Sub 1 leaderboard score vs DE baseline: fill in after 20:00.
~~~~

---

## File: `docs/rationale_skeleton.md`

~~~~markdown
# Rationale skeleton (≈ half a page) — owner A

Graded on: data use, model use, ranking logic, avoiding certain genes, one example target.
One short paragraph each, in that order. Plain declarative sentences. Fill every [ ] with a real
number from our files. If something didn't work, say so in one sentence and say what we did instead.

**Data use.** We pseudobulked the Crohn's atlas by cell type × sample ([n] samples, [n] donors)
and scored fibroblasts and macrophages, with monocytes in the comparison group. We used the
intermediate group ([non-inflamed patient tissue / mild disease]) as a gradient, not a binary:
genes that rise steadily healthy → intermediate → inflamed are more likely upstream than genes
that spike only at the extreme.

**Genetics.** Expression cannot separate cause from consequence; DNA can. We added Open Targets
genetic association scores for Crohn's (0.7) and IBD (0.3), direct associations, driven by the
L2G locus-to-gene model, with a published IBD TWAS (Devall et al. 2022) as a floor. L2G is
trained partly on known drug targets, so we capped genetics at [0.30] of the score.

**Model use.** [Geneformer variant] fine-tuned on held-out donors to separate healthy from
diseased cells (held-out AUROC [x]). In-silico knockout ranked [n] candidates by how far
deleting each gene moves diseased cells towards the healthy centroid. DE finds what differs;
perturbation finds what holds the state up. These models often fail to beat linear baselines
(Ahlmann-Eltze et al. 2025), so the model is one vote at 0.20; its ranking correlated with DE at
rho = [x]. [If dropped: say why in one sentence.]

**Ranking logic.** Five channels, rank-normalised, weighted sum, multiplied by tractability
(1.0 receptor/enzyme, 0.8 secreted, 0.5 other). Multiplicative, so an undruggable gene cannot
float to the top on evidence alone.

**Genes we excluded.** We removed [n] genes across seven classes (ribosomal [n], mitochondrial
[n], haemoglobin [n], histone [n], immunoglobulin [n], HLA [n], lncRNA [n]); they dominate naive
DE and none is a drug target. We down-weighted interferon/inflammatory hallmark genes (× 0.85)
because they mark inflammation rather than drive it; soft, not removed, because TNF sits in one
of those sets.

**Worked example: [gene].** [Cell type it marks] · [trend across the gradient] · [genetic
evidence] · [knockout result] · [modality, e.g. antibody against a surface receptor]. Strongest
choice: a receptor on the fibroblast–macrophage axis (e.g. OSMR/IL6ST), so we can talk about
breaking a self-reinforcing circuit.

**Limits.** Labels belong to the donor, not the cell. Genetics supports cause but not cell type
or drug direction. In-silico knockout measures centrality in a model trained on observational
data, not causation.
~~~~

---

## File: `src/check_contract.py`

~~~~python
"""Validate a handover file against the contracts in CLAUDE.md.

Usage:
    python src/check_contract.py scores/scores_expression.csv
    python src/check_contract.py scores/scores_priors.csv
    python src/check_contract.py scores/scores_perturbation.csv
    python src/check_contract.py scores/blacklist_counts.csv
    python src/check_contract.py out/submission.csv

The contract is chosen from the file name. Prints OK, or a list of problems and exits 1.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

ENSEMBL_RE = re.compile(r"^ENSG\d{11}$")

CONTRACTS = {
    "scores_expression": {
        "columns": ["ensembl_id", "symbol", "cell_type", "pct_expressing", "log2fc", "pval",
                    "rho_trend", "score_specificity", "score_disease", "score_trend"],
        "key": ["ensembl_id", "cell_type"],
        "unit": ["pct_expressing", "score_specificity", "score_disease", "score_trend"],
        "enums": {"cell_type": {"fibroblast", "macrophage"}},
    },
    "scores_priors": {
        "columns": ["ensembl_id", "symbol", "gen_IBD", "gen_CD", "gen_UC", "l2g_IBD", "l2g_CD",
                    "l2g_UC", "twas_hit", "score_genetic", "clin_max_phase", "clin_ibd",
                    "score_clinical", "tract_class", "tract_multiplier"],
        "key": ["ensembl_id"],
        "unit": ["gen_IBD", "gen_CD", "gen_UC", "l2g_IBD", "l2g_CD", "l2g_UC",
                 "score_genetic", "score_clinical"],
        "enums": {"twas_hit": {0, 1}, "clin_ibd": {0, 1},
                  "clin_max_phase": {0, 0.5, 1, 2, 3, 4},
                  "tract_class": {"receptor_enzyme", "secreted", "other", "none"},
                  "tract_multiplier": {1.0, 0.8, 0.5, 0.0}},
    },
    "scores_perturbation": {
        "columns": ["ensembl_id", "symbol", "cell_type", "shift", "null_z", "score_perturbation"],
        "key": ["ensembl_id", "cell_type"],
        "unit": ["score_perturbation"],
        "enums": {"cell_type": {"fibroblast", "macrophage"}},
    },
    "blacklist_counts": {
        "columns": ["class", "pattern", "n_removed"],
        "key": ["class", "pattern"],
        "unit": [],
        "enums": {},
    },
    "submission": {
        "columns": ["rank", "gene"],
        "key": ["gene"],
        "unit": [],
        "enums": {},
    },
}

TRACT_MAP = {"receptor_enzyme": 1.0, "secreted": 0.8, "other": 0.5, "none": 0.0}
BLACKLIST_RE = re.compile(r"^(RPL|RPS|MT-|IGH|IGK|IGL|HLA-|LINC)|-AS1$")


def pick_contract(path: Path) -> str:
    stem = path.stem
    for name in CONTRACTS:
        if stem.startswith(name):
            return name
    raise SystemExit(f"No contract matches file name '{path.name}'. "
                     f"Expected one of: {', '.join(CONTRACTS)}")


def check(df: pd.DataFrame, name: str) -> list[str]:
    c = CONTRACTS[name]
    errs: list[str] = []

    missing = [col for col in c["columns"] if col not in df.columns]
    extra = [col for col in df.columns if col not in c["columns"]]
    if missing:
        errs.append(f"missing columns: {missing}")
        return errs  # nothing else is meaningful
    if extra:
        print(f"  note: extra columns allowed but ignored by merge: {extra}")

    if df.empty:
        errs.append("file has no rows")
        return errs

    if df[c["key"]].duplicated().any():
        n = int(df[c["key"]].duplicated().sum())
        errs.append(f"{n} duplicate rows on key {c['key']}")

    if "ensembl_id" in df.columns:
        bad = df.loc[~df["ensembl_id"].astype(str).str.match(ENSEMBL_RE), "ensembl_id"]
        if len(bad):
            errs.append(f"{len(bad)} malformed ensembl_id (want ENSG + 11 digits, no version), "
                        f"e.g. {bad.head(3).tolist()}")

    if "symbol" in df.columns and df["symbol"].isna().any():
        errs.append(f"{int(df['symbol'].isna().sum())} rows with blank symbol")

    for col in c["unit"]:
        s = pd.to_numeric(df[col], errors="coerce")
        if s.isna().any():
            errs.append(f"{col}: {int(s.isna().sum())} NaN / non-numeric values (use 0 for no evidence)")
        elif (s < 0).any() or (s > 1).any():
            errs.append(f"{col}: values outside [0,1] (min {s.min():.3g}, max {s.max():.3g})")

    for col, allowed in c["enums"].items():
        vals = set(df[col].dropna().unique())
        try:
            vals = {float(v) for v in vals} if all(isinstance(a, (int, float)) for a in allowed) else vals
            allowed_cmp = {float(a) for a in allowed} if all(isinstance(a, (int, float)) for a in allowed) else allowed
        except (TypeError, ValueError):
            allowed_cmp = allowed
        bad = vals - allowed_cmp
        if bad:
            errs.append(f"{col}: unexpected values {sorted(map(str, bad))[:5]} (allowed {sorted(map(str, allowed))})")

    # contract-specific checks
    if name == "scores_expression":
        low = df["pct_expressing"] < 0.10
        leaked = df.loc[low, ["score_specificity", "score_disease", "score_trend"]].sum(axis=1) > 0
        if leaked.any():
            errs.append(f"{int(leaked.sum())} rows with pct_expressing < 0.10 but non-zero scores")
        for col in ["score_specificity", "score_disease", "score_trend"]:
            if (pd.to_numeric(df[col], errors="coerce") > 0).mean() < 0.01:
                errs.append(f"{col}: <1% of rows non-zero — scoring probably broken")

    if name == "scores_priors":
        mism = df["tract_class"].map(TRACT_MAP) != df["tract_multiplier"].astype(float)
        if mism.any():
            errs.append(f"{int(mism.sum())} rows where tract_multiplier doesn't match tract_class")
        if (df["score_genetic"] > 0).sum() < 50:
            errs.append("fewer than 50 genes with genetic evidence — pull probably failed")
        if (df["score_clinical"] > 0).sum() < 20:
            errs.append("fewer than 20 genes with clinical precedence — pull probably failed")
        known = {"TNF", "IL23A", "IL12B", "IL11", "ITGA4", "OSMR", "IL6ST", "JAK1"}
        dropped = df[df["symbol"].isin(known) & (df["tract_class"] == "none")]["symbol"].tolist()
        if dropped:
            errs.append(f"known targets classed as tract 'none' (would be dropped): {dropped}")

    if name == "submission":
        if len(df) != 100:
            errs.append(f"{len(df)} rows, need exactly 100")
        ranks = pd.to_numeric(df["rank"], errors="coerce")
        if sorted(ranks.dropna().astype(int).tolist()) != list(range(1, len(df) + 1)):
            errs.append("ranks are not exactly 1..N with no gaps")
        if df["gene"].isna().any() or (df["gene"].astype(str).str.strip() == "").any():
            errs.append("blank gene identifiers")
        hits = df.loc[df["gene"].astype(str).str.match(BLACKLIST_RE), "gene"].tolist()
        if hits:
            errs.append(f"blacklisted genes in submission: {hits}")
        smoke = {"TNF", "TNFSF15", "ITGA4", "IL23A", "IL12B", "JAK1", "IL6ST", "OSMR", "IL11"}
        present = smoke & set(df["gene"].astype(str))
        print(f"  smoke test: {len(present)}/{len(smoke)} known targets present {sorted(present)}")
        if not present:
            errs.append("smoke test failed: no known IBD targets — check gene-ID join, blacklist, tractability")

    return errs


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    path = Path(sys.argv[1])
    name = pick_contract(path)
    df = pd.read_csv(path)
    print(f"[{name}] {path} — {len(df):,} rows")
    errs = check(df, name)
    if errs:
        print("FAIL")
        for e in errs:
            print(f"  - {e}")
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
~~~~

---

## File: `ref/README.md`

~~~~markdown
# ref/ — small shared reference lists (committed)

ot_targets.csv (B1), twas_devall2022.csv (B3), soft_downweight.txt (B6), candidates_for_ko.txt (A4).
Large pulls and caches go in data/ (gitignored).
~~~~

---

## File: `.gitignore`

~~~~
# Additions for the repo .gitignore (merge with any existing one)
data/*
!data/.gitkeep
*.h5ad
*.parquet
__pycache__/
.ipynb_checkpoints/
checkpoints/
wandb/
*.pt
*.safetensors
~~~~
