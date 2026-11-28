# Finn (Packet C: models): status

Updated: 19:33

## Done since last update
- F1 done: fine-tune finished (epoch 4 final; held-out AUROC fibro 0.82 cell / 0.87 donor, macro 0.81 / 0.92).
  Knockout run on final checkpoint: top 500, then all 2,500 candidates, both cell types.
- F2 done: `scores/scores_perturbation.csv` (5,000 rows, check_contract OK) + `out/model_report.md`.
  Pushed 19:33, before the 19:35 freeze. Not read by Sub 1's merge.
- F3: this update.
- D1-D6 done on branch `drugability` (f9e38b3): B baseline, floor 0.7, collagen halving removed, direction flags
  described as a curated list. Not on main.

## Results
- null_z > 2: 23 genes (fibroblast), 45 (macrophage). 747 / 817 genes have score > 0; the rest not tested (<20 cells).
- Spearman rho vs score_disease: 0.16 fibro, 0.17 macro (all genes); about 0 among scored genes only.

## Next
- Drugability: D7 agreed. Zaki decides adoption for Sub 2. Wait for ref/direction_flags.csv (A5) to replace my 4 flags.
- Optional: Tahoe-x1 centrality; stronger null (more random genes). Hard abort stays 02:00 (not needed).

## Blockers / questions for Zaki
1. Perturbation weight in Sub 2: 0.20 as planned or 0.10? (see Suspicious)
2. Collagens (D4): halving removed. Without anchors they would enter at ranks 62-84; keep them out or in?

## Anything suspicious
- Top perturbation genes are interferon / immediate-early genes (STAT1, GBP1, IFITM3, FOS, B2M, HLA-B). 8 of the
  fibro top 20 and 5 of the macro top 20 are in the soft-downweight set. The model mostly uses the inflammation
  signature. Shifts rest on a median of ~50 cells.
- I launched a duplicate knockout run by mistake (another session had already started one). Same settings and seed;
  not compared, no known harm.
