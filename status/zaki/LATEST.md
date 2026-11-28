# Zaki (A, lead / data)
Updated: 23:29

## FINN
- Per S0 (23:20): use `ref/pseudobulk_group_means.csv` (36 rows = 12 groups x 3 conditions, mean
  ln(CPM+1)) and `ref/pct_expressing_group.csv` (conditions pooled), pushed in d701e62. Symbols:
  `ref/ot_targets.csv`. Rebuild: `python3 src/21_export_slim.py` (needs the local parquet).
- drugability merged into main (08d5ffd): S5 is done.
- merge.py reads `scores/scores_circuit.csv` if present (join on ensembl_id + cell_type, best row per
  pair, carries `partner_symbol` + `direction`) and `scores/scores_perturbation.csv` (cell_type must be
  fibroblast / macrophage). Knockout credit is zeroed for 14 dissociation-stress genes (FOS etc.).

## Done since last update
- Z10 (69cbf1a 1b243b5 220f369), Z11 (d701e62), Z12 + Z13 (239fe2a), S2 candidate approved + FOS rule (817fbb2),
  INSTRUCTIONS S0 for Zaki (23341bb), Z14 Sub 2 shape + 07:00 checklist in INSTRUCTIONS (247e395).
- S2: 45 anchors, 0/18 co-med in top 100, smoke 8/9, contract OK. 78 kept vs Sub 1.
  Tier order: mean proxy AP 0.342 -> 0.424, pursued AP 0.349 -> 0.544.
- Stale docs/BioHack_status_Sub2_plan.xlsx deleted (untracked; root copy is live).

## Running now / next step
- Stopped for the night (Z14). Next: Z15 at 07:00, checklist in INSTRUCTIONS "Sub 2 as built tonight".

## Questions for Zaki
1. T3 above T2: pursued AP 0.554 vs 0.544, mean AP lower. Kept spec order.

## Anything suspicious
- F13A1 (95), TNFSF13B (96): zero genetics; knockout is decisive (they clear the cut by 0.007 / 0.003).
- IL6ST (worked-example partner) T4 at 77: genetics 0.55, clinical 0.50.
