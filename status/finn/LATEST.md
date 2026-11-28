# Finn (Packet C: models): status

Updated: 19:50

## Done since last update
- Drugability v2 on branch `drugability` (11d3fb1). Not on main, not in any submission. Doc: `docs/drugability_weighting.md`.
  - New: DepMap essential rule (OT isEssential; kept only if phase>=3 immune drug: keeps DHFR/IMPDH2), replaces regex.
  - New: uses Avani's `ref/direction_flags.csv`, but only flags artefact/not-a-target genes WITHOUT genetics (21 genes:
    PPIs, SGLT2, IMiD machinery, NCBP1/2...). Genetics-backed flags (GPR65, PTPN2, IL2RA, CYLD) kept + modality note.
  - New: `src/drugability_eval.py`, 15 variants scored vs 7 proxy lists (OT CD/UC/IBD + 43 pursued IBD targets).
- Earlier: F1-F3 done (KO 2,500 x 2, scores_perturbation.csv + model_report.md).

## Results (recommended v2, floor 0.7, vs B alone)
- smoke 8 -> 8; pursued 33 -> 34; OT top100 35 -> 37; top200 51 -> 54; genetic 34 -> 43; clinical-proxy 46 -> 37.
- novel 20 -> 25; fibro/macro/tie 23/50/27 -> 30/52/18. Applying ALL 52 flags is worse on every proxy.
- P2Rank skipped: only 4 genes near the cut-off lack pocket evidence in OT.

## Next
- Zaki decides adoption for Sub 2. Re-run `drugability_eval.py` on final Sub 2 weights (with perturbation).

## Questions for Zaki
1. Adopt v2 for Sub 2? Main risk: if the hidden list is mechanical OT clinical evidence, the 21 artefacts were hits.
2. Perturbation weight in Sub 2: 0.20 or 0.10 (top KO genes are mostly IFN / immediate-early)?

## Anything suspicious
- Old 3-bucket tract_multiplier (0.5 for "other") is harsher than v2's floor 0.7: CCL2 121 -> 11, CCL11 24 -> 4.
