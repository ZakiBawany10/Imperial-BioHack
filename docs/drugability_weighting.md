# Drugability weighting v2: Sub 2 candidate (NOT merged, NOT in any submission)

Brief: "the targets most likely to succeed as interventions". v2 scores two questions per gene:
**can it be drugged** (tractability tier) and **should it be drugged** (essentiality + curated flags).
Outputs go to `out/drugability/` only; `src/merge.py` and `scores/` are untouched. Branch `drugability`.

Run (repo root, offline once `ref/opentargets/*.csv` exist):
```
.venv/Scripts/python.exe src/drugability.py            # recommended: floor 0.7, --direction artefact
.venv/Scripts/python.exe src/drugability_eval.py       # sweep of 15 variants vs proxy lists -> out/drugability/eval.csv
.venv/Scripts/python.exe src/fetch_ot_success.py       # only to refresh the OT cache (~2 min)
```

## What it does
`drug_multiplier = floor + (1 - floor) x tier` (floor 0.7). It **replaces** `tract_multiplier` (stacking double-penalises).
Not tractable, or excluded by the essential rule, gives 0 = dropped, as now. Then `x direction_factor` (0.5 if flagged).
1. **Tier (can):** best of four routes from Open Targets tractability (small molecule, antibody, other clinical,
   PROTAC), approved 1.0 down to druggable family 0.5. Antibody route needs a surface receptor (0.8) or a secreted
   ligand (0.7: anti-TNF and anti-IL-23 are secreted-ligand drugs). Protein-family prior for pocket routes only.
   +0.05 per extra route. Unchanged from v1.
2. **Essential genes (should, systematic, new):** DepMap common-essential genes (OT `isEssential`, 1,822 genes)
   are excluded unless a drug against them reached phase >= 3 in an immune-mediated disease
   (`score_clinical > 0.5`). Keeps DHFR (methotrexate) and IMPDH2 (mycophenolate). Drops UBE2L3, proteasome and
   polymerase subunits (oncology-only drugs). Replaces v1's hand-written regex.
3. **Curated flags (should, hand-checked, new source):** Avani's `ref/direction_flags.csv` (52 genes, one reason
   each, hand-check of B's top 100). This is a **curated exclusion list, not a rule**. Default mode `artefact`
   applies a flag (x0.5, loses anchor status) only when **both** of these hold:
   (a) the concern is "anchor artefact", "not a real target" or "not a selective target" (high/medium confidence);
   (b) the gene has **no human genetic evidence**, so its only support is a clinical record.
   In effect it removes co-medication artefacts (PPIs ATP4A/B, SGLT2, DAT/NET, XDH, IMiD machinery
   CRBN/DDB1/CUL4A/RBX1, NCBP1/2, incretin receptors, HMGCR, GHR, MC2R, PPARA).
   Flagged genes **with** genetics (GPR65, PTPN2, IL2RA, CYLD, ...) stay in. Where the flag says agonism is the
   therapeutic direction it is annotated "intended modality agonist/restore": a target can be agonised, not
   only inhibited. Four flags are overridden, with a reason in the script: S1PR4 (etrasimod target), PTGS1/2
   (the record comes from mesalazine), PPAT (thiopurine mechanism).

## Results: B alone vs B + drugability (same weights, same anchor rule)
The hidden list is unknown, so each top 100 is scored against **proxy** lists (`drugability_eval.py`). They are used
for evaluation only, never for scoring:
- *pursued*: 43 targets of IBD drug programmes at phase >= 2.
- *otN*: top N of OT overall association, CD/UC/IBD.
- *genetic*: OT genetic association >= 0.5.
- *clinical*: OT clinical >= 0.5.
- *exper*: OT animal model or literature.

The OT proxies share sources with our channels. They compare variants with each other; they do not predict the leaderboard.

| top 100 | changed | smoke /9 | pursued | pursued AP | ot100 | ot200 | ot300 | genetic | clinical | exper | novel (ph 0) | fibro/macro/tie |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B alone (Sub 1) | - | 8 | 33 | .320 | 35 | 51 | 65 | 34 | **46** | 46 | 20 | 23/50/27 |
| tier only, floor 0.7 (~v1) | 8 | 8 | 33 | .349 | 34 | 51 | 66 | 33 | 46 | 46 | 17 | 24/49/27 |
| tier only, floor 0.5 | 9 | 8 | 34 | **.371** | 33 | 48 | 65 | 33 | 46 | 46 | 13 | 25/48/27 |
| **v2 full, floor 0.7 (recommended)** | 21 | 8 | **34** | .335 | **37** | **54** | 65 | **43** | 37 | **47** | **25** | **30/52/18** |
| v2 full, floor 0.8 | 20 | 8 | 34 | .329 | 37 | 55 | 66 | 45 | 37 | 47 | 28 | 30/52/18 |
| v2 with ALL 52 flags applied | 37 | 8 | 31 | .292 | 32 | 45 | 56 | 37 | 33 | 43 | 26 | 35/52/13 |

Recommended vs B. **Out (21):** ATP4A, ATP4B, CRBN, CUL4A, DDB1, GHR, GIPR, GLP1R, HMGCR, MC2R, NCBP1, NCBP2, PPARA,
RBX1, SLC5A2, SLC6A2, SLC6A3, XDH (flags), UBE2L3 (essential), PPIF, PRDM1 (low tier: a transcription factor, a weak
target). **In (21):** NOD2, PTPN22, ERAP1, ERAP2, CCR2, CCL2, CCL8, VCAM1, ITGAL, ITGA2, TNFSF13B, C3, IKZF1, CTSK,
APOE, CACNA1C, EPHA7, ENOX1, GART, SHC1, SNX20.

## What the numbers say (honest reading)
- **The tractability tier alone barely moves hits** (±1 on every proxy, 8 genes changed). Its effect is on
  **ordering**: AP on pursued targets rises 0.320 → 0.349 (floor 0.7) or 0.371 (floor 0.5), because drugged targets
  move up. That is the "ranking quality" mark (15).
- **The "should" filters move more.** They swap ~9 genes whose only support is a (mostly co-medication) clinical
  record for genes with human genetics and atlas signal. The gains are genetic +9, ot100 +2, ot200 +3, pursued +1,
  more novel targets (20 → 25), more fibroblast genes (23 → 30) and fewer "tie" rows with no RNA evidence (27 → 18).
- **Main risk:** if the hidden list was built mechanically from OT clinical evidence, it contains the artefacts
  (clinical proxy 46 → 37). They all sit at OT overall rank 266-690, so they only count if the hidden list is longer
  than ~265 genes (ot300 is level, 65 vs 65). Avani's planned `clin_ibd` fix in `40_priors.py` would remove the same
  genes from the anchors at source. If Zaki does that fix, keep these flags anyway: they are then a no-op.
- **Applying all 52 flags is worse on every proxy** (-2 pursued, -3 ot100, -9 ot300). The "wrong direction" genes
  are mostly strong GWAS genes (PTPN2, GPR65, IL2RA, CYLD all OT top 150) and very likely on the hidden list.
- Floor: 0.7 is the balance. 0.5 gives the best AP but cuts novel targets to 13. 0.8 is about the same as 0.7.
  The multiplier range (x1.43) stays inside the top-100 score spread (x1.63), so it re-weights rather than filters (D6).

## Tested and not used
- **OT safety events / cancer-driver flags:** they hit TNF, JAK1, JAK2, IL6ST, PPARG. Using them would penalise the
  validated backbone of IBD therapy.
- **P2Rank (AlphaFold pocket prediction):** OT tractability already carries structure-based pocket evidence
  (High-/Med-Quality Pocket, Structure with Ligand). Around the top-100 cut-off (ranks 70-150) only 4 genes lack it:
  SMAD7 (antisense drug, so pockets are irrelevant), ALAS1, and ERRFI1 and LPP (adaptors already flagged as non-targets).
  At most 1-2 genes could move, so it is not worth a structure pipeline.
- Genetic constraint and mouse KO severity: many validated IBD targets have severe KO phenotypes (by design they
  sit in immune pathways), so these are not used.

## Rationale sentence if adopted
"We replaced a three-level tractability bucket with a graded drugability score (best of four modalities, Open Targets),
excluded DepMap core-essential genes unless a drug against them has shown a therapeutic window in immune disease
(keeping methotrexate's DHFR), and used a hand-checked list to remove genes whose only IBD evidence was a
co-medication record (e.g. proton-pump subunits). Genes with human genetic support but an agonist therapeutic
direction (e.g. GPR65, where the CD risk variant is loss-of-function) are kept and labelled with the intended modality."

## To adopt (Zaki only; merge.py is Packet A's)
Merge `out/drugability/drugability_scores.csv` on `ensembl_id`. Use `drug_multiplier` in place of `tract_multiplier`,
multiply by `direction_factor`, and exclude `direction_factor < 1` from anchors. `rerank()` in `src/drugability.py`
is the exact change. The multiplier is weight-agnostic, so it also works with the perturbation channel added.
Re-run `drugability_eval.py` on the final Sub 2 weights before submitting.
