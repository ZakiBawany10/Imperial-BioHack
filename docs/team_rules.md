# Team rules — Imperial BioHack, Helical track (formerly CLAUDE.md; AGENTS.md links here)

Claude Code: read this whole file first, then the packet file for the person you're working with
(ask them "Which packet are you — A, B or C?" if they haven't said). Stay inside that packet.

## The task in one paragraph
24h hackathon (closes **12:00 Sun 29 Nov**). From a curated single-cell RNA-seq atlas of
**Crohn's disease** (healthy / intermediate / diseased donors; focus cells = **fibroblasts and
macrophages**, monocytes also present) we submit a ranked CSV of **100 drug targets** + a
half-page rationale. Two submissions, best counts. Must beat a differential-expression (DE)
baseline already on the leaderboard.

Scoring (100): hit recovery vs a hidden list built from genetic/clinical/experimental evidence
(35 overlap + 15 ranking quality) · functional coverage of IBD biology (25) · rationale (25).

## Approach (settled — do not redesign)
Pseudobulk by cell type × sample → five scoring channels, each rank-normalised to 0–1 →
weighted sum → × tractability multiplier → top 100.

| Channel | Owner | Sub 1 (20:00 Sat) | Sub 2 (11:00 Sun) |
|---|---|---|---|
| Cell-type specificity | A (Zaki) | 0.20 | 0.15 |
| Disease specificity | A (Zaki) | 0.20 | 0.15 |
| Monotonic trend healthy→intermediate→diseased | A (Zaki) | 0.10 | 0.10 |
| Genetics (Open Targets + TWAS floor) | B (Avani) | 0.30 | 0.25 |
| Clinical precedence | B (Avani) | 0.20 | 0.15 |
| Geneformer in-silico knockout | C (Finn) | — | 0.20 |

Tractability multiplier (B): 1.0 membrane receptor / enzyme, 0.8 secreted, 0.5 other.
Genes with no tractability in any modality are dropped.

## People and packets
| Packet | Who | Owns | Hard deadlines |
|---|---|---|---|
| **A — Lead / Data** | Zaki | recon, gene map, pseudobulk, 3 expression scores, `src/merge.py`, submissions, rationale | expression scores 18:45 · Sub 1 20:00 (aim 19:55) · Sub 2 11:00 |
| **B — Priors** | Avani (leaves ~20:00) | Open Targets pull, genetics, clinical, tractability, TWAS list, blacklist | priors v1 18:00 · handover note before leaving |
| **C — Models** | Finn (overnight) | Helical/Geneformer fine-tune + in-silico knockout | go/no-go 21:30 · scores 01:00 · **hard abort 02:00** |

Packet files: `docs/packet_A_lead.md`, `docs/packet_B_priors.md`, `docs/packet_C_models.md`.

## Ground rules
1. **Only edit files your packet owns.** Everyone else hands over a CSV in `scores/`. Only A runs
   `src/merge.py` and only A submits. There is exactly one version of the answer.
2. **Canonical gene key = Ensembl gene ID** (`ENSG` + 11 digits, no version suffix like `.15`).
   Always carry `symbol` alongside. Every join asserts its match rate (see below).
3. **Validate before you push:** `python3 src/check_contract.py scores/<your_file>.csv`. It must
   print `OK`. A file that fails the checker does not get merged.
4. **Cache every external pull to `data/` on first success.** Never re-hit an API in a loop.
5. **Never fill missing values with mid-ranks.** No evidence = 0. Rank-normalise only non-zero
   values onto (0, 1].
6. Commit small and often: `git pull --rebase && git add <your files> && git commit && git push`.
7. `data/` is gitignored (atlas, caches). Small reference lists we must share go in `ref/`.
8. If something blocks you for 20+ minutes, tell Zaki in person. Don't silently re-plan.
9. **Status reporting.** After finishing ANY prompt or milestone, before going idle:
   1. Overwrite `status/<name>/LATEST.md` (`<name>` = zaki, avani or finn; max ~25 lines, plain
      English) with:
      - Updated: HH:MM
      - Done since last update (bullets, with commit hashes)
      - Running now / next step
      - Blockers or questions for Zaki (numbered, so they can be answered by number)
      - Anything suspicious in the results
   2. Append one line to `status/<name>/log.md`: `HH:MM | done | next | blockers`
   3. `git pull --rebase`, commit ONLY your status folder plus your own work files, push.
   Never edit another person's status folder.

## File contracts (authoritative — `src/check_contract.py` enforces these)

### `scores/scores_expression.csv` — owner A
One row per gene × focus cell type (`fibroblast`, `macrophage`).
```
ensembl_id,symbol,cell_type,pct_expressing,log2fc,pval,rho_trend,score_specificity,score_disease,score_trend
```
- `cell_type` ∈ {fibroblast, macrophage}. Scores in [0,1]. `pct_expressing` in [0,1].
- Genes expressed in <10% of target cells: keep the row, set all three scores to 0.

### `scores/scores_priors.csv` — owner B
One row per gene.
```
ensembl_id,symbol,gen_IBD,gen_CD,gen_UC,l2g_IBD,l2g_CD,l2g_UC,twas_hit,score_genetic,clin_max_phase,clin_ibd,score_clinical,tract_class,tract_multiplier
```
- `twas_hit`, `clin_ibd` ∈ {0,1}. `clin_max_phase` ∈ {0,0.5,1,2,3,4} (0.5 = early phase 1).
- `tract_class` ∈ {receptor_enzyme, secreted, other, none}; `tract_multiplier` ∈ {1.0, 0.8, 0.5, 0}.
- `score_genetic`, `score_clinical` in [0,1].

### `scores/blacklist.txt` + `scores/blacklist_counts.csv` — owner B
`blacklist.txt`: one Ensembl ID per line (hard removals).
`blacklist_counts.csv`: `class,pattern,n_removed` — goes verbatim into the rationale.
`ref/soft_downweight.txt`: Ensembl IDs that get × 0.85 (MSigDB hallmark IFN-α, IFN-γ,
inflammatory response, TNFα-via-NF-κB).

### `scores/scores_perturbation.csv` — owner C
```
ensembl_id,symbol,cell_type,shift,null_z,score_perturbation
```
Plus `out/model_report.md`: held-out-patient accuracy/AUROC, n genes perturbed, null method,
Spearman rho between perturbation ranking and the DE ranking.

### `out/submission.csv` — owner A
```
rank,gene
1,TNF
```
Exactly 100 rows, ranks 1–100, no duplicates. `out/submission_annotated.csv` carries every score
column + cell type (for the rationale and presentation; never submitted).

## Decisions already made (don't relitigate — reasons in `docs/decisions.md`)
- Atlas is **Crohn's only** → genetics = 0.7 × CD + 0.3 × IBD, **direct** associations (indirect
  IBD already contains CD evidence → double-count). UC pulled and kept as a column, not scored.
- Genetics is a score, not a filter. TWAS = floor inside genetics: max(OT score, 0.5 if TWAS hit).
- Known targets stay in (TNF, TNFSF15, ITGA4, ITGB7, IL23A, IL12B, JAK1–3, S1PR1, IL6ST, OSMR,
  IL11, IL7R). The smoke test needs several of these in the top 100.
- 10% expression filter zeros the expression scores; it does not drop the gene.
- No rank-slot quotas; pure weighted score + eye check.
- Monocytes are in the denominator of the specificity score. Monocyte-only markers must not crowd
  the top 100.
- External data is allowed (confirmed by Helical).

## Hard blacklist (B builds, A applies)
Prefixes: `RPL`, `RPS`, `MT-`, `HBA`, `HBB`, `HBD`, histones (`H1-`, `H2A`, `H2B`, `H3`, `H4`),
`IGH`, `IGK`, `IGL`, `HLA-`, `LINC`, suffix `-AS1`.

## Timeline (Sat → Sun)
| Time | Milestone | Who |
|---|---|---|
| 17:15 | Recon output committed to `docs/recon.md` | Zaki |
| 17:00 | `ref/ot_targets.csv` (Ensembl↔symbol reference) pushed | Avani |
| 17:30 | `data/gene_map.csv` | Zaki |
| 18:00 | `scores_priors.csv` + blacklist v1 pushed | Avani |
| 18:00 | Pseudobulk done | Zaki |
| 18:45 | `scores_expression.csv` v1 pushed; candidate gene list to Finn | Zaki |
| 19:15 | Merge dry run + smoke test | Zaki |
| 19:40 | Pre-submission checklist; rationale v1 | Zaki (+ Avani checks) |
| **20:00** | **Submission 1** (aim to submit by 19:55) | Zaki |
| 20:00 | Avani writes `docs/handover_B.md`, leaves | Avani |
| 21:30 | Classifier go/no-go (held-out AUROC) | Finn |
| 01:00 | `scores_perturbation.csv` | Finn |
| **02:00** | **Hard abort for the model layer** | Finn |
| 07:00–09:30 | Ensemble, re-weight from Sub 1 score | Zaki |
| 10:30 | Rationale final | Zaki |
| **11:00** | **Submission 2** | Zaki |

## Join check (use everywhere)
```python
def assert_join(left, right, key="ensembl_id", min_rate=0.9, name=""):
    rate = left[key].isin(right[key]).mean()
    print(f"[join {name}] {rate:.1%} of left keys matched")
    assert rate >= min_rate, f"join {name} matched only {rate:.1%} — check gene IDs"
```
(For priors ⋈ expression the rate is naturally lower — most expressed genes have no genetic
evidence. There, check that ≥90% of genes with `score_genetic > 0` found a match.)

## Biology primer for non-biologists
`docs/IBD biology for the team — plain-English primer.pdf` (or the claude.ai link if shared:
https://claude.ai/artifact/7dGvggMeUbhgfEmnWZu2ia)
