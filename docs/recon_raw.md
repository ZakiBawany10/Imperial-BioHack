# Recon (raw output of src/00_recon.py)

## 1. shape
```
(300000, 33538)
```

## 2. obs columns
```
individual_id: category, 343 unique
sanger_sample_id: category, 343 unique
disease_status: category, 2 unique
ti_ses_inflamed: category, 2 unique
condition: category, 3 unique
sex: category, 2 unique
age_binned_10: int64, 6 unique
cohort: category, 2 unique
category: category, 8 unique
label: category, 57 unique
atlas: category, 2 unique
biopsy_type: category, 1 unique
bead_version: category, 4 unique
bead_lot: category, 41 unique
chip_version: category, 3 unique
chip_lot: category, 41 unique
enzyme_lot_BLP: category, 12 unique
gem_lot: category, 33 unique
f2_f1_ratio: category, 9 unique
```

## value_counts: disease_status
```
disease_status
CD         195306
Healthy    104694
```

## value_counts: ti_ses_inflamed
```
ti_ses_inflamed
uninflamed    192157
inflamed      107843
```

## value_counts: condition
```
condition
CD_inflamed      107843
Healthy          104694
CD_uninflamed     87463
```

## value_counts: sex
```
sex
female    172801
male      127199
```

## value_counts: age_binned_10
```
age_binned_10
40    101391
30     56780
50     53886
60     53010
20     17833
70     17100
```

## value_counts: cohort
```
cohort
Replication    150322
Discovery      149678
```

## value_counts: category
```
category
Myeloid          72856
T cell           68233
Enterocyte       59548
Secretory        37907
B cell           25151
Plasma B cell    12977
Stem cell        12042
Mesenchymal      11286
```

## value_counts: label
```
label
Macrophages CD163-lo                     20343
Monocytes S100A8/9+                      12496
Macrophages ITGA4+                       12298
Macrophages CD163-hi                     11336
Fibroblasts                               7738
T cells CD4+ Treg                         5743
B cells                                   5742
B cells memory FCRL2+                     5742
B cells naive                             5742
Enterocytes bottom villus IFI27-lo        5742
Enterocytes mid villus ALDOB+             5742
Enterocytes precursor crypt KRT20+        5742
Enterocytes precursor crypt KRT20++       5742
Enterocytes progenitor crypt OLFM4-hi     5742
Enterocytes progenitor crypt OLFM4-lo     5742
Goblet cells BCAS1+                       5742
Goblet cells bottom villus                5742
Goblet cells mid villus                   5742
Goblet cells top villus                   5742
Plasma B cell XBP1/CD38+                  5742
Plasma B cell XBP1/CD38++                 5742
Stem cells MKI67+                         5742
Stem cells OLFM4+ LGR5+                   5742
T cells CD4+ PASK+                        5742
T cells CD4+ memory                       5742
T cells CD4+ memory CXCR6+                5742
T cells CD4+ naive                        5742
T cells CD4- CD8-                         5742
T cells CD4- CD8-lo                       5742
T cells CD8+ TRGC2+                       5742
T cells CD8+ tissue-resident              5742
T cells gd                                5742
cDC1                                      5742
Mast cells                                5646
B cells germinal centre/plasmablasts      5492
Enterocytes progenitor crypt GPX2+        5177
Tuft cells                                5003
Enterocytes top villus                    4826
T cells CD8+ GZMK+                        4475
Enteroendocrine cells                     4410
Enterocytes bottom villus IFI27-hi        4155
Enterocytes mid villus IFI27-lo           4115
T cells CD4+ LEF1+                        3838
Enterocytes mid villus IFI27-hi           3805
Goblet cells crypt MKI67+                 3775
Enterocytes BEST4+                        3018
ILCs                                      2499
B cells activated                         2433
Monocytes SOD2+                           2421
Macrophages CCL3/4+ CXCL9/10+             2373
Endothelial cells                         1864
Enterochromaffin cells                    1751
Pericyte cells                            1684
Plasma B cell XBP1/CD38++++               1325
Stem cells OLFM4+                          558
pDCs/cDC2                                  201
Plasma B cell XBP1/CD38+++                 168
```

## value_counts: atlas
```
atlas
not_atlas70    222209
atlas70         77791
```

## value_counts: biopsy_type
```
biopsy_type
terminal ileum    300000
```

## value_counts: bead_version
```
bead_version
V3.1    264174
V3       32788
NA        2773
V3.2       265
```

## value_counts: bead_lot
```
bead_lot
lot_201193     30026
lot_200994     26979
lot_154178     21243
lot_160848     18118
lot_167869     17040
lot_154471     14973
lot_168841     13979
lot_201160     13650
lot_154306     11545
NA             11032
lot_163112      9687
lot_200996      8617
lot_200179      8040
lot_168843      7958
lot_201183      7263
lot_201316      7211
lot_155152      7131
lot_163568      6444
lot_200367      6387
lot_160916      5345
lot_164275      5111
lot_164527      4980
lot_160485      4941
lot_156022      4930
lot_201415      4823
lot_200935      3678
lot_164638      2762
lot_200419      2274
lot_164719      2021
lot_154378      1706
lot_161416      1618
lot_160068      1312
lot_200936      1147
lot_1000122     1085
lot_201274      1031
lot_201275       906
lot_260994       872
lot_164633       769
lot_161999       637
164719           431
lot_201753       298
```

## value_counts: chip_version
```
chip_version
chip-g    263281
chip-b     32788
NA          3931
```

## value_counts: chip_lot
```
chip_lot
lot_201606     35683
lot_160673     29409
lot_200747     25550
lot_153744     24504
lot_201753     15094
lot_201758     14357
lot_154412     13162
lot_201861     13018
lot_160047     12562
lot_155159     11151
lot_200594     10354
lot_201605      9372
lot_153745      8284
lot_201994      7694
NA              7435
lot_200893      7102
lot_1000120     5098
lot_201157      5023
lot_162324      4952
lot_164197      4467
lot_160505      4117
lot_200742      3280
lot_201065      3120
lot_163095      3008
lot_202059      2873
lot_154337      2721
lot_201859      2596
lot_162965      2113
lot_154465      1706
lot_201052      1494
lot_202060      1446
lot_200943      1410
lot_155665       940
lot_200945       932
lot_201604       912
lot_201078       854
lot_162464       739
lot_201177       422
??               399
lot_162063       349
lot_168841       298
```

## value_counts: enzyme_lot_BLP
```
enzyme_lot_BLP
SLCP0325    87302
SLBZ4589    55596
SLCM2136    38512
SLCJ8076    37370
SLCL1744    26808
SLCD4967    16804
SLCB6672    13110
SCLM0032    12872
SLCM2186     7971
NA           1884
SLCP0326      964
5,019         807
```

## value_counts: gem_lot
```
gem_lot
lot_200698       36958
lot_201078       36598
lot_200838       30087
lot_160900       25827
lot_153884       21243
lot_200763       15871
lot_154287       14973
lot_154140       11545
lot_200707       10699
lot_200553       10641
lot_202001        8322
lot_155089        7131
lot_200372        6648
lot_200233        6313
lot_155652        6242
lot_161042        5345
UNKNOWN_GEM_1     4941
lot_202363        4823
NA                4333
lot_160851        4129
lot_200556        3698
lot_155287        3630
lot_202258        3572
lot_202563        3155
lot_200547        2694
lot_200378        2168
lot_202709        2096
lot_154290        1706
lot_161537        1323
lot_160935        1258
lot_201079        1075
lot_200909         534
lot_200104         422
```

## value_counts: f2_f1_ratio
```
f2_f1_ratio
NA          219011
04:01:00     35350
01:00:00     28470
01:01:00      6263
06:01:00      3807
28:01:00      3705
10:01:00      1730
26:01:00      1302
09:01:00       362
```

## 6. var.head()
```
                   MIR1302-2HG          FAM138A            OR4F5       AL627309.1       AL627309.3       AL627309.2       AL627309.4       AL732372.1           OR4F29       AC114498.1
gene_ids       ENSG00000243485  ENSG00000237613  ENSG00000186092  ENSG00000238009  ENSG00000239945  ENSG00000239906  ENSG00000241599  ENSG00000236601  ENSG00000284733  ENSG00000235146
feature_types  Gene Expression  Gene Expression  Gene Expression  Gene Expression  Gene Expression  Gene Expression  Gene Expression  Gene Expression  Gene Expression  Gene Expression
```

## var_names / var columns
```
['MIR1302-2HG', 'FAM138A', 'OR4F5', 'AL627309.1', 'AL627309.3', 'AL627309.2', 'AL627309.4', 'AL732372.1', 'OR4F29', 'AC114498.1']
['gene_ids', 'feature_types']
```

## 7. file keys
```
{'X': ['data', 'indices', 'indptr'], 'layers': [], 'obs': ['age_binned_10', 'atlas', 'bead_lot', 'bead_version', 'biopsy_type', 'category', 'cell_id', 'chip_lot', 'chip_version', 'cohort', 'condition', 'disease_status', 'enzyme_lot_BLP', 'f2_f1_ratio', 'gem_lot', 'individual_id', 'label', 'sanger_sample_id', 'sex', 'ti_ses_inflamed'], 'obsm': [], 'obsp': [], 'uns': ['source'], 'var': ['_index', 'feature_types', 'gene_ids'], 'varm': [], 'varp': []}
```

## 7. X
```
type=csr_matrix dtype=float32 min=1 max=6.166e+04 integers=True (first 2000 cells)
[[0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]]
```

## 7. layer None
```
type=csr_matrix dtype=float32 min=1 max=6.166e+04 integers=True (first 2000 cells)
[[0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]
 [0. 0. 0. 0. 0. 0. 0. 0. 0. 0.]]
```

## 7. raw
```
adata.raw is None
```
