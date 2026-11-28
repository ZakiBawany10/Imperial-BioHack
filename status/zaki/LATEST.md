# Zaki (A, lead / data)
Updated: 18:57

## Done since last update
- Step 6 sanity checks -> docs/sanity.md (e895860). Arithmetic, markers (10/10), direction (12/12),
  TNF/OSMR hand recompute (4/4) all PASS. Batch FLAGs below.
- Re-merged current + A/B/C on Avani's tractability fix be963c2 (7e65f7f). All 4 pass check_contract.

## Variant comparison (on be963c2 priors)
| | current | A | B | C |
|---|---|---|---|---|
| TNF | 122 | 95 | 50 | 169 |
| JAK1 | 144 | 80 | 52 | 203 |
| JAK2 | 3 | 2 | 3 | 3 |
| JAK3 | 111 | 57 | 48 | 147 |
| TYK2 | 4 | 4 | 4 | 4 |
| IL12B | 757 | 402 | 62 | 146 |
| IL23A | 4886 | 2672 | 99 | 1735 |
| ITGA4 | 1 | 1 | 1 | 1 |
| ITGB7 | 786 | 623 | 63 | 664 |
| S1PR1 | 2407 | 1381 | 72 | 315 |
| S1PR5 | 2409 | 1383 | 74 | 317 |
| TNFSF15 | 35 | 30 | 35 | 37 |
| IL6ST | 37 | 40 | 37 | 39 |
| OSMR | 7 | 6 | 7 | 7 |
| **smoke test (of 9)** | 4 | 6 | 8 | 4 |
| **enter / leave vs current** | — | +8 / -8 | +53 / -53 | +17 / -17 |
| **fibro / macro / tie** | 34 / 66 / 0 | 31 / 69 / 0 | 23 / 50 / 27 | 34 / 52 / 14 |
| **novel (phase 0)** | 42 | 40 | 20 | 41 |

## Next step
- Rationale v1 drafted in out/rationale.md (677e609); variant sentence in [brackets]. Then 19:40 checklist, submit by 19:55.

## Questions for Zaki
1. Which variant for Sub 1? Avani: B. Me: B is now defensible (8/9 smoke, IL6ST kept at 37),
   but it pulls in IBD-trial noise (ATP4A/B, GLP1R, GIPR, SLC6A2/3, HMGCR, NCBP1/2) and
   27 cell-type ties.
2. B anchor rule = IBD indication at phase >= 3 (score_clinical >= 0.75): 63 genes. OK?
3. Avani's Q2/Q3: demote CYLD/BCL2L11 (wrong direction)? relabel lymphocyte genes? Not done.

## Anything suspicious
- CHEMISTRY: old 10x V3 beads in 20% of inflamed donors vs 1% of healthy. Partly confounds DE.
- AGE: 77% of inflamed donors are under 50 vs 37% of healthy.
- No medication columns: anti-TNF/steroid exposure can't be checked.
- Top 20 same in all variants; lymphocyte genes (IL2RA, CD226, IL21R, CD244) labelled macrophage.
