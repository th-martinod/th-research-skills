---
name: tikz-figures
description: Draw TikZ diagrams for scientific papers (geometry, optical setup, scattering, flow, model structure), compile them standalone and inspect the rendered image before delivering. Use when the user asks for a schematic, diagram or TikZ figure, or to fix one.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.2.0
---

# tikz-figures

A diagram explains one idea. It is compiled and looked at as an image before it is delivered. Code that was never rendered is not a figure.

<!-- BEGIN shared-conventions -->
## House conventions (shared by all th-research-skills)

- **Language.** Reply in the language the user writes in. These instructions are in English, the output is not.
- **No semicolons** in prose written for the user (reports, drafts, explanations, captions). Use a period or a comma. Semicolons inside code or math are fine.
- **LaTeX to paste** goes in a fenced ```` ```latex ```` block, ready to copy into an existing document (a fragment, no preamble unless asked).
- **The .bib is sacred.** The user's `.bib` is a Zotero export. Never edit, reformat, re-sort or regenerate it, and never hand back a "corrected" copy. Cite only keys that exist in it. For a reference that is missing, give its DOI (so the user adds it in Zotero) and leave an empty `\cite{}` placeholder.
- **Never invent** a reference, DOI, page, quotation, number or result. If something cannot be verified with the tools at hand, say so explicitly and say what would verify it.
- **Hypotheses and scope are explicit.** Say what is assumed, where a statement holds and where it stops holding. Separate what is exact or verified from what is approximate, assumed or unchecked.
- **Physical sense.** Before trusting a result, ask whether it makes sense: signs, units, limits, orders of magnitude, symmetries, conservation laws, and whether a "result" is just numerical noise.
- **Domain.** The user works in physics, applied mathematics and engineering. Assume a strong mathematical background but not expertise in every subfield.
<!-- END shared-conventions -->

## Rules

- One standalone file per diagram (`\documentclass[tikz,border=2pt]{standalone}`), kept next to the paper in `figs/`, included as PDF or with `\input`.
- Black, blue and red only, plus grey for guides. Latin Modern. Font size readable at final width (a column is about 86 mm).
- Every symbol drawn is defined in the paper with the same notation. No symbol in the figure that the text does not use.
- Geometry must be honest: angles, ratios and directions consistent with the model. If not to scale, the caption says so.
- No decoration that carries no information (shadows, gradients, 3D effects).

## Procedure

1. Write one sentence: what the reader should see.
2. Write the TikZ. Use named coordinates and computed positions, not hand-tuned offsets where avoidable.
3. Compile: `latexmk -pdf -interaction=nonstopmode fig.tex`.
4. Render: `pdftoppm -png -r 200 fig.pdf preview`, then **look at the image**.
5. Check: overlapping labels, clipped elements, arrows pointing the right way, line weights, legibility at column width, consistency with the text.
6. Fix and repeat until clean. Deliver the source, the PDF and a two-sentence caption.
