# Evaluations

Each skill is tested on cases with a known answer. A case is a folder with:

- the input files (a manuscript, a `.bib`, a `.tex`),
- `prompt.md` or a prompt line in `expected.md`: what to ask,
- `expected.md`: the answer key or rubric, with a pass criterion.

## Public cases (`public/`)

Synthetic material with planted problems. Safe to publish, safe to share.

| Case | Skill | What it tests |
|---|---|---|
| `public/critique/` | critique | Sign error caught by physical sense, conclusion drawn from round-off noise, unstated hypothesis contradicting the title, overclaims, undefined symbol, dimension error, inconsistent color convention. |
| `public/reference-audit/` | reference-audit | DOI pointing to another work, duplicates, encoding damage, placeholder authors, URL in a title, key missing from the `.bib`, a citation that does not support its claim, standard results and methods without a source. |
| `public/explain/` | explain | Level 1 and 2 explanation of the optical theorem against a rubric. |

## Private cases (`private/`, ignored by git)

Real material is the best test, but unpublished manuscripts, referee reports and
working bibliographies must not be published. Put them in `evals/private/<skill>/<case>/`
with the same layout. Git ignores that folder.

## How to run a case

1. Start a fresh session with the skill installed.
2. Give it the prompt and the input files. Do not give it `expected.md`.
3. Save the answer in `evals/runs/<date>/<case>.md` (also ignored by git).
4. Mechanical checks: `python tools/lint_output.py --skill <skill> <answer>`.
5. Score the answer against `expected.md`. Record the score and the version of the skill.

For `reference-audit`, also check that the `.bib` is byte-identical before and after:

```bash
sha256sum refs.bib   # before and after, must match
```

When a skill changes, rerun all its cases and compare with the previous scores.
A change that fixes one case and breaks another is not an improvement.
