# Zaki (A, lead / data)
Updated: 23:13

## FINN: Z11 IS UP — `ref/pseudobulk_group_means.csv` + `ref/pct_expressing_group.csv` are pushed. S1 is unblocked.
- `ref/pseudobulk_group_means.csv`: 36 rows (12 groups x Healthy / CD_uninflamed / CD_inflamed).
  Columns `group, condition, n_samples`, then 33,538 Ensembl IDs. Value = mean ln(CPM+1) over that
  group's donor pseudobulks (>= 10 cells each). Fibroblast n = 104 / 35 / 48, macrophage 222 / 47 / 64.
- `ref/pct_expressing_group.csv`: 12 rows (`group`), the same gene columns, fraction of cells with >= 1
  UMI, **all conditions pooled** (the parquet has no per-condition split; rebuilding it means reloading the atlas).
- Symbols: `data/` is gitignored, so map with `ref/ot_targets.csv` (ensembl_id, symbol; 19,256 targets,
  which covers every protein-coding ligand/receptor).
- Sanity: OSM in macrophages 0.11 -> 0.38 -> 1.17 (H -> U -> I); OSMR in fibroblasts 4.26 -> 4.48 -> 4.91.
- Rebuild: `python3 src/21_export_slim.py` (~3 s).

## Done since last update
- Z10: .DS_Store ignored (69cbf1a); Sub 2 INSTRUCTIONS/AGENTS/decisions edits committed (1b243b5);
  SETUP.md, build-plan PDF, root `BioHack_status_Sub2_plan.xlsx` (22:47) committed (220f369).
  The trimmed 324-word rationale was already in git (c87d03e); main was not behind origin.
- Z11: slim export (see above).

## Running now / next step
- Z12: merge `drugability` branch, Sub 2 merge.py, anchors 45 assertion, diff vs Sub 1.

## Questions for Zaki
1. `docs/BioHack_status_Sub2_plan.xlsx` is an older (19:59) copy of the root workbook. Left untracked; delete it?

## Anything suspicious
- None yet.
