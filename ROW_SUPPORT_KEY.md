# Key to row_support.json

`row_support.json` gives each of the 134 rows of the August record a status word and, for most rows, one or more codes from F01 to F15. This page says what they mean. No score changes here.

The codes come from the list of findings of the September 2026 source check. That list has no definitions for the status words, so their meanings below are read from the rows that carry them. The key was written with help from Anthropic's Claude, which is one of the scored products.

## The codes

| Code | Rows | What it says |
|---|---|---|
| F01 | Microsoft Copilot 2.3 | The page that describes a way to check content is about Microsoft Designer. No saved page says that it also covers the consumer Copilot. |
| F02 | FLUX 1.1, 1.2, 1.3, 2.4, 5.1 | The score assumed that FLUX makes only images. The saved page also shows controls for video clips and sound. Whether they work was not tested. |
| F03 | Gemini 2.4 | Google describes marking across its consumer products. That alone does not show that every kind of output from Gemini is covered. |
| F04 | Firefly 1.1, 1.2, 1.3, 5.1 | The scoring accepted a sentence saying that AI runs the product, but not a product name with "AI" in it. The rubric does not spell this rule out, and there is no proof that it was fixed before the scoring. |
| F05 | Synthesia 2.4 | Synthesia says in general that it marks audio, images and video. Its technical details describe only the marking of video. The score depends on how the two passages are read together. |
| F06 | 1.1, 1.2, 1.3 and 5.1 for all twelve products; Claude 1.4 | The dates and the state of each account come from the observer's own notes. They were not confirmed independently. A saved first screen does not show what every new user sees. |
| F07 | 1.1, 1.2, 1.3 and 5.1 for all twelve products | The check read the text of the saved pages, not how they looked. Whether a notice was visible or easy to notice was not tested. |
| F08 | 5.2 for all twelve products; 2.1 to 2.4 for Canva and Vibe; 1.4 for all but ChatGPT, Claude and Microsoft Copilot | The search found no page that answers the question, or the text of the page was not kept. This does not prove that no such page exists. |
| F09 | ElevenLabs 2.1 to 2.4 | The score note says that the page on SynthID marking had no date. The saved page does show dates: published on 25 June 2026, updated on 28 July 2026. It still describes a partial rollout. |
| F10 | Meta AI 2.1 to 2.4 | The saved page shows two dates, 6 February 2024 and 1 April 2025. It does not say which parts changed. |
| F11 | Brand Studio 2.1 to 2.4 | Stability AI writes that marking is being introduced. That does not show that it was finished, or that it was missing. |
| F12 | Firefly 2.1 to 2.4 | A list of examples on the saved page came out empty when its text was extracted. The page documents marking and checking for images, not for every kind of output. |
| F13 | ChatGPT 1.4 | The score note does not quote OpenAI's example answer exactly. The example has an opening phrase before it says that it is an AI model. The score was a close call. |
| F14 | 5.2 for all twelve products | The first version said that seven providers' pages could not be found (error 404). The score notes record four. This was a search for documents, not a test of accessibility. |
| F15 | 7.1 for all fourteen rows | The Commission's page states 82 signatories in Section 1, but its table has 83 names. Mistral AI is listed there as "Mistral". Signing does not show that a product follows the rules. |

## The status words

| Status word | Rows | What it says |
|---|---|---|
| `score_review_required` | 4 | The value is in doubt and needs a new decision. |
| `interpretation_review` | 53 | The value depends on how the question or the saved page is read. |
| `source_support_candidate` | 34 | The row is matched to a saved statement by the provider. That is what the provider says, not a test. |
| `search_record_only` | 27 | Only the outcome of the search is on record. |
| `bounded_negative_candidate` | 2 | A general page was found, but it did not answer the question. The search was limited. |
| `membership_trace_candidate` | 14 | The answer comes from the Commission's list of signatories. It is about the provider, not the product. |

"Candidate" means that the check proposed this reading. It did not accept any score anew.
