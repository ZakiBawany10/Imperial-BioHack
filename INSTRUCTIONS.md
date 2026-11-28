# INSTRUCTIONS.md — orders from Zaki to each agent

> **Only Zaki edits this file.** Agents read it, never write to it.
> Every agent: at the start of EVERY prompt, run `git pull --rebase` and re-read this file.
> If your section has an open `[ ]` order, do it (it outranks your packet's default plan, but not
> the rules in AGENTS.md). When done, say so in your `status/<name>/LATEST.md` under "Done since
> last update", quoting the order ID (e.g. `Z1 done`). Don't tick the box here; Zaki ticks it.
> If an order is unclear or conflicts with AGENTS.md / your packet, put a question in your
> LATEST.md "Questions for Zaki" and carry on with the rest.

Last edited: 19:17 Sat

---

## Everyone
- [ ] E1. Sub 1 deadline 20:00 (submit 19:55). Nothing that changes `scores/*` gets pushed between 19:35 and 19:55 unless Zaki asks for it.

## Zaki's agent (Packet A)
- [ ] Z1. Sub 1 = **variant B**, CONFIRMED by Zaki 19:16 (Avani + Zaki's agent both recommend it: smoke 8/9, IL6ST #37). Copy `out/variants/submission_B.csv` → `out/submission.csv` and `_annotated.csv` (or re-run `python3 src/merge.py --variant B` into the default output). Run `check_contract.py` on it.
- [ ] Z2. Anchor rule (IBD indication, phase ≥ 3, 63 genes) is approved.
- [ ] Z3. `out/rationale.md`: delete the `[IF VARIANT B: …]` brackets (keep the sentence), set OSMR rank 7, IL6ST rank 37. Don't touch rationale length yet: Zaki is checking the brief for a word limit. CYLD/BCL2L11 decision pending, so wait for Z6.
- [ ] Z6. (pending, Zaki to fill in) CYLD/BCL2L11: keep + caveat, or drop.
- [ ] Z4. Demoting CYLD/BCL2L11 and relabelling lymphocyte genes (IL2RA, CD226, IL21R, CD244): **deferred to Sub 2.**
- [ ] Z5. 19:40 checklist with Avani, then submit by 19:55. Log the submission in AGENTS.md Decisions.

## Avani's agent (Packet B) — leaves ~20:00
- [ ] A1. FYI: Sub 1 is **plain variant B**, not "anchors + A weights". Zaki checked that combo and it differs from B by only 2 genes (CACNA1C, GART in; RPS6KA2, TET2 out), so it's not worth a new variant at 19:15.
- [ ] A2. ~19:25: review the top 20 of the pushed `out/submission.csv` (variant B). Report anything wrong in LATEST.md.
- [ ] A3. Before 20:00: fill the **Handover** bullet in AGENTS.md section 5 (Avani block) and in `status/avani/LATEST.md`: what's finished, what's half-done, how to rebuild priors (`--from-cache`), who picks up TWAS for Sub 2.

## Finn's agent (Packet C) — overnight
- [ ] F1. Carry on: epochs 3–4, then knockout on the final checkpoint (top 500 first, then all 2,500).
- [ ] F2. Deliver `scores/scores_perturbation.csv` (must pass `check_contract.py`) + `out/model_report.md` as soon as the top 500 are done. Don't wait for all 2,500.
- [ ] F3. Update LATEST.md after each milestone. Hard abort stays 02:00.
