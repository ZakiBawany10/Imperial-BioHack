# Sanity checks (src/sanity_checks.py)

Reports only; no scores were changed.


## 1. Arithmetic

- **PASS** `plasma_cell|OTARscRNA14111783`: 18 cells, 169,115 UMIs recomputed from raw cells; log-CPM identical to the file
- **PASS** `other_myeloid|OTARscRNA14309619`: 29 cells, 115,013 UMIs recomputed from raw cells; log-CPM identical to the file
- **PASS** `stem_cell|OTARscRNA13763870`: 23 cells, 26,683 UMIs recomputed from raw cells; log-CPM identical to the file
- **PASS** CPM sums to 1e6 in all 2,979 pseudobulks (max relative deviation 2.3e-07, float32 storage)

## 2. Marker specificity

`score_specificity` is rank-normalised (0–1) among genes passing the 10% filter.

- **PASS** 10/10 markers ≥ 0.9 in their own type and ≤ 0.5 in the other

| gene   | expected in   |   spec in fibroblast |   spec in macrophage | verdict   |
|:-------|:--------------|---------------------:|---------------------:|:----------|
| COL1A1 | fibroblast    |                0.981 |                0     | PASS      |
| COL3A1 | fibroblast    |                0.982 |                0     | PASS      |
| DCN    | fibroblast    |                0.999 |                0     | PASS      |
| LUM    | fibroblast    |                0.999 |                0     | PASS      |
| PDGFRA | fibroblast    |                1     |                0     | PASS      |
| CD68   | macrophage    |                0     |                0.99  | PASS      |
| C1QA   | macrophage    |                0     |                0.997 | PASS      |
| C1QB   | macrophage    |                0     |                0.998 | PASS      |
| CD163  | macrophage    |                0     |                0.999 | PASS      |
| MRC1   | macrophage    |                0     |                0.996 | PASS      |


## 3. Direction (log2fc, CD inflamed vs healthy)

- **PASS** 12/12 as expected (≈0 means |log2fc| < 0.5)

| gene    | cell type   | expected   |   log2fc | verdict   |
|:--------|:------------|:-----------|---------:|:----------|
| ACTB    | fibroblast  | ≈0         |    0.106 | PASS      |
| ACTB    | macrophage  | ≈0         |    0.491 | PASS      |
| GAPDH   | fibroblast  | ≈0         |    0.083 | PASS      |
| GAPDH   | macrophage  | ≈0         |    0.364 | PASS      |
| B2M     | fibroblast  | ≈0         |    0.486 | PASS      |
| B2M     | macrophage  | ≈0         |    0.187 | PASS      |
| IL1B    | macrophage  | >0         |    1.922 | PASS      |
| CXCL9   | macrophage  | >0         |    2.923 | PASS      |
| CXCL10  | macrophage  | >0         |    2.852 | PASS      |
| CHI3L1  | fibroblast  | >0         |    2.708 | PASS      |
| MMP3    | fibroblast  | >0         |    2.549 | PASS      |
| IL13RA2 | fibroblast  | >0         |    0.869 | PASS      |


## 4. Disease and trend agree

- **PASS** fibroblast: 100.0% of 895 genes with score_disease > 0.8 have rho_trend > 0
- **PASS** macrophage: 100.0% of 1,041 genes with score_disease > 0.8 have rho_trend > 0

## 5. Batch / covariate confound (donor level; one sample per donor)

343 donors. Flag if Cramér's V ≥ 0.25 against condition, or if one level holds ≥ 10 donors of whom ≥ 75% share one condition.

**No medication / treatment columns exist in this atlas** (no anti-TNF, steroid or immunomodulator fields), so drug exposure of the CD donors cannot be checked.

- **FLAG** CHEMISTRY: older 10x V3 beads / chip-b used for 1% of Healthy, 6% of CD_uninflamed, 20% of CD_inflamed donors. Inflamed-vs-healthy DE partly overlaps a chemistry difference.
- **FLAG** AGE: under 50 in 37% of Healthy, 57% of CD_uninflamed, 77% of CD_inflamed donors.
- Processing lots (bead / chip / gem / enzyme) track recruitment batches and are strongly associated with condition (V 0.29–0.46). Not corrected for.

| column         |   levels |   Cramér's V | skewed levels (non-healthy majority)   | verdict   |
|:---------------|---------:|-------------:|:---------------------------------------|:----------|
| cohort         |        2 |         0.08 | —                                      | PASS      |
| atlas          |        2 |         0.23 | —                                      | PASS      |
| bead_version   |        4 |         0.24 | —                                      | PASS      |
| chip_version   |        3 |         0.24 | —                                      | PASS      |
| sex            |        2 |         0.1  | —                                      | PASS      |
| age_binned_10  |        6 |         0.23 | —                                      | PASS      |
| f2_f1_ratio    |        9 |         0.36 | 04:01:00: 17 donors, 82% CD_inflamed   | FLAG      |
| bead_lot       |       41 |         0.45 | —                                      | FLAG      |
| chip_lot       |       41 |         0.46 | lot_153744: 11 donors, 82% CD_inflamed | FLAG      |
| gem_lot        |       33 |         0.42 | —                                      | FLAG      |
| enzyme_lot_BLP |       12 |         0.29 | —                                      | FLAG      |


`cohort` × condition (donors)


| cohort      |   Healthy |   CD_uninflamed |   CD_inflamed |
|:------------|----------:|----------------:|--------------:|
| Discovery   |       114 |              28 |            29 |
| Replication |       118 |              19 |            35 |


`bead_version` × condition (donors)


| bead_version   |   Healthy |   CD_uninflamed |   CD_inflamed |
|:---------------|----------:|----------------:|--------------:|
| NA             |         4 |               0 |             0 |
| V3             |         2 |               3 |            13 |
| V3.1           |       225 |              44 |            51 |
| V3.2           |         1 |               0 |             0 |


`chip_version` × condition (donors)


| chip_version   |   Healthy |   CD_uninflamed |   CD_inflamed |
|:---------------|----------:|----------------:|--------------:|
| NA             |         6 |               0 |             0 |
| chip-b         |         2 |               3 |            13 |
| chip-g         |       224 |              44 |            51 |


`age_binned_10` × condition (donors)


|   age_binned_10 |   Healthy |   CD_uninflamed |   CD_inflamed |
|----------------:|----------:|----------------:|--------------:|
|              20 |        11 |               3 |             4 |
|              30 |        28 |               9 |            16 |
|              40 |        47 |              15 |            29 |
|              50 |        53 |               9 |             8 |
|              60 |        66 |               7 |             7 |
|              70 |        27 |               4 |             0 |


`f2_f1_ratio` × condition (donors)


| f2_f1_ratio   |   Healthy |   CD_uninflamed |   CD_inflamed |
|:--------------|----------:|----------------:|--------------:|
| 01:00:00      |        21 |               1 |            12 |
| 01:01:00      |        11 |               0 |             1 |
| 04:01:00      |         0 |               3 |            14 |
| 06:01:00      |         0 |               1 |             1 |
| 09:01:00      |         1 |               0 |             0 |
| 10:01:00      |         0 |               0 |             1 |
| 26:01:00      |         0 |               0 |             1 |
| 28:01:00      |         0 |               1 |             0 |
| NA            |       199 |              41 |            34 |


## 6. Independent recompute of log2fc and Mann–Whitney p

Per-donor pseudobulks rebuilt from raw cells one sample at a time (no shared code with the pipeline's matrix aggregation), then compared with scores_expression.csv.

- **PASS** 4/4 gene × cell-type pairs match the file

| gene   | cell type   | n inflamed / healthy   |   log2fc recomputed |   log2fc file |   p recomputed |    p file | verdict   |
|:-------|:------------|:-----------------------|--------------------:|--------------:|---------------:|----------:|:----------|
| TNF    | fibroblast  | 48 / 104               |             0.62054 |       0.62054 |      0.00189   | 0.00189   | PASS      |
| TNF    | macrophage  | 64 / 222               |             0.62207 |       0.62207 |      0.002597  | 0.002597  | PASS      |
| OSMR   | fibroblast  | 48 / 104               |             0.94522 |       0.94522 |      4.066e-11 | 4.066e-11 | PASS      |
| OSMR   | macrophage  | 64 / 222               |             0.26551 |       0.26551 |      1.974e-07 | 1.974e-07 | PASS      |

