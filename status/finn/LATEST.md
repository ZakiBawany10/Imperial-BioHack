Updated: 18:25

## Done since last update
- Modal billing sorted (card, $200 credits, $50 limit). GPU hello-world passed on an NVIDIA A10 (a937fb9)
- Image with python 3.11 + helical (cu128) + scanpy + scikit-learn builds on Modal
- src/modal_app.py: volume "biohack", fetch_atlas (S3 -> volume, 1 h timeout), make_subset
  (fibro + macro, all 3 conditions, cap 300 cells/donor/group, 1 h timeout), inspect_helical

## Running now / next step
- Atlas downloading S3 -> Modal volume (in progress); then helical API inspection
- Next: run make_subset, then write src/50_finetune.py from helical's own Geneformer API
  (Healthy vs CD_inflamed, donor split, CD_uninflamed held out, A10G, checkpoint every epoch)
- Still aiming: fine-tune running by 19:00, go/no-go 21:30

## Blockers / questions for Zaki
1. None.

## Anything suspicious
- Nothing in results yet (no model output). Fibroblast test set will be thin; will report
  donor-level AUROC alongside cell-level.
