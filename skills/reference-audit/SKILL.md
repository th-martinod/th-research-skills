---
name: reference-audit
description: Audit the references of a scientific manuscript from its .bib (a Zotero export) and its .tex. Checks that each reference exists and its metadata matches the DOI, finds duplicates, wrong or missing DOIs, damaged entries, retractions and dubious venues, classifies every citation by its role (load-bearing, data source, method, standard result, classic, comparison, novelty contrast, background...) and how critical it is, and checks that the critical ones actually support the claim they are cited for. Use when the user asks to check, verify, audit or validate references, citations or a bibliography. Never edits the .bib.
license: MIT
metadata:
  author: Thomas Martinod
  repository: https://github.com/th-martinod/th-research-skills
  version: 0.1.0
---

# reference-audit

A reference can be wrong in three different ways, and they need different checks:

1. **The entry is wrong.** The DOI points to another paper, the metadata is
   damaged, the entry is a duplicate, the paper was retracted.
2. **The citation is wrong.** The entry is fine but the paper does not say what
   the manuscript cites it for.
3. **A citation is missing.** A standard equation, method, dataset or closest
   prior work is used without a source.

This skill checks all three and says how much each problem matters, using the
role of each citation in the argument.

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

## The .bib is read-only

The `.bib` comes from Zotero ("Add item by identifier" with the DOI, then the
native Zotero import in Overleaf). Fields such as `language`, `url`, `urldate`
or `abstract` may or may not be present, and that is normal. **Do not report
missing optional fields as problems.** Do not edit the file. Every fix is an
instruction for Zotero: "re-import by DOI", "merge these two items", "correct
the title", "add this item by DOI 10.xxxx".

## Inputs

- The `.bib` (required).
- The `.tex` file or files (strongly recommended: without them the citation
  roles and claim checks cannot be done, only the entry checks).
- Optional: the supplementary `.tex`, the target journal.

## Procedure

### 1. Structural pass (offline, fast)

If Python is available, run the bundled script on the files, read-only:

```bash
python scripts/check_bib.py refs.bib --tex main.tex [--tex si.tex] --format md
```

It reports, per entry: duplicates (same DOI or same normalized title), missing
DOI, missing required fields for the entry type, damaged characters (encoding
errors such as `�`), suspicious titles (titles containing a URL, a journal
name, "collection", or that look like a container rather than a work), placeholder
authors (`others`, `et al.`), keys cited in the `.tex` but absent from the `.bib`,
and entries never cited. If Python is not available, do the same checks by reading
the file. See `references/checks.md` for each check and how to report it.

### 2. Metadata against the DOI (online)

For every entry with a DOI, fetch the registered metadata and compare title,
first author, year and venue. Use whatever the environment offers, in this order:

1. `python scripts/check_bib.py refs.bib --online` (uses the Crossref REST API,
   needs network access to `api.crossref.org`).
2. A web-fetch tool on `https://api.crossref.org/works/<DOI>`.
3. A web-fetch tool on `https://doi.org/<DOI>` or a search engine.

A title mismatch means the DOI belongs to another work: this is the most
dangerous error, because the reference looks fine in the PDF but points
readers to the wrong paper. A Zotero "Add by identifier" with a mistyped DOI
produces exactly this, and also produces entries that have nothing to do with
the manuscript's field. Flag entries whose topic is unrelated to the manuscript.

For entries without a DOI, search Crossref by title and author and propose the
DOI only if title, authors and year all match. Otherwise say "no DOI found".

If no network access is available, say so once, list which checks were skipped,
and give the user the `--online` command to run locally.

### 3. Status of the work

- **Retractions and corrections.** Crossref records them as updates
  (`update-to` on the notice, `updated-by` or `relation` on the work). Also
  search "<title> retraction" when the paper is load-bearing.
- **Preprint vs published.** If an arXiv or other preprint is cited and a
  published version exists, flag it.
- **Venue.** Flag possible predatory or low-quality venues as a *flag*, never as
  a verdict: unknown publisher, journal not indexed, very broad scope, recent
  ISSN with huge output. Say what was checked.

### 4. Classify every citation in context

Find every `\cite`-like command in the `.tex` (`\cite`, `\citep`, `\citet`,
`\citealp`, `\autocite`, `\parencite`, `\textcite`, `\nocite`, with optional
arguments and several keys). For each occurrence read the sentence and decide:

- **Role**, from the taxonomy in `references/citation-roles.md`: load-bearing,
  data source, method or tool, standard result, classic or priority,
  comparison or benchmark, novelty contrast, supporting evidence, background,
  pointer, plus the modifiers self-citation, secondary source and preprint.
- **Criticality**, from the role and from what the sentence depends on:
  critical, important, supportive or peripheral.

A key cited several times can have several roles. Use the highest criticality.

### 5. Check that critical citations support their claim

For every critical citation, and for important ones when time allows:

1. State the exact claim the manuscript attributes to the source.
2. Read the source: the abstract at least, and the relevant section when
   accessible (arXiv, publisher page, open-access copy, the user's PDF).
3. Verdict: **supported**, **partially supported** (the source says something
   weaker, narrower or under other assumptions), **not supported**, or **could
   not verify** (no access). Say what was read.
4. For data and parameter values, check the number and its units in the source.
5. For classics, check that the cited work actually contains the result (results
   are often attributed to the wrong classic, or to a textbook that only repeats them).

6. Check every attribution of a specific item (an equation, a value, a figure, a
   condition of validity), not only the general claim: find where in the source it
   appears and report the equation, table or page. If only the abstract was read,
   say "abstract only" next to the verdict.

Never claim a source supports something you did not read. "Could not verify"
is an honest and useful answer.

### 6. Missing citations

Scan the `.tex` for things that need a source and do not have one: governing
equations, Green's functions, standard transforms or summation methods,
closures, theorems, numerical methods and their parameters, software,
datasets, numerical constants, and the closest prior work when novelty is
claimed. For each one, propose a source **with a DOI that you verified**, and
the placeholder `\cite{}` to paste. If no source was verified, say "needs a
source" without naming one.

## Output (in the chat)

In the user's language:

```
**Summary.** N entries, M cited in the text. X problems that must be fixed before submission. One sentence on the worst one.

### Must fix
1. **key** (role, criticality). The problem. *Why it matters.* *What to do in Zotero / in the text.*

### Metadata to correct in Zotero
- **key**: field, current value, registered value, source of the registered value.

### Claims not supported or only partially supported
- **key** cited for "<claim>" (location). What the source actually says. Suggested action.

### Missing citations
- Location, what needs a source, proposed reference with DOI (verified), placeholder.

### Citation map
Table of critical and important citations: key, role, criticality, where, verdict.

### Not checked
- What could not be verified and why. Commands the user can run locally.
```

Order "Must fix" by criticality of the citation and by severity of the problem.
A wrong DOI on a load-bearing citation comes before a duplicate background entry.
