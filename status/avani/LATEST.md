# Avani (Packet B: priors): status

Updated: 18:37

## Done since last update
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
- TWAS: still no xlsx in data/twas/ (18:37). Cut-off 18:50, otherwise it stays skipped for Sub 1
- 19:40 checklist with Zaki

## Questions for Zaki
1. Re-merge on be963c2 before choosing a variant?
2. Demote loss-of-function / wrong-direction genes (CYLD, BCL2L11) via a small cited list, like the overrides? (~10 min)
3. Label lymphocyte genes "immune (non-myeloid)" in the annotated file/rationale, instead of "macrophage"?
