# Zaki (A, lead / data)
Updated: 18:32

## Done since last update
- Steps 2-4 noted (monocytes stay; merge priors in git at 19:15; West et al. kept).
- Step 5: decisions.md #14 + rationale skeleton say "across donor groups", not over time (8d22c25).
- Step 1: variants A, B, C in out/variants/ (f6ffcac). All pass check_contract. out/submission.csv unchanged.

## Variant comparison (rank; top-100 stats)
| | current | A | B | C |
|---|---|---|---|---|
| TNF | 142 | 107 | 50 | 197 |
| JAK1 | 166 | 91 | 52 | 235 |
| JAK2 | 3 | 2 | 3 | 3 |
| JAK3 | 124 | 64 | 48 | 165 |
| TYK2 | 4 | 4 | 4 | 4 |
| IL12B | 928 | 473 | 62 | 164 |
| IL23A | 5345 | 3059 | 100 | 2012 |
| ITGA4 | 1 | 1 | 1 | 1 |
| ITGB7 | 962 | 744 | 63 | 785 |
| S1PR1 | 2810 | 1705 | 73 | 364 |
| S1PR5 | 2812 | 1707 | 75 | 366 |
| TNFSF15 | 41 | 34 | 41 | 43 |
| IL6ST | 43 | 46 | 102 | 45 |
| OSMR | 8 | 6 | 8 | 8 |
| **smoke test (of 9)** | 4 | 5 | 7 | 4 |
| **enter / leave vs current** | — | +8 / -8 | +54 / -54 | +10 / -10 |
| **fibro / macro / tie** | 40 / 60 / 0 | 37 / 63 / 0 | 25 / 48 / 27 | 39 / 53 / 8 |
| **novel (phase 0)** | 48 | 47 | 21 | 48 |

## Next step
- Step 6 sanity checks, then rationale v1.

## Questions for Zaki
1. B as written gives 269 anchors (clin_ibd = any IBD drug on the gene, phase = max over ANY
   indication; broad drugs pull in GABA receptors, complex I, HDACs, polymerases). I used
   phase >= 3 FOR AN IBD indication (score_clinical >= 0.75): 63 anchors. OK?
2. Which variant for Sub 1? Mine: A. B recovers 7/9 smoke genes but drags in noise from
   IBD-trial mappings (ATP4A/B, GLP1R, GIPR, SLC6A2/3, HMGCR, DHFR, CRBN, NCBP1/2), drops IL6ST
   and IL7R (phase 2), cuts novel genes 48 -> 21, and puts 27 genes with no RNA evidence in the top 100.

## Anything suspicious
- C barely helps (S1PR1 2810 -> 364): neutral 0.5 alone can't lift genes with genetics 0.
- In A, TNF is still 107 and IL12B/IL23A/S1PR1 stay far out.
