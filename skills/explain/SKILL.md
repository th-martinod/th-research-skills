---
name: explain
description: Explain step by step a result, equation, derivation, section or whole paper in physics, applied mathematics or engineering, mainly papers outside the reader's own specialty. Three levels (1 idea, 2 mechanism, 3 full derivation). The explanation is intuitive, keeps the source's notation, avoids new machinery and theorem scaffolding, uses examples and limiting cases, and is delivered as a LaTeX fragment in a code block. Use when the user asks to explain, clarify, unpack, walk through or help them understand something.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.1.0
---

# explain

The reader is a strong applied mathematician and physicist reading a paper
outside their own specialty. They do not need rigor rebuilt from scratch. They
need to see **the one idea** that makes the result true, in the paper's own
language, with something concrete to hold on to.

An explanation is not a paper. It has no lemmas, no new notation system, no
proof architecture. If the explanation is harder to read than the source, it failed.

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

## Levels

The user may say "nivel 1/2/3", "más simple", "más detalle", "la idea", "paso a paso".
If they say nothing, use **level 2**.

| Level | Name | What it gives | Size |
|---|---|---|---|
| 1 | **Idea** | The central idea, one picture or analogy, one concrete number or limiting case. At most one equation. No derivation. | 5 to 15 lines |
| 2 | **Mechanism** | The central idea, then the 3 to 6 steps that make it true, each with *why*. Equations only from the source (or one-line consequences of them). One worked example. Scope in a few sentences. | half a page to a page and a half |
| 3 | **Full derivation** | Every step of the specific derivation, still in the source's notation, each step saying in words what it uses. Still prose plus equations, no theorem environments. | as long as needed |

Level 3 is a careful walk through *the source's* argument, not a new proof. If
the source skips steps, fill them in. Do not replace the source's route with a
different, heavier one.

## Before writing

Answer these for yourself. If you cannot answer the first two, read more of the source.

1. **The question.** What question does this result answer, in one sentence?
2. **The central idea.** Why is the answer what it is, in one sentence, without
   symbols? Everything in the explanation must serve this sentence.
3. **What the reader brings.** Calculus, linear algebra, ODEs and PDEs, basic
   mechanics, electromagnetism and thermodynamics are known. Field-specific
   vocabulary (rheology, OCT, KAM theory, whatever the paper is about) is not.
4. **The minimum new concepts.** Which concepts from the field are unavoidable?
   Introduce each one in plain words, with what it is for, before using it. Aim
   for at most two at level 2.
5. **Something concrete.** A number, a limiting case, a picture, a symmetry
   that can be seen, an analogy from everyday physics. Pick the one that makes
   the central idea obvious.

## Rules

These come from explanations the user found useless. Each rule is a failure
that already happened.

1. **Keep the source's notation.** Do not rename symbols (no "let a := Q/2"),
   do not introduce operators, families of functions or index conventions that
   the source does not use. New symbols: none at level 1, at most two at level 2,
   only when unavoidable at level 3, always defined in words first.
2. **No paper scaffolding.** No theorem, lemma, proposition, corollary or
   definition environments. No table of contents, no "Step 1 to Step 7" with
   cross-references, no "Result A/B/C", no proof flowcharts, no tables listing
   what is exact and what is approximate. Use prose with displayed equations.
3. **No heavy machinery for a simple point.** If a picture, a symmetry argument,
   a Taylor expansion or a one-line computation explains it, do not bring in
   complex derivatives, group theory, special functions or general theorems. If
   the source itself uses heavy machinery, say in plain words what that
   machinery does for the argument before showing it.
4. **Do not prove prerequisites.** Recall a standard fact in one sentence
   ("the sum of the N-th roots of unity is zero") instead of proving it.
5. **One route.** Give one explanation. Do not add a second proof "in Fourier
   space", a third "with complex numbers". If another route is genuinely
   illuminating, mention it in one sentence at the end.
6. **The idea comes first.** The central idea is stated within the first three
   sentences. The reader should be able to stop there and know the answer.
7. **Say why, not only what.** Every step says why it is taken ("we expand
   because the neighbours are far away compared to the size of the pair").
8. **Concrete before abstract.** Show the example or the limiting case early,
   then generalize.
9. **Short scope, not a disclaimer wall.** One short paragraph on where the
   result holds and what it does not say. Not a section.
10. **No verification tables.** Numerical checks belong to a verification note,
    not to an explanation. One number that illustrates the idea is welcome.

## Output

- One sentence outside the block, at most, saying what the block covers and its level.
- The explanation goes in a single ```` ```latex ```` block, as a fragment that
  compiles inside an `article` or `amsart` document with `amsmath` and
  `amssymb`. No preamble, no custom macros, no `\section` numbering unless the
  user asks (use `\paragraph{}` or plain text). No TikZ unless the user asks
  for a figure.
- Language: the user's language.
- After the block, at most one line offering the other levels, for example
  "¿Lo quieres más simple (nivel 1) o con la derivación completa (nivel 3)?".

## Self-check before sending

- [ ] Is the central idea in the first three sentences?
- [ ] Count the new symbols. Within the budget for the level?
- [ ] Any theorem-like environment, table of contents or step cross-references? Remove them.
- [ ] Is there one concrete example, number, limiting case or picture?
- [ ] Does every step say why it is taken?
- [ ] Would a strong physicist from another field follow level 1 or 2 without a pencil?
- [ ] Is it shorter and easier than the source passage it explains?

See `references/examples.md` for a bad and a good explanation of the same result.
