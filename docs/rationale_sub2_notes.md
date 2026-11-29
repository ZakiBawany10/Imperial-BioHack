# Sub 2 rationale notes (for Z16, owner A)

Facts to use in the Sub 2 rationale, each with its source. Numbers are from the current build
(`S2h_circuit_mono`: fresh knockout, monocyte-sender circuit at 0.15; same 100 genes as S2f_ko427).
Draft rationale: `out/rationale_sub2_draft.md` (not final).

## Decisions (Zaki, 01:00)
- Autophagy / bacterial sensing is 1 -> 3 on the **12-gene list** (supersedes the "0 of 10" in INSTRUCTIONS).
- TET2's loss (Sub 1 rank 43; ot100, genetic, exper; now ~115) is accepted and noted.
- Direction channel = negative result, **three of four calls contradict pharmacology** (CD80, CCL2, PRKAA1).
- Item 7 = a wash, not a loss.
- Verified citations only: West 2017 (over 200 patients across two phase 3 cohorts); vixarelimab =
  anti-OSMRbeta, blocks OSM and IL-31, phase 2 in **ulcerative colitis**, not Crohn's.
  Not used unless verified: Immunai/AstraZeneca bioRxiv 2026 (IL6ST knockout by cell type), olamkicept
  (Zhang et al. JAMA 2023).
- Correction vs Sub 1: "Crohn's genetics 0.95" for OSMR was our rank-normalised channel score; the
  Open Targets CD score is 0.60. OSMR's knockout z is 0.87 (score 0.78 is a rank), i.e. weak.

## Rules for the write-up (Zaki)
- **If the circuit 10% expression filter is changed** (Finn is testing two fixes for OSM->OSMR: OSM is in
  1.6% of macrophages, so the pair fails the filter), the write-up states that we changed the filter,
  why, and how many pairs the change affected. Not only that the worked example appeared.
  **Applied (Finn option a, 14bb5f6):** monocytes added as senders only; OSM in 16.4% of inflamed monocytes
  vs 3.3% of macrophages; +26 qualifying pairs (82 -> 108), 24 not OSM; 77% of added pairs inflammatory vs
  33% existing and 20% for a loosened-threshold control. Option (b) inflamed-only pct rejected (31%,
  16 of 26 pairs identical to the control). OSM -> OSMR+IL6ST is pair #1 of 108 (raw 24.9 vs 8.1 next).
- S2h vs S2f_ko427: same 100 genes; order only. OSMR 33 -> 32, IL6ST 82 -> 67, CD80 19 -> 8 (circuit
  CD274 -> CD80 0.80 only; its knockout is tested-neutral, z -0.23), TLR8 373 -> 118 (out), LIFR -> 622.
  CD80 is also a "contradicting" direction call: the biggest riser is the least trustworthy call.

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
- Mean AP@100 0.326 -> 0.424; pursued AP up 73% (0.320 -> 0.554). **On S2h: 0.326 -> 0.420, pursued
  0.320 -> 0.544 (+70%)**; hits unchanged from S2f. Ordering alone (S2h score order -> tiers): pursued 0.342 -> 0.544.

## Circuit channel
- CellPhoneDB v5, 2,508 pairs, 82 pair-directions qualify; 106 genes non-zero. At 0.15 it brings in
  CCR2 (CCL2->CCR2), VCAM1, LTBR, C3, CCL8. CXCL9 / CXCL10 (interferon, soft-downweighted) and APP
  (APP->CD74, known CellPhoneDB artefact) do not enter the top 100 (S2f_ko427: CXCL10 110, APP 169, CXCL9 279).
- Costs ~1.5 hits on the Open Targets-derived proxies (IL7R, SNX20 drop out): expected for a channel
  that adds non-Open-Targets signal.

## Final list decision: S2i_cut2 (Zaki, 01:30)
- Off S2h_circuit_mono. NTSR1 + CNR1 removed from anchors (flagged in ref/direction_flags.csv, on no
  evidence list); every other anchor kept (incl. PTGS1, PTGS2, ELANE, GUCY2C). No genetics anchor.
  Anchors 63 (Sub 1) -> 45 -> **43**. CNR1 60 -> 1992, NTSR1 63 -> 1993. In: IL1R1 (99), IPMK (100).
- Hits vs S2h: ot200 54 -> 55, ot300 67 -> 68, genetic 43 -> 45, others equal. pursued AP .5435 -> .5450,
  exper AP .3074 -> .3096, mean AP .4198 -> .4245.
- MS4A1 also meets the rule as written on our seven proxy lists (flagged medium, on none) -- open question.
- Positive controls: of the 43 anchors, the atlas + model channels alone pick 3 (ITGA4, JAK2, CD80); the
  full score without the anchor rule picks 14; 16 have no RNA evidence. 57 = what the method nominated.
- Themes from `ref/ibd_themes.csv` (Finn): autophagy/bacterial sensing 1 -> 3 of 19 (NOD2, TLR4), trafficking
  8 -> 12 of 16 (CCL2 CCR2 ITGAL VCAM1), IL-23/Th17 4 -> 5 (TRAF3IP2), innate/complement 0 -> 1 (C3), none down.
  Differs from Zaki's tally (12-gene autophagy list, trafficking 6 -> 8, complement 2 -> 3).
- S2i testability: 27 of 100 untestable, 22 of them anchors.

## S2k_final (Zaki, 02:00) -- the list as committed (7e82f28)
- MS4A1 out of anchors (same rule). 42 clinical anchors + 3 genetic controls (ref/genetic_controls.csv,
  one reason each) = 45 guaranteed (Sub 1: 63). Controls placed in tier 2 (IL7R 51, GPR35 52, RIPK2 53):
  as-written pursued AP .5522 -> .5555, exper .3280 -> .3324 vs leaving them at 99-100 by the rules.
- vs S2i_cut2: in GPR35 IL7R RIPK2; out MS4A1 (-> 1992), IL1R1 (-> 101), IPMK (-> 102). vs Sub 1: 73 kept, 27 new.
- Hits: ot100 37, ot200 56, ot300 70, genetic 46, clinical 37, exper 51, pursued 35. pursued AP .556, exper AP .332.
- Guaranteed 45: atlas + model channels alone pick 3 (CD80 ITGA4 JAK2); 15 have no RNA evidence.
- Nominated 55; 10 on none of the seven evidence lists: C3 CCL8 CD244 (circuit) CDH13 FADS1 GART PDE8A PPIF RELT SIRAL2.
- Knockout vs known targets (Finn, 74cacd0, reproduced, 2,000-shuffle permutation): current file fibro AUROC 0.61
  p 0.20 (12 known), macro 0.53 p 0.72 (18 known). Underpowered, not evidence of failure.
- Symbols: Open Targets uses IL36R and SIRAL2; only the atlas gene map has IL1RL2 / FAM118A. No other mismatch.
  drugability_eval.PURSUED keys spesolimab as IL1RL2, so our IL36R is not counted: pursued hits 35 (36 if fixed),
  pursued AP .556 (.569 if fixed). Not changed (Finn's file).
- S2l_floor (test, not adopted): out FADS1 PDE8A RELT GART SIRAL2 PPIF CDH13; in IL1R1 IPMK USP25 CACNA1C CPEB4
  DUSP22 ADCY7 (all genetics-list genes). ot300 70 -> 74, genetic 46 -> 53, pursued AP .556 -> .550. Circular.
