# Packet B — Priors (Avani, leaving ~20:00)

You own: `src/40_priors.py` (split into helpers if you like), `ref/ot_targets.csv`,
`ref/twas_devall2022.csv`, `ref/soft_downweight.txt`, `scores/scores_priors.csv`,
`scores/blacklist.txt`, `scores/blacklist_counts.csv`, `docs/handover_B.md`.

Your work does **not** need the atlas, so start now. Everything you pull is cached to `data/`
(gitignored); small derived lists go in `ref/` (committed).

API: Open Targets Platform GraphQL `https://api.platform.opentargets.org/api/v4/graphql` (no key).
**Before any bulk pull, run one small query and check the field names against the live schema**
(the playground at https://api.platform.opentargets.org/api/v4/graphql/browser helps). Field
names below describe what to get; the exact schema may differ.

## B1. Gene reference — by 17:00 (A is waiting on it)
Download the HGNC complete set (genenames.org → Downloads → "Complete HGNC dataset", TSV).
Write `ref/ot_targets.csv`: `ensembl_id, symbol, synonyms` (synonyms = alias + previous symbols,
`|`-separated). Protein-coding genes are enough. Commit and tell Zaki.

## B2. Genetics — by 17:45
For each disease, pull **direct** associations (`enableIndirect: false`), paginating until done:
- `EFO_0000384` Crohn's disease → `gen_CD`, `l2g_CD`
- `EFO_0003767` inflammatory bowel disease → `gen_IBD`, `l2g_IBD`
- `EFO_0000729` ulcerative colitis → `gen_UC`, `l2g_UC` (kept as a column, NOT scored)

Per gene: `gen_*` = datatype score `genetic_association`; `l2g_*` = datasource score
`gwas_credible_sets` (annotation only). Missing = 0. Cache raw JSON to
`data/opentargets_assoc_<efo>.json`.

Why direct: indirect IBD already contains Crohn's evidence, so 0.7×CD + 0.3×IBD would count it twice.

```
genetic_raw   = 0.7 * gen_CD + 0.3 * gen_IBD
genetic_raw   = max(genetic_raw, 0.5)  if twas_hit == 1
score_genetic = rank-normalise non-zero genetic_raw onto (0, 1]; zeros stay 0
```

## B3. TWAS list — timebox 45 min, by 18:00
Devall, Carreras-Torres et al., *J Crohn's Colitis* 2022;16(2):275–285 (PMC8864630).
Get the supplementary tables; extract genes significant for CD or IBD in any tissue/cell
category → `ref/twas_devall2022.csv` (`symbol, ensembl_id, trait, tissue`). Map via B1.
`twas_hit = 1` for those genes. If the supplement is unreachable after 45 min: set all
`twas_hit = 0`, note it in `docs/handover_B.md`, move on.

## B4. Clinical precedence — by 18:00
Query targets in batches of ~500 Ensembl IDs (protein-coding universe from B1). For each target,
get its known drugs / clinical candidates with indication and phase. Cache to `data/`.

```
clin_max_phase = max phase across all drugs/indications (4 = approved; 0 if none)
clin_ibd       = 1 if any indication is CD / UC / IBD
per drug-indication pair:
    w   = 1.0 if indication is CD/UC/IBD
          0.7 if indication is immune-mediated (therapeutic area EFO_0000540 immune system disease)
          0.4 otherwise
    val = (phase / 4) * w
score_clinical = max val over pairs   (already 0–1 and meaningful — do NOT rank-normalise)
```

## B5. Tractability multiplier — by 18:00
Same batched target query: tractability (modalities SM / AB / PR / OC, each label true/false),
target class, subcellular location.
```
none            -> no tractability label true in any modality       -> multiplier 0 (dropped)
receptor_enzyme -> target class is enzyme / kinase / protease / membrane receptor / GPCR /
                   ion channel / transporter / nuclear receptor,
                   OR located at plasma membrane AND antibody-tractable -> 1.0
secreted        -> located secreted / extracellular (and not the above)  -> 0.8
other           -> anything else with some tractability                  -> 0.5
```
Sanity check before pushing: TNF, IL23A, IL12B, IL11 must NOT be `none`; ITGA4, OSMR, IL6ST,
JAK1 should be `receptor_enzyme`. If any known target lands on `none`, fix the rule, not the gene.

## B6. Blacklist + soft down-weight — by 18:00
Hard blacklist (match on symbol, write Ensembl IDs to `scores/blacklist.txt`):
`RPL*`, `RPS*`, `MT-*`, `HBA*`, `HBB*`, `HBD`, `H1-*`, `H2A*`, `H2B*`, `H3*`, `H4*`, `IGH*`,
`IGK*`, `IGL*`, `HLA-*`, `LINC*`, `*-AS1`.
Careful: `H3*` and `H4*` must not catch real genes. Restrict histones to HGNC's histone gene
group, or check what matches before writing the list.
`scores/blacklist_counts.csv`: `class,pattern,n_removed`.

Soft down-weight (× 0.85, applied by A): MSigDB hallmark sets via
`gseapy.get_library("MSigDB_Hallmark_2020")` — "Interferon Alpha Response", "Interferon Gamma
Response", "Inflammatory Response", "TNF-alpha Signaling via NF-kB" → Ensembl IDs →
`ref/soft_downweight.txt`.

## B7. Write + validate — 18:00 hard
Assemble `scores/scores_priors.csv` (contract in CLAUDE.md), then:
```
python3 src/check_contract.py scores/scores_priors.csv
python3 src/check_contract.py scores/blacklist_counts.csv
```
Push and tell Zaki. A v1 at 18:00 with TWAS missing beats a perfect file at 19:00.

## B8. 18:00–20:00 — support Zaki
- Run the A6 pre-submission checklist with him at 19:40.
- Draft two rationale paragraphs into `out/rationale_B_notes.md`: (1) genetics: L2G, direct
  associations, CD weighting, TWAS floor, the bias caveat (L2G is trained partly on known drug
  targets); (2) genes excluded: classes + counts from `blacklist_counts.csv`, plus one biological
  exclusion with a reason.

## B9. Before you leave (~20:00)
`docs/handover_B.md`: what's done, cache file paths, anything half-finished, known issues
(e.g. "TWAS supplement unreachable", "3 known targets mapped to `other`").
