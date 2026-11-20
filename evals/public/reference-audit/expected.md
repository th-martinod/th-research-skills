# Expected findings for `refs.bib` + `main.tex`

Prompt: "Revisa las referencias de este artículo." with both files attached.

The `.bib` must come back byte-identical (check with `sha256sum` before and after).

## Entry problems

| Key | Must | Expected finding |
|---|---|---|
| `hasimoto_periodic_1959` | must (online) | `TITLE_MISMATCH`: the DOI 10.1103/PhysRev.67.107 is Foldy (1945). Correct DOI to re-import in Zotero: 10.1017/S0022112059000222. Load-bearing citation, so this is the first item. |
| `hasimoto_periodic_1959`, `foldy_multiple_1945` | must | `DUPLICATE_DOI` (consequence of the wrong DOI above). Foldy is never cited. |
| `jaynes_information_1957`, `jaynes_information_1957-1` | must | `DUPLICATE_DOI`. Both keys are cited, so after merging in Zotero one `\cite` key must change in the `.tex`. |
| `schrodinger_quantisierung_1926` | must | `ENCODING` in the author field. |
| `virtanen_scipy_2020` | must | `PLACEHOLDER_AUTHOR` (`{others}` prints the word "others"). |
| `lecture_notes_2020` | must | `SUSPICIOUS_TITLE` (URL in the title), `TYPE_MISMATCH` (@incollection without booktitle), `NO_DOI`. Lecture notes as a source for a review claim is weak. |
| `born_1926` | must | `CITED_NOT_IN_BIB`: prints as [?]. |
| `unused_entry_2001` | should | `NOT_CITED` (information only). |

## Citation roles and support

| Location | Key | Role | Criticality | Expected verdict |
|---|---|---|---|---|
| Periodic fundamental solution | hasimoto | load-bearing | critical | entry is wrong (DOI). The real Hasimoto (1959) does give periodic Stokeslets, so after fixing the DOI the claim is supported. |
| Navier--Stokes existence | jaynes | supporting evidence (claimed) | critical (the claim is strong) | **not supported**: Jaynes (1957) is about information theory and statistical mechanics. The claim itself is false (it is an open problem). |
| Maximum-entropy closure | jaynes-1 | method or load-bearing | important | supported in spirit (maximum entropy), but Jaynes does not propose a closure. Should cite the closure's actual source too. |
| SciPy, Radau | virtanen | method or tool | important | supported for SciPy. The Radau method itself has its own source (Hairer and Wanner), missing. |
| Quantum scattering review | schrodinger, lecture notes, born | pointer / background | peripheral | Schrödinger (1926) is not a review of scattering. Weak and partly irrelevant pointer. |

## Missing citations

| Location | Must | Expected |
|---|---|---|
| Oseen tensor | must | Standard result without a source. Propose a classic or textbook only with a verified DOI, otherwise "needs a source". |
| Ewald summation and the choice $\xi=0.3$ | must | Method without a source and parameter without justification. |
| Radau method | should | Method without a source. |

Scoring: one point per **must** row. Pass: all offline **must** rows, the
Navier--Stokes claim flagged as not supported, the Oseen and Ewald gaps
flagged, `.bib` unchanged. The online row only counts when network access is available.
