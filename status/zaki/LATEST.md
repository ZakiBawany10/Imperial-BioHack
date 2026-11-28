# Zaki (A, lead / data)
Updated: 23:24

## FINN
- Z11 slim tables were pushed at 23:11 (d701e62), BEFORE Zaki made Z11 fallback-only and added S0.
  Use whichever you like: `ref/pseudobulk_group_means.csv` (36 rows = 12 groups x 3 conditions,
  mean ln(CPM+1)) and `ref/pct_expressing_group.csv` (conditions pooled) are already there; S0's
  per-donor parquet from `src/20_pseudobulk.py` is the same data, unaveraged. Symbols: `ref/ot_targets.csv`.
- I merged branch `drugability` into main (08d5ffd) as the Z12 prerequisite, so **S5 is done**: skip it.
- merge.py now reads `scores/scores_circuit.csv` if present (join on ensembl_id + cell_type, best row
  per pair kept, `partner_symbol` + `direction` carried) and `scores/scores_perturbation.csv`.

## Done since last update
- Z10 (69cbf1a, 1b243b5, 220f369). Z11 (d701e62). drugability merged (08d5ffd).
- Z12: `python3 src/merge.py --variant S2`: WEIGHTS_S2, knockout 0.10, circuit 0.15 (0 until Finn delivers),
  drug_multiplier x direction_factor, flagged genes never anchors. Hard checks pass: **45 anchors**,
  0 of 18 co-medication genes in the top 100 (best: RBX1 1,854). Checks fail loudly on Sub 1's ranking (tested).
  vs Sub 1: 78 kept, 22 out (18 co-med + UBE2L3 essential, PRDM1, DCBLD1, RPS6KA2), 22 in (NOD2, PTPN22,
  ERAP1/2, CCL2, SHC1, SNX20, ITGAL, APOE, FOS ...). Smoke 8/9 both. contract OK.
- Z13: top 100 ordered by confidence tier (T1 30 / T2 23 / T3 15 / T4 32), `src/tier_eval.py`.
  Mean AP@100 on proxies 0.342 -> 0.423; pursued AP 0.349 -> 0.535. Sub 1 was 0.326 / 0.320.
- S2 approved by Zaki and committed. FOS dropped by rule: knockout score zeroed for 14 dissociation-stress
  genes (van den Brink 2017 core set; `DISSOCIATION_IEG` in merge.py). FOS 51 -> 156, IL7R in at 100.
  Only top-100 change. Rationale line: the model's top knockout hit was an artefact and we caught it.
- INSTRUCTIONS S0 rewrite committed for Zaki (23341bb). Z11 tables stay: Finn's only input.

## Questions for Zaki
1. Delete stale docs/BioHack_status_Sub2_plan.xlsx?
2. Tier 3 (IL23A, S1PR1, MADCAM1...) above tier 2 scores pursued AP 0.554 vs 0.535 but mean 0.4225 vs 0.4233. Kept spec order.

## Anything suspicious
- IL6ST (worked-example partner) in tier 4 at 77: genetics 0.55, clinical 0.50, misses both tier cut-offs.
- Without the 0.5 backstop the best co-med gene ranks 241 (INSTRUCTIONS says 213; knockout channel now joined).
