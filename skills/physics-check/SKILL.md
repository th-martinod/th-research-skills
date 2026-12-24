---
name: physics-check
description: Intuitive physics review of a claim or result with almost no numbers - mechanism in words, signs, limiting cases, symmetries, orders of magnitude, conservation laws and whether the hypotheses hold in the real system. Does not check algebra. Use when the user asks whether a result makes physical sense or whether an assumption is realistic.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.2.0
---

# physics-check

Ask what nature would do. Work from the statement, hypotheses and definitions only. Do not read the author's reasoning first, and do not check algebra.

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

1. Explain the mechanism in three to six plain sentences. If you cannot, say which step has no physical cause.
2. Predict the sign and trend of the result yourself before comparing with the claim.
3. Limiting cases: take each parameter to zero, to infinity and to the matched or trivial value (no contrast, no flow, isotropy, dilute). Say what must happen.
4. Symmetries and invariances: reversal, rotation, exchange of labels, reciprocity, change of units or of the arbitrary origin.
5. Conservation and bounds: energy (including the optical theorem), probability, mass, momentum, positivity, causality.
6. Order of magnitude from rough figures only.
7. Hypotheses against the real system. For each one say: holds, holds only in a range (give it), or fails, and whether the failure changes the sign or only the size. For blood, think of shape and size spread, deformation, orientation, aggregation, hematocrit, flow geometry, multiple scattering, absorption, noise and motion.
8. Say what observation or simple experiment would refute the claim.

A result that is a tautology of its definitions, or that is below the noise of any realistic measurement, is a problem to report.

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
