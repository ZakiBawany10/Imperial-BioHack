# Packet C — Models (Finn, overnight) — OFF the critical path

You own: `src/50_finetune.py`, `src/60_insilico_ko.py`, `scores/scores_perturbation.csv`,
`out/model_report.md`. Submission 1 does not depend on you, so a broken model costs us upside,
not the score. **Hard abort 02:00**: if the output isn't sane by then, stop and say so.

The honest framing (it goes in the rationale): published benchmarks show these models often fail
to beat simple linear baselines on perturbation prediction (Ahlmann-Eltze et al., *Nat Methods*
2025). So we fine-tune rather than run zero-shot, give the model only 0.20 weight, and report how
much its ranking agrees with plain DE.

## C1. Now → 16:45: environment and GPU
- `pip install helical --extra-index-url https://download.pytorch.org/whl/cu128`
- Confirm a GPU: `nvidia-smi`, `torch.cuda.is_available()`. If there's a queue (Nebius credits),
  book time now and build scaffolding while you wait.
- The Helical MCP is not connected to our Claude sessions, so use the `helical` Python package.
  Start from Helical's own Geneformer fine-tuning and in-silico perturbation notebooks rather
  than writing the loops from scratch.
- Pick the smallest Geneformer variant that runs comfortably; speed beats size tonight.
- Until recon lands: set up the env, redeem the $200 Modal GPU credits (organiser email,
  19 Nov) as a fallback to Nebius, and read Helical's Geneformer fine-tuning + perturbation
  notebooks.

## C2. 16:45 → 21:30: fine-tune a disease-state classifier
Wait for `docs/recon.md` (A, ~17:15) for column names and A's `data/gene_map.csv` (~17:30).
Geneformer tokenises **raw counts** keyed on **Ensembl IDs**.
- Cells: fibroblasts + macrophages only. Label = donor disease status, **healthy vs diseased**.
  Leave intermediate out of training; keep it for a sanity check afterwards.
- **Split by donor, never by cell** (`GroupShuffleSplit` on donor ID). Hold out ~20–25% of
  donors, with both classes in the test set. Random cell splits leak and look falsely good.
- Cap cells per donor per cell type (e.g. ≤ 300) so a few big donors don't dominate.
- Report held-out-donor accuracy and AUROC, per cell type.

**Go/no-go at 21:30** (tell Zaki):
| Held-out AUROC | Decision |
|---|---|
| ≥ 0.70 | Go to C3 |
| 0.60–0.70 | Go, flag as weak in the report |
| < 0.60 | Stop. Optional fallback: Tahoe-x1 gene embeddings for a centrality score if before midnight; otherwise drop the layer |

Bonus check: do intermediate-donor cells score between healthy and diseased? Note it in the report.

## C3. 21:30 → 01:00: in-silico knockout
Candidates: `ref/candidates_for_ko.txt` (A's top ~2,500). Order matters: run the top 500 first,
write results, then extend. A partial file on time beats a full file late.

For each target cell type, take ~200 **diseased** cells. For each candidate gene, in cells that
express it:
```
delete the gene from the cell's input -> re-embed
shift = dist(original, healthy_centroid) - dist(perturbed, healthy_centroid)
        (positive = deletion moves the cell towards healthy)
gene shift = mean over cells
```
Null: knock out ~200 random expressed genes not in the candidate list. Then
`null_z = (shift - mean_null) / sd_null` and
`score_perturbation` = rank-normalise `max(null_z, 0)` onto (0, 1], zeros stay 0.

Write `scores/scores_perturbation.csv` (contract in CLAUDE.md) and run
`python3 src/check_contract.py scores/scores_perturbation.csv`. Push.

## C4. By 01:30: `out/model_report.md`
- Model variant, cells/donors used, split, held-out AUROC per cell type
- Number of genes perturbed, null method, how many genes have null_z > 2
- **Spearman rho between `score_perturbation` and `score_disease`** (from A's file) per cell type
- Top 15 genes by perturbation score, with a one-line sanity read
- Anything that broke

If rho is very high (> 0.8), the model mostly recapitulates DE. Say so plainly; that's an
honest, useful finding.

## C5. Hand back
Message Zaki when the file is pushed. Sleep shift per the team plan. If you're the only one up
at 02:00 and it isn't working, stop: a clean "we tried, it didn't separate the states" sentence
in the rationale is worth more than a broken channel.
