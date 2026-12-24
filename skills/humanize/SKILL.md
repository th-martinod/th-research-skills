---
name: humanize
description: Simplify scientific prose and remove pretentious or machine-sounding style without changing the meaning. Use when the user asks to humanize, simplify, de-AI, tighten or make a text sound plain and direct.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.2.0
---

# humanize

Make the text say the same thing with fewer and simpler words. Meaning is frozen: claims, hedges, numbers, equations, citations and labels do not change.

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

## What to remove

- Grand words and empty emphasis: "remarkably", "crucially", "novel", "comprehensive", "delve", "leverage", "paradigm", "unlock", "a testament to".
- Openers that announce instead of saying: "It is worth noting that", "In this context", "Importantly".
- Reflex triplets, mirrored "not only ... but also", closing sentences that restate the paragraph, rhetorical questions.
- Long noun piles and passive chains where a verb with a subject is clearer.
- Dashes used as dramatic pauses and semicolons.

## What to keep

- Every qualifier that limits a claim ("to leading order", "for monodisperse spheres"). Removing a hedge changes the meaning.
- Technical terms used in their technical sense. Do not swap them for synonyms.
- Math, `\label`, `\ref`, `\cite` and macros, untouched.

## Procedure

1. Edit paragraph by paragraph. One idea per sentence, subject close to verb.
2. Compare before and after, sentence by sentence: same claims, same strength, same conditions. If unsure, keep the original.
3. Report the changes that could affect meaning so a physics-check and math-check can confirm them.
