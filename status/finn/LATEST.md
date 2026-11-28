Updated: 19:25

## Done since last update
- Fine-tune FINISHED (4 epochs, gf-6L-10M-i2048, A10G, ~55 min). Final checkpoint = epoch 4
  (pre-declared; not picked by test score). Held-out donors, never seen in training:
    epoch | fibro AUROC cell / donor | macro AUROC cell / donor
      1   |   0.79 / 0.83            |   0.81 / 0.87
      2   |   0.81 / 0.87            |   0.83 / 0.89
      3   |   0.82 / 0.87            |   0.82 / 0.91
      4   |   0.82 / 0.87            |   0.81 / 0.92
  Plateaued after epoch 2. Test set: 14 CD + ~50 healthy donors per cell type.
- CD_uninflamed check PASSES (final): mean P(CD) Healthy / uninflamed / inflamed
    fibro 0.24 / 0.42 / 0.67;  macro 0.39 / 0.57 / 0.79
- D1 done: drugability re-weighting pushed to branch `drugability` (not main): src/drugability.py,
  docs/drugability_weighting.md, out/drugability/. Sub 2 only (D2). D3-D7 still open.

## Running now / next step
- Knockout launched 19:25 on final checkpoint: top 500 candidates + 200 null genes,
  both cell types in parallel (2x A10G). Then extend to all 2,500 (resumes), then
  scores_perturbation.csv + contract check + push.

## Blockers / questions for Zaki
1. None.

## Anything suspicious
- Single-gene deletion effects are tiny (cosine shift ~+/-0.001); null z-score makes them
  comparable. Expect only a modest number of genes with null_z > 2.
- Many candidates are expressed in < 20 of the 200 target cells -> scored 0 (not tested).
