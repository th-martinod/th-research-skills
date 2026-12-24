"""Structural tests for th-research-skills. Run with `python -m pytest`."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILLS = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
PUBLIC = ROOT / "evals" / "public"


def load(name: str, path: pathlib.Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


check_bib = load("check_bib", ROOT / "skills/reference-audit/scripts/check_bib.py")
lint = load("lint_output", ROOT / "tools/lint_output.py")


def frontmatter(path: pathlib.Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert m, f"{path} has no YAML frontmatter"
    fields = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"([a-z_]+):\s*(.*)", line)
        if mm and not line.startswith(" "):
            fields[mm.group(1)] = mm.group(2).strip()
    return fields


# ---------------------------------------------------------------- skills


def test_there_are_skills():
    assert {p.name for p in SKILLS} >= {"critique", "reference-audit", "explain", "idea-check",
                                        "physics-check", "math-check", "tikz-figures",
                                        "humanize", "companion"}


@pytest.mark.parametrize("skill", SKILLS, ids=lambda p: p.name)
def test_frontmatter(skill):
    fm = frontmatter(skill / "SKILL.md")
    assert fm["name"] == skill.name
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fm["name"])
    assert len(fm["name"]) <= 64
    assert "claude" not in fm["name"] and "anthropic" not in fm["name"]
    assert 50 < len(fm["description"]) <= 1024
    assert "<" not in fm["description"] and ">" not in fm["description"]


@pytest.mark.parametrize("skill", SKILLS, ids=lambda p: p.name)
def test_referenced_files_exist(skill):
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    for ref in re.findall(r"`((?:references|scripts)/[^`\s]+)`", text):
        assert (skill / ref).exists(), f"{skill.name}: missing {ref}"


def test_conventions_in_sync():
    r = subprocess.run([sys.executable, str(ROOT / "tools/sync_conventions.py"), "--check"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_plugin_manifest():
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    assert plugin["name"] == "th-research-skills"
    assert market["plugins"][0]["name"] == plugin["name"]
    assert plugin["version"] == market["plugins"][0]["version"]


# ---------------------------------------------------------------- check_bib parser


def test_parser_edge_cases():
    text = r"""
    @comment{ignore me @article{nope, title={x}} }
    @string{jfm = "Journal of Fluid Mechanics"}
    @article{a1,
      title = {A {Nested} {B}race {\textit{title}}},
      journal = jfm,
      author = "Doe, J. and {Smith and Sons}",
      year = 1999,
      note = "part one" # " and two",
    }
    @book(b2, title={Parenthesized}, publisher={P}, author={X, Y}, year={2000})
    """
    entries = {e.key: e for e in check_bib.parse_bib(text)}
    assert set(entries) == {"a1", "b2"}
    a1 = entries["a1"]
    assert a1.get("journal") == "Journal of Fluid Mechanics"
    assert a1.get("year") == "1999"
    assert a1.get("note") == "part one and two"
    assert check_bib.split_authors(a1.get("author")) == ["Doe, J.", "{Smith and Sons}"]
    assert entries["b2"].type == "book"


def test_citation_extraction():
    tex = r"""
    See \cite{a,b} and \citet[p.~3]{c}, \parencite[see][]{d}. % \cite{commented}
    \nocite{*} 100\% \autocite{e}
    """
    keys = [c["key"] for c in check_bib.find_citations(tex)]
    assert keys == ["a", "b", "c", "d", "e"]


def test_title_similarity():
    assert check_bib.title_similarity(
        "Information {Theory} and {Statistical} {Mechanics}",
        "Information Theory and Statistical Mechanics") == 1.0
    assert check_bib.title_similarity(
        "On the periodic fundamental solutions of the Stokes equations",
        "The Multiple Scattering of Waves. I. General Theory") < 0.6


# ---------------------------------------------------------------- check_bib on the public fixture


def run_fixture():
    bib = PUBLIC / "reference-audit/refs.bib"
    tex = PUBLIC / "reference-audit/main.tex"
    before = hashlib.sha256(bib.read_bytes()).hexdigest()
    entries = check_bib.parse_bib(bib.read_text(encoding="utf-8"))
    findings = check_bib.check_entries(entries)
    findings += check_bib.check_tex(entries, check_bib.find_citations(
        tex.read_text(encoding="utf-8"), "main.tex"))
    after = hashlib.sha256(bib.read_bytes()).hexdigest()
    return findings, before, after


def test_fixture_offline_findings():
    findings, _, _ = run_fixture()
    got = {(f.code, f.key) for f in findings}
    expected = {
        ("DUPLICATE_DOI", "jaynes_information_1957"),
        ("DUPLICATE_DOI", "jaynes_information_1957-1"),
        ("DUPLICATE_DOI", "hasimoto_periodic_1959"),
        ("DUPLICATE_DOI", "foldy_multiple_1945"),
        ("ENCODING", "schrodinger_quantisierung_1926"),
        ("PLACEHOLDER_AUTHOR", "virtanen_scipy_2020"),
        ("SUSPICIOUS_TITLE", "lecture_notes_2020"),
        ("TYPE_MISMATCH", "lecture_notes_2020"),
        ("NO_DOI", "lecture_notes_2020"),
        ("CITED_NOT_IN_BIB", "born_1926"),
        ("NOT_CITED", "unused_entry_2001"),
        ("NOT_CITED", "foldy_multiple_1945"),
    }
    assert expected <= got, expected - got


def test_fixture_no_false_positives_on_clean_entry():
    findings, _, _ = run_fixture()
    assert not [f for f in findings if f.key == "jaynes_information_1957"
                and f.code not in {"DUPLICATE_DOI"}]


def test_bib_is_never_modified():
    _, before, after = run_fixture()
    assert before == after
    src = (ROOT / "skills/reference-audit/scripts/check_bib.py").read_text()
    assert not re.search(r"open\([^)]*['\"][wa]", src), "the script must not write files"


def test_cli_runs(tmp_path):
    r = subprocess.run([sys.executable, str(ROOT / "skills/reference-audit/scripts/check_bib.py"),
                        str(PUBLIC / "reference-audit/refs.bib"), "--tex",
                        str(PUBLIC / "reference-audit/main.tex"), "--format", "json"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    assert data["entries"] == 8 and data["online"] is False


# ---------------------------------------------------------------- online logic with a fake registry


FOLDY = {"title": ["The Multiple Scattering of Waves. I. General Theory of Isotropic "
                   "Scattering by Randomly Distributed Scatterers"],
         "author": [{"family": "Foldy", "given": "Leslie L."}],
         "issued": {"date-parts": [[1945, 2]]}}


def fake_fetch(url: str):
    if "api.crossref.org/works/10.1103/physrev.67.107" in url.lower():
        return {"message": FOLDY}
    if "api.crossref.org/works/10.9999/retracted" in url:
        return {"message": {"title": ["A retracted study"],
                            "author": [{"family": "Roe"}],
                            "issued": {"date-parts": [[2010]]},
                            "updated-by": [{"type": "retraction", "DOI": "10.9999/notice"}]}}
    if "api.crossref.org/works?" in url:
        return {"message": {"items": [{"DOI": "10.1234/found",
                                       "title": ["An entry that is never cited"],
                                       "author": [{"family": "Roe"}],
                                       "issued": {"date-parts": [[2001]]}}]}}
    return None  # everything else: 404 in Crossref and DataCite


def test_online_title_mismatch_and_not_found():
    entries = check_bib.parse_bib((PUBLIC / "reference-audit/refs.bib").read_text())
    findings = check_bib.check_online(entries, fetch=fake_fetch, delay=0)
    got = {(f.code, f.key) for f in findings}
    assert ("TITLE_MISMATCH", "hasimoto_periodic_1959") in got
    assert ("TITLE_MISMATCH", "foldy_multiple_1945") not in got
    assert ("DOI_NOT_FOUND", "jaynes_information_1957") in got  # fake registry knows nothing
    assert ("DOI_CANDIDATE", "unused_entry_2001") in got


def test_online_retraction():
    e = check_bib.Entry("article", "r", {"title": "A retracted study", "author": "Roe, R.",
                                         "year": "2010", "doi": "10.9999/retracted"}, 1)
    codes = {f.code for f in check_bib.check_online([e], fetch=fake_fetch, delay=0)}
    assert codes == {"RETRACTED"}


# ---------------------------------------------------------------- output linter


def test_lint_good_explanation_passes(tmp_path):
    examples = (ROOT / "skills/explain/references/examples.md").read_text(encoding="utf-8")
    blocks = re.findall(r"```latex\n.*?```", examples, re.S)
    assert len(blocks) == 2
    for block in blocks:
        answer = tmp_path / "a.md"
        answer.write_text("Nivel 2.\n\n" + block + "\n", encoding="utf-8")
        assert lint.check_explain(answer.read_text()) == []


def test_lint_bad_explanation_fails():
    bad = "Intro; more intro.\n```latex\n\\begin{lema}x\\end{lema}\n\\newcommand{\\a}{b}\n```\n"
    problems = lint.check_explain(bad)
    assert any("semicolon" in p for p in problems)
    assert any("theorem" in p for p in problems)
    assert any("macro" in p for p in problems)


def test_lint_ignores_semicolons_in_math_and_tikz():
    ok = ("```latex\nSea $f(x;\\theta)$ y \\[ g(a;b) \\]\n"
          "\\begin{tikzpicture}\\draw (0,0)--(1,1);\\end{tikzpicture}\n"
          "% comment; with semicolon\n```\n")
    assert lint.check_explain(ok) == []
