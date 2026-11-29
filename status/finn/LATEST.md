# Finn (Packet C: models + circuit): status

Updated: 01:00 Sun

## >>> ZAKI: `scores/scores_circuit.csv` REBUILT (01:00, check_contract OK). Re-merge now. <<<
Monocytes added as senders (option a). 135 rows = 115 genes (macrophage 73, fibroblast 62). Columns and cell types
unchanged. `direction` gains `monocyte->fibroblast` / `monocyte->macrophage` (contract updated, logged in AGENTS.md 7).
The 23:42 version described below is superseded.

### For the write-up (circuit channel change, 00:55)
- **What changed:** monocytes added as a *sender* cell type (monocyte -> fibroblast, monocyte -> macrophage). They are
  **senders only**: no monocyte gene is scored as a target, and monocytes are not merged into the macrophage group
  (so monocyte markers cannot pass as macrophage genes).
- **Why:** checking the worked example showed OSM is made by monocytes in this atlas: 16.4% of inflamed monocytes vs
  3.3% of inflamed macrophages, below the 10% expression filter. So the macrophage-only channel could not see it.
- **Three options tested** (`src/72_circuit_experiments.py`, `out/circuit_experiments/summary.csv`):
  (a) add monocytes as senders; (b) apply the 10% filter to inflamed cells only instead of all cells; (c) no change.
- **Null / control:** the same filter just loosened (to 8%) until it admits as many pairs as (b). A fix had to add
  *inflammatory* signal, not just more pairs. Signal = share of added pairs whose ligand is in an MSigDB Hallmark
  inflammation set (Inflammatory Response, TNF-a via NF-kB, IL-6/JAK/STAT3, IFN-g Response), chosen before running.
- **Result:** (a) **+26 qualifying pairs (82 -> 108), 24 of them not OSM; 77% of what it adds is inflammatory, vs 33%
  for the existing pairs and 20% for the loosening control.** (b) +26 pairs, none OSM, 31% inflammatory, and 16 of its
  26 identical to the loosening control, so (b) was rejected as no better than an arbitrary threshold change.
- **It also rescued the pair we expected:** monocyte OSM -> OSMR+IL6ST is now the **#1 pair of 108** (raw 24.9, about 3x
  the next, ICAM1 -> ITGAX/ITGB2 at 8.1). In `scores_circuit.csv` **OSMR ranks #1, IL6ST #2, LIFR #3 of 135 rows**
  (partner OSM). OSM itself has no row, because monocyte genes are not targets.
- Other monocyte pairs worth naming: RNASET2 -> TLR8 (TLR8 #16), CD274 (PD-L1) -> CD80 (CD80 #28), CD44 -> TYROBP.
- Unchanged known axes: ITGAL #10, CCL2 #11 / CCR2 #12, VCAM1 #23, ITGA4 #26, TNFRSF1A #54.

## Landed (pushed, check_contract OK)
- **S1 `scores/scores_circuit.csv` (23:42; SUPERSEDED at 01:00, see top).** 126 rows = 106 genes (macrophage 67, fibroblast 59 rows).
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
    Same for IL1B->IL1R1+IL1RAP (limited by IL1RAP, 5% of fibroblasts; IL1R1 itself is in 59-67%), IL6 (1%), IL11 (0%).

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
- Correction to point 1 above: Healthy is 38% of macrophage cells (17,713 H / 9,747 U / 18,890 I), so it does not
  dominate macrophages. It does in fibroblasts (3,698 H / 2,060 U / 1,980 I; inflamed only 26%).

## Circuit filter experiments (00:40; scores_circuit.csv NOT rebuilt)
Test (Finn): run (a) and (b), count the pairs each adds besides OSM -> OSMR. Adds broadly = real bias, take it;
only rescues OSM = reject, go with (c). Code `src/72_circuit_experiments.py`; results `out/circuit_experiments/`
(`summary.csv`, `added_pairs.csv`). The default `src/70_circuit.py` run reproduces the committed scores file
byte for byte; experiments write only to `out/circuit_experiments/`.
- (b) inputs: `ref/pct_expressing_group_condition.csv` (new, `src/71_pct_by_condition.py` on Modal, atlas on the
  volume, same definition as Zaki's pct). Re-weighting it by cell counts reproduces the pooled table to 1e-4.
- **Control** (added so (b) has something to beat): the same pooled filter, just loosened until it admits as many
  pairs as (b). That happens at 8%.
- **"Signal" measure, chosen before running:** share of pairs whose ligand is in an MSigDB Hallmark inflammation set
  (Inflammatory Response, TNF-a via NF-kB, IL-6/JAK/STAT3, IFN-g Response; 544 genes, from `ref/cache`).

| config | qualifying pairs | added | added excl. OSM | added with raw > 1 | OSM pairs | new genes | inflammation share (all / added) |
|---|---|---|---|---|---|---|---|
| baseline (current) | 82 | – | – | – | 0 | – | 33% / – |
| **(b)** 10% of *inflamed* cells | 108 | 26 | **26** | 17 | **0** | 30 | 32% / **31%** |
| **(a)** + monocyte sender | 108 | 26 | **24** | 6 | **2** | 15 | 44% / **77%** |
| control: pooled filter at 8% | 112 | 30 | 30 | 16 | 0 | 35 | 30% / 20% |

No config loses any baseline pair.

**(b) does not rescue OSM, and the prior does not hold for the IL-6 family.** Even in *inflamed* macrophages OSM is in
3.3% of cells, IL6 1.7%, LIF 0.2%, IL11 0.1%, so pooling is not why they fail. These ligands are rare in macrophages.
(b) does add 26 other pairs, all with rising ligands (median rise 0.58 vs 0.39 for the control). But:
- **16 of its 26 are the same pairs the plain 8% control adds** (HBEGF->EGFR, VEGFA->NRP1, PLAU->PLAUR,
  CCL8->CCR5, IGF1->IGF1R, plus 3 glutamate-receptor pairs).
- **Its added pairs are no more inflammatory than baseline (31% vs 33%).**
- (b)-only pairs: TGFA->EGFR, LGALS9->HAVCR2 (TIM-3), LGALS9->P4HB, ANXA1->FPR2, APP->FPR2, PVR->CD226,
  RARRES2->CCRL2, CD320->JAML, SEMA4D->PTPRC, APP->TNFRSF21.
- Reading: it adds pairs broadly, but about what any looser threshold would. It is a defensible principle (the
  channel scores inflamed signalling, so filter on inflamed cells), not evidence of a bias specific to inflammation.

**(a) recovers OSM strongly and its other additions are inflammation-enriched.** OSM is in 16.4% of inflamed monocytes.
monocyte->fibroblast OSM->OSMR+IL6ST raw = **24.9, 3x the current #1 pair** (ICAM1, 8.1); OSM->LIFR 15.4. Besides OSM:
RNASET2->TLR8, CD274(PD-L1)->CD80, CD44->TYROBP, CD48->CD244, FTH1/FTL->SCARA5 (raw > 1), and 18 weak ones (TGFB1,
TNFSF10, SEMA4D, raw < 0.7). 77% of the added ligands are in the Hallmark inflammation sets, vs 33% at baseline.
- Caveat 1: this widens the scope. A new sender adds pairs by construction, so 24 is not comparable with (b)'s 26.
- Caveat 2 (integration): OSMR/IL6ST/LIFR score under `fibroblast` (fine). OSM itself and the other monocyte
  ligands would have `cell_type = monocyte`, which the contract does not allow and which merge would drop. That needs
  either a contract/merge change or dropping the monocyte-side rows (keeping only the receptor genes).

**My reading against the test:** neither one "only rescues OSM".
- **(b)** passes on count but fails on signal: it adds what loosening adds, and it does not touch OSM.
- **(a)** passes on both count and signal, but it is a change of scope, not a bias fix.

Either way the rationale should say that the macrophage -> fibroblast OSM axis is not supported in this atlas: OSM
comes from monocytes (16% of inflamed monocytes vs 3% of inflamed macrophages).

## Questions for Zaki / Finn
1. ~~Circuit: (a), (b) or (c)?~~ Decided 00:55: (a), monocytes as senders only. Rebuilt 01:00, see top.

## Done since last update
- S5 already done by Zaki (08d5ffd). S4 skipped as ordered.
- New contracts `scores_circuit` / `scores_direction` in `check_contract.py` (logged in AGENTS.md section 7).
