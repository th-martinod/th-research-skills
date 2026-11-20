#!/usr/bin/env python3
"""Read-only audit of a BibTeX file (a Zotero export) and the .tex that cites it.

The .bib is opened read-only and is never modified. Every finding is an
instruction for Zotero or for the .tex, never a rewritten .bib.

Usage
-----
    python check_bib.py refs.bib [--tex main.tex ...] [--online] [--format md|json]

Offline checks need only the Python standard library. ``--online`` queries the
Crossref REST API (https://api.crossref.org) and, for DOIs Crossref does not
know, the DataCite API. Set the environment variable ``CROSSREF_MAILTO`` to your
e-mail to use Crossref's polite pool.

Exit status is 0, or 1 with ``--strict`` when an error-level finding exists.
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass, field
from typing import Callable, Iterable

__version__ = "0.1.0"

# --------------------------------------------------------------------------
# Data structures
# --------------------------------------------------------------------------


@dataclass
class Entry:
    type: str
    key: str
    fields: dict[str, str]
    line: int

    def get(self, name: str, default: str = "") -> str:
        return self.fields.get(name, default)


@dataclass
class Finding:
    code: str
    severity: str  # "E" error, "W" warning, "I" information
    key: str
    message: str
    details: dict = field(default_factory=dict)


# --------------------------------------------------------------------------
# BibTeX parser (tolerant, no dependencies)
# --------------------------------------------------------------------------

_SKIP_TYPES = {"comment", "preamble"}


def parse_bib(text: str) -> list[Entry]:
    """Parse BibTeX text into entries. Unknown syntax is skipped, not fatal."""
    entries: list[Entry] = []
    strings: dict[str, str] = {}
    i, n = 0, len(text)
    while True:
        at = text.find("@", i)
        if at < 0:
            break
        m = re.match(r"@\s*([A-Za-z]+)\s*([({])", text[at:])
        if not m:
            i = at + 1
            continue
        etype = m.group(1).lower()
        open_ch = m.group(2)
        close_ch = "}" if open_ch == "{" else ")"
        body_start = at + m.end()
        body_end = _find_matching(text, body_start - 1, open_ch, close_ch)
        if body_end < 0:
            break
        body = text[body_start:body_end]
        line = text.count("\n", 0, at) + 1
        i = body_end + 1
        if etype in _SKIP_TYPES:
            continue
        if etype == "string":
            for name, value in _parse_fields(body, strings):
                strings[name] = value
            continue
        comma = body.find(",")
        if comma < 0:
            entries.append(Entry(etype, body.strip(), {}, line))
            continue
        key = body[:comma].strip()
        fields = dict(_parse_fields(body[comma + 1 :], strings))
        entries.append(Entry(etype, key, fields, line))
    return entries


def _find_matching(text: str, start: int, open_ch: str, close_ch: str) -> int:
    depth = 0
    in_quote = False
    for j in range(start, len(text)):
        c = text[j]
        if c == '"' and open_ch == "(" and depth == 1:
            in_quote = not in_quote
        if in_quote:
            continue
        if c == "{" or (c == open_ch and open_ch == "("):
            depth += 1
        elif c == "}" or (c == close_ch and close_ch == ")"):
            depth -= 1
            if depth == 0:
                return j
    return -1


def _parse_fields(body: str, strings: dict[str, str]) -> Iterable[tuple[str, str]]:
    j, n = 0, len(body)
    while j < n:
        m = re.compile(r"\s*,?\s*([A-Za-z][\w\-:.+]*)\s*=\s*").match(body, j)
        if not m:
            break
        name = m.group(1).lower()
        j = m.end()
        parts: list[str] = []
        while j < n:
            c = body[j]
            if c == "{":
                end = _find_matching(body, j, "{", "}")
                if end < 0:
                    end = n - 1
                parts.append(body[j + 1 : end])
                j = end + 1
            elif c == '"':
                k, depth = j + 1, 0
                while k < n:
                    if body[k] == "{":
                        depth += 1
                    elif body[k] == "}":
                        depth -= 1
                    elif body[k] == '"' and depth == 0:
                        break
                    k += 1
                parts.append(body[j + 1 : k])
                j = k + 1
            else:
                mm = re.compile(r"[^,#}\s]+").match(body, j)
                if not mm:
                    break
                tok = mm.group(0)
                parts.append(strings.get(tok.lower(), tok))
                j = mm.end()
            ws = re.compile(r"\s*#\s*").match(body, j)
            if ws and ws.end() > j and "#" in ws.group(0):
                j = ws.end()
                continue
            break
        yield name, "".join(parts).strip()
        k = body.find(",", j)
        if k < 0:
            break
        j = k + 1


# --------------------------------------------------------------------------
# Text normalization helpers
# --------------------------------------------------------------------------

_LATEX_CMD = re.compile(r"\\[A-Za-z]+\*?\s*")
_LATEX_ACCENT = re.compile(r"\\[`'^\"~=.uvHtcdbrk]\s*\{?([A-Za-z])\}?")


def strip_latex(s: str) -> str:
    s = _LATEX_ACCENT.sub(r"\1", s)
    s = s.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")
    s = _LATEX_CMD.sub(" ", s)
    s = s.replace("{", "").replace("}", "").replace("$", "")
    s = s.replace("--", "-").replace("~", " ")
    return re.sub(r"\s+", " ", s).strip()


def normalize_title(s: str) -> str:
    s = strip_latex(s)
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"<[^>]+>", " ", s)  # Crossref titles may carry <i>, <sub>
    s = re.sub(r"[^0-9a-zA-Z]+", " ", s).lower()
    return re.sub(r"\s+", " ", s).strip()


def normalize_doi(doi: str) -> str:
    doi = doi.strip()
    doi = re.sub(r"^(https?://)?(dx\.)?doi\.org/", "", doi, flags=re.I)
    doi = re.sub(r"^doi:\s*", "", doi, flags=re.I)
    return doi.strip().lower()


def title_similarity(a: str, b: str) -> float:
    na, nb = normalize_title(a), normalize_title(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    ratio = difflib.SequenceMatcher(None, na, nb).ratio()
    # Subtitles: one title is the main part of the other.
    shorter, longer = sorted((na, nb), key=len)
    if len(shorter) >= 20 and longer.startswith(shorter):
        ratio = max(ratio, 0.9)
    return ratio


def split_authors(author_field: str) -> list[str]:
    parts, depth, cur = [], 0, []
    tokens = re.split(r"(\{|\}|\s+and\s+)", author_field)
    for tok in tokens:
        if tok == "{":
            depth += 1
        elif tok == "}":
            depth -= 1
        if depth == 0 and re.fullmatch(r"\s+and\s+", tok or ""):
            parts.append("".join(cur).strip())
            cur = []
        else:
            cur.append(tok)
    if cur:
        parts.append("".join(cur).strip())
    return [p for p in parts if p]


def family_name(author: str) -> str:
    a = strip_latex(author)
    if "," in a:
        fam = a.split(",", 1)[0]
    else:
        words = a.split()
        fam = words[-1] if words else ""
    return normalize_title(fam)


# --------------------------------------------------------------------------
# Offline checks
# --------------------------------------------------------------------------

REQUIRED = {
    "article": [("author",), ("title",), ("journal", "journaltitle"), ("year", "date")],
    "book": [("author", "editor"), ("title",), ("publisher",), ("year", "date")],
    "inbook": [("author", "editor"), ("title",), ("publisher",), ("year", "date")],
    "incollection": [("author",), ("title",), ("booktitle",), ("year", "date")],
    "inproceedings": [("author",), ("title",), ("booktitle",), ("year", "date")],
    "phdthesis": [("author",), ("title",), ("school", "institution"), ("year", "date")],
    "mastersthesis": [("author",), ("title",), ("school", "institution"), ("year", "date")],
    "misc": [("title",), ("year", "date")],
}
DOI_EXPECTED = {"article", "book", "inbook", "incollection", "inproceedings"}

URL_IN_TEXT = re.compile(r"(https?://|www\.|\.(com|org|net|edu)/)", re.I)
CONTAINER_TITLE = re.compile(
    r"(\bcollections?\s+of\b|^\s*(the\s+)?(proceedings|journal|annals|transactions|"
    r"comptes rendus|bulletin)\b)",
    re.I,
)
MOJIBAKE = re.compile("[\u00c2\u00c3][\u0080-\u00bf]")


def check_entries(entries: list[Entry]) -> list[Finding]:
    out: list[Finding] = []
    by_doi: dict[str, list[str]] = {}
    by_title: dict[str, list[str]] = {}
    for e in entries:
        doi = normalize_doi(e.get("doi"))
        if doi:
            by_doi.setdefault(doi, []).append(e.key)
        nt = normalize_title(e.get("title"))
        if len(nt) > 15:
            by_title.setdefault(nt, []).append(e.key)

        # Required fields
        for alts in REQUIRED.get(e.type, []):
            if e.type == "incollection" and alts == ("booktitle",):
                continue  # reported as TYPE_MISMATCH below
            if not any(e.get(a).strip() for a in alts):
                out.append(Finding("MISSING_FIELD", "W", e.key,
                                   f"@{e.type} has no '{'/'.join(alts)}'.",
                                   {"field": alts[0]}))

        # DOI
        if e.type in DOI_EXPECTED and not doi:
            out.append(Finding("NO_DOI", "W", e.key,
                               "No DOI. Find it and re-import by identifier, or confirm "
                               "the work has none (very old works, some books)."))

        # Encoding damage
        for name, value in e.fields.items():
            if "\ufffd" in value or MOJIBAKE.search(value):
                out.append(Finding("ENCODING", "E", e.key,
                                   f"Damaged characters in '{name}': {value[:80]!r}.",
                                   {"field": name}))

        # Title checks
        title = e.get("title")
        plain = strip_latex(title)
        if title:
            if URL_IN_TEXT.search(title):
                out.append(Finding("SUSPICIOUS_TITLE", "E", e.key,
                                   "The title contains a URL. The entry probably holds a "
                                   "container or web page, not the work.",
                                   {"title": plain}))
            elif CONTAINER_TITLE.search(plain):
                out.append(Finding("SUSPICIOUS_TITLE", "E", e.key,
                                   "The title looks like a container (journal, collection, "
                                   "proceedings), not a work.", {"title": plain}))
            letters = [c for c in plain if c.isalpha()]
            if len(letters) > 12 and sum(c.isupper() for c in letters) / len(letters) > 0.9:
                out.append(Finding("SUSPICIOUS_TITLE", "W", e.key,
                                   "Title is all in capitals.", {"title": plain}))
            if len(plain.split()) < 2 and e.type != "misc":
                out.append(Finding("SUSPICIOUS_TITLE", "W", e.key,
                                   "Title is a single word.", {"title": plain}))
            journal = e.get("journal") or e.get("booktitle")
            if journal and normalize_title(journal) == normalize_title(title):
                out.append(Finding("SUSPICIOUS_TITLE", "E", e.key,
                                   "Title is identical to the journal or book title."))

        # Authors
        author = e.get("author")
        if "author" in e.fields:
            names = split_authors(author)
            lowered = [strip_latex(a).lower() for a in names]
            if not names:
                out.append(Finding("PLACEHOLDER_AUTHOR", "E", e.key, "Empty author field."))
            if re.search(r"\{\s*others\s*\}", author):
                out.append(Finding("PLACEHOLDER_AUTHOR", "E", e.key,
                                   "Author list contains '{others}' as a literal name. It "
                                   "prints the word 'others'. Complete the author list."))
            elif "others" in lowered:
                out.append(Finding("PLACEHOLDER_AUTHOR", "W", e.key,
                                   "Author list truncated with 'and others'. Most journals "
                                   "want the full list in the bibliography."))
            if any(a in {"et al", "et al.", "anonymous", "anon", "unknown"} for a in lowered):
                out.append(Finding("PLACEHOLDER_AUTHOR", "E", e.key,
                                   "Placeholder author name."))

        # Type mismatches
        if e.type == "incollection" and not e.get("booktitle"):
            out.append(Finding("TYPE_MISMATCH", "W", e.key,
                               "@incollection without booktitle. If this is a whole book "
                               "use the type 'Book' in Zotero, if it is a chapter add the "
                               "book title."))
        if e.type == "misc" and e.get("journal") and doi:
            out.append(Finding("TYPE_MISMATCH", "W", e.key,
                               "@misc with a journal and a DOI. Probably a journal article."))

        url = e.get("url").lower()
        if url and doi:
            if "arxiv.org" in url and not doi.startswith("10.48550"):
                out.append(Finding("URL_DOI_MISMATCH", "W", e.key,
                                   "URL points to arXiv but the DOI is a journal DOI. "
                                   "Check which version is cited."))

    for doi, keys in by_doi.items():
        if len(keys) > 1:
            for k in keys:
                out.append(Finding("DUPLICATE_DOI", "E", k,
                                   f"Same DOI as {', '.join(x for x in keys if x != k)}. "
                                   "Merge the items in Zotero.", {"doi": doi, "keys": keys}))
    for nt, keys in by_title.items():
        if len(keys) > 1:
            dois = {normalize_doi(next(e for e in entries if e.key == k).get("doi"))
                    for k in keys}
            if len(dois - {""}) > 1:
                continue  # same title, different DOIs: probably different works
            if any(f.code == "DUPLICATE_DOI" and f.key in keys for f in out):
                continue
            for k in keys:
                out.append(Finding("DUPLICATE_TITLE", "W", k,
                                   f"Same title as {', '.join(x for x in keys if x != k)}.",
                                   {"keys": keys}))
    return out


# --------------------------------------------------------------------------
# .tex cross-reference
# --------------------------------------------------------------------------

CITE_RE = re.compile(
    r"\\([A-Za-z]*cite[A-Za-z]*)\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^}]*)\}"
)


def strip_tex_comments(text: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in text.splitlines())


def find_citations(tex: str, source: str = "") -> list[dict]:
    tex = strip_tex_comments(tex)
    out = []
    for m in CITE_RE.finditer(tex):
        line = tex.count("\n", 0, m.start()) + 1
        for key in m.group(2).split(","):
            key = key.strip()
            if key and key != "*":
                out.append({"key": key, "command": m.group(1), "line": line,
                            "source": source})
    return out


def check_tex(entries: list[Entry], citations: list[dict]) -> list[Finding]:
    keys = {e.key for e in entries}
    cited = {c["key"] for c in citations}
    out: list[Finding] = []
    for k in sorted(cited - keys):
        where = [f"{c['source']}:{c['line']}" for c in citations if c["key"] == k]
        out.append(Finding("CITED_NOT_IN_BIB", "E", k,
                           f"Cited in the .tex ({', '.join(where[:5])}) but not in the .bib. "
                           "Prints as [?].", {"locations": where}))
    for k in sorted(keys - cited):
        out.append(Finding("NOT_CITED", "I", k, "Never cited in the .tex files given."))
    return out


# --------------------------------------------------------------------------
# Online checks (Crossref, DataCite)
# --------------------------------------------------------------------------

Fetcher = Callable[[str], "dict | None"]


def http_json(url: str, timeout: float = 20.0) -> dict | None:
    mailto = os.environ.get("CROSSREF_MAILTO", "")
    ua = f"th-research-skills/{__version__} (https://github.com/th-martinod/th-research-skills"
    ua += f"; mailto:{mailto})" if mailto else ")"
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return json.load(r)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def crossref_work(doi: str, fetch: Fetcher = http_json) -> dict | None:
    data = fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/"))
    return data.get("message") if data else None


def datacite_work(doi: str, fetch: Fetcher = http_json) -> dict | None:
    data = fetch("https://api.datacite.org/dois/" + urllib.parse.quote(doi, safe="/"))
    if not data:
        return None
    attrs = data.get("data", {}).get("attributes", {})
    return {
        "title": [t.get("title", "") for t in attrs.get("titles", [])[:1]],
        "author": [{"family": c.get("familyName") or c.get("name", "")}
                   for c in attrs.get("creators", [])],
        "issued": {"date-parts": [[attrs.get("publicationYear")]]},
        "container-title": [attrs.get("publisher", "")],
        "_source": "datacite",
    }


def registered_year(msg: dict) -> int | None:
    for k in ("published-print", "published-online", "issued", "published", "created"):
        parts = msg.get(k, {}).get("date-parts", [[None]])
        if parts and parts[0] and parts[0][0]:
            try:
                return int(parts[0][0])
            except (TypeError, ValueError):
                continue
    return None


def compare_with_registered(e: Entry, msg: dict) -> list[Finding]:
    """Compare a bib entry with registered metadata (Crossref-shaped dict)."""
    out: list[Finding] = []
    reg_title = (msg.get("title") or [""])[0]
    sim = title_similarity(e.get("title"), reg_title)
    if e.get("title") and reg_title and sim < 0.6:
        out.append(Finding("TITLE_MISMATCH", "E", e.key,
                           "The DOI is registered to a different work. Re-import by the "
                           "correct DOI.",
                           {"bib_title": strip_latex(e.get("title")),
                            "registered_title": strip_latex(reg_title),
                            "similarity": round(sim, 2)}))
    elif e.get("title") and reg_title and sim < 0.85:
        out.append(Finding("TITLE_MISMATCH", "W", e.key,
                           "Title differs from the registered one (maybe a subtitle or a "
                           "typo).", {"bib_title": strip_latex(e.get("title")),
                                      "registered_title": strip_latex(reg_title),
                                      "similarity": round(sim, 2)}))
    authors = msg.get("author") or []
    if authors and e.get("author"):
        bib_first = family_name(split_authors(e.get("author"))[0])
        reg_first = normalize_title(authors[0].get("family") or authors[0].get("name", ""))
        if bib_first and reg_first and bib_first != reg_first \
                and bib_first not in reg_first and reg_first not in bib_first:
            out.append(Finding("AUTHOR_MISMATCH", "W", e.key,
                               "First author differs from the registered metadata.",
                               {"bib": bib_first, "registered": reg_first}))
    year_field = e.get("year") or e.get("date")[:4]
    reg_year = registered_year(msg)
    if year_field.isdigit() and reg_year and abs(int(year_field) - reg_year) > 1:
        out.append(Finding("YEAR_MISMATCH", "W", e.key,
                           "Year differs from the registered metadata.",
                           {"bib": int(year_field), "registered": reg_year}))
    for upd in (msg.get("updated-by") or []) + (msg.get("update-to") or []):
        kind = (upd.get("type") or "").lower()
        if "retract" in kind or "withdraw" in kind:
            out.append(Finding("RETRACTED", "E", e.key,
                               "A retraction or withdrawal notice exists for this work.",
                               {"notice_doi": upd.get("DOI", "")}))
        elif kind in {"correction", "erratum", "corrigendum", "expression_of_concern"}:
            out.append(Finding("CORRECTED", "W", e.key,
                               f"A {kind.replace('_', ' ')} exists for this work. Check "
                               "whether it affects what is cited.",
                               {"notice_doi": upd.get("DOI", "")}))
    rel = msg.get("relation") or {}
    for item in rel.get("is-retracted-by", []):
        out.append(Finding("RETRACTED", "E", e.key, "Retracted.",
                           {"notice_doi": item.get("id", "")}))
    for item in rel.get("is-preprint-of", []):
        out.append(Finding("HAS_PUBLISHED_VERSION", "W", e.key,
                           "This is a preprint with a published version.",
                           {"published_doi": item.get("id", "")}))
    return out


def search_doi_candidate(e: Entry, fetch: Fetcher = http_json) -> Finding | None:
    title = strip_latex(e.get("title"))
    if not title:
        return None
    first = family_name(split_authors(e.get("author"))[0]) if e.get("author") else ""
    q = urllib.parse.urlencode({"query.bibliographic": f"{title} {first}".strip(),
                                "rows": 3})
    data = fetch("https://api.crossref.org/works?" + q)
    if not data:
        return None
    year = (e.get("year") or e.get("date")[:4])
    for item in data.get("message", {}).get("items", []):
        reg_title = (item.get("title") or [""])[0]
        if title_similarity(title, reg_title) < 0.9:
            continue
        reg_year = registered_year(item)
        if year.isdigit() and reg_year and abs(int(year) - reg_year) > 1:
            continue
        authors = item.get("author") or []
        reg_first = normalize_title(authors[0].get("family", "")) if authors else ""
        if first and reg_first and first != reg_first:
            continue
        return Finding("DOI_CANDIDATE", "I", e.key,
                       "Crossref has a work with the same title, first author and year. "
                       "Check it and add it in Zotero by this DOI.",
                       {"doi": item.get("DOI", ""), "registered_title": reg_title})
    return None


def check_online(entries: list[Entry], fetch: Fetcher = http_json,
                 delay: float = 0.1) -> list[Finding]:
    out: list[Finding] = []
    for e in entries:
        doi = normalize_doi(e.get("doi"))
        try:
            if doi:
                msg = crossref_work(doi, fetch)
                if msg is None:
                    msg = datacite_work(doi, fetch)
                if msg is None:
                    out.append(Finding("DOI_NOT_FOUND", "E", e.key,
                                       "The DOI is not registered in Crossref or DataCite.",
                                       {"doi": doi}))
                else:
                    out.extend(compare_with_registered(e, msg))
            elif e.type in DOI_EXPECTED:
                cand = search_doi_candidate(e, fetch)
                if cand:
                    out.append(cand)
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            out.append(Finding("NETWORK", "I", e.key, f"Online check failed: {exc}"))
        time.sleep(delay)
    return out


# --------------------------------------------------------------------------
# Reporting
# --------------------------------------------------------------------------

SEV_ORDER = {"E": 0, "W": 1, "I": 2}
SEV_NAME = {"E": "Must fix", "W": "Should fix", "I": "Information"}


def to_markdown(findings: list[Finding], n_entries: int, n_cited: int,
                online: bool) -> str:
    lines = [f"# Bibliography audit ({n_entries} entries, {n_cited} distinct keys cited)", ""]
    if not online:
        lines += ["Online checks were not run (use --online). DOIs, titles and retractions "
                  "were not verified against the registries.", ""]
    for sev in ("E", "W", "I"):
        items = [f for f in findings if f.severity == sev]
        if not items:
            continue
        lines.append(f"## {SEV_NAME[sev]} ({len(items)})")
        lines.append("")
        for f in sorted(items, key=lambda f: (f.code, f.key)):
            extra = ""
            if f.code == "TITLE_MISMATCH":
                extra = (f" Bib: \"{f.details['bib_title']}\". Registered: "
                         f"\"{f.details['registered_title']}\".")
            elif f.code == "DOI_CANDIDATE":
                extra = f" DOI: {f.details['doi']}."
            lines.append(f"- `{f.code}` **{f.key}**: {f.message}{extra}")
        lines.append("")
    if not findings:
        lines.append("No findings.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bib", help="BibTeX file (opened read-only)")
    ap.add_argument("--tex", action="append", default=[], help=".tex file (repeatable)")
    ap.add_argument("--online", action="store_true", help="query Crossref and DataCite")
    ap.add_argument("--format", choices=["md", "json"], default="md")
    ap.add_argument("--strict", action="store_true", help="exit 1 if errors are found")
    ap.add_argument("--version", action="version", version=__version__)
    args = ap.parse_args(argv)

    with open(args.bib, encoding="utf-8", errors="replace") as fh:
        entries = parse_bib(fh.read())
    findings = check_entries(entries)

    citations: list[dict] = []
    for path in args.tex:
        with open(path, encoding="utf-8", errors="replace") as fh:
            citations += find_citations(fh.read(), os.path.basename(path))
    if args.tex:
        findings += check_tex(entries, citations)
    if args.online:
        findings += check_online(entries)

    findings.sort(key=lambda f: (SEV_ORDER[f.severity], f.code, f.key))
    n_cited = len({c["key"] for c in citations})
    if args.format == "json":
        json.dump({"entries": len(entries), "cited_keys": n_cited, "online": args.online,
                   "citations": citations, "findings": [asdict(f) for f in findings]},
                  sys.stdout, indent=2, ensure_ascii=False)
        print()
    else:
        print(to_markdown(findings, len(entries), n_cited, args.online))
    if args.strict and any(f.severity == "E" for f in findings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
