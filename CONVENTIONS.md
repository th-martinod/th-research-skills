# House conventions

These rules apply to every skill in this repository. The block between the
markers below is copied verbatim into each `skills/*/SKILL.md` by
`tools/sync_conventions.py`, so every skill stays self-contained (a skill can be
installed alone) while all of them obey the same rules. Edit the block here,
then run `python tools/sync_conventions.py`. The test suite fails if any skill
drifts from this file.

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

## Notes for humans

- The user's figure style for Python plots: one figure per quantity (no subplots
  or insets), black, blue and red, `legend(loc="best")`, Latin Modern Math.
  Skills that produce figures will read this section.
- Bibliographies come from the native Zotero import in Overleaf. Fields such as
  `language`, `url` or `urldate` may or may not be present, because entries are
  created with Zotero's "Add item by identifier" (DOI wand) and are not edited by hand.
