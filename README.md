# Public evidence under Article 50 of the EU AI Act

What twelve consumer AI products (ChatGPT, Gemini, Microsoft Copilot, Claude, Meta AI, Vibe, FLUX, ElevenLabs, Firefly, Synthesia, Brand Studio, Canva) showed in public about the transparency rules in Article 50 of the EU AI Act, as recorded on 5 and 6 August 2026. Ten questions per product, each answered yes, no, or nothing found. It is for researchers, journalists and anyone who follows the AI Act.

It counts public evidence. It is not a compliance test, a ranking or legal advice. Four cells are still in doubt: see `CORRECTION_NOTE.md`.

One result: for 8 of the 12 products, the August record holds a public statement that at least some of the output carries a machine-readable mark (question 2.1). Whether the marks work was not tested.

- See the results: [live explorer](https://nmairesearch.github.io/article50-explorer/). Click a cell for the question, the source and the note.
- The full table and the meaning of codes 1.1 to 7.1 are in `article50_snapshot_v1_1.md`, section "The snapshot".

**Status, 23 December 2026.** The collection for the December repeat is finished. It was planned for 3 to 9 December and took place from 19 to 23 December 2026 (UTC). The results are still being worked out. Everything here is still the August record, and `REPEAT_PROTOCOL.md` stays as it was written before the repeat.

This work was produced through an AI-assisted workflow directed by the author. The systems used and their conflicts are identified in the AI assistance, conflicts and limitations section.

Purpose: distribute the version 1.1 historical correction and its reproducibility material. The revised paper is `article50_snapshot_v1_1.md` and `Article50_Snapshot_v1_1.pdf`. The work's concept DOI is https://doi.org/10.5281/zenodo.21819102.

`Article50_Snapshot_v1_2026-08-08.pdf` and `article50_snapshot_v1.md` are the first version, kept for the record and replaced by version 1.1. Please do not cite them. `CORRECTION_NOTE.md` lists what was withdrawn or qualified.

AI assistance: original work with Anthropic; retrospective correction with OpenAI GPT-6; separate bounded audit advice from Gemini. All three providers have products in the scored set. The author retains analytical responsibility. Review is not exhaustive.

The CSV preserves 134 historical records for 12 scored products and the separately recorded provider membership rows. It is not a current survey or an accepted rescore. Copilot detection attribution and the FLUX, Gemini and Synthesia coverage cells remain unresolved. The product-name interpretation, visual prominence and capture provenance also retain explicit limits. Read `CORRECTION_NOTE.md` before using totals.

## Reproduction

Python 3, standard library only. No keys, network or models are required. Run in your terminal from this directory:

```sh
python3 -B reproduce.py
```

On Windows, an older clone may be refused with "identity mismatch". Git had changed the line endings there; that is not a change in the evidence. Please clone again.

The command validates the exact frozen input identities and complete historical row set, reconstructs score summaries and checks the saved signatory parse. It rejects changed or incomplete data. It does not regenerate every paper table, validate source interpretations, authenticate capture times or run a future survey. The signatory parser is read-only by default; an explicit new output path must not already exist.

`row_support.json` records source locators, historical values and unresolved interpretations. `ROW_SUPPORT_KEY.md` explains its codes F01 to F15 and its status words. `EVIDENCE_EXTRACTS.md` supplies selected sanitised passages. Sources marked `not_in_bundle` are excluded private captures, not missing promised downloads. The original public bundle also omitted these captures. Consequently the public material cannot independently reproduce every account-state judgement.

`article50_rubric_v1.md` retains the scoring rules with disclosed corrections to stale state/disclosure wording. `article50_primary_verification.md` identifies the included legal primaries and their limits. Provider documentation is evidence of a public declaration, not proof of technical performance or legal compliance.

`REPEAT_PROTOCOL.md` defines a later matched comparison and a separately reported extension. It does not authorise collection, account creation, model use or publication. Current documentation developments do not backfill the historical scores.

## Licence and verification

NMAI Research material is CC BY 4.0. Third-party official documents and quoted evidence retain their own rights and attribution; this licence does not relicense them. Historical totals derive from the CSV, and membership counts from the saved Commission page. No scientific performance baseline was run. This is independent analysis and open-science documentation, not legal advice.

## Verification note

The paper and `article50_primary_verification.md` identify the legal and documentary sources. Historical values and unresolved support remain distinct. A protocol specifies future observations; it supplies no new product result. No model, detector or account experiment was performed for this correction.

## AI assistance, conflicts and limitations

The research question, method, sourcing decisions and analytical judgements are the author's. Historical work used Anthropic assistance; this correction uses OpenAI GPT-6. Google Gemini provided separate bounded audit advice. These systems are not always neutral parties to the subject matter: their providers have products in the scored set. Advice is not author acceptance or legal clearance.

Guarantee: limited to the reproducible summaries and evidence boundaries in the Verification note. reproduce.py checks the frozen inputs and reconstructs score summaries, not every table or source judgement. A reader can check this without trusting either party.

What the author cannot guarantee: text drafted by a language model can carry errors that are locally plausible, consistent in tone with the surrounding prose, and therefore survive review. The author does not claim the review is exhaustive. Corrections are logged against the DOI when surfaced.

No warranty is offered beyond the terms of the CC BY 4.0 licence. Independent analysis and open-science documentation only, not legal advice.
