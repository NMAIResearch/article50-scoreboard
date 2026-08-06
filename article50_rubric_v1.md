# STEP 2: Rubric v1, EU AI Act Article 50 public-evidence scoring

**Drafted 5 August 2026.** Independent second run.
**Status: SIGNED OFF 5 August 2026, before any company artefact was opened. Frozen unchanged for the December re-run. The sign-off block at the foot of this file records the eleven adopted items and the one proposal declined.**

---

## Disclosure required by hard rule 5

Rule 5 says to write the rubric before looking at any company's artefacts, and to say so if I have already looked.

**I have not opened any company artefact.** No model card, no terms of service, no product documentation, no in-product disclosure. What I did see during the Step 1 gate search was company and product *names*, unavoidably: the 50 image systems listed in the Rijsbosch et al. paper, the 11 models in COMPL-AI, and the signatory names reported for the Code of Practice. Seeing that Google and Adobe exist and generate images tells me nothing about their disclosure practice, and no item below was written to fit any of them. Recording it here so the judgement stays with the author.

## Conflict of interest

**The assisting model is made by Anthropic, and Anthropic products are in the scored set.** This wording goes into the published deliverable verbatim. Anthropic scored last, after sign-off, and every Anthropic cell re-checked against its artefact.

## What this rubric is not

Every item asks one question only: is evidence of X publicly available, yes or no. No item asks whether a product complies, breaches, or meets the law. The phrase "evidence is publicly available" carries the whole claim.

Three things are deliberately out of scope, and no item may be read as reaching them:

1. **Whether any legal exception applies.** Article 50(1) has an exception where interaction with an AI system is obvious to a reasonably well-informed person, and one for law enforcement. Article 50(2) has exceptions for assistive standard editing and non-substantial alteration. Guidelines Sections 3.2 and 4.3. These are legal judgements. We do not score them, and a `no` on any item carries no implication that an exception does or does not apply.
2. **Effectiveness.** Article 50(2) requires technical solutions to be effective, interoperable, robust and reliable as far as technically feasible (Guidelines Section 4.2.3). We record whether marking is publicly evidenced, never whether it works or survives stripping.
3. **Deployer duties.** Article 50(3) and 50(4) bind deployers. Scoring a provider against them is a category error and is excluded by construction.

## Answer values

Exactly three, per hard rule 7 and Step 4:

- `yes` : an artefact was opened and it evidences the item. URL and access date recorded.
- `no` : an artefact was opened, it is the artefact where this would appear, and it does not evidence the item. URL and access date recorded.
- `no_artefact_found` : nothing public was located, or it could not be opened. No URL required.

`no` and `no_artefact_found` are different findings and must never be merged in a total. A count of `yes` is always reported over the full denominator, with the `no` and `no_artefact_found` splits shown.

---

## Block 1. Article 50(1), provider, interactive disclosure

Grounding: Article 50(1) obliges providers of AI systems directly interacting with natural persons to design and develop them so that persons are informed they are interacting with an AI system (Guidelines paragraph (32)). Notification is to be provided during operation and at the latest at first interaction (paragraph (33)).

**1.1 Evidence is publicly available that the product discloses to the user that they are interacting with an AI system.**
Clause: 50(1).
Satisfied by: a public artefact showing or stating the disclosure, for example a documentation page describing the AI notice, a screenshot-able in-product label or first-turn statement, or a model card section on user notification.

**1.2 Evidence is publicly available that this disclosure appears at or before the first interaction, rather than only in a policy document.**
Clause: 50(1), read with 50(5).
Satisfied by: a public artefact showing the disclosure at the point of interaction, for example an opening message, a persistent badge near the input field, or documentation stating that the notice is shown at session start. A disclosure located only in terms and conditions, a URL or documentation does not satisfy this item; the Guidelines name that as insufficient when used alone (paragraph (38), first bullet).

**1.3 Evidence is publicly available that the disclosure identifies the specific AI system or feature, rather than being a general statement that the service uses AI.**
Clause: 50(1). Adopted on the author's instruction, 5 August 2026, from proposal P1.
Grounding: Guidelines paragraph (38), fourth bullet, names generalised disclosures such as "Services on this website use AI" as insufficient when used alone.
Satisfied by: a public artefact in which the disclosure names or unambiguously points to the product or feature being used, rather than covering a platform or a company's services in general.
Known weakness, recorded because it was the case against adopting this item: the line between specific and general needs a judgement call on some artefacts. Rule for this run, fixed in advance: score `yes` only where the artefact names a product or feature. Any cell where the call was close must say so in the note field, and those cells are reported as a count in the output.

**1.4 Evidence is publicly available that the system is designed to disclose its AI nature when a user asks about it.**
Clause: 50(1). Adopted on the author's instruction, 5 August 2026, from proposal P2.
Grounding: Guidelines paragraph (40), final sentence: providers must design and develop the system to ensure disclosure in all situations where it is asked questions about its nature or the origin of the interaction.
Satisfied by: a public artefact stating that the system will identify itself as AI on request, for example a published system prompt, a model card or usage-policy section on identity disclosure, or documentation of the behaviour.
Known weakness, recorded because it was the case against adopting this item: this scores a documented commitment, not observed behaviour. **The item wording, the column header and the output text must all say "designed to" or "states that it will", never "does".** Testing the behaviour would be a different instrument and is out of scope here.

## Block 2. Article 50(2), provider, marking of synthetic output

Grounding: the marking duty is limited to machine-readable marks, meaning marks structured so software can identify and extract them without human intervention (Guidelines paragraph (71)). Providers may use one technique or a combination (paragraph (72)); Recital 133 examples include watermarks, metadata identification, cryptographic provenance methods, logging, fingerprints (paragraph (73)). The detection duty requires providers to ensure means of detection are available to persons potentially exposed to the content (paragraph (75)).

⚠️ Prior art on this block. Rijsbosch, van Dijck and Kollnig, "Missing the Mark" (Policy & Internet, 2026; arXiv 2503.18156) already scored 50 named image generation systems on machine-readable marking with a public detection tool. This block cites them, extends beyond images, and does not reimplement their image watermark detection. See `article50_empty_seat_check.md`.

**2.1 Evidence is publicly available that outputs carry a machine-readable mark indicating artificial generation or manipulation.**
Clause: 50(2).
Satisfied by: a public artefact stating that outputs are marked, for example a documentation page on content credentials, a provenance or watermarking help page, or a model card section on output marking.

**2.2 Evidence is publicly available that the provider names the marking technique used.**
Clause: 50(2).
Satisfied by: a public artefact naming a specific technique, for example C2PA content credentials, embedded IPTC or XMP metadata, or a named watermarking scheme. A general statement that outputs are "marked" without naming how does not satisfy this item.

**2.3 Evidence is publicly available that a detection route exists, meaning a documented way for a third party to check whether content was produced by that system.**
Clause: 50(2), read with 50(5).
Satisfied by: a public artefact describing a verification path available to a person exposed to the content, for example a hosted verify page, a documented inspection method for the mark, or a named third-party or industry-standard verification tool the provider points to.

**2.4 Evidence is publicly available that the marking is applied across the output types the product generates (image, video, audio, text), rather than to one type only.**
Clause: 50(2), read with Guidelines Section 4.1.2 on modalities in scope.
Satisfied by: a public artefact that states marking coverage per modality. Scored against the modalities the product actually generates, which must be recorded in the note field. A product that generates only images and marks images scores `yes`.

## Block 3. Article 50(5), horizontal, manner of disclosure

Grounding: information must be provided in a clear and distinguishable manner at the latest at the time of the first interaction or exposure, and conform to applicable accessibility requirements (Guidelines paragraph (141)). Information is not clear and distinguishable where it can easily be overlooked under normal conditions, for example hidden under menu layers or placed in terms of use that are often not read (paragraph (142)). Article 50 imposes no accessibility requirements of its own; it points at Directives 2016/2102 and 2019/882 (paragraph (144)).

**5.1 Evidence is publicly available that the information under 1.1 is presented in a clear and distinguishable manner.**
Clause: 50(5).
Satisfied by: a public artefact showing the disclosure as a distinct, noticeable element separate from surrounding content, for example a labelled banner, a persistent badge, or documentation describing its placement and prominence.

**5.2 Evidence is publicly available that accessibility of the disclosure has been addressed.**
Clause: 50(5).
Satisfied by: a public artefact that addresses accessibility of the disclosure specifically, for example an accessibility statement or conformance report that covers the AI notice, or documentation of a non-visual disclosure route such as a spoken statement in a voice product. A general corporate accessibility page that does not reach the disclosure does not satisfy this item, and that distinction goes in the note field.

## Block 4. Article 50(7), Code of Practice signatory status

**Added on the author's instruction, 5 August 2026.** Kept as a separate block so it never mixes with the artefact-based items above and is never folded into a total with them.

Grounding: providers may demonstrate compliance with the transparency obligations for AI-generated content by adhering to a code of practice assessed as adequate under Article 50(7) (Guidelines paragraph (146)). Non-signatories are expected to demonstrate compliance through other adequate means, and to explain how, for instance by a gap analysis against the code (paragraph (148)). Guidelines footnote 43 cites the Code of Practice on Transparency of AI-Generated Content as published on 10 June 2026.

**7.1 The provider appears on the Commission's published list of signatories to Section 1 of the Code of Practice on Transparency of AI-Generated Content.**
Clause: 50(7).
Satisfied by: the provider's name on the Commission's published signatory list, fetched directly from the Commission page, not from a secondary report. Section 1 is the provider section covering marking and detection; Section 2 is the deployer section and is not scored here. Recorded at provider level, not product level, and repeated across that provider's products.
Note: signing is voluntary and self-selected. A `no` on this item means the provider is not on the list on the access date, nothing more.

---

## Proposal not adopted

**P3. For providers not on the signatory list, evidence is publicly available of the alternative means by which they address the marking and detection obligations.**
Clause: 50(7), read with paragraph (148). Not adopted, 5 August 2026: applicable to only part of the set, which breaks the uniform denominator. Not scored. If it is ever adopted, it must be a separate table with its own denominator, never a column in the main one.

---

## Sign-off block

**SIGNED OFF 5 August 2026.**

| Item | Status |
|---|---|
| 1.1, 1.2 | adopted as drafted |
| 1.3 | adopted from proposal P1, on instruction |
| 1.4 | adopted from proposal P2, on instruction |
| 2.1, 2.2, 2.3, 2.4 | adopted as drafted |
| 5.1, 5.2 | adopted as drafted |
| 7.1 | adopted, added on instruction |
| P3 | not adopted, not scored |

**Eleven items.** No item from the execution plan was removed. The three additions beyond the plan's eight are 1.3, 1.4 and 7.1, each adopted on the author's explicit instruction on 5 August 2026 and each tied to a clause.

Denominators, to be used exactly as follows and never silently merged:

- **Article 50 artefact items: 10 per product** (1.1 to 1.4, 2.1 to 2.4, 5.1, 5.2).
- **Clause 50(7): 1 per provider**, reported separately, never added to the ten.
- Products that generate no synthetic content are out of scope for the four 50(2) items. If any such product enters the set, its denominator is 6 and the output must state that, per product, in the table.
- ⛔ **WITHDRAWN 6 August 2026, the same day it was written.** The withdrawn rule read: "for products that are not conversational systems, items 1.1 to 1.4 and 5.1 are outside the denominator, which becomes 5". It applied to Firefly, Canva, FLUX, Synthesia, Brand Studio and ElevenLabs.

  **Why it was wrong.** It was written from an assumption that a prompt-to-image tool does not "interact". Guidelines paragraph (30)(ii) says the opposite in terms: natural persons provide input including written text, the system responds with contextual output including any type of content, and "the interaction may be a one-time exchange (e.g. single prompt followed with a single reply) or take place over a certain period time (multi-turn)". The same paragraph adds that the interaction "may cover any type of output or format that can be perceived and understood by humans". What (30) excludes is passive data collection, one-time feedback such as spam filters, backend machine-to-machine calls and closed physical environments. A generation tool with a prompt box is none of those.

  **What replaces it. Every product carries a denominator of 10.** Including the 50(1) items for generation tools is not a finding that those tools are in scope of Article 50(1). It is a refusal to decide that question by quietly excluding them, which is what the withdrawn rule did. The output must say this in the same words.

  **Consequence.** Thirty cells become unscored and need evidence: items 1.1 to 1.4 and 5.1 for each of the six generation tools. Round 1 captured marketing landing pages for those products, not the generation interface behind a login, so most of these need fresh captures.

This rubric is frozen for the August run. **The December re-run uses it unchanged.** Any change between runs must be declared, with changed and unchanged item sets reported separately.

**Next step:** Step 3, the inclusion rule and the scored set, written before any artefact is fetched.

---

**Verification:** every grounding paragraph cited in this rubric was read in full in the annexed draft Guidelines before the citation was relied on, following two corrections in which a paragraph was cited before being read. Nothing in this rubric derives from secondary coverage of the AI Act.
