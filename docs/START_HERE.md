# Start here — paste one line into Claude Code on your machine

Everyone: `git pull`, open Claude Code in the repo root (it reads `CLAUDE.md` automatically),
then paste your line.

**A — Zaki (lead / data):**
> I'm Zaki, builder A. Read CLAUDE.md and docs/packet_A_lead.md. Start with A1 recon on the atlas at <path>, write docs/recon.md, and stop to show me before A3.

**B — Avani (priors, leaves ~20:00):**
> I'm Avani, builder B. Read CLAUDE.md and docs/packet_B_priors.md. Start with B1 (HGNC gene reference), then B2. Check the Open Targets schema with one small query before any bulk pull. Validate every output with src/check_contract.py.

**C — Finn (models, overnight):**
> I'm Finn, builder C. Read CLAUDE.md and docs/packet_C_models.md. Start with C1: install helical, confirm a GPU, and find Helical's Geneformer fine-tuning and in-silico perturbation notebooks. Wait for docs/recon.md before writing the data loader.

Checkpoints are in the CLAUDE.md timeline. If you're 20+ minutes behind a checkpoint, tell Zaki.
