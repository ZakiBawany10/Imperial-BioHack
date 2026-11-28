# Drugability weighting: proposal to judge (NOT merged)

Brief: "the targets most likely to succeed as interventions". Our current tractability multiplier
(1.0 / 0.8 / 0.5) is the only place that idea lives. This proposal replaces it with a graded score.
`src/merge.py` and `scores/` are untouched; everything lands in `out/drugability/`.

Run: `.venv/Scripts/python.exe src/drugability.py [--floor 0.4] [--no-direction]` (repo root).

## What it does
`drug_score = tier x safety x direction`, then `drug_multiplier = floor + (1 - floor) x drug_score`
(floor 0.4; no tractability = 0 = dropped, as now). It REPLACES `tract_multiplier`; stacking both would
double-penalise.

| Part | Rule | Source |
|---|---|---|
| tier | best of 4 routes. Approved 1.0, advanced clinical 0.95, phase 1 0.8, high-quality ligand 0.8, HQ pocket 0.7, ligand structure 0.65, med pocket 0.55, druggable family 0.5. Antibody route needs an extracellular-reachable protein: surface receptor 0.8, secreted ligand 0.7. PROTAC-only evidence is capped low (0.2-0.45). +0.05 per extra independent route. | Open Targets tractability labels (already in `ref/opentargets/`) |
| class factor | small-molecule / PROTAC routes only: GPCR, kinase, protease, channel 1.0; enzymes 0.9; epigenetic 0.8; unclassified 0.75; transcription factor 0.6. Not applied to antibodies. | OT target class |
| safety | x0.5 for essential/housekeeping (proteasome, actin, polymerases, EIF/EEF, CCT, CUL1...) and structural collagens. Optional `ref/depmap_common_essentials.txt` extends it. | curated regex |
| direction | x0.5 CYLD, BCL2L11; x0.7 ERRFI1, KSR1 | Avani's 7b review |

## Effect on the top 100 (default settings, same channel weights as the current pipeline)
- 18 genes swap in/out. Mean drug_score of the top 100 rises 0.85 -> 0.90.
- **Out:** PRDM1 (transcription factor, 22 -> 565), CYLD (13 -> 254), BCL2L11 (11 -> 154), PPP2R2A, IFIH1,
  CDC42, RHOA, LRRK2, SLC transporters with no real pocket.
- **In:** TNF (122 -> 89), JAK3 (111 -> 75), TLR4, TLR8, FLT3, IL17RA, CXCL10, HGF, C3, NOD2.
- Smoke targets in top 100: 4/9 -> 5/9. IL12B 757 -> 180, IL6ST 37 -> 18, JAK1 144 -> 107.
- Cell-type split 66/34 -> 65/35. Route mix: 48 small molecule, 44 antibody, 8 other.

## Things to judge (honest caveats)
1. **It does not fix the smoke test.** IL23A (3324), IL11, S1PR1, ITGB7 stay far down because the 10%
   expression filter zeroes their RNA channels. That is a separate lever (variant B anchors / variant C).
   Drugability and anchors stack well: the weighting orders the 100, the anchors guarantee the known ones.
2. **It cannot be validated against the hidden list.** If the list is genetics/clinical-heavy, a
   tractability tilt may help only marginally (cost-free ranking-quality gain at best). Submit it as Sub 2
   only if Sub 1's score suggests hit recovery is not already saturated; otherwise use it for the
   functional-score and rationale marks.
3. **Secreted ligands.** Build plan favours receptors (0.8x). Here secreted ligands score 0.7 vs surface
   0.8 because TNF, IL-23, IL-12/23 antibodies are the most successful IBD drugs. Change `AB_SECRETED` if
   you disagree.
4. **Floor matters.** At floor 0.6 the essential-gene penalty is too weak (ACTB, CUL1 re-enter the top 100).
   Keep 0.4 or strengthen `ESSENTIAL_FACTOR`.
5. **Lymphocyte-labelled genes still rank high** (IL2RA, PTPRC, CD226, CD244, IL21R). Not a drugability
   issue; unchanged.
6. **Curated lists are hand-picked.** The essential regex and the four direction flags are judgement calls;
   a DepMap common-essentials file would be a better source if anyone can download it.
7. Collagens and ACTB-type hits showed up as artefacts in the first run; both are now handled but
   it shows the labels need eyeballing, so check the "biggest climbs" printout before adopting.

## Rationale sentence if adopted
"Rather than a three-level tractability bucket, we scored each gene's chance of a successful
intervention from Open Targets tractability evidence across four modalities (small molecule, antibody,
degrader, other), weighted small-molecule routes by protein-family druggability, penalised essential
housekeeping machinery that is tractable but toxic, and down-weighted genes where inhibition is expected
to worsen disease (CYLD, BCL2L11). This removed transcription factors and intracellular scaffolds such as
PRDM1 from the top 25 while keeping receptors and enzymes with clinical precedent."

## To adopt (Zaki only; merge.py is Packet A's)
In `build_ranking`, merge `out/drugability/drugability_scores.csv` on `ensembl_id` and use `drug_multiplier`
in place of `tract_multiplier`. `rerank()` in `src/drugability.py` shows the exact change.
