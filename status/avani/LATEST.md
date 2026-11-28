# Avani (Packet B: priors): status

Updated: 19:25

## Done since last update
- **A1 read.** Sub 1 = plain B.
- **A2 done.** Top-20 review of out/variants/submission_B.csv (below). Contract OK, smoke test 8/9. Verified out/submission.csv == variant B byte-for-byte (a568ef5).
- **A3 done.** Handover below + in AGENTS.md section 5 (Avani block trimmed to pointer + handover, per rule 4)

## A2: variant B top 20 (no blockers for Sub 1; all already known, Z4 defers fixes to Sub 2)
- Nothing technically broken: no blacklisted genes, no duplicates; top 100 = 89 receptor_enzyme / 6 other / 5 secreted.
- Cell-type labels: lymphocyte genes shown as "macrophage": IL2RA #2, CD226 #12, CD244 #14, IL21R #16 (11-17% expr), PRKCB #5, PTPRC #6. TYK2 #4 "fibroblast" with specificity 0.06.
- Direction-of-effect: CYLD #13, BCL2L11 #11 (Z6 pending; caveat already in rationale_B_notes (d)). Weak/odd: KSR1 #10 (scaffold pseudokinase), SMURF1 #20 (E3 ligase, direction unclear).
- Minor: FCGR2B #9 has a phase-3 drug with no indication in OT, so score_clinical is 0 (by design: no indication, no credit).

## Handover (Avani leaves ~20:00)
- **Finished:** scores/scores_priors.csv (tract fix be963c2, overrides 9471271), blacklist + counts + soft down-weight (28fe564), ref/clinical_overrides.csv, rationale notes a-d (out/rationale_B_notes.md)
- **Rebuild priors:** `python3 src/40_priors.py --from-cache` (offline, ~5 s, from ref/opentargets/). Without the flag it re-pulls OT (~15 min, MONDO IDs, Bs-batched)
- **Blacklist:** `src/41_blacklist.py` needs data/hgnc_complete_set.txt (HGNC GCS download); outputs already committed
- **Half-done: TWAS** (twas_hit = 0). PMC blocks scripts, so the xlsx must be downloaded by hand from PMC8864630 Supplementary Material into data/twas/. Then parse CD/IBD-significant genes into ref/twas_devall2022.csv (symbol, ensembl_id, trait, tissue). The script already reads that file and applies the 0.5 floor. Then rebuild --from-cache, run check_contract, and restore the TWAS sentence in rationale_B_notes (a). ~15 min.
- **Known gaps:** 6 known targets have genetics 0 (OT direct): TNF, IL23A, JAK1, JAK3, ITGB7, S1PR1 (carried by clinical). IL11 has no IBD drug (not overridden).

## Questions for Zaki
2. D1-D7 (drugability): not written by Avani's agent. No drugability files or branches exist on Avani's laptop, so it's probably Finn's or another machine's.
1. Who picks up TWAS for Sub 2: Zaki's agent in the 07:00-09:30 window? (A3 asks me to name someone; I can't assign it)
