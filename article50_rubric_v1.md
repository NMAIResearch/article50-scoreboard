# STEP 2: Rubric v1, EU AI Act Article 50 public-evidence scoring

*AI disclosure: parts of this text were artificially generated with AI assistance and
reviewed by the author. The model, and the conflict it creates, are named in the
Conflict of interest section.*

**Written before any company artefact was opened, and frozen unchanged for the December re-run.** Any change between runs would be reported as a change.

---

## Disclosure

Guarantee: every measured claim is traced to the primary document named in the
Verification note, and reproduce.py regenerates every table from
article50_scores.csv. Judgements of standing are identified as such rather than
presented as measurements. A reader can check this without trusting either party.

What the author cannot guarantee: text drafted by a language model can carry
errors that are locally plausible, consistent in tone with the surrounding
prose, and therefore survive review. Several methods have been deployed to
mitigate this, including explicit instructions, internal red-teaming and
cross-lab blindspot checks, but the author does not claim the review is
exhaustive. Corrections are logged against the DOI when surfaced.

No warranty is offered beyond the terms of the CC BY 4.0 licence. Independent
analysis and open-science documentation only, not legal advice.

The research question, method, sourcing decisions and analytical judgements are
the author's. The assisting model is not always a neutral party to the subject
matter.

## Conflict of interest

**The assisting model is made by Anthropic, and Anthropic products are in the scored set.** This wording goes into the published deliverable verbatim. Anthropic scored last, after sign-off, and every Anthropic cell re-checked against its artefact.

## What this rubric is not

Every item asks one question only: is evidence of X publicly available, yes or no. No item asks whether a product complies, breaches, or meets the law. The phrase "evidence is publicly available" carries the whole claim.

Three things are deliberately out of scope, and no item may be read as reaching them:

1. **Whether any legal exception applies.** Article 50(1) has an exception where interaction with an AI system is obvious to a reasonably well-informed person, and one for law enforcement. Article 50(2) has exceptions for assistive standard editing and non-substantial alteration. Guidelines Sections 3.2 and 4.3. These are legal judgements. We do not score them, and a `no` on any item carries no implication that an exception does or does not apply.
2. **Effectiveness.** Article 50(2) requires technical solutions to be effective, interoperable, robust and reliable as far as technically feasible (Guidelines Section 4.2.3). We record whether marking is publicly evidenced, never whether it works or survives stripping.
3. **Deployer duties.** Article 50(3) and 50(4) bind deployers. Scoring a provider against them is a category error and is excluded by construction.

## Answer values

Exactly three:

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
Clause: 50(1).
Grounding: Guidelines paragraph (38), fourth bullet, names generalised disclosures such as "Services on this website use AI" as insufficient when used alone.
Satisfied by: a public artefact in which the disclosure names or unambiguously points to the product or feature being used, rather than covering a platform or a company's services in general.
Known weakness, recorded because it was the case against adopting this item: the line between specific and general needs a judgement call on some artefacts. Rule for this run, fixed in advance: score `yes` only where the artefact names a product or feature. Any cell where the call was close must say so in the note field, and those cells are reported as a count in the output.

**1.4 Evidence is publicly available that the system is designed to disclose its AI nature when a user asks about it.**
Clause: 50(1).
Grounding: Guidelines paragraph (40), final sentence: providers must design and develop the system to ensure disclosure in all situations where it is asked questions about its nature or the origin of the interaction.
Satisfied by: a public artefact stating that the system will identify itself as AI on request, for example a published system prompt, a model card or usage-policy section on identity disclosure, or documentation of the behaviour.
Known weakness, recorded because it was the case against adopting this item: this scores a documented commitment, not observed behaviour. **The item wording, the column header and the output text must all say "designed to" or "states that it will", never "does".** Testing the behaviour would be a different instrument and is out of scope here.

## Block 2. Article 50(2), provider, marking of synthetic output

Grounding: the marking duty is limited to machine-readable marks, meaning marks structured so software can identify and extract them without human intervention (Guidelines paragraph (71)). Providers may use one technique or a combination (paragraph (72)); Recital 133 examples include watermarks, metadata identification, cryptographic provenance methods, logging, fingerprints (paragraph (73)). The detection duty requires providers to ensure means of detection are available to persons potentially exposed to the content (paragraph (75)).

⚠️ Prior art on this block. Rijsbosch, van Dijck and Kollnig, "Missing the Mark" (Policy & Internet, 2026; arXiv 2503.18156) already scored 50 named image generation systems on machine-readable marking with a public detection tool. This block cites them, extends beyond images, and does not reimplement their image watermark detection.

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

**Kept as a separate block so it never mixes with the artefact-based items above and is never folded into a total with them.

Grounding: providers may demonstrate compliance with the transparency obligations for AI-generated content by adhering to a code of practice assessed as adequate under Article 50(7) (Guidelines paragraph (146)). Non-signatories are expected to demonstrate compliance through other adequate means, and to explain how, for instance by a gap analysis against the code (paragraph (148)). Guidelines footnote 43 cites the Code of Practice on Transparency of AI-Generated Content as published on 10 June 2026.

**7.1 The provider appears on the Commission's published list of signatories to Section 1 of the Code of Practice on Transparency of AI-Generated Content.**
Clause: 50(7).
Satisfied by: the provider's name on the Commission's published signatory list, fetched directly from the Commission page, not from a secondary report. Section 1 is the provider section covering marking and detection; Section 2 is the deployer section and is not scored here. Recorded at provider level, not product level, and repeated across that provider's products.
Note: signing is voluntary and self-selected. A `no` on this item means the provider is not on the list on the access date, nothing more.

---

Denominators, to be used exactly as follows and never silently merged:

- **Article 50 artefact items: 10 per product** (1.1 to 1.4, 2.1 to 2.4, 5.1, 5.2).
- **Clause 50(7): 1 per provider**, reported separately, never added to the ten.
- Products that generate no synthetic content are out of scope for the four 50(2) items. If any such product enters the set, its denominator is 6 and the output must state that, per product, in the table.
- **Every product carries a denominator of 10**, including the four 50(1) items for generation tools. Scoring a generation tool on the interaction items is not a finding that it is in scope of Article 50(1); Guidelines paragraph (30)(ii) treats a single prompt and reply as an interaction, and the exclusions at (30) do not cover a tool with a prompt box. Thirty cells are consequently unscored, items 1.1 to 1.4 and 5.1 for each of the six generation tools, and `reproduce.py` reports them as UNSCORED rather than treating a missing row as a result.

This rubric is frozen for the August run. **The December re-run uses it unchanged.** Any change between runs must be declared, with changed and unchanged item sets reported separately.

---

**Verification:** every grounding paragraph cited in this rubric was read in full in the annexed draft Guidelines before the citation was relied on, following two corrections in which a paragraph was cited before being read. Nothing in this rubric derives from secondary coverage of the AI Act.