# Rationale notes — Packet B (priors)

**(a) Genetics.** Human genetic support is scored from Open Targets Platform *direct*
target–disease associations for Crohn's disease (MONDO_0005011) and inflammatory bowel
disease (MONDO_0005265), using the `genetic_association` evidence score, whose GWAS
component is Open Targets' locus-to-gene (L2G) model over fine-mapped credible sets.
Because the atlas is Crohn's-only, genetics = 0.7 × CD + 0.3 × IBD; we use direct rather
than indirect associations because indirect IBD already propagates Crohn's evidence and
would count it twice (UC, MONDO_0005101, is kept as an annotation column only). Genes that
are significant in the Crohn's/IBD cell-compartment TWAS of Devall et al. (J Crohn's Colitis
2022) get a floor of 0.5, so expression-mediated risk genes without a strong L2G call are
not lost. Non-zero scores are rank-normalised onto (0, 1]; no evidence stays 0. In total
1,334 protein-coding genes carry genetic support. Genetics is a weighted score, not a filter,
and is capped at 30% of the total because L2G is trained partly on known drug targets: it
helps recover established targets but is biased against novel ones.
<!-- TWAS: update the sentence above if the supplement could not be parsed ("TWAS skipped"). -->

**(b) Genes excluded.** Before ranking, 7,248 genes were hard-removed as technical or
non-actionable signal (matched on HGNC symbol across all locus types): ribosomal proteins
(RPL* 1,198; RPS* 587), mitochondrially encoded genes (MT-* 37), haemoglobins (HBA* 3, HBB* 2,
HBD 1), histones (115 in total: H1-* 12, H2A* 34, H2B* 31, H3* 22, H4* 16; restricted to HGNC's
histone gene groups so look-alike symbols are not caught), immunoglobulin segments (IGH* 210,
IGK* 109, IGL* 99), HLA genes (44), long intergenic non-coding RNAs (LINC* 2,342) and antisense
transcripts (*-AS1 2,501). Each gene is counted once, under the first class it matches. The filter was checked by
hand rather than applied blindly: the RPS6KA/RPS6KB kinases (RSK and S6K) match the `RPS*`
prefix but are signalling kinases with small-molecule chemistry, not ribosomal proteins, so
they were deliberately kept. A further 521 genes from four MSigDB hallmark sets (IFN-α and
IFN-γ response, inflammatory response, TNF-α signalling via NF-κB) are down-weighted × 0.85
rather than removed, because generic inflammation markers would otherwise crowd out
disease-specific mechanisms.
