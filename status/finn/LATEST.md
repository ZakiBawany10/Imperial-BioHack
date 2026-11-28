Updated: 19:04

## Done since last update
- Fine-tune epoch 1 done. Held-out donors (never seen in training):
    fibroblast: AUROC cell 0.79, donor 0.83 (14 CD / 48 healthy donors)
    macrophage: AUROC cell 0.81, donor 0.87 (14 CD / 51 healthy donors)
  -> GO (>= 0.70). Decision made early; no need to wait for 21:30.
- Bonus check passes: CD_uninflamed scores between Healthy and CD_inflamed in both cell types
  (mean P(CD) fibro 0.26 / 0.34 / 0.51; macro 0.43 / 0.53 / 0.71)
- src/60_insilico_ko.py written + smoke-tested on the epoch-1 checkpoint: works, ~0.15 s/gene,
  our embedding path matches helical's own classifier output exactly (corr 1.000)

- Epoch 2 better: fibro AUROC cell 0.81 / donor 0.87; macro 0.83 / 0.89.
  CD_uninflamed still in between (fibro 0.26/0.40/0.61, macro 0.40/0.55/0.75)

## Running now / next step
- Fine-tune epochs 3-4 running (A10G), done ~19:28
- Then: knockout on final checkpoint, top 500 then all 2,500 candidates, both cell types
  (200 held-out CD_inflamed cells each; null = 200 random expressed non-candidates)
- scores_perturbation.csv likely well before 23:30 at this speed

## Blockers / questions for Zaki
1. None. 19:00 check-in: atlas on Modal YES, fine-tune running YES, go/no-go = GO.

## Anything suspicious
- Single-gene deletion effects are tiny (cosine shift ~+/-0.001); the null z-score is what makes
  them comparable. Expect only a modest number of genes with null_z > 2.
- Many candidates are expressed in < 20 of the 200 target cells -> scored 0 (not tested).
