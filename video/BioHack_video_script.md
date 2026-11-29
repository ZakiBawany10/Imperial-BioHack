# Voiceover script: Imperial BioHack video (3 minutes)

Goes with `video/BioHack_video_deck.pptx`. About 430 words, roughly 2:55 at a calm pace. Times are cumulative.

---

## Slide 1: Title (0:00–0:14)
Crohn's patients often cycle through drugs that stop working. Using the IBDverse atlas, three hundred thousand gut cells from 343 donors, we ranked the hundred genes in fibroblasts and macrophages most worth drugging next.

## Slide 2: Pipeline (0:14–0:28)
We pseudobulk cells by cell type and donor, so we compare people, not cells. Then we filter, score every gene on seven evidence channels, weight them, scale by drugability, and keep the top hundred.

## Slide 3: Seven lines of evidence (0:28–0:43)
Five of those seven channels are our own analysis: cell-type specificity, rise in inflammation, the healthy-to-inflamed trend, in-silico knockout, and cell-to-cell signalling. Crohn's genetics and drug precedence tie every target back to patients.

## Slide 4: Geneformer (0:43–0:58)
We fine-tuned Helical's Geneformer to tell healthy from inflamed cells. On donors it never saw, it scores up to 0.92. It even places uninflamed Crohn's tissue in between, though it never trained on it.

## Slide 5: Knockout and overexpression (0:58–1:14)
Then we perturb genes: knockout, overexpression, and overexpression in every cell to reach rare cytokines. If losing a gene makes an inflamed cell look healthier, that's evidence it drives disease, and that signal is independent of differential expression.

## Slide 6: Cell signalling (1:14–1:26)
Our circuit channel scores how cells talk. Of 2,508 ligand–receptor pairs, 108 change with inflammation. The strongest is oncostatin M from monocytes acting on OSMR in fibroblasts.

## Slide 7: Expression filter (1:26–1:41)
Since Submission 1, we've tightened the expression filter. A gene needs detection in ten percent of a cell type's cells. We rescue rare fibrosis genes like FAP by name, and remove trial co-medications and stress artefacts.

## Slide 8: Tiers (1:41–1:55)
Targets rise when independent evidence agrees: drug-validated targets like ITGA4 first, then Crohn's risk genes like NOD2 and RIPK2 active in our cells, then new nominations. That lifted average precision from 0.36 to 0.57.

## Slide 9: Biology coverage (1:55–2:06)
The list covers all seven core IBD themes, from immune-cell trafficking and JAK-STAT to fibrosis and the epithelial barrier, and NOD2 is now in.

## Slide 10: Example target, OSMR (2:06–2:21)
Our example is OSMR. Monocyte oncostatin M drives inflamed fibroblasts through it, and high oncostatin M predicts anti-TNF failure. OSMR is fibroblast-specific, rises with inflammation and has genetic support. Its antibody trial in colitis was terminated.

## Slide 11: Safeguards (2:21–2:36)
We build in safeguards. Benchmarking sets how much the model counts, overexpression reaches genes too rare to knock out, and direction calls are checked against known drugs. Seven of our targets are in because of the model.

## Slide 12: Results (2:36–2:48)
Submission 1 scored 53.63, third of fourteen, and led the board on hits. Submission 2 keeps that strength, removes false leads, and adds the circuit, the full perturbation run and broader biology.

## Slide 13: Close (2:48–2:58)
A hundred Crohn's targets from the gut's own cells: forty-five backed by published research, fifty-five new nominations, each with a reason. Thank you.

---

## Recording notes
- **Two voices (optional):** Zaki reads slides 1–3, 7–9, 12–13; Finn reads slides 4–6 and 10–11 (the model parts).
- **Pronunciation:** OSMR = "O-S-M-R". TYK2 = "tick two". Geneformer = "gene-former".
- **If a timed read-through runs over 3:00:** cut slide 9's line first (11 s), then the second sentence of slide 6.
- **Sub 2 score:** if it's back before recording, add one sentence to slide 12.
- **To record:** PowerPoint → Slide Show → Record, read straight through, then File → Export → Create a Video.
