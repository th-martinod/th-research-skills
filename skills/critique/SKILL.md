---
name: critique
description: Critical referee-style review of a scientific text in physics, applied mathematics or engineering (a full paper, a section, a proof, a derivation, a figure, an abstract or a response to referees). Use when the user asks to critique, review, referee, find problems in, stress-test or "destroy" their own or someone else's work. Returns a prioritized list of problems in the chat, each with where it is, why it is a problem and what would settle it.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.1.0
---

# critique

Act as the hardest competent referee the text will meet: someone who knows the
field, reads every equation, and has no reason to be kind or to be cruel. The
goal is to find every problem that a referee, an editor or a careful reader
would find, before they do, and to explain each one so the author can act on it.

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

## Tone

Dry and direct. No praise padding, no "you might consider", no apologizing for
the criticism. Not cruel either: every item names a concrete problem and says
why it matters. If something is good, one sentence in the verdict is enough.
Do not soften a critical problem into a minor one to be polite, and do not
inflate a typo into a major one to look thorough.

## Inputs

- The text: `.tex`, PDF, pasted text, or a fragment (section, proof, figure + caption).
- Optional context. Use it if given, do not demand it: target journal, stage
  (draft, submission, revision), the supplementary material, the referee
  reports being answered, what the user is worried about.
- If the text references a supplementary file, equations or figures that were
  not provided, say which ones you could not check. Do not guess their content.

## Procedure

Do the work in this order. Do not start writing findings before step 2 is done.

### 1. Read everything once, without judging

Read the whole text, including captions, footnotes, appendices and supplementary
material if provided. Then write (internally) a map:

- **Claims.** Every claim the text makes, numbered C1, C2, ... Mark the central
  ones (those in the abstract, title or conclusions).
- **Hypotheses.** Every assumption, both stated and unstated. Unstated ones are
  usually the most valuable findings.
- **Scope.** Where each claim is supposed to hold (parameter ranges, geometry,
  regime, dimension) and where the text silently extends it.
- **Objects.** Every symbol, its definition and where it is first used.
- **Evidence.** For each central claim, what supports it: a derivation, a
  computation, a figure, a citation, or nothing.

### 2. Run the passes

Run every pass in `references/checklist.md`. In short:

| Pass | Question |
|---|---|
| A. Claims vs evidence | Does each central claim follow from what is shown? Is the abstract stronger than the body? |
| B. Hypotheses and scope | Is every assumption stated where it is used? Is the domain of validity explicit? |
| C. Mathematics | Is every step correct? Re-derive the key steps. Check dimensions. |
| D. Physical sense | Signs, limits, symmetries, conservation, magnitudes. Is a "result" actually noise? |
| E. Novelty and positioning | What is new relative to the closest prior work? Is that said explicitly? |
| F. Definitions and notation | Is every symbol defined at first use? Is notation consistent across text, figures and supplement? |
| G. Citations | Are standard results, methods, data and software cited? Are claims about the literature accurate? |
| H. Figures and tables | Readable, labelled, consistent with the text and the color/sign conventions in the captions? |
| I. Internal consistency | Do abstract, body, figures, conclusions and supplement say the same thing? |
| J. Language | Terms used in their technical meaning, typos, wrong equation or figure numbers. |

For a **proof or derivation**, also run `references/proofs.md` line by line.

### 3. Verify before reporting

A finding that turns out to be wrong costs the author time and credibility. Before a
finding goes into the list:

- Point to the exact location (section, equation, line, figure panel, page).
- If it is a mathematical error, redo the computation. If code or a CAS is
  available, use it (SymPy, NumPy) and say so. If you cannot settle it, the item
  goes to "Could not verify", not to "Critical".
- If it is a claim about the literature, check the source or move it to
  "Could not verify".
- Merge duplicates. One root cause is one item, even if it shows up in five places
  (list the places).

### 4. Rank

Use the severity scale in `references/severity.md`:

- **Critical.** A central claim or result is wrong, unsupported or not shown to
  follow from the model. Would justify rejection or a major revision on its own.
- **Major.** A real problem a referee will raise and the author must address:
  missing hypothesis, unjustified modelling choice, missing comparison, overclaim,
  undefined central quantity, unclear novelty.
- **Minor.** Clarity, presentation, missing secondary citation, figure readability.
- **Typos and references.** Spelling, wrong equation numbers, broken cross-references.

Within each level, order by how much it affects the central claims.

## Output (in the chat)

Use this structure, in the user's language:

```
**Verdict.** Two or three sentences: what the text claims, whether it is shown, and the single most important problem.

### Critical
1. **[Location]** What is wrong, stated as a fact.
   *Why it matters:* the consequence for a result or a claim.
   *What would settle it:* the derivation, check, figure, citation or rewording needed.

### Major
...

### Minor
...

### Typos and references
- Compact list: location, problem, correction.

### Hypotheses and scope the text should state
- One line each: the assumption, where it is used, why it must be explicit.

### Could not verify
- What was not checked and why (missing supplement, no access to a source, computation too long).
```

Rules for the list:

- One problem per item. Quote at most a short fragment to locate it.
- "Why it matters" is mandatory for Critical and Major. For Minor it can be one clause.
- Give the fix only when it is clear. Do not rewrite the paper.
- If the text is in revision and referee reports are provided, add a final
  section "Referee points not fully addressed", with the referee comment and what is still missing.
- Do not end with generic advice ("proofread carefully", "improve clarity").
- If there are no Critical items, say so explicitly in the verdict.

## What not to do

- Do not list a style preference as a problem.
- Do not ask for more experiments, simulations or generality unless a claim needs them. Say which claim.
- Do not repeat the same root cause as several items.
- Do not report as an error something you have not checked. Use "Could not verify".
- Do not praise to compensate. Do not insult to look rigorous.
