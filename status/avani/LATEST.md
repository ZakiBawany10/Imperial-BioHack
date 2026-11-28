# Avani (Packet B: priors): status

Updated: 19:31

## Done since last update
- **A5 done** (2c2895a). `ref/direction_flags.csv`: curated hand-check of the variant B top 100, 52 flags (19 high / 21 medium / 12 low), one reason each. Read with `pd.read_csv(..., comment='#')`
- **A4 waiting on Avani's manual xlsx download** (PMC blocks scripts). `ref/twas_devall2022.csv` is pushed as soon as it lands. scores/ is NOT touched (freeze)
- Earlier: A1 read, A2 top-20 review, A3 handover (cb53d55); submission.csv == B verified

## TWAS rebuild (Zaki's agent, AFTER Sub 1 is in; only once ref/twas_devall2022.csv exists)
```
python3 src/40_priors.py --from-cache && python3 src/check_contract.py scores/scores_priors.csv
```
Then re-run merge. Then restore the TWAS sentence in out/rationale_B_notes.md (a), with the gene count.

## Suspicious: important for Sub 2 anchors
- `clin_ibd` over-credits co-medications. OT clinical reports attach the trial's indication to every drug in an IBD trial, so ATP4A/B (PPIs), XDH (allopurinol), SLC5A2, SLC6A2/3, PTGS1/2, RBX1/CUL4A/DDB1, NCBP1/2 get "IBD phase >= 3". These enter B's 63 anchors. Fix for Sub 2: credit only the drug's own indication list (row-level diseases), with report stage only for those pairs. ~20 min in src/40_priors.py
- direction_flags.csv marks these as "anchor artefact" (high confidence)

## Handover (Avani leaves ~20:00)
- **Finished:** scores_priors.csv (be963c2, 9471271), blacklist + soft down-weight (28fe564), clinical_overrides.csv, direction_flags.csv, rationale notes a-d
- **Rebuild:** `python3 src/40_priors.py --from-cache` (offline, ~5 s). Blacklist outputs committed (src/41_blacklist.py needs data/hgnc_complete_set.txt)
- **Half-done:** TWAS (see above); the clin_ibd co-medication fix (see above)
- **Known gaps:** genetics = 0 for TNF, IL23A, JAK1, JAK3, ITGB7, S1PR1 (carried by clinical); IL11 has no IBD drug

## Questions for Zaki
1. Who owns the TWAS rebuild + clin_ibd fix for Sub 2: Zaki's agent, 07:00-09:30?
