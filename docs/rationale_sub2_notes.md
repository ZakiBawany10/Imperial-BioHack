# Sub 2 rationale notes (for Z16, owner A)

Facts to use in the Sub 2 rationale, each with its source. Numbers are from the current build
(`S2f_ko427`: fresh 427-gene knockout, circuit 0.15) and must be refreshed after the last rebuild.

## Rules for the write-up (Zaki)
- **If the circuit 10% expression filter is changed** (Finn is testing two fixes for OSM->OSMR: OSM is in
  1.6% of macrophages, so the pair fails the filter), the write-up states that we changed the filter,
  why, and how many pairs the change affected. Not only that the worked example appeared.

## Avoiding certain genes
- 18 trial co-medications inherited an IBD phase-4 record in Open Targets (PPIs, SGLT2, incretin
  receptors, IMiD machinery ...). All 18 have Crohn's genetics 0; dropped from the anchor set
  (63 -> 45 anchors) using a hand-checked list (`ref/direction_flags.csv`). merge.py fails if any is in the top 100.
- DepMap common-essential genes are excluded unless a drug reached phase >= 3 in immune disease (keeps DHFR, IMPDH2).
- Dissociation-stress genes: the knockout's top hit was FOS (z 14.8), an immediate-early gene induced by
  tissue dissociation. Knockout credit is zeroed for 14 such genes (van den Brink 2017 core set);
  FOS 51 -> ~180. 7 genes affected (DUSP1 FOS IER2 JUN JUNB JUND ZFP36).
- 10% expression filter: a gene must be detected in >= 10% of a cell type's cells to earn RNA credit
  (`MIN_PCT` in src/30_expression_scores.py). Sub 1 never mentioned it; it is a graded column.

## Model use (report the null result honestly)
- Knockout does not separate known Crohn's targets from other genes (AUROC 0.50 macrophage, 0.64
  fibroblast, p = 0.18), hence weight 0.10 and use for direction.
- Testability: the knockout needs the gene in >= 20 of 200 target cells. In the current top 100,
  **29 genes are untestable in their scored cell type, 24 of them anchors** (secreted cytokines and
  low-abundance receptors: IL12B, IL23A, S1PR1 ...). It is a property of the data, not of coverage:
  all 100 were sent to the model.
- Item 7 test (Z15): dropping untestable genes out of the weighted sum instead of scoring them 0
  measured slightly worse (mean proxy AP 0.4238 -> 0.4210, ot300 hits 67 -> 66; pursued AP 0.554 ->
  0.558). Reverted per the order. The rationale can still say we distinguished "tested, no effect"
  from "could not be tested" and checked whether penalising the second mattered: it moved 3 genes.
- KO vs overexpression are not mirror images (Spearman 0.18 / 0.03): direction labels used as
  annotations only (Finn, `out/model_report.md`).

## Circuit channel
- CellPhoneDB v5, 2,508 pairs, 82 pair-directions qualify; 106 genes non-zero. At 0.15 it brings in
  CCR2 (CCL2->CCR2), VCAM1, LTBR, C3, CCL8. CXCL9 / CXCL10 (interferon, soft-downweighted) and APP
  (APP->CD74, known CellPhoneDB artefact) do not enter the top 100 (CXCL10 110, APP ~160, CXCL9 ~280).
- Costs ~1.5 hits on the Open Targets-derived proxies (IL7R, SNX20 drop out): expected for a channel
  that adds non-Open-Targets signal.
