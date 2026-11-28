# Zaki (A, lead / data)
Updated: 19:20

## Done since last update
- Z1 done: out/submission.csv + _annotated.csv = variant B (a568ef5). check_contract OK, smoke 8/9
  (IL12B IL23A IL6ST ITGA4 JAK1 OSMR TNF TNFSF15; IL11 missing). 63 anchors in the top 100.
- Z2 done: anchor rule (IBD indication, phase >= 3, score_clinical >= 0.75) used as approved.
- AGENTS.md sections 1/3/4 filled, CLAUDE.md = @AGENTS.md, old rules -> docs/team_rules.md (be9113b).

## Running now / next step
- Holding Z3 (rationale brackets) until Zaki answers Z6. Then Z5: 19:40 checklist, submit by 19:55.

## Questions for Zaki
1. Z6: CYLD (#13) / BCL2L11 (#11): keep + caveat, or drop?

## Anything suspicious
- Top 100: 50 macrophage, 23 fibroblast, 27 ties (anchors with no RNA evidence in either cell type).
- Top 20: ITGA4 IL2RA JAK2 TYK2 PRKCB PTPRC OSMR ITGAV FCGR2B KSR1 BCL2L11 CD226 CYLD CD244 CD40
  IL21R RELT MAP3K8 PLAU SMURF1. Lymphocyte genes labelled macrophage (relabel deferred, Z4).
- Batch flags in docs/sanity.md: old 10x chemistry 20% of inflamed vs 1% of healthy donors; inflamed donors younger.
