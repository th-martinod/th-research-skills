# Checks and how to report them

Codes are the ones printed by `scripts/check_bib.py`. Severity: **E** must fix,
**W** should fix, **I** information.

## Entry checks (offline)

| Code | Sev. | Check | Report as |
|---|---|---|---|
| `DUPLICATE_DOI` | E | Two keys with the same DOI. | Merge the two items in Zotero. Say which key the `.tex` uses. |
| `DUPLICATE_TITLE` | W | Two keys with the same normalized title (and no DOI conflict). | Probably a duplicate. Merge in Zotero if confirmed. |
| `NO_DOI` | W | Article, book, chapter or proceedings without a DOI. Not raised for `@misc` web resources or for works that predate DOIs and have none registered. | Find the DOI and re-import by identifier, or confirm there is none. |
| `MISSING_FIELD` | W | A field the entry type needs to print a usable reference (author, title, year, journal for articles, publisher for books). | Complete in Zotero. |
| `ENCODING` | E | Replacement characters (`�`) or mojibake (`Ã©`). These print as garbage. | Correct the field in Zotero (usually the title or journal). |
| `SUSPICIOUS_TITLE` | E/W | Title contains a URL, looks like a container ("collections of", "proceedings of", "journal of"), is all caps, or is very short. | The entry probably holds the wrong title. Re-import by DOI. |
| `PLACEHOLDER_AUTHOR` | E | Author list contains `others`, `et al.`, `anonymous` or is empty. | Complete the author list in Zotero. |
| `TYPE_MISMATCH` | W | `@incollection` without `booktitle` that looks like a whole book, `@article` without `journal`, `@misc` that has a journal and a DOI. | Correct the item type in Zotero. |
| `URL_DOI_MISMATCH` | W | The `url` points to arXiv while the entry has a journal DOI (or the reverse). | Check which version is cited. |
| `CITED_NOT_IN_BIB` | E | A key cited in the `.tex` is not in the `.bib`. | Prints as `[?]`. Add the item or fix the key. |
| `NOT_CITED` | I | An entry in the `.bib` is never cited. | Information only. With natbib or biblatex it will not print. |

Do not report missing `language`, `url`, `urldate`, `abstract`, `issn`,
`copyright` or `keywords`. They come or do not come from Zotero, and the user does
not fill them by hand.

## Online checks

| Code | Sev. | Check | Report as |
|---|---|---|---|
| `DOI_NOT_FOUND` | E | The DOI does not resolve in Crossref (also check doi.org, some DOIs are registered with DataCite or mEDRA, for example arXiv and Zenodo). | Wrong DOI. Find the correct one. |
| `TITLE_MISMATCH` | E | The registered title differs from the entry title (similarity below 0.6 after normalization). | **The DOI points to another work.** Highest priority: re-import by the correct DOI. |
| `AUTHOR_MISMATCH` | W | The first author's family name differs. | Check the entry. |
| `YEAR_MISMATCH` | W | Year differs by more than one (online-first vs issue year differs by one, that is normal). | Check which year the journal uses. |
| `RETRACTED` | E | A retraction notice exists for the work. | Must not be cited as support. Cite it only to discuss the retraction. |
| `CORRECTED` | W | A correction or erratum exists. | Check whether the correction affects what is cited. |
| `HAS_PUBLISHED_VERSION` | W | A preprint DOI or arXiv entry whose published version exists. | Cite the published version unless the preprint is needed. |
| `DOI_CANDIDATE` | I | For entries without DOI, a Crossref search found a work with matching title, authors and year. | Propose the DOI. Only propose when all three match. |

## Off-topic entries

A DOI typed with one wrong digit often resolves to a real paper in an unrelated
field (biochemistry in a fluid mechanics paper). The script cannot judge topic.
Read the titles of all entries and flag those that obviously do not belong to
the manuscript's subject. If they are not cited, say they can be deleted from
the Zotero collection. If they are cited, it is a `TITLE_MISMATCH`-class error.
