# Decisions log (Sat 28 Nov)

1. **Genetics = 0.7 × CD + 0.3 × IBD, direct associations.** Atlas is Crohn's only (confirmed
   15:59). UC (MONDO_0005101) is pulled and kept as a column, not scored. Indirect IBD already
   includes Crohn's evidence, so combining indirect scores would double-count.
2. **Genetics is a score, not a filter.** A hard filter kills novel candidates and the
   functional-coverage score. Capped at 0.30 because L2G is trained partly on known drug
   targets (good for hit recovery, biased against novelty).
3. ~~**TWAS = floor inside genetics**~~ **— REVERSED 19:35 Sat, TWAS scrapped entirely for Sub 1 and
   Sub 2.** Reason in AGENTS.md decisions log. `twas_hit` stays 0 for all genes; the code handles the
   missing `ref/twas_devall2022.csv` by design. Original decision kept below for the record:
   max(OT score, 0.5 if TWAS hit). Source: Devall,
   Carreras-Torres et al., J Crohn's Colitis 2022;16(2):275. TWAS on its own over-calls
   neighbouring co-regulated genes and uses bulk tissue (Wainberg et al., Nat Genet 2019), so it
   rescues genes rather than leading.
4. **10% expression filter zeros the expression scores; it doesn't drop the gene.** Otherwise
   low-abundance cytokines (TNF, IL23A, IL12B) vanish.
5. **No rank-slot quotas.** Pure weighted score; the checklist catches a bad shape.
6. **Tractability multiplier** 1.0 receptor/enzyme, 0.8 secreted, 0.5 other; no tractability → drop.
7. **Sparse channels:** no evidence = 0, never a mid-rank.
8. **External data allowed** (Helical, 15:54).
9. **Foundation model at 0.20, fine-tuned, not zero-shot**, with the model-vs-DE rank
   correlation reported (Ahlmann-Eltze et al., Nat Methods 2025).
10. **Known targets stay in.** Hidden list draws on clinical evidence.
11. **Open Targets disease IDs are MONDO, not EFO** (found 16:50 — the EFO IDs in the packet
    return null on the live API). Cite these in the rationale:
    Crohn's disease **MONDO_0005011** · IBD **MONDO_0005265** · ulcerative colitis **MONDO_0005101**.
    Pulled with `Bs` (target-ID) batches: OT's plain index pagination reshuffles score ties
    between pages, silently duplicating ~1% of rows and dropping the same number.
12. **Clinical stage mapping** (OT `clinicalStage` → `clin_max_phase`): approval / phase 4 /
    withdrawn = 4; pre-approval and phase 2/3 = 3; phase 2 and phase 1/2 = 2; phase 1 = 1;
    early phase 1 = 0.5; IND / unknown = 0. Agreed with Zaki 17:30.
13. **3 clinical overrides for Open Targets linking gaps, listed in ref/clinical_overrides.csv**
    (TNFSF15 tulisokibart ph3; IL6ST olamkicept ph2; IL7R lusvertikimab ph2; each cited).
    Overrides only raise evidence. IL11 checked: no IBD drug at phase ≥2, not overridden.
14. **The atlas is cross-sectional** (one sample per donor; different donors in each state).
    Describe the trend channel as a trend "across donor groups" (healthy → CD uninflamed → CD
    inflamed), never "over time" or "progression". Agreed with Zaki 18:30.

## Citation corrections for the rationale
- The TWAS paper's first author is **Devall**, not Carreras-Torres. Abstract: 78 novel genes by
  compartment (19 immune, 25 epithelial, 22 mesenchymal). Verify the build plan's
  "39 novel genes" figure before quoting it.
- Kedzierska et al. (Genome Biology 2025) tested zero-shot cell embeddings, not perturbation.
  Cite Ahlmann-Eltze for the perturbation claim.

## Worked-example candidate
IL6ST / OSM–OSMR (fibroblast–macrophage circuit). Source paper (Immunai/AstraZeneca, bioRxiv
2026.02.06.699999): IL6ST knockout in fibroblasts (+OSM) was anti-fibrotic; in macrophages it
*increased* inflammation. Same gene, opposite effect by cell type: the case for cell-type
resolution. Backup: OSMR in fibroblasts.

## Open
- Hidden list: approved vs novel targets? Unanswered; assuming approved targets count.
- CSV format: get a Helical scientist to eyeball it before Sub 1.
- Sub 1 submitted (variant B, confirmed 22:06). Leaderboard score vs DE baseline: still to fill in — it drives the Sub 2 re-weighting (A7).
