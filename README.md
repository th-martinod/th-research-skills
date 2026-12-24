# th-research-skills

An open, replicable set of agent skills for doing research with AI in
**physics, applied mathematics and engineering**. The skills follow the open
Agent Skills format (one folder with a `SKILL.md` per skill), so they work in
Claude, Claude Code and any other agent that reads that format. Claude is the
main target.

Each skill encodes one research habit as explicit, inspectable instructions,
with evaluation cases that anyone can rerun.

| Skill | What it does |
|---|---|
| [`critique`](skills/critique/SKILL.md) | Referee-style critique of a paper, section, proof, derivation or figure. Dry and direct, a prioritized list of problems in the chat, each with location, why it matters and what would settle it. Hypotheses, scope and physical sense are checked explicitly. |
| [`reference-audit`](skills/reference-audit/SKILL.md) | Audits a `.bib` (Zotero export, never modified) against the `.tex`: wrong or missing DOIs, duplicates, damaged entries, retractions, citations that do not support their claim, missing citations. Classifies each citation by role (load-bearing, data source, method, standard result, comparison, novelty contrast, ...) and criticality. Includes a dependency-free checker script. |
| [`explain`](skills/explain/SKILL.md) | Explains a result or paper from outside your specialty at three levels (idea, mechanism, full derivation). Keeps the source's notation, no theorem scaffolding, concrete examples first. Output as a LaTeX fragment. |
| [`idea-check`](skills/idea-check/SKILL.md) | Does the manuscript or plan answer its own question? Drift, surplus work, missing results, overreach. No algebra. |
| [`physics-check`](skills/physics-check/SKILL.md) | Mechanism in words, signs, limits, symmetries, magnitudes, conservation, realism of hypotheses. Returns a verdict, never edits. |
| [`math-check`](skills/math-check/SKILL.md) | Independent rederivation, units, SymPy, limits, convergence, independent tests. Returns a verdict, never edits. |
| [`tikz-figures`](skills/tikz-figures/SKILL.md) | TikZ schematics, compiled and inspected as images. |
| [`humanize`](skills/humanize/SKILL.md) | Plain, direct prose with the meaning unchanged. |
| [`companion`](skills/companion/SKILL.md) | Explained version of a paper with every derivation step. |

## Install

**Claude Code**

```
/plugin marketplace add th-martinod/th-research-skills
/plugin install th-research-skills@th-research-skills
```

**Any agent that reads Agent Skills** (Claude Code, Codex, Cursor, Gemini CLI, ...)

```bash
npx skills add th-martinod/th-research-skills
```

or copy the folders by hand:

```bash
git clone https://github.com/th-martinod/th-research-skills.git
cp -r th-research-skills/skills/* ~/.claude/skills/     # or ~/.codex/skills, ~/.cursor/skills
```

**Claude apps.** Zip a skill folder (for example `skills/critique`) and upload
it as a custom skill in Claude's settings.

## Use

Just ask. The skills trigger from their descriptions:

- "Critica esta sección" / "Review this proof as a referee would"
- "Revisa las referencias de este artículo" (attach the `.bib` and the `.tex`)
- "Explícame este resultado, nivel 1" / "Walk me through this derivation, level 3"

The reference checker also runs on its own:

```bash
python skills/reference-audit/scripts/check_bib.py refs.bib --tex main.tex
python skills/reference-audit/scripts/check_bib.py refs.bib --tex main.tex --online   # Crossref + DataCite
```

## Design principles

1. **Explicit over implicit.** Every rule is written in the skill, not left to the model's taste.
2. **Shared house conventions.** [`CONVENTIONS.md`](CONVENTIONS.md) holds the rules every
   skill obeys (no invented references, explicit hypotheses, the `.bib` is read-only, ...).
   `tools/sync_conventions.py` copies them into each skill so every skill can be installed alone.
3. **Human in the loop.** The skills review, check and explain. They do not write
   papers on their own and they never edit the author's sources (the `.bib` in particular).
4. **Replicable.** Each skill has evaluation cases with known answers in [`evals/`](evals/),
   mechanical checks in `tools/lint_output.py`, and a test suite (`python -m pytest`).
   Releases are versioned (see [`CHANGELOG.md`](CHANGELOG.md)).

## Evaluate

See [`evals/README.md`](evals/README.md). Public cases are synthetic and have
planted problems with an answer key. Private cases (your own unpublished
manuscripts) go in `evals/private/`, which git ignores.

## Roadmap

Planned skills, in no particular order: TikZ figures, writing humanizer
calibrated on the author's own texts, formalization of informal statements,
Lean 4 formalization (with `lean-lsp-mcp`), and a family of scientific-computing
skills (symbolic derivation with SymPy, stiff ODEs, finite differences and
finite elements, verification suites with pytest, reproducibility).

## Cite

See [`CITATION.cff`](CITATION.cff). Releases are meant to be archived on Zenodo
(GitHub integration), so that each version gets its own DOI.

## License

MIT. See [`LICENSE`](LICENSE).

---

### En español

Un conjunto abierto y replicable de skills para investigar con IA en física,
matemáticas aplicadas e ingeniería. Las skills están escritas en inglés para
que cualquiera pueda usarlas, pero responden en el idioma en que se les hable.
