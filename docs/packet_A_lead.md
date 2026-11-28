# Packet A — Lead / Data (Zaki) — CRITICAL PATH

You own: `src/00_recon.py`, `src/10_gene_map.py`, `src/20_pseudobulk.py`,
`src/30_expression_scores.py`, `src/merge.py`, `out/`, `docs/recon.md`, the rationale.
Nothing else blocks Submission 1 except you. Protect 20:00 above everything.

## A1. Recon — by 17:15 (after the download)
Write `src/00_recon.py`. Load with `sc.read_h5ad(path, backed="r")` and write `docs/recon.md` with:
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

## A2. Gene map — by 17:30
Input: atlas `var` + B's `ref/ot_targets.csv` (ensembl_id, symbol, synonyms).
Output: `data/gene_map.csv` — `atlas_gene, ensembl_id, symbol`.
- If the atlas already has Ensembl IDs, strip version suffixes and you're done.
- If symbols only: map approved symbol first, then synonyms; log unmapped count. Expect >90%
  of protein-coding genes to map.

## A3. Pseudobulk — by 18:00
- Unit = **cell type × sample** (sample = donor × tissue state; fall back to donor if no sample column).
- Sum **raw counts**, drop pseudobulk samples with < 10 cells, normalise to CPM, `log1p`.
- Keep per (cell type, gene): `pct_expressing` = fraction of that cell type's cells with count > 0.
- Save `data/pseudobulk_logcpm.parquet` (rows = samples, cols = genes) + `data/pseudobulk_meta.csv`.

## A4. Three expression scores — by 18:45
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
  `python3 src/check_contract.py scores/scores_expression.csv`.
- Send C the **candidate list**: top 2,500 genes by mean of the three scores, either cell type →
  `ref/candidates_for_ko.txt`.

Optional if ahead: monocyte→macrophage maturation axis (genes rising monocyte → macrophage within
diseased samples) as an extra column; not weighted in Sub 1.

## A5. Merge — dry run 19:15, final before the 19:40 checklist
Write `src/merge.py` from the five steps below. Run `src/check_contract.py` on
`out/submission.csv` as the smoke test.
1. Join expression (gene × cell type) to priors (gene) on `ensembl_id`; assert join.
2. Apply `scores/blacklist.txt` (remove) and `ref/soft_downweight.txt` (× 0.85).
3. Drop `tract_class == none`. Weighted sum (CLAUDE.md weights) × `tract_multiplier`.
4. Per gene keep the max over cell types; record which cell type won.
5. Top 100 → `out/submission.csv` + `out/submission_annotated.csv`.

## A6. Pre-submission checklist (19:40) — Avani double-checks with you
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
- [ ] Aim to submit by 19:55, not at 19:59

## A7. After Sub 1
- Read the leaderboard score vs the DE baseline; note it in `docs/decisions.md`.
- 07:00: merge `scores_perturbation.csv` if C delivered sane output; otherwise re-weight the five
  channels and spend the morning on the rationale.
- Rationale structure: `docs/rationale_skeleton.md`. Final by 10:30, Sub 2 by 11:00.
