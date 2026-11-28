# Finn (Packet C: models + circuit): status

Updated: 23:58 Sat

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

- **S3 `scores/scores_direction.csv` (23:58), OK.** 854 rows = 427 genes x 2 cell types. Script `src/61_direction.py`,
  all numbers in `out/direction_summary.json`, write-up in `out/model_report.md` (Sub 2 section).
  - Gene set `ref/candidates_sub2.csv`: Sub 1 top 100 + drug-weighted top 400 + smoke 9 + 31 named (NOD2, PTPN22,
    autophagy...). Same cells / centroid / checkpoint; 196 of 200 null genes reused. KO reproduces old run r = 1.000.
  - **Untestable by KO (< 20 of 200 cells): fibro 183/427, macro 188/427. Sub 1 top 100: 60 fibro / 46 macro.**
    0 genes outside the vocab, so all get an overexpression-in-all-cells test instead. TNF: 1 / 12 cells, unclear.
  - Labels (|direction_z| >= 2): fibro 13 block / 8 activate / 406 unclear; macro 34 / 11 / 382. Sub 1 top 100:
    0 labelled in fibro, 3 block + 3 activate in macro.
  - **Null-ish result:** KO and OE are NOT mirror images: Spearman(z_ko, z_oe) 0.18 / 0.03; opposite signs in 43% / 50%
    of tested genes = chance. `concordant` column flags the ones that do mirror (fibro 6/8, macro 13/10 block/activate).
    Recommend: use as labels in the rationale, not as a filter or multiplier.
  - Readable: OSM block in macrophages (z 5.6); IDO1, MMP12, FCGR3A, TNFSF13B, F13A1 block (concordant); NFKBIA
    activate in both. Suspect: FOS top block; CXCL10 / CCL2 flip between cell types; DDB1 activate.
- **S3 extended knockout `scores/scores_perturbation.csv` (23:58), OK.** 5,204 rows: old 2,500 + 102 never-tested
  Sub 2 genes per cell type (`run` = ko_2500 / sub2). Scores re-rank-normalised per cell type -> old genes' scores
  shift slightly; re-run merge on it.

## Questions for Zaki
1. OSM: want a variant where the filter uses % expressing in *inflamed* cells only? Needs per-condition pct
   (one Modal run on the atlas). Changes the rule to make our example appear, so I have not done it.

## Done since last update
- S5 already done by Zaki (08d5ffd). S4 skipped as ordered.
- New contracts `scores_circuit` / `scores_direction` in `check_contract.py` (logged in AGENTS.md section 7).
