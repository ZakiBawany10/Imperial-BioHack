# Rationale — Submission 1 (v1 draft)

**Data use.** We pseudobulked the IBDverse terminal-ileum Crohn's atlas (300,000 cells, 343
donors, one sample per donor) by cell type × donor, keeping pseudobulks with at least 10 cells,
and scored fibroblasts (187 donor pseudobulks) and macrophages (333). Specificity compares each
gene's mean expression in healthy donors across 12 cell-type groups, with monocytes kept as their
own group so monocyte markers do not pass as macrophage genes. Disease scoring compares CD-inflamed
with healthy donors (fold change × Mann–Whitney significance, up-regulated genes only). The
non-inflamed CD group is used as a middle step: we favour genes that rise in order across donor
groups (healthy → CD uninflamed → CD inflamed). The atlas is cross-sectional, so this is a trend
across donor groups, not over time. Genes detected in under 10% of a cell type get no expression
credit there but are not dropped.

**Genetics.** Expression cannot separate cause from consequence; DNA can. We used Open Targets
direct genetic association scores for Crohn's disease (0.7) and IBD (0.3), driven by the L2G
locus-to-gene model; 1,334 protein-coding genes have support. Direct, not indirect, because
indirect IBD already contains the Crohn's evidence. L2G is trained partly on known drug targets,
so genetics is capped at 30% of the score. A planned TWAS floor (Devall et al. 2022) was skipped:
the supplementary tables could not be retrieved in time.

**Model use.** We fine-tuned Geneformer to separate healthy from CD-inflamed cells, splitting by
donor; held-out-donor AUROC was 0.79 in fibroblasts and 0.81 in macrophages, and non-inflamed CD
cells scored between the two groups. The in-silico knockout channel was not ready for this
submission and carries no weight here; it is planned for Submission 2.

**Ranking logic.** Five channels, each rank-normalised to 0–1 with no evidence scored 0: cell-type
specificity 0.20, disease 0.20, trend 0.10, genetics 0.30, clinical precedence 0.20 (drug phase,
weighted by IBD indication). The sum is multiplied by tractability (1.0 receptor/enzyme, 0.8
secreted, 0.5 other; genes with no tractable modality are dropped), so an undruggable gene cannot
rise on evidence alone. Each gene keeps its better cell type. The 63 genes with an
approved or phase 3 IBD drug are guaranteed a place in the top 100.

**Genes we excluded.** 7,248 genes matched technical or non-actionable classes and were removed:
ribosomal (1,785), mitochondrial (37), haemoglobin (6), histone (115), immunoglobulin (418), HLA (44),
lncRNA (2,342) and antisense (2,501). RPS6K kinases match the ribosomal prefix but were kept on
purpose. 521 interferon and inflammatory hallmark genes were down-weighted (× 0.85) rather than
removed, because they mark inflammation more than drive it, and TNF sits in one of those sets.

**Worked example: OSMR in fibroblasts (rank 7).** Oncostatin M from inflammatory myeloid cells
signals through OSMR–IL6ST on stromal cells; high mucosal OSM predicts anti-TNF failure (West et
al., Nat Med 2017). In our data OSM is induced in macrophages, while OSMR is fibroblast-restricted
(38% of fibroblasts, <1% of macrophages), up in inflamed tissue (log2FC 0.95, p = 4 × 10⁻¹¹) and
rising across donor groups (ρ = 0.46). It has strong Crohn's genetic support (0.95) and a phase 2
antibody (vixarelimab): an antibody against a surface receptor that breaks a macrophage →
fibroblast circuit. Its co-receptor IL6ST (rank 37) shows why cell type matters: knocking it out
is anti-fibrotic in fibroblasts but increased inflammation in macrophages (Immunai/AstraZeneca,
bioRxiv 2026).

**Limits.** Disease labels belong to the donor, not the cell. Older 10x chemistry was used for 20%
of inflamed donors but 1% of healthy ones, inflamed donors are younger, and the atlas records no
medication, so some disease signal may reflect batch or treatment. Some top genes labelled
"macrophage" are lymphocyte genes detected at low levels. Genetics supports cause but not cell
type or drug direction: CYLD (#13) and BCL2L11 (#11) are kept on genetic evidence, but
CYLD restrains NF-κB signalling and BCL2L11 (BIM) promotes apoptosis, so inhibiting either
could worsen inflammation; we would check risk-allele direction before taking them forward.
