# Zaki (A, lead / data)
Updated: 17:53

## Done since last update
- A5 src/merge.py + first top 100 in out/ (3bac515). Checker: OK. TWAS not used.
- Checker now spares RPS6K kinases, matching the blacklist (it failed on RPS6KA2, rank 49) (3bac515).
- decisions.md backup example is now OSMR in fibroblasts (3bac515).

## Result
- Top 100: 60 macrophage, 40 fibroblast. 16,685 genes ranked (213 blacklisted, 2,175 not tractable).
- --no-trend variant: 97/100 genes shared, 18/20 of the top 20. Submitted file uses trend.
- Ranks: ITGA4 1, OSMR 8, TNFSF15 41, IL6ST 43, IL7R 74 | TNF 142, JAK1 166, IL12B 928,
  S1PR1 2810, IL23A 5345 | CXCL10 473, CXCL9 966
- Smoke test: 4/9 in top 100.

## Top 20 (spec, disease, trend, genetic, clinical, tractability, soft x0.85)
| # | gene | cell | spec | dis | trend | gen | clin | tract | soft | final |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ITGA4 | macro | 0.96 | 0.55 | 0.50 | 0.99 | 1.00 | 1.0 |  | 0.851 |
| 2 | IL2RA | macro | 0.97 | 0.89 | 0.78 | 0.99 | 0.50 | 1.0 |  | 0.847 |
| 3 | JAK2 | macro | 0.92 | 0.98 | 0.99 | 0.99 | 1.00 | 1.0 | y | 0.831 |
| 4 | TYK2 | fibro | 0.06 | 0.89 | 0.81 | 1.00 | 1.00 | 1.0 |  | 0.772 |
| 5 | SNX20 | macro | 0.86 | 0.96 | 0.92 | 0.97 | 0.00 | 1.0 |  | 0.749 |
| 6 | PRKCB | macro | 0.36 | 0.97 | 0.96 | 0.94 | 0.50 | 1.0 |  | 0.744 |
| 7 | PTPRC | macro | 0.70 | 0.93 | 0.95 | 0.94 | 0.20 | 1.0 |  | 0.744 |
| 8 | OSMR | fibro | 0.92 | 0.99 | 1.00 | 0.95 | 0.50 | 1.0 | y | 0.737 |
| 9 | ITGAV | fibro | 0.86 | 0.91 | 0.95 | 0.67 | 0.40 | 1.0 |  | 0.732 |
| 10 | FCGR2B | macro | 0.92 | 0.94 | 0.83 | 0.89 | 0.00 | 1.0 |  | 0.722 |
| 11 | KSR1 | macro | 0.86 | 0.91 | 0.84 | 0.90 | 0.00 | 1.0 |  | 0.706 |
| 12 | BCL2L11 | macro | 0.77 | 0.89 | 0.89 | 0.94 | 0.00 | 1.0 |  | 0.704 |
| 13 | ERRFI1 | fibro | 0.72 | 0.95 | 0.93 | 0.88 | 0.00 | 1.0 |  | 0.689 |
| 14 | CD226 | macro | 0.81 | 0.83 | 0.79 | 0.93 | 0.00 | 1.0 |  | 0.688 |
| 15 | CYLD | macro | 0.72 | 0.83 | 0.90 | 0.96 | 0.00 | 1.0 |  | 0.687 |
| 16 | CD244 | macro | 0.87 | 0.90 | 0.88 | 0.82 | 0.00 | 1.0 |  | 0.687 |
| 17 | CD40 | macro | 0.84 | 0.98 | 0.98 | 0.99 | 0.20 | 1.0 | y | 0.680 |
| 18 | IL21R | macro | 0.80 | 0.97 | 0.89 | 0.79 | 0.00 | 1.0 |  | 0.678 |
| 19 | LPP | fibro | 0.76 | 0.75 | 0.86 | 0.96 | 0.00 | 1.0 |  | 0.675 |
| 20 | RELT | macro | 0.93 | 0.94 | 0.95 | 0.68 | 0.00 | 1.0 |  | 0.672 |

## Next step
- 19:15 Avani reviews top 20; 19:40 checklist; rationale v1.

## Blockers or questions for Zaki
1. TNF, JAK1, IL23A, S1PR1 miss the top 100 (genetic = 0; IL23A, S1PR1 also under 10% expression). Keep settled weights, or change?
2. 13 of the top 100 have healthy monocyte CPM over 3x both fibroblast and macrophage. Accept or penalise?

## Anything suspicious
- Over 3x: PRKCB PTPRC MAP3K8 IL6R FCGR2A NOD2 TNFRSF1A GPR65 PPIF CSF2RB TET2 LILRB3 ADAMTSL4.
- Genetics is heavy: 85/100 have genetic > 0; 49/100 have clinical > 0.
- IL7R wins as fibroblast with only 10.2% of cells expressing, just over the cut.
- Monocyte denominator rests on 10 healthy donors.
