# Zaki (A, lead / data)
Updated: 19:23

## Done since last update
- Z3 done: rationale brackets removed, anchor sentence kept, OSMR rank 7, IL6ST rank 37 (1818c76). Length untouched.
- Z6 done: CYLD (#13) / BCL2L11 (#11) kept; direction caveat added to Limits (1818c76).
- Z1 done: out/submission.csv + _annotated.csv = variant B (a568ef5). check_contract OK, smoke 8/9
  (IL12B IL23A IL6ST ITGA4 JAK1 OSMR TNF TNFSF15; IL11 missing). 63 anchors in the top 100.
- Z2 done: anchor rule (IBD indication, phase >= 3, score_clinical >= 0.75) used as approved.
- AGENTS.md sections 1/3/4 filled, CLAUDE.md = @AGENTS.md, old rules -> docs/team_rules.md (be9113b).

## Running now / next step
- Next: Z5, 19:40 checklist with Avani, submit by 19:55, log it in AGENTS.md Decisions.

## Questions for Zaki
1. Avani asks who picks up TWAS for Sub 2 (my suggestion: Zaki's agent, 07:00-09:30).
2. Rationale is ~670 words (about a page); trim once you've checked the brief's word limit?

## Anything suspicious
- Top 100: 50 macrophage, 23 fibroblast, 27 ties (anchors with no RNA evidence in either cell type).
- Top 20: ITGA4 IL2RA JAK2 TYK2 PRKCB PTPRC OSMR ITGAV FCGR2B KSR1 BCL2L11 CD226 CYLD CD244 CD40
  IL21R RELT MAP3K8 PLAU SMURF1. Lymphocyte genes labelled macrophage (relabel deferred, Z4).
- Batch flags in docs/sanity.md: old 10x chemistry 20% of inflamed vs 1% of healthy donors; inflamed donors younger.
