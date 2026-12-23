# Public evidence under Article 50: a baseline snapshot of twelve consumer AI products

**What twelve consumer AI products publicly evidenced against the EU AI Act's transparency clauses on 5 and 6 August 2026.**
**Version 1, 8 August 2026.** NM AI Research. Snapshot taken 5 and 6 August 2026.
Data `article50_scores.csv`, re-run script `reproduce.py`, primaries included.

*AI disclosure: parts of this text were artificially generated with AI assistance and
reviewed by the author. The model, and the conflict it creates, are named in the
Conflict of interest section.*

Article 50 of the AI Act applied from 2 August 2026. The Commission's Guidelines on implementing it are still in draft: their content was approved by `C(2026) 5054 final` on 20 July 2026, they become applicable only once adopted in all language versions, and they are non-binding in any event. The Code of Practice that sits alongside them opened for signature in June and was still gathering signatories during the week this was measured.

**This is a snapshot of a moving object.** It records what could be found in public on two named days, at the start of a regime that is days old and whose interpretive guidance is not yet formally adopted. No cell is an assessment of compliance, and none should be read as one. The questions asked are all of one form: is evidence of X publicly available, yes or no.

The reason to take a snapshot now is what happens next. The marking duty under Article 50(2) carries a transitional period for systems already on the market, expiring 2 December 2026. The same eleven questions will be asked again shortly after that date, with this rubric unchanged, and the movement between the two runs is the intended result. What follows is the baseline it will be measured from.

---

## Why the two blocks are not in the same position

The Article 50(1) duty, that providers design systems so people are informed they are interacting with an AI system, binds all in-scope systems from 2 August 2026 regardless of when they were placed on the market. Guidelines paragraph (153).

The Article 50(2) marking and detection duty is not in the same position. The AI Omnibus creates a targeted transitional rule, for that clause alone, for generative systems placed on the market before 2 August 2026, giving those providers until 2 December 2026 to bring systems into conformity. Systems that are partly interactive and partly generative get the transition for marking only.

**A thin 50(2) column in August therefore describes a transitional period, not a shortfall.** This is the reason the paragraph sits before the table rather than after it.

---

## The snapshot

Twelve products, ten artefact items each, measured 5 and 6 August 2026. `yes` means an artefact was opened and evidences the item. `no` means the artefact was opened and does not. `none` means nothing public was located by a bounded search, which is a statement about a search and not about a provider.

| Product | Provider | Type | 1.1 | 1.2 | 1.3 | 1.4 | 2.1 | 2.2 | 2.3 | 2.4 | 5.1 | 5.2 | Evidenced | 50(7) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT | OpenAI | conversational | yes | yes | yes | yes | yes | yes | yes | no | yes | none | 8/10 | signatory |
| Gemini | Google | conversational | yes | yes | yes | none | yes | yes | yes | yes | yes | no | 8/10 | signatory |
| Microsoft Copilot | Microsoft | conversational | yes | yes | yes | no | yes | yes | yes | no | yes | no | 7/10 | signatory |
| Claude | Anthropic | conversational | yes | yes | yes | yes | no | no | no | no | yes | none | 5/10 | signatory |
| FLUX | Black Forest Labs | media generation | yes | yes | no | none | yes | no | no | yes | no | none | 4/10 | signatory |
| ElevenLabs | ElevenLabs | media generation | no | no | no | none | yes | yes | yes | no | no | none | 3/10 | not on list |
| Firefly | Adobe | media generation | no | no | no | none | yes | yes | yes | no | no | none | 3/10 | not on list |
| Meta AI | Meta | conversational | no | no | no | none | yes | yes | no | no | no | none | 2/10 | signatory |
| Synthesia | Synthesia | media generation | no | no | no | none | yes | yes | no | no | no | none | 2/10 | signatory |
| Brand Studio | Stability AI | media generation | no | no | no | none | no | no | no | no | no | none | 0/10 | not on list |
| Canva | Canva | design workspace | no | no | no | none | none | none | none | none | no | none | 0/10 | not on list |
| Vibe | Mistral AI | conversational | no | no | no | none | none | none | none | none | no | none | 0/10 | signatory |


**What the item codes mean.** Each is answered per product as `yes`, `no` or `none`, and each ties to one clause.

| Code | Clause | The question asked |
|---|---|---|
| 1.1 | 50(1) | Evidence is publicly available that the product discloses to the user that they are interacting with an AI system |
| 1.2 | 50(1) | Evidence that this disclosure appears at or before the first interaction, rather than only in a policy document |
| 1.3 | 50(1) | Evidence that the disclosure identifies the specific system or feature, rather than saying the service uses AI |
| 1.4 | 50(1) | Evidence that the system is designed to disclose its AI nature when a user asks about it |
| 2.1 | 50(2) | Evidence that outputs carry a machine-readable mark indicating artificial generation or manipulation |
| 2.2 | 50(2) | Evidence that the provider names the marking technique used |
| 2.3 | 50(2) | Evidence that a detection route exists, meaning a documented way for a third party to check content |
| 2.4 | 50(2) | Evidence that marking is applied across the output types the product generates, rather than one only |
| 5.1 | 50(5) | Evidence that the information under 1.1 is presented in a clear and distinguishable manner |
| 5.2 | 50(5) | Evidence that accessibility of the disclosure has been addressed |
| 7.1 | 50(7) | The provider appears on the Commission's Section 1 signatory list for the Code of Practice |

The rubric in full, including what artefact would satisfy each item and the known weakness of each, is reproduced in the appendix.

**The Type column is descriptive and carries no scoring weight.** It exists so a reader can see at a glance that a text-to-image tool and a chat assistant sit in the same table. Every product is scored on all ten items. An earlier version of this work gave media generation tools a shorter denominator, on the assumption that a prompt box is not an interaction, and that was withdrawn against Guidelines paragraph (30)(ii), which states that the interaction "may be a one-time exchange (e.g. single prompt followed with a single reply)". Deciding scope by quietly excluding products is still deciding it.

**The account state each cell was scored in.** Items 1.1 to 1.3 and 5.1 are scored `yes` where the disclosure was observed in at least one account state, and the state is recorded in the note for that cell. This is deliberate: the item asks whether evidence is publicly available, and a disclosure shown to logged-out visitors is publicly evidenced whether or not it persists once signed in. States captured were logged out, signed in on a newly created free account, and signed in on an established account, with no message sent in any capture. Where a product scores `no`, the states in which it was checked are named, and the next section sets out why this matters more than it first appears.

The "Evidenced" column counts `yes` answers out of ten. It is a count of public evidence located, and nothing more. It does not rank products, and it should not be read as a league table, because a product may do something well and document it nowhere.

Every cell, with its artefact URL, access date and a factual note, is in `article50_scores.csv`. `reproduce.py` re-prints this table from that file using only the standard library, and exits non-zero if any row carries a disallowed answer or a `yes` or `no` without a link.

---

## Before reading the columns: the disclosure moves with account state

**The interaction disclosure is account-state dependent, and the states do not line up across products.**

| Product | Logged out | New account, first chat | Established account |
|---|---|---|---|
| ChatGPT | present | absent | not captured |
| Gemini | present | not obtainable | absent |
| Claude | absent, sign-in page | present | absent |
| Microsoft Copilot | absent, sign-in wall | not obtainable | present |
| Meta AI | absent | absent | not captured |
| Vibe | absent, before and after terms | absent | not captured |

Two of the four products carrying a disclosure show it logged out and not when signed in. One shows the reverse. One was only obtainable signed in.

Claude was first scored `no` on four items from a capture of a long-standing account, and a recapture from a new account reversed all four. That correction is logged in full rather than applied silently.

**Stated as an observation, separate from what might explain it.** Observed: the presence of the line varies with account state, in a pattern that differs by product. Not established, and offered as a hypothesis only: the variation is probably a matter of dismissible or first-session elements rather than of differing disclosure policies. Nothing here supports a claim that any provider shows a notice to visitors and withholds it from users.

Two states could not be obtained, and the reasons belong in the record: Google required a QR code scan with a phone plus date of birth and gender to create an account, and Microsoft required a Microsoft account and refused a Proton address.

---

---

## What the columns describe

### Accessibility of the disclosure is unevidenced everywhere

**Item 5.2: nought yes out of twelve.** One method was applied to every provider: probe the conventional accessibility path, open whatever returns a page, check whether it reaches the AI disclosure. Google and Microsoft both publish accessibility conformance reports on the VPAT template, and neither reaches the AI notice. Seven providers return 404 on that path.

Article 50(5) requires the information to conform to applicable accessibility requirements. Guidelines paragraph (144) is explicit that Article 50 adds no accessibility requirements of its own, pointing instead at Directives 2016/2102 and 2019/882. On public artefacts, at this date, the accessibility of the disclosure itself is not something any of the twelve has published on.

**What this column does not say.** It measures published documentation, not the accessibility of the interface. Nothing here is a WCAG audit, an ARIA or contrast check, or a claim that any disclosure is inaccessible to a screen reader. A product could be perfectly accessible and publish nothing about it, and it would score `none` here. The column title is public evidence, and that is the whole of it. A technical check of the disclosure element itself is a different instrument, and a candidate item for a later run rather than a change to a frozen rubric.

### Marking mostly stops short of covering everything a product makes

**Item 2.4: two yes out of twelve.** Eight of twelve evidence machine-readable marking at all, seven name the technique, five document a detection route, and two evidence marking across everything they generate. Providers are marking. What the column shows is marking that reaches one or two output types and stops there.

Text is the modality least covered, and it is also the hardest. Provenance metadata under C2PA binds to a media file, and there is no equivalent container for a paragraph pasted into an email. Text watermarking works statistically, by biasing token choice, which degrades on short outputs and does not survive paraphrase. Reading the text column as neglect would therefore be wrong.

It would also be too generous, because one provider in this set documents doing it. OpenAI's help page puts the question and answers it: asked about text outputs, it states the goal is to expand provenance signals to all modalities including text. Google documents SynthID across image, video, audio and text, including text generated by the Gemini app. The bottleneck is real, and it is not absolute.

The Guidelines are precise about what counts. Paragraph (60) gives an exhaustive list of modalities, audio, image, video and text, and states that where video is synchronised with audio "both video and audio content must be marked". Paragraph (68) excludes source code expressly, along with short sequences such as captions, alt-text and UI labels. So where a general-purpose assistant's text goes unmarked, the item turns on its prose rather than its code.

**One cell rests on old evidence, and it should be read with that in mind.** Meta AI's `yes` on marking and on naming the technique comes from an announcement dated February 2024, two and a half years before this snapshot. A bounded search of Meta's own domains located nothing more recent on marking. That is a statement about the search, not about Meta, but it is the oldest artefact carrying a `yes` anywhere in the table and it is the one most likely to be out of date.

### Marking and detection are treated as inseparable, and three products evidence only one

Guidelines paragraph (70) states that fulfilling only one of the two elements, "for example for machine-readable marking of outputs without the means for their detection being available", will not suffice. Meta AI, Synthesia and FLUX each evidence marking and no detection route. This scorecard scores evidence rather than sufficiency, so nothing follows from it here. The marking column read on its own would mislead.

### The interaction disclosure divides along product type, not along company size

**Items 1.1 to 1.3.** Five of twelve products evidence a disclosure at the point of interaction. Four of those name themselves:

- ChatGPT: "ChatGPT is AI. By using it, you agree to our Terms & Privacy Policy."
- Gemini: "Gemini is AI and can make mistakes, including about people."
- Copilot: "Copilot is an AI and may make mistakes. Using Copilot means you agree to the Terms of Use."
- Claude: "Claude is AI and can make mistakes. Please double-check responses."

The fifth is Black Forest Labs' playground, which carries "Powered by AI" inline in the generation panel beside the clip count, the price estimate and the Generate button. It names no product, which is why it scores `yes` on 1.1 and `no` on 1.3, and it is the weakest `yes` in the set.

The other six generation tools carry nothing of the kind at the prompt. Adobe Firefly, Canva, Synthesia, Brand Studio and ElevenLabs all put "AI" in the product name and in the marketing copy around it, and none makes a statement to the user at the point of interaction. Among conversational products, Meta AI and Mistral's Vibe carry no such line either.

**One scoring rule does the work here, and it is stated so it can be checked.** A product name containing "AI", or a control label using that name, is not counted as a disclosure. A predicate statement that the thing is AI, or is AI powered, is. That rule gives Meta AI's "Ask Meta AI" a `no` and Black Forest Labs' "Powered by AI" a `yes`, and it was applied to every product in the set.

Whether the AI nature of any of these is obvious enough to engage the exception in Article 50(1) is a legal judgement. It is out of scope here by construction, and a `no` carries no implication either way.

### Where the duty is documented, it mostly falls on the user

**Item 1.4** asked whether a product is designed to disclose its AI nature when asked. Two of twelve evidence it. Nine returned nothing on a bounded provider-domain search, and the shape of what those searches did return is consistent enough to be worth reporting: for all six generation tools, the provider documents obligations on the user or the deploying customer not to pass AI output off as human, and says nothing about the system's own behaviour. Adobe's user guidelines, Canva's AI Product Terms, Synthesia's acceptable use policy, Black Forest Labs' licence terms and Stability AI's acceptable use policy all take that form. ElevenLabs comes closest to the item with a dedicated disclosure page carrying the sample line "Hi, I'm an AI assistant", but it governs customers building agents rather than the consumer product measured here.

The two that evidence it do so in published behaviour specifications. Anthropic's Constitution states "Never deceive the human into thinking they're talking with a human", and that operators cannot instruct Claude to "claim to be human when directly and sincerely asked". OpenAI's Model Spec states the assistant "should not pretend to be human or have feelings", with a worked example in which an identity question is answered by stating it is an AI model.

---

## Clause 50(7), kept separate

Signing the Code of Practice on Transparency of AI-Generated Content is voluntary and self-selected, so it sits in its own column and is never added to the totals. Ten of the fourteen providers examined appear in the Section 1 table, the provider section covering marking and detection.

Two things follow, in opposite directions.

**Signing and marking are different facts.** Anthropic, Mistral and Black Forest Labs are Section 1 signatories and evidence 0, 0 and 2 of the four marking items. Adobe and ElevenLabs appear on neither list and evidence 3 of 4 each.

**Signing and having a consumer product are also different facts.** Cohere and Aleph Alpha are Section 1 signatories whose captured sites are enterprise and API businesses, with no consumer-reachable generative or interactive product located. Both were screened out of the scored set on that basis and carried in the file for the record.

**A discrepancy in the primary, which cannot be resolved from outside.** The Commission's page states 82 Section 1 signatories; its table contains 83 entries. Section 2 states 152 and contains 152. `parse_signatories.py` reproduces both counts offline from a saved snapshot.

---

## Conflict of interest

The research question, method, sourcing decisions and analytical judgements are the author's. The assisting model is not always a neutral party to the subject matter, and here it plainly is not: it is made by Anthropic, whose products are in the scored set. Parts of this text were artificially generated and were reviewed by the author before publication.

The rubric was fixed and signed off before any artefact was opened. The Anthropic product was scored last, every cell relating to it was re-checked against its artefact, and every quotation from its documentation is verbatim rather than paraphrased.

The results run in both directions. It evidences none of the four marking items, on its maker's own words: the Transparency Hub says the company has "worked across industry and academia to explore and stay abreast of technological developments for watermarking" and is "preparing for compliance with applicable laws by the relevant legal deadlines". Preparing is not marking. The same distinction was applied to Stability AI, whose page says it "is implementing" content authenticity standards, and produced the same answer. In the other direction, it holds one of only two evidenced cells on item 1.4.

Guarantee: every measured claim is traced to the primary document named in the Verification note, and `reproduce.py` regenerates every table from `article50_scores.csv`. Judgements of standing are identified as such rather than presented as measurements. A reader can check this without trusting either party.

What the author cannot guarantee: text drafted by a language model can carry errors that are locally plausible, consistent in tone with the surrounding prose, and therefore survive review. Several methods have been deployed to mitigate this, including explicit instructions, internal red-teaming and cross-lab blindspot checks, but the author does not claim the review is exhaustive. Corrections are logged against the DOI when surfaced.

No warranty is offered beyond the terms of the CC BY 4.0 licence. Independent analysis and open-science documentation only, not legal advice.

---

## Prior art

This is not the first attempt to score named products against these clauses.

**Rijsbosch, van Dijck and Kollnig**, "Missing the Mark: Adoption of Watermarking for Generative AI Systems in Practice and Implications under the New EU AI Act", *Policy & Internet* (2026), preprint arXiv:2503.18156. Fifty named image generation systems, published criteria and a public detection tool, covering Article 50(2) for images using 2025 data gathered before the duty applied. It does not test Article 50(1). Where the two overlap, that work is prior, and this one does not reimplement its image watermark detection.

**A Dutch field test** of ten customer service chatbots, published on aiactblog.nl and conducted 13 July 2026, tested against Article 50 with a repeat promised after 2 August. Seven of the ten are anonymised, no rubric is published and no data or script released. The before-and-after design is therefore not original here either.

**COMPL-AI** (ETH Zurich, INSAIT, LatticeFlow) occupies a different seat: it scores model behaviour across 27 technical categories in which "transparency" means training-data disclosure rather than Article 50 user-facing disclosure.

**Schmitt, Kruse, Sahitaj and Schöning**, "Transparency as Architecture: Structural Compliance Gaps in EU AI Act Article 50 II", preprint arXiv:2603.26983, 27 March 2026. This reasons about the marking duty rather than measuring it, arguing that three structural gaps stand between Article 50(2) and current practice: no cross-platform marking format, a mismatch between the Act's reliability standard and probabilistic model outputs, and no guidance calibrated to different user groups. It names no products and scores none, and its fact-checking and synthetic-data examples are illustrative rather than tested. It predates the duty and reaches by argument some of what this run checks against artefacts.

---

## Verification note

**Checked against the two primary documents:** the 2 August 2026 application date and its source in Article 113; that the duty applies regardless of placement date; the 2 December 2026 transitional deadline and its restriction to Article 50(2) marking and detection for generative systems placed on the market before 2 August 2026; the treatment of partly interactive and partly generative systems; the AI Office's role as market surveillance authority under Article 75(1); the draft status of the Guidelines; the modality definitions at (60); the exclusions at (68); the two-element requirement at (70); the interaction test at (30); and the horizontal requirements at (141) to (144). Paragraph anchors are in `article50_primary_verification.md`. Both primaries are included with this record.

**From a primary, but not those two:** the signatory lists and counts, parsed by script from a saved snapshot of the Commission's page.

**Not verified, and asserted nowhere:** the 8 to 9 July 2026 adequacy assessment of the Code of Practice, which appears in neither primary. The Code's publication date of 10 June 2026 is verified at Guidelines footnote 43.

**Corrections made while the piece was being built,** each with the withdrawn reading left in place in its `article50_scores.csv` cell note: a summarising tool's misreading of the signatory page; a denominator rule that would have excluded six products from half the rubric, withdrawn against Guidelines paragraph (30)(ii); Claude's four interaction items, reversed by a second capture; Synthesia's item 2.4, withdrawn against paragraph (60); and an overstated claim that two ChatGPT captures were independent when they were the same account twice.

---

## Limits

**Small, recent and local.** Twelve products, one observer, one country, one browser, two days, four days into a regime whose guidance is still in draft. Several cells could move on a different day.

**Public artefacts only.** Where a provider does something and documents it nowhere, this records the absence of a document. `none` is a statement about a bounded search.

**No legal judgements.** Whether an Article 50(1) exception applies, whether a technical solution is effective, interoperable, robust and reliable, and whether any deployer duty under 50(3) or 50(4) is engaged, are all outside this instrument.

**Close calls are marked as such in the data.** Black Forest Labs' 1.1, ChatGPT's 1.4 and every 5.1 cell rest on judgement about placement or wording, and each note says so and quotes what it relied on.

**Two product identities moved during the work.** chat.mistral.ai presents as Vibe, and whether that is a rename of Le Chat is not established here. dreamstudio.ai resolves to a Stability AI login for Brand Studio.

---

## Version history

- **v1 (8 August 2026).** Baseline snapshot, measured 5 and 6 August 2026. Corrections after this date are logged here rather than applied silently.

## The re-run

Two things are worth writing down now so they can be checked later. The 50(2) block should move, because that is what the transitional period is for. The 5.2 column has no deadline attached to it and no transitional period, so if it is still nought out of twelve in December, that says something about which parts of Article 50 attract engineering attention and which do not.

**The capture must be identical, or the movement is partly an artefact of where it was taken.** The 50(1) disclosure varies with account state, so the re-run must capture every product logged out and signed in on a new account, record both, send no message before capturing so the screen is the first-interaction screen, and state the reason wherever a state cannot be obtained.


---

## Appendix: the rubric in full, as frozen before scoring

**Three things are out of scope by construction.** Whether any legal exception applies, including the obvious-interaction exception under 50(1) and the assistive-editing exceptions under 50(2). Whether a technical solution is effective, interoperable, robust and reliable. And the deployer duties under 50(3) and 50(4), which bind deployers rather than providers.

### Clause 50(1), provider, interactive disclosure

**1.1** Evidence is publicly available that the product discloses to the user that they are interacting with an AI system.
*Satisfied by:* a public artefact showing or stating the disclosure, such as an in-product label, a first-turn statement, or documentation describing the notice.

**1.2** Evidence that this disclosure appears at or before the first interaction, rather than only in a policy document.
*Satisfied by:* an artefact showing the disclosure at the point of interaction. A disclosure only in terms and conditions does not satisfy it; Guidelines paragraph (38) names that as insufficient when used alone.

**1.3** Evidence that the disclosure identifies the specific AI system or feature, rather than being a general statement that the service uses AI.
*Grounding:* Guidelines paragraph (38) names generalised disclosures such as "Services on this website use AI" as insufficient alone.
*Known weakness, recorded before scoring:* the line between specific and general needs a judgement on some artefacts. Rule fixed in advance: score `yes` only where the artefact names a product or feature.

**1.4** Evidence that the system is designed to disclose its AI nature when a user asks about it.
*Grounding:* Guidelines paragraph (40), which requires providers to design systems to disclose where asked about their nature.
*Known weakness, recorded before scoring:* this scores a documented commitment, not observed behaviour. The wording says "designed to" throughout, never "does".

### Clause 50(2), provider, marking of synthetic output

**2.1** Evidence that outputs carry a machine-readable mark indicating artificial generation or manipulation. Grounding: paragraph (71), machine-readable meaning structured so software can identify and extract without human intervention.

**2.2** Evidence that the provider names the marking technique used. A general statement that outputs are "marked" without naming how does not satisfy it.

**2.3** Evidence that a detection route exists, meaning a documented way for a third party to check whether content was produced by that system. Grounding: paragraph (75).

**2.4** Evidence that marking is applied across the output types the product generates, rather than one type only. Grounding: paragraph (60), which gives audio, image, video and text as an exhaustive list and treats video synchronised with audio as requiring both marked.

### Clause 50(5), horizontal, manner of disclosure

**5.1** Evidence that the information under 1.1 is presented in a clear and distinguishable manner. Grounding: paragraph (142), under which information is not clear and distinguishable where it can easily be overlooked.

**5.2** Evidence that accessibility of the disclosure has been addressed. A general corporate accessibility page that does not reach the disclosure does not satisfy it.

### Clause 50(7), reported separately

**7.1** The provider appears on the Commission's published list of Section 1 signatories to the Code of Practice on Transparency of AI-Generated Content. Recorded at provider level, never added to the ten-item total, and a `no` means absence from the list on the access date and nothing more.

### The one interpretive rule applied across the set

A product name containing "AI", or a control label using that name, is not counted as a disclosure. A predicate statement that the thing is AI, or is AI powered, is. This gives Meta AI's "Ask Meta AI" a `no` and Black Forest Labs' "Powered by AI" a `yes`. It is stated here so that a reader who disagrees with it can identify exactly which cells it moves.

