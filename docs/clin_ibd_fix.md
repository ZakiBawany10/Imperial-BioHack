# clin_ibd co-medication fix (A6)

Full write-up: **`docs/handover_B.md` section 4** (problem, the 22 artefact anchors, where it stopped, next step).

Key finding (19:45): the planned fix ("credit IBD only via the drug's own row-level indication list")
**does not work**. OT `drugAndClinicalCandidates.rows[].diseases` is contaminated the same way
(omeprazole, febuxostat, empagliflozin, bupropion, modafinil list CD/UC). So `--from-cache` has the
row-level data but it doesn't help. Use a curated source (ChEMBL `drug.indications`, which needs a re-pull),
or demote the 22 artefacts via `ref/direction_flags.csv`. Nothing changed in code; no branch pushed.
