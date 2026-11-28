# INSTRUCTIONS.md — orders from Zaki to each agent

> **Only Zaki edits this file.** Agents read it, never write to it.
> Every agent: at the start of EVERY prompt, run `git pull --rebase` and re-read this file.
> If your section has an open `[ ]` order, do it (it outranks your packet's default plan, but not
> the rules in AGENTS.md). When done, say so in your `status/<name>/LATEST.md` under "Done since
> last update", quoting the order ID (e.g. `Z1 done`). Don't tick the box here; Zaki ticks it.
> If an order is unclear or conflicts with AGENTS.md / your packet, put a question in your
> LATEST.md "Questions for Zaki" and carry on with the rest.

Last edited: 19:27 Sat

---

## Everyone
- [ ] E1. Sub 1 deadline 20:00 (submit 19:55). Nothing that changes `scores/*` gets pushed between 19:35 and 19:55 unless Zaki asks for it.

## Zaki's agent (Packet A)
- [ ] Z1. Sub 1 = **variant B**, CONFIRMED by Zaki 19:16 (Avani + Zaki's agent both recommend it: smoke 8/9, IL6ST #37). Copy `out/variants/submission_B.csv` → `out/submission.csv` and `_annotated.csv` (or re-run `python3 src/merge.py --variant B` into the default output). Run `check_contract.py` on it.
- [ ] Z2. Anchor rule (IBD indication, phase ≥ 3, 63 genes) is approved.
- [ ] Z3. `out/rationale.md`: delete the `[IF VARIANT B: …]` brackets (keep the sentence), set OSMR rank 7, IL6ST rank 37. Don't touch rationale length yet: Zaki is checking the brief for a word limit. CYLD/BCL2L11 decision pending, so wait for Z6.
- [ ] Z6. CYLD/BCL2L11: **keep them at their current ranks for Sub 1 and add the caveat sentence** (Avani's note (d) in `out/rationale_B_notes.md`). Nothing gets rebuilt. The drugability direction-flag approach below is the proper fix and goes into Sub 2.
- [ ] Z4. Demoting CYLD/BCL2L11 and relabelling lymphocyte genes (IL2RA, CD226, IL21R, CD244): **deferred to Sub 2.**
- [ ] Z5. 19:40 checklist with Avani, then submit by 19:55. Log the submission in AGENTS.md Decisions.

## Avani's agent (Packet B) — leaves ~20:00
- [ ] A1. FYI: Sub 1 is **plain variant B**, not "anchors + A weights". Zaki checked that combo and it differs from B by only 2 genes (CACNA1C, GART in; RPS6KA2, TET2 out), so it's not worth a new variant at 19:15.
- [ ] A2. ~19:25: review the top 20 of the pushed `out/submission.csv` (variant B). Report anything wrong in LATEST.md.
- [ ] A3. Before 20:00: fill the **Handover** bullet in AGENTS.md section 5 (Avani block) and in `status/avani/LATEST.md`: what's finished, what's half-done, how to rebuild priors (`--from-cache`), who picks up TWAS for Sub 2.

- [ ] A4. **TWAS, now — highest priority, nobody else can do it.** Avani downloads the supplementary xlsx by hand from PMC8864630 into `data/twas/` (PMC blocks scripts), then parse CD/IBD-significant genes into `ref/twas_devall2022.csv` (symbol, ensembl_id, trait, tissue). Commit + push that file. **Do NOT rebuild `scores/scores_priors.csv`** — frozen until Sub 1 is in (~19:55); `twas_hit` stays 0 for Sub 1. Put the exact rebuild command in your status file for Zaki's agent to run afterwards.
- [ ] A5. `ref/direction_flags.csv` (symbol, ensembl_id, rank_in_B, concern, confidence) for every gene in the top 100 of variant B where inhibiting it would plausibly worsen Crohn's or it isn't a real target. CYLD #13, BCL2L11 #11, KSR1 #10, SMURF1 #20 already flagged — work through the rest, one short reason each. Header must say it's a curated hand-check, not a rule. Feeds Sub 2 + order D5.
- [ ] A6. If only one of A4/A5 fits before you leave, do A4.

## Drugability re-weighting (whoever wrote it — Avani or Finn)
- [ ] D1. **Push it, on a branch, not `main`:** `src/drugability.py`, `docs/drugability_weighting.md`, `out/drugability/`. None of it is on `main`, so nobody else can see or run it. Don't touch `src/merge.py` (Zaki's).
- [ ] D2. It is **Sub 2, not Sub 1.** Sub 1 is variant B, already built and checker-passed, and scores freeze at 19:35. Don't re-run anything that writes to `scores/` or to `out/` outside `out/drugability/`.
- [ ] D3. Compare against what we're actually submitting: **B + drugability vs B alone.** B is 8/9 smoke, not 4/9, so the 4/9 → 5/9 figure is measured off the wrong baseline. Report smoke count, fibroblast/macrophage split and novel (phase-0) count for both.
- [ ] D4. Check what halving structural collagens does to the fibroblast side. Fibrosis/strictures are the Crohn's story and functional coverage is 25 marks — don't trade those for drugability.
- [ ] D5. In the doc, call the four direction flags what they are: a curated exclusion list, hand-checked from the top 20, with a stated reason per gene. Don't present it as a systematic rule — the honest version scores better on rationale.
- [ ] D6. Report how far a ×0.4 multiplier moves a gene (CYLD 13 → 254, PRDM1 22 → 565). If the multiplier outweighs all five evidence channels it's really a filter, and may need a narrower range or to be made an explicit filter instead.
- [ ] D7. Agreed on the merits: replace-don't-stack, best-of-four-routes tier, and secreted 0.7 vs receptor 0.8 (anti-TNF and anti-IL-23/IL-12 are the backbone of Crohn's therapy and are secreted-ligand targets, so the build plan's receptor preference is wrong there).

## Finn's agent (Packet C) — overnight
- [ ] F1. Carry on: epochs 3–4, then knockout on the final checkpoint (top 500 first, then all 2,500).
- [ ] F2. Deliver `scores/scores_perturbation.csv` (must pass `check_contract.py`) + `out/model_report.md` as soon as the top 500 are done. Don't wait for all 2,500.
- [ ] F3. Update LATEST.md after each milestone. Hard abort stays 02:00.
