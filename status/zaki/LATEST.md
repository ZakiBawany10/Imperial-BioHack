# Zaki (A, lead / data)
Updated: 17:45

## Done since last update
- A1 recon + A2 gene map (58d9057). Read docs/recon.md.
- A3 pseudobulk (12 groups) + A4 expression scores v1 + 2,500 KO candidates (cc25b4c). Checker: OK.
- Added status reporting rule to CLAUDE.md (7ab3914).
- Pulled Avani's priors, blacklist and notes (up to cd9c8a5). Priors pass the checker.

## Running now / next step
- Nothing running. Next: A5, write src/merge.py and build the first top 100 (dry run 19:15).

## Blockers or questions for Zaki
1. Go ahead with src/merge.py now?
2. TWAS: twas_hit = 1 for 0 genes. Is it still coming? If not, the rationale must not claim it.
3. docs/decisions.md backup example "PTGIR in macrophages" fails the 10% filter there. Drop it?

## Anything suspicious
- IL23A, IL12B, IL11, OSM, S1PR1 are under 10% of cells in both focus types: expression scores 0.
- IL11 also had 0 genetic and clinical score in priors v1, so it may miss the top 100.
- Monocyte (10), endothelial (16), pericyte (23): few healthy donors in the specificity denominator.
- KO candidate list includes 32 blacklist-pattern names (2 in the top 500).
