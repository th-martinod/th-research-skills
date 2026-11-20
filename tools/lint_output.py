#!/usr/bin/env python3
"""Mechanical checks on a skill's answer (the parts of a rubric a script can check).

Usage:
    python tools/lint_output.py --skill explain answer.md
    python tools/lint_output.py --skill critique answer.md

It checks only what can be checked mechanically: format, forbidden constructs and
semicolons in prose. Judgment criteria stay in each eval's rubric.
"""

from __future__ import annotations

import argparse
import re
import sys

THEOREM_ENVS = r"theorem|thm|lemma|lem|lema|proposition|prop|proposicion|corollary|cor|" \
               r"corolario|definition|defn|definicion|teorema"


def latex_blocks(text: str) -> list[str]:
    return re.findall(r"```latex\s*\n(.*?)```", text, flags=re.S)


def prose_only(text: str) -> str:
    """Remove code fences, math and LaTeX commands to leave prose."""
    text = re.sub(r"```(?!latex).*?```", " ", text, flags=re.S)
    text = re.sub(r"```latex\s*\n", "", text)
    text = text.replace("```", " ")
    text = re.sub(r"(?<!\\)%.*", " ", text)  # LaTeX comments
    text = re.sub(r"\\begin\{(tikzpicture|axis|pgfpicture)\}.*?\\end\{\1\}", " ",
                  text, flags=re.S)  # TikZ syntax uses semicolons
    text = re.sub(r"\\(usetikzlibrary|pgfplotsset|tikzset)\{.*?\}", " ", text, flags=re.S)
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    text = re.sub(r"\\\[.*?\\\]", " ", text, flags=re.S)
    text = re.sub(r"\\begin\{(equation|align|gather|multline)\*?\}.*?"
                  r"\\end\{\1\*?\}", " ", text, flags=re.S)
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = re.sub(r"\\\(.*?\\\)", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"&\w+;", " ", text)  # HTML entities
    return text


def check_common(text: str) -> list[str]:
    problems = []
    prose = prose_only(text)
    for m in re.finditer(r"[^\n]{0,30};[^\n]{0,30}", prose):
        problems.append(f"semicolon in prose: ...{m.group(0).strip()}...")
    return problems


def check_explain(text: str) -> list[str]:
    problems = check_common(text)
    blocks = latex_blocks(text)
    if len(blocks) != 1:
        problems.append(f"expected exactly one ```latex block, found {len(blocks)}")
    body = "\n".join(blocks)
    if re.search(r"\\begin\{(" + THEOREM_ENVS + r")\*?\}", body):
        problems.append("theorem-like environment found")
    if "\\tableofcontents" in body:
        problems.append("\\tableofcontents found")
    if re.search(r"\\(re)?newcommand|\\DeclareMathOperator|\\def\\", body):
        problems.append("custom macro definition found")
    if re.search(r"\\documentclass|\\begin\{document\}", body):
        problems.append("preamble found (the block must be a fragment)")
    outside = re.sub(r"```latex\s*\n.*?```", "", text, flags=re.S).strip()
    if len([ln for ln in outside.splitlines() if ln.strip()]) > 3:
        problems.append("more than three lines of text outside the LaTeX block")
    return problems


def check_critique(text: str) -> list[str]:
    problems = check_common(text)
    heads = {
        "verdict": r"veredicto|verdict",
        "critical": r"cr[ií]tic[oa]s?|critical",
        "major": r"mayor(es)?|major",
        "minor": r"menor(es)?|minor",
        "unverified": r"no (pude|se pudo) verificar|could not verify|sin verificar",
    }
    for name, pat in heads.items():
        if not re.search(pat, text, flags=re.I):
            problems.append(f"missing section: {name}")
    if re.search(r"you (might|may) (want to )?consider|podr[ií]as considerar", text, re.I):
        problems.append("hedging phrase found")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skill", required=True, choices=["explain", "critique", "common"])
    ap.add_argument("answer")
    args = ap.parse_args(argv)
    with open(args.answer, encoding="utf-8") as fh:
        text = fh.read()
    check = {"explain": check_explain, "critique": check_critique,
             "common": check_common}[args.skill]
    problems = check(text)
    for p in problems:
        print(f"FAIL: {p}")
    if not problems:
        print("OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
