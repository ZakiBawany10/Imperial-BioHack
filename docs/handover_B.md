# Handover: Packet B (priors), Avani, Sat 28 Nov 19:50

Every file below rebuilds on a fresh clone with no `data/` and no network, except where noted.
Python 3 + `requirements.txt`. Run from the repo root.

## 1. Files Avani owns

| File | Last commit | Rebuild (time) |
|---|---|---|
| `ref/ot_targets.csv`: 19,256 HGNC protein-coding genes (ensembl_id, symbol, synonyms) | 3cb8bdc | awk filter of HGNC (approved, `locus_group == "protein-coding gene"`, valid ENSG) on `ref/cache/hgnc_complete_set.txt.gz`; not scripted, so don't rebuild unless HGNC changes |
| `scores/scores_priors.csv` | 9471271 (logic: be963c2) | `python3 src/40_priors.py --from-cache` (~5 s, offline) |
| `ref/opentargets/genetics_slim.csv`, `targets_slim.json.gz`: slim OT extract (2.1 MB) | 0faed98 | `python3 src/40_priors.py` without the flag re-pulls OT (~15 min; needs `data/`, writes raw caches there) |
| `ref/clinical_overrides.csv`: 3 cited raises | 9471271 | hand-curated (section 3) |
| `scores/blacklist.txt`, `scores/blacklist_counts.csv`, `ref/soft_downweight.txt` | 28fe564 | `python3 src/41_blacklist.py` (~4 s; reads `ref/cache/` if `data/` is missing) |
| `ref/cache/hgnc_complete_set.txt.gz`, `ref/cache/msigdb_hallmark_2020.csv` | fa7a663 | source: HGNC complete set TSV (`https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt`), `gseapy.get_library("MSigDB_Hallmark_2020")` |
| `ref/direction_flags.csv`: curated hand-check of variant B top 100, 52 flags | 2c2895a | hand-curated (section 3); read with `comment='#'` |
| `out/rationale_B_notes.md` (a) genetics, (b) exclusions, (c) OSMR/IL6ST worked example, (d) direction limitation | 36c9f55 + later | text |
| `src/40_priors.py`, `src/41_blacklist.py` | 983a6cf | n/a |

Check after any rebuild: `python3 src/check_contract.py scores/scores_priors.csv` and `... scores/blacklist_counts.csv`.

## 2. Open Targets query (exactly what we did)
- Endpoint `https://api.platform.opentargets.org/api/v4/graphql`, no key.
- **Disease IDs are MONDO now** (the EFO IDs in the packet return null): Crohn's `MONDO_0005011`, IBD `MONDO_0005265`, UC `MONDO_0005101` (UC is a column only, not scored).
- `disease.associatedTargets(enableIndirect: false, Bs: [<=2000 Ensembl IDs], page: {index: 0, size: 3000})`. **Direct only**, because indirect IBD already contains Crohn's evidence.
  `gen_*` = datatype `genetic_association`; `l2g_*` = datasource `gwas_credible_sets`.
  `genetic_raw = 0.7*gen_CD + 0.3*gen_IBD`, then rank-normalise non-zero values onto (0, 1].
- **Pagination gotcha:** plain `page.index` paging reshuffles tied scores between pages, so about 1% of rows are duplicated and the same number silently dropped. Always filter by target-ID batches (`Bs`) small enough to fit one page (max page size 3000).
- Clinical: `knownDrugs` is gone; use `target.drugAndClinicalCandidates.rows { maxClinicalStage drug diseases clinicalReports { clinicalStage diseases } }`. Pass 1 = all targets in batches of 500; pass 2 = clinicalReports for the 1,539 drugged targets in batches of 10 (reports are large).
- Tractability: `target.tractability{modality label value}`, `targetClass{label}`, `subcellularLocations{location}`.

## 3. Judgement calls made today
- **Stage mapping** (decisions.md 12): approval / phase 4 / withdrawn = 4; pre-approval, phase 2/3 = 3; phase 2, phase 1/2 = 2; phase 1 = 1; early phase 1 = 0.5; IND / unknown = 0.
- **IBD indication** = disease name contains "crohn", "ulcerative colitis" or "inflammatory bowel". Immune weight 0.7 = therapeutic area `EFO_0000540`; otherwise 0.4. Unmapped trial diseases give no score credit, only `clin_max_phase` (that's why FCGR2B has phase 3 but score 0).
- **Clinical overrides** (raise only; cited in the file): TNFSF15 tulisokibart ph3; IL6ST olamkicept ph2; IL7R lusvertikimab ph2. IL11 checked: no IBD drug at phase ≥ 2, so not overridden.
- **Tractability:** class match on enzyme, kinase, protease, membrane receptor, GPCR, ion channel, transporter or nuclear receptor gives `receptor_enzyme`. So does a surface protein that is antibody-tractable, where surface means a cell/plasma membrane or generic UniProt "Membrane" location, not purely peripheral-cytoplasmic, AND either TM/signal-peptide evidence (AB label `UniProt SigP or TMHMM`) or single-/multi-pass/GPI topology (fix be963c2; OSMR depended on the generic "Membrane" case). Secreted/extracellular gives `secreted`; any other tractable gene is `other`; no true label gives `none`. Known side effects: ChEMBL calls BCL2L11 an "ion channel" and PRDM1/SMURF1/CYLD "enzymes", so they get 1.0.
- **Blacklist:** built over all HGNC locus types (the atlas has LINC/-AS1). Histone patterns are restricted to HGNC histone gene groups (115 genes). `RPS6K*` (RSK/S6K kinases) and `RPS19BP1` are deliberately spared from `RPS*`. Each gene is counted once, under the first class it matches.
- **Direction flags:** a gene was flagged if inhibiting it plausibly worsens Crohn's (protective / loss-of-function biology, or the approved drug is an agonist), if it's a safety concern, or if it's not a real target (essential machinery, an anchor pulled in by an incidental IBD-trial drug). Confidence is my own judgement. It's a curated list, not a rule.
- TWAS: **dropped** by Zaki 19:35 for both submissions; `twas_hit = 0` everywhere (the code tolerates the missing `ref/twas_devall2022.csv`).

## 4. Half-done: the `clin_ibd` co-medication fix (A6)
**Problem:** OT attaches a trial's indication to every drug in the trial. So co-medications and background drugs (PPIs, allopurinol, SGLT2 inhibitors, antidepressants, NSAIDs, IMiD machinery) get `clin_ibd = 1` at phase ≥ 3 and enter variant B's 63 anchors. The ones in B's top 100: ATP4A, ATP4B, XDH, SLC5A2, SLC6A2, SLC6A3, PTGS1, PTGS2, RBX1, CUL4A, DDB1, NCBP1, NCBP2, HMGCR, GIPR, GLP1R, MC2R, PPARA, S1PR4, CRBN, GHR, ELANE (all "anchor artefact" in `ref/direction_flags.csv`).

**Where it stopped (19:45):** the planned fix ("credit IBD only if it's in the drug's own row-level indication list") **does not work**. I tested it on the raw cache: `drugAndClinicalCandidates.rows[].diseases` is contaminated the same way (omeprazole, febuxostat, empagliflozin, bupropion and modafinil all list CD/UC). No branch was pushed; no code was changed.

**Next step (Sub 2, ~30 min):** use a curated source instead of trial records. Two options:
1. ChEMBL drug indications via OT `drug.indications` (type `clinicalIndicationsFromDrugImp`; schema not yet inspected; one introspection query on its `rows` type comes first). Credit IBD only where ChEMBL's indication for that drug is CD/UC/IBD.
2. Simpler, no new data: keep `clin_ibd = 1` only when the drug's `mechanismsOfAction` targets the gene and the drug is in a short known-IBD-drug list. Or just demote the 22 artefacts above using `ref/direction_flags.csv` (confidence high).

Whichever is chosen, write it to `scores/scores_priors_comedfix.csv` first and compare anchors. Expected: about 22 anchors out; TNF, IL23A, IL12B, ITGA4, ITGB7, JAK1 and S1PR1 stay in (their drugs are genuinely IBD-indicated); TNFSF15 and IL6ST stay via `ref/clinical_overrides.csv`.

## 5. Known gaps
- Genetics = 0 (OT direct) for TNF, IL23A, JAK1, JAK3, ITGB7, S1PR1: carried by clinical = 1.0 and the anchors.
- IL11: no IBD drug, so clinical = 0.
- TWAS dropped.
- Lymphocyte genes (IL2RA, CD226, CD244, IL21R, PRKCB, PTPRC) are labelled "macrophage" in B (Z4: Sub 2).

## 6. What I'd change for Sub 2 (priority order)
1. Remove the 22 co-medication anchor artefacts (section 4). They take top-100 slots from real targets.
2. Use `ref/direction_flags.csv` high-confidence "wrong direction" flags (CYLD, PTPN2, GPR65, TET2, FCGR2B, TLR9, PTGS1/2) as a demotion, stated in the rationale as a curated check.
3. Relabel lymphocyte genes "immune (non-myeloid)".
4. Re-check the worked-example numbers in `rationale_B_notes.md` (c) if expression is re-run.

## 7. Reachability
Avani: <FILL IN: phone reachable tonight? until when? tomorrow from when?>
