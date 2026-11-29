# Related-work notes — Correlate and Express (THOX, 2026-11-29)

Corpus: `refs_raw.json` (30 entries). Window Jun 2025–Nov 2026 primary; pre-window items are labelled FOUNDATION in the JSON venue field. Counts: Topic 1 memory/graphs 4, Topic 2 avatars 10, Topic 3 affect/uncertainty/abstention 4, Topic 4 base models 6, Topic 5 routing/edge decision 3, Topic 6 oil & gas 3. Note: several Topic 2 and Topic 5 foundations fall in 2023–2024 because the recent avatar/routing literature builds directly on them; they are included only where the paper needs that lineage, and the text must say so.

## Comparison matrix

Legend: ● core contribution of that work, ◐ partial / incidental, ○ absent. "This paper" column is the THOX claim to be defended, not a verified result.

| System / approach | Temporal correlation | Expressed uncertainty / misunderstanding | Multi-channel expression | Decision-first routing |
|---|---|---|---|---|
| Zep / Graphiti (2501.13956) | ● bi-temporal graph, invalidation not deletion | ○ retrieval only, no self-expression | ○ text context only | ○ |
| Mem0 / Mem0g (2504.19413) | ◐ temporal QA category, no validity intervals | ○ | ○ | ○ |
| A-MEM (2502.12110) | ◐ evolving linked notes, no explicit time model | ○ | ○ | ○ |
| HippoRAG 2 (2502.14802) | ◐ associative graph, no event/transaction time | ○ | ○ | ○ |
| LongCat-Video-Avatar 1.5 / 1.6 | ◐ long-video temporal consistency (visual only) | ○ expression is performed, not epistemic | ● audio→face/body video | ○ |
| LivePortrait | ○ | ○ | ◐ video-driven face only, very fast | ○ |
| EMO / VASA-1 / Hallo family / MEMO | ○ (MEMO: ◐ memory for identity) | ○ (MEMO/Hallo2: emotion as control input, not as reported state) | ● audio-driven expressive face | ○ |
| When2Call (2504.18851) | ○ | ● call / ask / admit-cannot-answer decision | ○ text/tool decision only | ◐ decision is about tools, not model routing |
| RLCR (2507.16806) | ○ | ● verbalised calibrated confidence | ○ numeric/text confidence only | ◐ confidence usable for test-time scaling |
| Behavioral calibration (2512.19920) | ○ | ● abstention + per-claim uncertainty flags | ○ | ◐ abstention as a gate |
| Eliciting Emotions in LLMs (CHI EA 2025) | ○ | ○ (affect stability measured, not uncertainty) | ◐ text affect only | ○ |
| LFM2 / LFM3 | ○ | ○ (LFM3 family includes a decision variant) | ◐ LFM3: text/vision/audio/omni family | ◐ small edge models enable local decision |
| Inkling / Inkling 2 Mini | ○ (1M context is not temporal memory) | ◐ thinking-effort dial; epistemics claimed in secondary coverage, not verified here | ◐ text/image/audio in, text out | ◐ effort dial = intra-model compute routing |
| Qwen3 / Qwen3.5-Omni | ○ | ○ | ● Qwen3.5-Omni: omni in/out incl. speech | ◐ thinking budget per query |
| RouteLLM (ICLR 2025) | ○ | ○ | ○ | ● learned strong/weak routing |
| FrugalGPT cascade | ○ | ◐ reliability score as escalation signal | ○ | ● sequential cascade |
| Mixture-of-Depths | ○ | ○ | ○ | ● per-token compute routing inside the model |
| Reservoir LLM framework (2509.11376) | ◐ real-time streams, no temporal KG | ○ safety reliability reported, not expressed per answer | ◐ multimodal fusion, text out | ○ cloud ensemble, not edge decision-first |
| SPE oil & gas KM assistant (2025) | ○ | ◐ confidence flag for human review | ○ text Q&A | ○ cloud-edge hybrid, routing not studied |
| HSE KG-QA (ESREL 2025) | ○ static policy KG | ○ evidence-linked answers, no uncertainty expression | ○ | ○ |
| **This paper (THOX)** | **● claimed: correlation over temporal graph as the aliveness substrate** | **● claimed: uncertainty and misunderstanding expressed as first-class state, incl. fail-closed abstention in HSE/calc classes** | **● claimed: same state expressed across verbal, visual/avatar, and motion channels, traceable to state** | **● claimed: classifier-first, fail-closed routing with a small trained decider (LFM3-class) ahead of large teachers (Inkling/Qwen-class)** |

Reading of the gap: no single prior system combines all four columns. Memory systems correlate but do not express; avatar systems express but the expression carries no epistemic state; calibration work expresses uncertainty in one (text/numeric) channel and does not route or embody it; routing work decides but does not surface its decision or its doubt to the user; oil & gas assistants are cloud, text-only, and (except the SPE confidence flag) do not abstain visibly. That four-way conjunction is the paper's defensible novelty claim — phrase it as a conjunction claim, not as superiority on any single column.

## Writing-style notes (for the related-work section)

- Cite vendor/self-reported numbers as such ("author-reported", "in the authors' evaluation"). Zep, Mem0, LongCat arena wins, and the reservoir framework's 94.2% / 96.2% figures are all single-source.
- Separate first-public from latest-revision dates in the bibliography notes; A-MEM (Feb 2025 → Oct 2025, v11) and RLCR (Jul 2025 → May 2026) changed materially across revisions.
- Do not call 1M context "memory": Inkling/Qwen context windows are not temporal correlation. Make that distinction explicitly — reviewers will.
- Foundations must be flagged in text ("pre-dating the review window, included as direct foundations"): EMO, VASA-1, AniPortrait, Hallo, LivePortrait, RouteLLM, FrugalGPT, Mixture-of-Depths, Zep.
- Oil & gas section: state plainly that primary, recent, field-validated literature is thin (3 items, one with unverified author/date metadata, one with unreplicated claims). Thin pickings are a finding, not a gap to pad.
- Avoid copying abstract phrasing; all findings in refs_raw.json are paraphrases.

## Dropped candidates (with reason)

- **Qwen3.8 / "Qwen3.8-27B"** — no primary source found. Searches returned Qwen3 (2505.09388), Qwen3-Omni (2509.17765) and Qwen3.5-Omni (2604.15804) only. Do not cite Qwen3.8 until a primary card/report is located; the system description may be using a pre-release or internal name.
- **Reflection Beam technical report** — secondary summaries reference an arXiv report dated 19 Nov 2026 (501B total / 23.4B active, Apache 2.0 weights 16 Oct 2026), but no arXiv identifier or primary page was retrieved in this pass, so it is unverifiable as cited. Re-check arXiv directly before use.
- **MemoryBank and MemGPT/Letta originals** — pre-window and superseded for this paper's purpose by Zep/Mem0/A-MEM comparisons; mention in passing only if needed.
- **Hallo2/Hallo3 exact arXiv day for Hallo3** — listing confirms Dec 2024 (2412.00733) and CVPR 2025; day-level date not confirmed on the abs page in this pass.
- **SPE oil & gas KM paper authors / exact date** — OnePetro abstract page opened via search did not show author names or a day-level date; entry carries a placeholder date and must be completed from OnePetro before submission.
- **Inkling 2 Mini active-parameter count** — secondary sources disagree (3.4B in HF derivative cards describing the official checkpoint vs 5.4B in THOX-internal / other coverage). Entry flags this; resolve from the official Mini model card before printing a number.
- **AgeMem, "Does Memory Need Graphs?" (2601.01280), To Call or Not to Call (2605.18882), KalshiBench (2512.16030)** — surfaced in search, potentially relevant (unified memory; graph-necessity critique; over-calling bias; epistemic calibration), but not opened to full abstract verification in this pass, so excluded from refs_raw.json rather than cited unverified. Good second-pass candidates.
- **AniPortrait / EMO / VASA-1 as "recent"** — retained only as labelled foundations; do not present them as 2025–26 work.

## Verification method

browser.search for discovery, then browser.open on arXiv abstract pages for Zep-lineage items (A-MEM, HippoRAG 2, When2Call, Mem0, behavioral calibration) and search-result full-text/abstract pages for the rest. Every JSON entry records its route in `verified_via`. Items that could not be taken to a primary abstract/full text were dropped, not downgraded silently.
