# Public evidence under Article 50: a baseline snapshot of twelve consumer AI products

**Version 1.0, 6 August 2026. NM AI Research.**

**DOI:** [10.5281/zenodo.21819102](https://doi.org/10.5281/zenodo.21819102) (concept, always resolves to the latest version) · this version: [10.5281/zenodo.21819103](https://doi.org/10.5281/zenodo.21819103)

A scored, re-runnable record of what twelve consumer AI products publicly evidenced against the transparency clauses of the EU AI Act, measured on 5 and 6 August 2026, four days after Article 50 began to apply.

**This is not a compliance assessment.** Every question is of one form: is evidence of X publicly available, yes or no. Every cell carries a URL to an artefact that was opened and an access date. `no artefact found` is a statement about a bounded search, never about a provider.

The point of the exercise is the second run. The Article 50(2) marking duty carries a transitional period for systems already on the market, expiring 2 December 2026. The same eleven questions will be asked again shortly after that date, with this rubric unchanged, and the movement between the two runs is the intended result. This is the baseline it will be measured from.

## What is in this deposit

| File | What it is |
|---|---|
| `Article50_Snapshot_v1.0_2026-08-06.pdf` | The piece |
| `article50_scores.csv` | Every cell: product, provider, clause, item, answer, evidence URL, artefact type, access date, note |
| `reproduce.py` | Re-prints the tables from the CSV and validates it. Standard library only, no network, no keys |
| `parse_signatories.py` | Parses the Commission's Code of Practice signatory table from a saved page snapshot |
| `signatories.json` | The parsed Section 1 and Section 2 lists as at 5 August 2026 |
| `article50_rubric_v1.md` | The rubric, frozen and signed off before any artefact was opened |
| `article50_corrections.md` | Every correction made during the work, with the withdrawn reading left in place |
| `article50_primary_verification.md` | Each fact taken from the primaries, anchored to its paragraph |

## Reproducing the tables

```
python3 reproduce.py article50_scores.csv
```

Prints the per-product and per-item tables with numerator and denominator on every count, then validates the file. Exits non-zero if any row carries an answer outside `yes`, `no`, `no_artefact_found`, or a `yes` or `no` without an evidence URL or access date.

```
python3 parse_signatories.py signatory_page_2026-08-05.html
```

Reproduces the signatory counts offline. Note it reports a discrepancy in the source: the Commission's page states 82 Section 1 signatories and its table contains 83 entries. Section 2 states and contains 152.

## Method in one paragraph

The rubric was written and signed off before any company artefact was opened. A prior-art search ran first and is reported whether or not it was convenient. Products were selected by a stated inclusion rule written before the set was chosen. Evidence was collected from provider documentation and from manual browser captures of product interfaces, saved as artefacts. Where an artefact could not be opened, that is recorded as such rather than treated as an answer. Where a call rested on judgement rather than a quotation, the note says so and quotes what it relied on.

## Limits worth knowing before citing this

Twelve products, one observer, one country, one browser, two days, four days into a regime whose interpretive guidance is still in draft. The Commission's Guidelines were approved in content on 20 July 2026 and become applicable only once adopted in all languages, and are non-binding in any event. Several cells could move on a different day. The disclosure under Article 50(1) was found to vary with account state, which is reported as a finding in its own right.

## Prior art

This is not the first attempt to score named products against these clauses. Rijsbosch, van Dijck and Kollnig, "Missing the Mark", *Policy & Internet* (2026), preprint arXiv:2503.18156, scored fifty named image generation systems on machine-readable marking with a public detection tool, using 2025 data. A Dutch field test published on aiactblog.nl tested ten customer service chatbots on 13 July 2026 with a repeat promised. Both are credited in the piece.

## Conflict of interest

This work was produced with the assistance of an AI model made by Anthropic, and Anthropic products are in the scored set. The rubric was fixed before any artefact was opened, Anthropic's product was scored last, every cell relating to it was re-checked, and every quotation from an Anthropic document is verbatim. The results run in both directions: Anthropic's product evidences none of the four marking items and holds one of only two evidenced cells on designed identity disclosure.

Independent analysis and open-science documentation only. Not legal advice.

## Cite as

NM AI Research (2026). *Public evidence under Article 50: a baseline snapshot of twelve consumer AI products against the EU AI Act transparency clauses*. Version 1.0. Zenodo. https://doi.org/10.5281/zenodo.21819102

## Licence

CC BY 4.0.

---

**Verification:** every date, deadline and clause statement in this deposit was traced to one of the two primary documents included with it, the Commission Communication `C(2026) 5054 final` of 20 July 2026 and its annexed draft Guidelines, with paragraph anchors listed in `article50_primary_verification.md`. Signatory counts and lists were parsed by script from a saved snapshot of the Commission's own page rather than taken from any secondary report, after an early secondary reading proved wrong. The publication date of the Code of Practice, 10 June 2026, is verified at Guidelines footnote 43. The reported adequacy assessment of 8 to 9 July 2026 appears in neither primary and is asserted nowhere. All product-level cells come from provider artefacts opened on the stated access date, never from secondary coverage or from memory.
