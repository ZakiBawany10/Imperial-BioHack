# Finn (Packet C: models + circuit): status

Updated: 23:42 Sat

## Landed (pushed, check_contract OK)
- **S1 `scores/scores_circuit.csv` (23:42), OK.** 126 rows = 106 genes (macrophage 67, fibroblast 59 rows).
  Script `src/70_circuit.py` (2 s, offline). Pair table for the rationale: `out/circuit_pairs.csv`.
  - DB: **CellPhoneDB v5** (downloaded, not hand-written) in `ref/lr_db/cellphonedb_v5/`. 2,508 ligand-receptor
    pairs, all mapped to Ensembl; x2 directions = 4,998 pair-directions; **82 qualify** (fibro->macro 56, macro->fibro 26).
  - Score = (ligand rise in inflamed senders) x (receptor level on inflamed receivers) x (1 + receptor rise).
    Complexes = min over subunits. 10% expression filter on both sides. Score is a rank in (0, 1]; absent = 0.
  - Top pairs: ICAM1->ITGAX/ITGB2, CXCL9/CXCL10->DPP4, ICAM1->ITGAL, **CCL2->CCR2**, C3->C3AR1, APP->CD74,
    THBS1->CD36, TNFSF10->TNFRSF10B, **VCAM1->ITGA4/ITGB1**. TNF->TNFRSF1A rank 31, TGFB1->TGFBR rank 66.
  - Note: the Sub 2 entrants CCL2, CCR2, VCAM1, ITGAL and C3 all get a circuit score without being picked for it.
  - **Sanity check: OSM->OSMR does NOT surface.** Not tuned. Reason: OSM is in 2% of macrophages and
    `pct_expressing_group.csv` is pooled across conditions, so the 10% filter removes it (dL is +1.06, so it does rise).
    Same for IL1B->IL1R1 (IL1R1 5% of fibroblasts), IL6 (1%), IL11 (0%).

## Running
- **S3 GPU jobs** (launched 23:24, ~6 min): KO + overexpression, 427 genes + 200 nulls x 2 cell types.
  Gene set `ref/candidates_sub2.csv` = Sub 1 top 100 + drug-weighted top 400 + smoke 9 + 31 named (NOD2, PTPN22,
  autophagy genes...). `scores/scores_direction.csv` next.

## Questions for Zaki
1. OSM: want a variant where the filter uses % expressing in *inflamed* cells only? Needs per-condition pct
   (one Modal run on the atlas). Changes the rule to make our example appear, so I have not done it.

## Done since last update
- S5 already done by Zaki (08d5ffd). S4 skipped as ordered.
- New contracts `scores_circuit` / `scores_direction` in `check_contract.py` (logged in AGENTS.md section 7).
