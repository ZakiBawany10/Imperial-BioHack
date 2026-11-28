# Finn (Packet C: models + circuit): status

Updated: 00:10 Sun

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

## OSM -> OSMR diagnosis (00:10, Zaki's question; nothing rebuilt)
- **OSM is in CellPhoneDB v5, and the mapping is fine.** Two pairs: `OSM -> OSMR+IL6ST` and `OSM -> LIFR+IL6ST`
  (interaction_input.csv lines 1806-1807). All subunits mapped to Ensembl and found in the atlas.
- **It scores 0 for one reason only: macrophage OSM is below the 10% filter.** macrophage -> fibroblast row
  (`out/circuit_pairs.csv`):

  | | % cells expressing | healthy logCPM | inflamed logCPM | rise | passes 10%? |
  |---|---|---|---|---|---|
  | OSM in macrophages (ligand) | **1.6%** | 0.11 | 1.17 | **+1.06** | **no** |
  | OSMR+IL6ST in fibroblasts (receptor, min of subunits) | 37.5% | 4.26 | 4.91 | +0.66 | yes |

  The receptor side passes easily and also rises. The rise in OSM is among the larger ligand rises (about 10x
  on the logCPM scale), but OSM is in so few macrophages that the filter cuts it. If OSM passed the filter,
  raw score = 1.06 x 4.91 x 1.66 = 8.6, **above the current #1 pair (ICAM1, 8.1)**.
- **Why OSMR and IL6ST get no score at all:** a gene is scored only through a qualifying pair, and none of the
  20 IL6ST-containing pair-directions qualify. Every IL-6-family ligand is rare in macrophages: IL6 0.9%, OSM 1.6%,
  LIF 0.2%, IL11 0.04%, IL27/EBI3 6.4%.
- **Two things make the 2% look worse than it is (both Zaki's call):**
  1. `pct_expressing_group.csv` pools all three conditions, and Healthy dominates the sample count, so an
     inflammation-induced ligand gets diluted. % of *inflamed* macrophages only would be higher (number unknown:
     it needs a per-condition table, from one Modal run on the atlas).
  2. **Monocytes express OSM in 15.8% of cells**, which passes the filter on its own. The circuit only uses
     macrophage and fibroblast as senders. Inflammatory monocytes are the OSM source described in IBD
     (West et al. 2017), so a monocyte -> fibroblast direction would recover OSM -> OSMR **without changing the
     10% rule**. It is a one-line change to `GROUPS` / sender list in `src/70_circuit.py`.
- Not done: either change would let our worked example through, so the decision belongs with whoever owns the rationale.

## Questions for Zaki
1. OSM: (a) add monocyte as a sender (keeps the 10% rule; recommended), (b) filter on % of inflamed cells (needs a
   Modal run), or (c) leave as is and say in the rationale that the circuit misses OSM because of the filter?

## Done since last update
- S5 already done by Zaki (08d5ffd). S4 skipped as ordered.
- New contracts `scores_circuit` / `scores_direction` in `check_contract.py` (logged in AGENTS.md section 7).
