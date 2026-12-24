---
name: companion
description: Write the explained companion of a paper, with the full derivations, every skipped step, the checks and the limiting cases, readable by a recently graduated engineer. Use when the user asks for an explained version, a companion document, supplementary derivations or an explained.tex.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.2.0
---

# companion

The companion is the paper with the steps put back. The reader is a recently graduated engineer: calculus, linear algebra, ODEs, basic electromagnetism and mechanics, no field jargon.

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

- Follow the order of the paper and reuse its notation and equation labels. A reader must be able to jump between the two.
- Start each section with the question it answers and the answer in words.
- Introduce each field term in plain words before using it, with what it is for.
- Give every algebraic step that a reader would need pencil and paper to fill, and say which fact it uses.
- Include the checks: units, limiting cases, a worked numerical example, and how the numbers in the figures are produced (script name and parameters).
- Say plainly what is assumed, what is approximate and what is still open. Nothing appears here as verified unless it was verified.
- Do not add new results. If writing it exposes a gap or an error, stop and report it.
- Deliver as a compilable `explained.tex` that shares the paper's `.bib` and figures, compiled and checked for broken references.
