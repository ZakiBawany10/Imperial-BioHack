# Avani (Packet B: priors): status

Updated: 18:12

## Done since last update
- West et al. Nat Med 2017;23(5):579-589 verified (Crossref, doi:10.1038/nm.4307); worked example now cites it (212a815)
- B1 gene reference `ref/ot_targets.csv`, 19,256 protein-coding genes (3cb8bdc)
- B2/B4/B5/B7 `scores/scores_priors.csv`, contract OK (c938d76)
- B6 blacklist: 7,248 IDs, histones 115 (HGNC group only), RPS6K kinases kept; soft down-weight 521 (28fe564)
- Slim OT extract `ref/opentargets/` (2.1 MB); `python src/40_priors.py --from-cache` rebuilds offline in 5 s, fresh clone identical (0faed98)
- MONDO IDs, stage mapping and override line in decisions.md (5536121, 9471271)
- 3 cited clinical overrides: TNFSF15 ph3, IL6ST ph2, IL7R ph2. IL11 not overridden: no IBD drug at phase 2 or later (9471271)
- Rationale notes (a) genetics, (b) exclusions, (c) OSMR/IL6ST worked example (58f0da4, cd9c8a5)
- TWAS SKIPPED: PMC blocks scripted downloads, xlsx not downloaded by 17:45; twas_hit = 0 for all genes; rationale sentence updated

## Running now / next
- TWAS (due 18:45): waiting for Avani's manual xlsx download into data/twas/, then parse, rebuild --from-cache, push
- 7b (~18:45): top-20 review of each variant in out/variants/ once Zaki pushes them

## Questions for Zaki
(none open; Q1 TWAS and Q2 West et al. answered)

## Suspicious / worth knowing
- Genetics = 0 for TNF, IL23A, JAK1, JAK3, ITGB7, S1PR1 (OT direct). They are carried by clinical = 1.0.
- OT index pagination silently drops ~1% of genes; anyone else pulling OT should batch by target ID (Bs).
- Worked-example numbers come from expression v1 (cc25b4c); re-check if expression is re-run.
