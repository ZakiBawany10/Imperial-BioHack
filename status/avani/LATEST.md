# Avani (Packet B: priors): status

Updated: 19:02

## Done since last update
- Rationale notes (d): 2-sentence direction-of-effect limitation, CYLD + BCL2L11 (36c9f55)
- West et al. Nat Med 2017;23(5):579-589 verified, cited in worked example (212a815); trend now "across donor groups" (a7c7962)
- **Tractability bug fixed (be963c2). Please re-run merge.** Surface rule counted peripheral/cytoplasmic "cell membrane" proteins. 1,472 genes receptor_enzyme -> other; all known targets unchanged; contract OK. In your top 20: SNX20, ERRFI1, LPP drop to x0.5 (NOD2 #36 too: intracellular, correct)
- 7b variant review below (done on pre-fix priors)

## 7b: top-20 review (A, B, C top 20s are ~identical; differences start below 20)
Misleading cell-type labels (lymphocyte genes labelled "macrophage", low %expr = likely T/NK contamination or doublets):
IL2RA (Treg, 17%), CD226 (T/NK, 15%), IL21R (T/B, 12%), CD244 (NK, 11%), PRKCB (mainly B), PTPRC (pan-leukocyte).
ITGA4 is "macrophage", but vedolizumab acts on gut-homing lymphocytes. TYK2 is "fibroblast" with specificity 0.06 (ubiquitous).
Biologically odd (wrong drug direction or not a real target):
CYLD (anti-inflammatory tumour suppressor, inhibiting it would worsen disease), BCL2L11 (BIM, pro-apoptotic; "ion channel" is a ChEMBL artefact),
KSR1 (scaffold pseudokinase), ERRFI1 (EGFR brake), PRDM1 (transcription factor), LPP/SNX20 (adaptors; fixed by be963c2).
Pick: **B.** Hidden list is genetic/clinical evidence, and B gets 7/9 smoke targets in (IL23A, IL12B, ITGB7, S1PR1, TNF, JAK1).
Its cost (IL6ST to #102, 27 cell-type ties) is smaller than A/C missing IL23A/ITGB7 entirely.

## Running now / next
- TWAS: SKIPPED for Sub 1 (no xlsx by 18:50 cut-off). Can add for Sub 2 if the file arrives
- ~19:20 review new top 20 of out/submission.csv (anchors + A weights), once pushed
- 19:40 checklist with Zaki

## Questions for Zaki
(none open; re-merge done 7e65f7f, no demotion list, relabelling with Zaki's agent)
- Note: post-fix B is stronger still (smoke 8/9, IL6ST back to #37)
