# Recon — IBDverse terminal ileum atlas (300k cells)

Raw output: `docs/recon_raw.md` (from `python3 src/00_recon.py`).

## Shape
300,000 cells × 33,538 genes. 343 donors, 343 samples. Source: E-MTAB-16999.

## Columns to use (`adata.obs`)
| Meaning | Column | Values |
|---|---|---|
| Donor | `individual_id` | 343 |
| Sample | `sanger_sample_id` | 343 — **one sample per donor**, so sample = donor |
| Disease state | `condition` | `Healthy`, `CD_uninflamed`, `CD_inflamed` |
| Disease yes/no | `disease_status` | `Healthy`, `CD` |
| Fine cell type | `label` | 57 labels |
| Broad cell type | `category` | 8: Myeloid, T cell, Enterocyte, Secretory, B cell, Plasma B cell, Stem cell, Mesenchymal |

**Ordinal state:** `Healthy` 0, `CD_uninflamed` 1, `CD_inflamed` 2. "Intermediate" is
**non-inflamed tissue from Crohn's patients**, not mild disease. Different donors from the inflamed
group (no paired samples).

## Focus cell types (exact `label` spellings)
- **fibroblast:** `Fibroblasts` (no subtypes; `Pericyte cells` and `Endothelial cells` are separate)
- **macrophage:** `Macrophages CD163-hi`, `Macrophages CD163-lo`, `Macrophages ITGA4+`,
  `Macrophages CCL3/4+ CXCL9/10+`
- **monocyte:** `Monocytes S100A8/9+`, `Monocytes SOD2+`

T cells, B cells and epithelium are all present.

## Donors and cells
| Cell type | State | Donors with ≥1 cell | Donors with ≥10 cells | Median cells | Cells |
|---|---|---|---|---|---|
| fibroblast | Healthy | 221 | 104 | 9 | 3,698 |
| fibroblast | CD_uninflamed | 47 | 35 | 18 | 2,060 |
| fibroblast | CD_inflamed | 64 | 48 | 20 | 1,980 |
| macrophage | Healthy | 232 | 222 | 52 | 17,713 |
| macrophage | CD_uninflamed | 47 | 47 | 147 | 9,747 |
| macrophage | CD_inflamed | 64 | 64 | 212 | 18,890 |
| monocyte | Healthy | 122 | 10 | 2 | 723 |
| monocyte | CD_uninflamed | 34 | 13 | 5 | 1,707 |
| monocyte | CD_inflamed | 56 | 43 | 36 | 12,487 |

All donors: Healthy 232, CD_uninflamed 47, CD_inflamed 64.

## Genes
`adata.var_names` = symbols (unique). `adata.var["gene_ids"]` = Ensembl IDs (unique, all
well-formed, no version suffix). **No symbol mapping needed.**

## Counts
`adata.X` is raw integer UMI counts. No layers, no `.raw`.

## Caveats
- Many labels are capped at 5,742 cells, so cell-type **proportions are not meaningful**.
- Only 104 of 232 healthy donors have ≥10 fibroblasts.
- Many monocyte cells come from inflamed donors (12,487 of 14,917).
- `cohort` (Discovery / Replication) is present in all three states.

## For Finn
Use `individual_id` for the donor split, `condition` for labels, `var["gene_ids"]` for tokenising.
Raw counts are in `X`.
