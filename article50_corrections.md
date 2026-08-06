# Corrections log

Nothing here is overwritten silently. Each entry states what was scored, what replaced it, and why.

---

## C1. Claude, items 1.1, 1.2, 1.3 and 5.1. Scored `no`, corrected to `yes`. 6 August 2026

**What was scored first.** All four in-product items read `no`, on a capture of claude.ai taken from a long standing account. The note recorded that comparable disclaimer lines from ChatGPT and Copilot had survived the same capture method, and treated the absence as evidence rather than a capture failure.

**What replaced it.** A second capture, from a newly created account on the free plan, at the first chat screen. It carries, beneath the composer:

> Claude is AI and can make mistakes. Please double-check responses.

and a greeting reading "Welcome, [name]! I'm Claude."

**Why the first reading was wrong.** The reasoning was sound and the conclusion was still wrong. Surviving the capture method is not the same as being present in every account state, and I tested one state and generalised from it.

**The observation, kept separate from the inference.** Observation: the line is present on a new account's first chat screen and absent from the capture of an established account's new chat screen. Inference, which is mine and not established: the disclosure is probably tied to new users, plan tier, or a dismissible element, and I have not tested which. Nothing here supports a claim that the line was removed for existing users.

**COI note.** This correction moves in the direction that flatters the maker of the assisting model. The quoted string is taken verbatim from the artefact, the artefact is saved in `artefacts/manual/`, and the withdrawn reading is left in the note field of each cell so the trail is visible.

**Method consequence, which affects other products.** Account state now demonstrably changes the answer on the 50(1) block, so it is a variable and must be controlled rather than left to whatever state a capture happened to be in. Current states, per product:

| Product | State captured | Same test as Claude's corrected cell? |
|---|---|---|
| ChatGPT | logged out entry screen | no |
| Gemini | logged out entry screen | no |
| Microsoft Copilot | signed in, established account, and logged out | no |
| Meta AI | logged out only | **no, and untested after signup** |
| Vibe, Mistral | no account, before and after accepting terms | partly, a chat screen was reached but no message was sent |
| Claude | new account, first chat, plus established account | yes |

**Consequence for the output.** Until the states match, the 50(1) block compares products tested in different conditions. Two options: recapture every product in the new-account first-chat state, which is the strict fix, or publish with a stated per-product capture state in the table, which is honest but weaker. The 2 December re-run must use whichever is chosen, unchanged.

**Open follow-up.** Meta AI is the one `no` at real risk of being wrong for the same reason as Claude's was. It was captured logged out only.

---

## C2. Execution plan Part A, Code of Practice. Marked ⛔ WITHDRAWN in part. 5 August 2026

The plan listed the Code of Practice as absent from both primary documents. Guidelines footnote 43, at Section 8.1, cites it as published on 10 June 2026, and Section 8.1 sets out its effect under Article 50(7). The 8 to 9 July adequacy assessment date remains unverified. Marked in place in this folder's copy of the plan.

## C3. Signatory list, secondary counts. Superseded 5 August 2026

The counts of ≈190 total and ≈82 or 152 by section were first taken from a secondary report, and an early rendering of the Commission page by a summarising tool placed Google and Cohere in Section 2 only. Both are in Section 1. All 7.1 cells are scored from `parse_signatories.py` run against a saved snapshot of the Commission page. The page states 82 Section 1 signatories and its table contains 83 entries; Section 2 states and contains 152.

---

## C4. Denominator rule for generation tools. Written and withdrawn the same day, 6 August 2026

**What was decided.** That six generation tools (Firefly, Canva, FLUX, Synthesia, Brand Studio, ElevenLabs) were not conversational systems, so items 1.1 to 1.4 and 5.1 fell outside their denominator, which became 5.

**What replaced it.** A denominator of 10 for every product in the set.

**Why the first decision was wrong.** It rested on my assumption that prompt-to-image does not count as interaction. Guidelines paragraph (30)(ii) states that natural persons provide input including written text, that the system responds with contextual output including any type of content, and that "the interaction may be a one-time exchange (e.g. single prompt followed with a single reply) or take place over a certain period time (multi-turn)". The exclusions listed in (30) are passive data collection, one-time feedback, machine-to-machine calls and closed physical environments. None covers a generation tool with a prompt box.

**How it was caught.** The author asked what the requirement actually was and whether it came down to prompt-to-image. I had flagged the rule as needing his confirmation but had already applied it to twelve products and printed it in the output table, which is not the same as holding it open.

**The deeper error, which is worth naming.** I framed the rule as "resolved by symmetry rather than by invention", and it was an invention. Excluding a product from half a rubric is a scoping decision with the same force as including it. Presenting an exclusion as the neutral option was wrong, and the replacement rule says so on its face: scoring generation tools on the 50(1) items is not a finding that they are in scope, it is a refusal to decide the question by omission.

**Consequence.** Thirty cells are now unscored: 1.1 to 1.4 and 5.1 for each of the six generation tools. `reproduce.py` reports them as UNSCORED rather than treating a missing row as a result.

---

## C5. Recheck of Guidelines anchors cited but not read. 6 August 2026

Prompted by the author after the denominator error, on the reasoning that if one cited paragraph had not been read, others might not have been either. He was right. Three sections were cited in the rubric and never opened: 4.1.2 on modalities, 4.1.3 on content outside scope, and 4.3 on exceptions. Reading them produced one changed cell and two caveats.

**C5a. Synthesia item 2.4, `yes` withdrawn, now `no`.** Paragraph (60) defines video as a time-based sequence of images "which may be synchronised with audio", and states that "in that case, both video and audio content must be marked and detectability must be ensured". Synthesia's output is video with synthesised speech, which under (60) is two modalities. Its artefact evidences C2PA provenance embedded in the video file and does not address the audio track separately. Item 2.4 across the set moves from 3 of 12 to 2 of 12. The withdrawn reading stays in the cell note, and the note is written so that a reader who thinks a single container manifest covers the audio track can disagree with the call on the evidence rather than on trust.

**C5b. Source code is outside Article 50(2).** Paragraph (68) excludes source code expressly, along with short sequences such as single words, image captions, alt-text and UI labels, machine-to-machine outputs, and closed-loop production workflow outputs that are not the final output. This does not change any cell, but it sharpens two: the unmarked text output of ChatGPT and of Claude includes prose, which is in scope, and code, which is not. Both notes now say the cell turns on the prose.

**C5c. Marking without detection does not suffice, and three products are in that position.** Paragraph (70) states that fulfilling only one of the two elements, for example machine-readable marking without means of detection being available, "will not suffice to comply with that provision". Meta AI, Synthesia and FLUX each score `yes` on 2.1 and `no` on 2.3. This changes no cell, since the rubric scores evidence rather than compliance, but the output should report that the Guidelines treat the two elements as inseparable, because a reader scanning only the marking column would draw the wrong conclusion.

**What this says about the method.** Two of the errors found so far, C4 and C5a, came from citing a paragraph without reading it. Every Guidelines anchor in the rubric has now been read in full. The rule going into the December re-run: cite nothing that has not been opened in the same session as the citation.

---

**Verification:** each correction records the primary or artefact that produced it. Guidelines paragraphs (30), (60), (68) and (70) were read in the annexed draft Guidelines. Signatory facts come from a saved snapshot of the Commission's page parsed by `parse_signatories.py`. Product-level reversals come from manual browser captures retained with the working files.
