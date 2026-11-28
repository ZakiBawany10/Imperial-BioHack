# Drugability weighting: Sub 2 candidate (NOT merged, NOT for Sub 1)

Brief: "the targets most likely to succeed as interventions". Our tractability multiplier (1.0 / 0.8 / 0.5)
is the only place that idea lives. This replaces it with a graded score. `src/merge.py` and `scores/` are
untouched; outputs go to `out/drugability/` only. Revised after Zaki's orders D3-D7 (19:30).

Run (repo root): `python src/drugability.py [--floor 0.7] [--no-direction] [--no-anchors]`.
Baseline is now **variant B** (what Sub 1 submits), not the no-anchor pipeline.

## What it does
`drug_score = tier x direction`; `drug_multiplier = floor + (1 - floor) x drug_score` (floor 0.7); no
tractability = 0 = dropped, as now. It REPLACES `tract_multiplier` (stacking double-penalises). (D7: agreed.)
- **tier:** best of 4 routes (small molecule, antibody, other clinical modality, PROTAC) from Open Targets
  tractability labels: approved 1.0, advanced clinical 0.95, phase 1 0.8, high-quality ligand 0.8, HQ pocket
  0.7, ligand structure 0.65, med pocket 0.55, druggable family 0.5; antibody route needs an
  extracellular-reachable protein (surface receptor 0.8, secreted ligand 0.7; anti-TNF, anti-IL-23, anti-IL-12/23
  are secreted-ligand drugs, so the build plan's receptor preference is wrong for them); PROTAC-only evidence
  capped at 0.2-0.45; +0.05 per extra independent route. Protein-family prior (kinase/GPCR/protease 1.0 ...
  transcription factor 0.6) applies to the small-molecule and PROTAC routes only.
- **Two curated exclusion lists (D5), not rules:**
  1. *Direction of effect:* four genes hand-checked from the top 20 of B, x0.5 (CYLD, BCL2L11) or x0.7
     (ERRFI1, KSR1), one stated reason each (`DIRECTION_FLAGS` in the script). Avani's fuller
     `ref/direction_flags.csv` (order A5) should replace this dict.
  2. *Essential / housekeeping machinery* (proteasome, actin, polymerases, EIF/EEF, CCT, CUL1...): excluded
     outright by a hand-written regex. It is incomplete (ARPC2 still slips in); a DepMap common-essentials file
     dropped into `ref/depmap_common_essentials.txt` is picked up automatically and would be the proper source.

## D3: B alone vs B + drugability (same channel weights)
| | smoke /9 | novel (phase 0) | fibro / macro / tie | genes changed |
|---|---|---|---|---|
| B alone (Sub 1) | 8 | 20 | 23 / 50 / 27 | - |
| B + drugability, floor 0.9 | 7 | 21 | 25 / 48 / 27 | 10 |
| B + drugability, floor 0.8 | 8 | 19 | 24 / 49 / 27 | 9 |
| **B + drugability, floor 0.7 (default)** | **8** | **17** | **26 / 47 / 27** | **8** |
| B + drugability, floor 0.6 | 8 | 13 | 25 / 48 / 27 | 10 |
| B + drugability, floor 0.4 | 8 | **9** | 26 / 47 / 27 | 12 |
| *B + old tractability + only the 4 direction flags removed* | 8 | 18 | 25 / 48 / 27 | 3 |

(Rows other than the default and floor 0.4 were measured before the ACTB regex fix; ACTB-type genes shift them
by a gene or two. Re-run the script for exact figures.)

The earlier "4/9 -> 5/9" was against the wrong baseline. Against B the smoke count does not move (8/9): no
gain there. Default: out CYLD, PRDM1, PPIF, RPS6KA2, SLC39A11, TET2, UBE2L3, USP25; in CCL2, ERAP2, NOD2,
APOE, GART, ENOX1, SHC1, ARPC2.

## D6: is the multiplier really a filter?
Yes at floor 0.4. B's top-100 scores run 0.85 -> 0.52 (rank 1 / rank 100 = x1.63) but a 0.4-1.0 multiplier
spans x2.5, so it outweighs all five evidence channels together. That is why CYLD 13 -> 291 and PRDM1 22 -> 500+,
and why novel genes fall 20 -> 9. A range narrower than the score spread (floor >= 0.7, range x1.43) behaves
like a multiplier. **Recommendation: floor 0.7.** The simplest honest alternative is the last table row: keep
old tractability and remove the four flagged genes explicitly; 3 genes change, nothing else moves.

## D4: collagens
Halving structural collagens is removed. Under B (anchors) no collagen is in the top 100 either way. Without
anchors, un-halved COL18A1/COL6A5/COL6A3/COL4A1 enter at ranks 62-84 (halved: 387-454), driven by an Open
Targets "other clinical modality" label that is likely a collagen-product artefact. Judgement call for Zaki:
they add fibroblast/fibrosis coverage but are weak real targets. Not decided here.

## Caveats
1. No gain on the smoke test vs B; the case for adopting rests on the rationale and functional marks, and
   hit recovery cannot be validated against the hidden list.
2. Novel-gene count falls at every floor below 0.9; check it again before Sub 2 on the final channel weights
   (the perturbation channel changes the ranking).
3. Both exclusion lists are hand curation; present them as such.

## Rationale sentence if adopted
"We replaced a three-level tractability bucket with a graded drugability score from Open Targets
tractability evidence across four modalities. Separately we hand-checked the top 20 for direction of
effect, down-weighting four genes with a stated reason each (e.g. CYLD, a brake on NF-kB), and excluded
essential housekeeping machinery."

## To adopt (Zaki only; merge.py is Packet A's)
Merge `out/drugability/drugability_scores.csv` on `ensembl_id` and use `drug_multiplier` in place of
`tract_multiplier`; `rerank()` in `src/drugability.py` shows the exact change, including variant-B anchors.
