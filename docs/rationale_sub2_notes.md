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
  fibroblast, p = 0.18), hence weight 0.10 only.
- Testability: the knockout needs the gene in >= 20 of 200 target cells. In the current top 100,
  **29 genes are untestable in their scored cell type, 24 of them anchors** (secreted cytokines and
  low-abundance receptors: IL12B, IL23A, S1PR1 ...). It is a property of the data, not of coverage:
  all 100 were sent to the model.
- Item 7 test (Z15): dropping untestable genes out of the weighted sum instead of scoring them 0 was
  **a wash, not a loss**: it raised pursued AP 0.554 -> 0.558 (the only non-Open-Targets proxy) and
  fell 0.003 on mean AP (0.4238 -> 0.4210; ot300 hits 67 -> 66). Not adopted (default kept). The
  rationale can say we distinguished "tested, no effect" from "could not be tested" and checked
  whether penalising the second mattered: it moved 3 genes.

## Therapeutic direction (honest negative result; not weighted)
- We tested block vs activate with the opposite perturbation (in-silico overexpression vs knockout,
  Finn, `scores/scores_direction.csv`). **Inconclusive for 96 of the 100 genes**: only 4 get a confident
  call (|direction_z| >= 2) in the cell type they are scored in. We report it; it is not weighted and
  demotes nothing (merge.py does not read the file). 99 of 100 in the file (SIRAL2 / FAM118A missing).
- All four calls:
  - CD80 (rank 19, macrophage) **activate** — contradicts pharmacology: abatacept blocks CD80/CD86.
  - CCL2 (32, fibroblast) **activate** — contradicts pharmacology: the CCL2-CCR2 axis is a blocking
    target. CCL2 also flips to "block" in macrophages (where it is untestable by knockout, 8 cells).
  - FCGR2B (79, macrophage) **activate** — plausible: FcgRIIB is an inhibitory receptor; agonism is the
    therapeutic idea.
  - PRKAA1 (81, macrophage) **block** — questionable: PRKAA1 is AMPK, and AMPK activators (metformin)
    are the anti-inflammatory direction.
- Known genetics-backed "activate" candidates come back unclear: CYLD, GPR65, BCL2L11 (both cell types).
- KO and overexpression are not mirror images (Spearman 0.18 fibroblast / 0.03 macrophage).

## Ranking logic (Z13 order, re-tested on S2f_ko427)
- Top 100 ordered by confidence tier. T1 clinical precedence + atlas or genetic support (ranks 1-30),
  T2 strong genetics + atlas (31-50), T3 clinical, no RNA (51-65), T4 rest (66-100).
- Per-tier hit rates: T1 ot300 80%, genetic 23%, pursued 67%; T2 ot300 100%, genetic 100%, pursued 20%;
  exper 60% in both.
- Tested T2 above T1: ot300 AP 0.582 -> 0.617, exper 0.305 -> 0.304, **pursued 0.554 -> 0.353**.
  Not close; T1 stays first because pursued is the only non-Open-Targets list. Re-ordering moves no
  genes in or out, so overlap is unaffected. (The five OT slices ot100/200/300, genetic, clinical are
  nested, so read pursued and exper separately, not only mean AP.)

## Functional coverage vs Sub 1 (Zaki's theme tally)
- Autophagy / bacterial sensing 1 -> 3 (NOD2, TLR4); trafficking 6 -> 8 (CCR2, VCAM1); IL-23/Th17
  4 -> 5 (TRAF3IP2); innate / complement 2 -> 3 (C3); no theme fewer. All six named genes verified
  new vs Sub 1.
- Check before writing: INSTRUCTIONS.md (anchor-rule section) says Sub 1 had **0 of 10** autophagy /
  bacterial-sensing genes; this tally says 1. Use one theme list in the write-up. TET2 (Sub 1 rank 43;
  ot100, genetic, exper) left the list; it is in none of the themes named here.

## Overall vs Sub 1 (proxies, S2f_ko427)
- Better on 6 of 7 proxies on hits: ot100 35 -> 36, ot200 51 -> 54, ot300 65 -> 67, genetic 34 -> 43,
  exper 46 -> 48, pursued 33 -> 34. The only fall is clinical 46 -> 37: the 49-gene list that contains
  the co-medication contamination we removed on purpose.
- Mean AP@100 0.326 -> 0.424; pursued AP up 73% (0.320 -> 0.554).

## Circuit channel
- CellPhoneDB v5, 2,508 pairs, 82 pair-directions qualify; 106 genes non-zero. At 0.15 it brings in
  CCR2 (CCL2->CCR2), VCAM1, LTBR, C3, CCL8. CXCL9 / CXCL10 (interferon, soft-downweighted) and APP
  (APP->CD74, known CellPhoneDB artefact) do not enter the top 100 (S2f_ko427: CXCL10 110, APP 169, CXCL9 279).
- Costs ~1.5 hits on the Open Targets-derived proxies (IL7R, SNX20 drop out): expected for a channel
  that adds non-Open-Targets signal.
