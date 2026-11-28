# Rationale skeleton (≈ half a page) — owner A

Graded on: data use, model use, ranking logic, avoiding certain genes, one example target.
One short paragraph each, in that order. Plain declarative sentences. Fill every [ ] with a real
number from our files. If something didn't work, say so in one sentence and say what we did instead.

**Data use.** We pseudobulked the Crohn's atlas by cell type × sample ([n] samples, [n] donors)
and scored fibroblasts and macrophages, with monocytes in the comparison group. We used the
intermediate group (non-inflamed tissue from Crohn's patients) as a middle step, not a binary:
we favour genes that rise in order across donor groups (healthy → CD uninflamed → CD inflamed)
over genes that differ only at the extreme. The atlas is cross-sectional (one sample per donor),
so this is a trend across donor groups, not over time.

**Genetics.** Expression cannot separate cause from consequence; DNA can. We added Open Targets
genetic association scores for Crohn's (0.7) and IBD (0.3), direct associations, driven by the
L2G locus-to-gene model, with a published IBD TWAS (Devall et al. 2022) as a floor. L2G is
trained partly on known drug targets, so we capped genetics at [0.30] of the score.

**Model use.** [Geneformer variant] fine-tuned on held-out donors to separate healthy from
diseased cells (held-out AUROC [x]). In-silico knockout ranked [n] candidates by how far
deleting each gene moves diseased cells towards the healthy centroid. DE finds what differs;
perturbation finds what holds the state up. These models often fail to beat linear baselines
(Ahlmann-Eltze et al. 2025), so the model is one vote at 0.20; its ranking correlated with DE at
rho = [x]. [If dropped: say why in one sentence.]

**Ranking logic.** Five channels, rank-normalised, weighted sum, multiplied by tractability
(1.0 receptor/enzyme, 0.8 secreted, 0.5 other). Multiplicative, so an undruggable gene cannot
float to the top on evidence alone.

**Genes we excluded.** We removed [n] genes across seven classes (ribosomal [n], mitochondrial
[n], haemoglobin [n], histone [n], immunoglobulin [n], HLA [n], lncRNA [n]); they dominate naive
DE and none is a drug target. We down-weighted interferon/inflammatory hallmark genes (× 0.85)
because they mark inflammation rather than drive it; soft, not removed, because TNF sits in one
of those sets.

**Worked example: [gene].** [Cell type it marks] · [trend across donor groups] · [genetic
evidence] · [knockout result] · [modality, e.g. antibody against a surface receptor]. Strongest
choice: a receptor on the fibroblast–macrophage axis (e.g. OSMR/IL6ST), so we can talk about
breaking a self-reinforcing circuit.

**Limits.** Labels belong to the donor, not the cell. Genetics supports cause but not cell type
or drug direction. In-silico knockout measures centrality in a model trained on observational
data, not causation.
