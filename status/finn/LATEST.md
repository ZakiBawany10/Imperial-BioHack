Updated: 18:32

## Done since last update
- Atlas on Modal volume "biohack" (pulled straight from S3)
- Subset: fibro + macro, cap 300 cells/donor/group -> 46,414 cells (src/modal_app.py::make_subset)
- Tokenised for Geneformer gf-6L-10M-i2048 (smallest): 46,414 cells, 20,044 genes in vocab
  (helical's duplicate-ID collapse crashes on this atlas; turned off — IDs are already unique)
- src/50_finetune.py written: donor split, class-weighted loss, checkpoint + metrics every epoch,
  resumable

## Running now / next step
- FINE-TUNE RUNNING on Modal A10G since 18:28 (4 epochs, ~14 min each -> done ~19:30)
  Train Healthy vs CD_inflamed. Held out by donor: fibro 14 CD / 48 healthy donors,
  macro 14 CD / 51 healthy. CD_uninflamed (47 donors) never trained on; scored after.
- Each epoch logs held-out AUROC (cell + donor level, per cell type) -> go/no-go well before 21:30
- Next: src/60_insilico_ko.py (knockout = delete gene token, re-embed, shift towards healthy)

## Blockers / questions for Zaki
1. None. 19:00 check-in: atlas on Modal YES, fine-tune running YES.

## Anything suspicious
- Median cell uses 2,022 of 2,048 input tokens, so low-ranked genes get truncated in busy cells.
  Matters for knockout: a gene outside a cell's top 2,048 can't be knocked out in that cell.
- Fibroblast test set is small (579 CD cells from 14 donors); donor-level AUROC will be noisy.
