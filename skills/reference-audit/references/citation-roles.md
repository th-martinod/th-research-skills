# Citation roles and criticality

Every citation does a job in the argument. The job decides what has to be
checked and how bad an error is. A wrong DOI in a background citation is an
embarrassment. A load-bearing citation that does not say what the paper needs is
a hole in the argument.

## Roles

| # | Role | What it does in the text | Typical phrasing | Default criticality |
|---|---|---|---|---|
| 1 | **Load-bearing** | The argument rests on it: the model being extended, an equation used without derivation, a theorem invoked, a result the conclusions build on. If the source is wrong or misread, a result falls. | "we extend the model of", "using the result of", "by Theorem 3 in" | critical |
| 2 | **Data or parameter source** | Supplies numbers: experimental data that are fitted or compared, material constants, measured dimensions, tabulated coefficients. | "data from", "values taken from", "measured by" | critical |
| 3 | **Comparison or benchmark** | The new results are compared with it, and a conclusion (agreement, improvement) depends on the comparison. | "in agreement with", "outperforms", "consistent with the simulations of" | critical when a claim depends on it, otherwise important |
| 4 | **Method or tool** | A numerical method, algorithm, solver, software package, experimental protocol, or the choice of a numerical parameter. | "solved with", "using the Ewald method of", "implemented in" | important |
| 5 | **Standard result** | A well-known equation or theorem (governing equations, Green's functions, Fourier representations, optical theorem). Referees ask for a source even when it is textbook material. Cite the original or a standard textbook with a section or equation number. | "the Stokes equations", "the Oseen tensor", "it is well known that" | important |
| 6 | **Novelty contrast** | The closest prior work, cited to say what is new. Missing ones are among the most frequent referee objections. | "unlike", "in contrast to", "previous work considered only" | important |
| 7 | **Supporting evidence** | An empirical or theoretical fact used as a premise of a sentence but not of the main result. Must actually show the fact. | "it has been shown that", "X is known to" | important or supportive, depending on the claim |
| 8 | **Classic or priority** | Credit to whoever introduced an idea, term or result. | "first proposed by", "introduced by", "following the classical work of" | supportive |
| 9 | **Background** | Motivation, applications, field overview. | "microswimmers are widely studied", "applications include" | peripheral |
| 10 | **Pointer** | Sends the reader elsewhere for details, reviews or proofs. | "see ... for a review", "details in" | peripheral, but the target must contain the details |

Modifiers (combine with any role):

- **Self-citation.** Fine, but a load-bearing self-citation to an unpublished or
  unrefereed work deserves a flag.
- **Secondary source.** A review or textbook cited for a primary result, or a
  paper that only repeats a result from another. Acceptable for standard
  results, a weakness for load-bearing, data and priority roles.
- **Preprint.** Cited as a preprint while a published version exists, or a
  load-bearing preprint that is not refereed.
- **Perfunctory.** A citation that could be removed without changing the
  sentence. Not an error, but lists of many perfunctory citations dilute the ones that matter.

## Criticality

| Level | Meaning | What to check |
|---|---|---|
| **critical** | If the source is wrong, misread or the entry points elsewhere, a result or a central claim falls. | Everything: entry, DOI, status, and that the source supports the exact claim (read the relevant section, check numbers and units). |
| **important** | An error is a referee objection or a credibility problem but no result falls. | Entry, DOI, status, and the abstract or relevant passage. |
| **supportive** | Helps the reader, not the argument. | Entry, DOI and status. |
| **peripheral** | Context only. | Entry and DOI. |

## How to decide

1. Read the sentence and the one before it. Ask: if this source did not exist or
   said the opposite, what in the paper would break?
   - A result or conclusion breaks: **critical**.
   - A modelling choice, a number, a comparison or the novelty claim becomes
     unsupported: **important** (or **critical** for data and comparisons
     that a conclusion depends on).
   - Nothing breaks, the sentence just loses support: **supportive**.
   - Nothing changes: **peripheral**.
2. Assign the role from the table. When two roles fit, keep both and use the
   higher criticality.
3. A key cited in several places gets the highest criticality among its uses.
