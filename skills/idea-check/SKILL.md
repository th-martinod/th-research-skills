---
name: idea-check
description: Check whether a manuscript, plan or result list actually answers its own research question. Finds drift, unnecessary calculations, missing results and conclusions stronger than the evidence. Does not check algebra. Use when the user asks whether a paper or plan answers the question, is on track, is overreaching or contains material that should be cut.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.2.0
---

# idea-check

Judge the argument, not the algebra. Assume every equation is right and ask whether the set of results answers the question.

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

## Procedure

1. Write the question and the thesis in one sentence each, in your own words. If the text does not allow it, that is the first Critical problem.
2. List the central results. For each one: which part of the thesis needs it, and what kind of evidence backs it (derivation, computation, data, citation, nothing).
3. Look for:
   - **Drift.** Results that answer a neighbouring question.
   - **Surplus.** Calculations that could be removed without weakening the thesis.
   - **Gaps.** A result, comparison, control or limiting case the thesis needs and does not have.
   - **Overreach.** Conclusions, abstract or title stronger than the evidence (model to real system, one regime to all, correlation to mechanism, identifiability assumed).
   - **Falsifiability.** Name the outcome that would make the thesis false. If none exists, say so.
   - **Novelty.** What is claimed as new, against the closest prior work that is named. Claims of novelty without a comparison are a problem.
4. Say in one line whether the thesis should be kept, narrowed (give the narrower sentence) or replaced.

Do not rederive anything. Algebra and numbers belong to math-check, mechanisms to physics-check, sources to reference-audit.

## Output

```
Verdict: PASS | FIX | FALSE | UNDECIDABLE (one sentence why)

Critical
1. [location or claim] The problem, stated as a fact.
   Settled by: the test, limit, computation or source that would decide it.
Major
...
Minor
...
Not checked: what was left out and why.
```

- PASS: nothing critical or major. FIX: the claim survives after the listed changes.
  FALSE: at least one central statement is wrong, with a counterexample or computation.
  UNDECIDABLE: the material given is not enough, and say what is missing.
- Never edit the text, the code or the figures. Report only.
- Do not soften a problem, and do not invent one to look thorough. An empty list is a valid result.
