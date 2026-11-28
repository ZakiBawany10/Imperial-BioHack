Updated: 18:05

## Done since last update
- Local setup on Finn's laptop: git, Python 3.11, .venv with requirements + modal 1.6.4
- Read CLAUDE.md, packet C, recon.md, ref/celltype_groups.csv, ref/candidates_for_ko.txt (2,500 IDs)
- Plan change agreed: ALL GPU work runs on Modal (Finn's own account). Laptop has no NVIDIA GPU, and
  Windows Smart App Control blocks anndata's compiled libs locally, so nothing heavy runs here.

## Running now / next step
- Modal logged in (workspace finn-oreilly), status push works (2474a06)
- Modal billing sorted: card linked, $200 credits on account, $50 spend limit set. Spend so far $0.00.
- Now: GPU hello-world (5 min timeout), then atlas -> Modal volume "biohack"
- Next: Modal volume "biohack", atlas pulled S3 -> volume, subset fibro + macro (cap 300/donor/group),
  tokenise, fine-tune Healthy vs CD_inflamed on A10G/L4 (donor split, CD_uninflamed held out)
- Target: fine-tune running by 19:00, go/no-go 21:30

## Blockers / questions for Zaki
1. None yet. Timeouts: 1 h data, 2 h fine-tune (checkpoint each epoch), 3 h knockout (resumable,
   writes every 100 genes).

## Anything suspicious
- Fibroblast test set will be thin (~12 inflamed donors held out). I'll report donor-level AUROC
  alongside cell-level AUROC.
