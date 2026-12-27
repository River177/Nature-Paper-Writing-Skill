# Introduction / Opening Main (*Nature* & *Nature* Portfolio — Responsible AI & Society)

In ***Nature* main**, the opening section has **no "Introduction" heading**—it begins directly under the bold Summary paragraph and flows straight into the first declarative Results heading. In ***Nature* portfolio journals** (*NMI*, *Nat. Hum. Behav.*, *Nat. Med.*, *Nat. Commun.*, *Nat. Comput. Sci.*), an explicit `Introduction` heading is standard. Regardless of journal, the rhetorical architecture is unified (`references/corpus-profile.md`).

## 1. Empirical Targets (n = 71 Unified Corpus)

From `references/corpus-profile.md` (`corpus_stats.json`):
- **Word count**: median **791** words (p10–p90: **507–1,355**; aim tighter, ~500–800 words, for *Nature* main).
- **Paragraphs & sentences**: median **6** paragraphs (p10–p90: 4–10); median **32** sentences (p10–p90: 19–55).
- **Rhetorical timing**: the concrete **Gap / Risk** first appears early at median position **0.133** (p10–p90: 0.023–0.500; n = 69), and the **Contrast** against prior work/assumptions first appears at median position **0.310** (p10–p90: 0.136–0.768; n = 42). Never bury the gap in the final paragraph.
- **Style**: mean sentence length median **25.3** words (p10–p90: 22.3–29.4); numbers median **4** (p90: 14); connectors median **0.95 / 100 words** (p90: 1.54); trailing participial clauses median **10.3%** (p90: 25.0%); zero em-dashes.

## 2. The 5-Move Responsible AI Introduction Arc

1. **Broad societal, clinical, or scientific anchor (Paragraph 1)**: Open with the human, institutional, or epistemic stake of AI deployment—never with *"In recent years, large language models have attracted increasing attention."* Ground the opening in a real-world phenomenon (medical triage, public deliberation, judicial/hiring decisions, scientific literature integrity, human–AI collaboration).
2. **Credit specific prior progress and existing safeguards (Paragraph 2)**: Cite concrete prior advances in AI capabilities, safety alignment, fairness auditing, or behavioral evaluation, introducing the specific benchmarks, paradigms, or assumptions your study will test or challenge.
3. **Isolate the concrete gap, disparity, or unresolved causal tension (Paragraphs 2–3)**: State explicitly *what* fails, *who* is affected, *under what condition*, and *why* existing benchmarks, closed-API evaluations, or technical mitigations miss it. Name 1–3 closest prior studies and state one checkable difference (e.g., open-weight replication, causal counterfactual design, blinded domain-expert evaluation, disaggregated subgroup audit, or ecological validity).
4. **The `Here we …` pivot & study design (Paragraphs 4–5)**: State your central research question, hypothesis, or auditing framework directly. Explain the experimental or computational strategy in plain multidisciplinary language (mentioning model families, human/expert baselines, or causal controls at a high level, and pointing to **Fig. 1** if it is an overview/study-design schematic).
5. **High-level preview of findings & broader significance (Final Paragraph)**: Synthesize the main discoveries in 2–4 crisp prose sentences (avoiding conference-style bulleted contribution lists), previewing both the core risk/mechanism and mitigation/residual-risk takeaway, and bridge directly into the first declarative Results subsection.

## 3. Rules & Anti-Patterns
- **No separate Related Work section**: *Nature*-family papers weave targeted positioning directly into Introduction paragraphs 2–3 and Discussion.
- **No bulleted "Our contributions are threefold:" lists**: write a tight closing prose paragraph instead.
- **No implementation trivia**: keep API parameters, prompt templates, IRB protocol numbers, and statistical formulas in Methods.
- **No anthropomorphic framing or hype**: describe AI outputs and measurable risks objectively.
- **No repetition with the Abstract**: expand the scientific and societal context rather than recycling Abstract sentences verbatim.
- **Say each claim once**: follow the Step 4 claim index so the gap, design, and headline preview each have one home.

## 4. Checklist
- [ ] Opening sentence anchors a broad societal, clinical, or scientific stake.
- [ ] Specific prior work is credited before the gap; closest studies are differentiated concretely.
- [ ] Gap names both the observable failure/disparity and its underlying cause or evaluation blind spot.
- [ ] `Here we …` paragraph states the study design and core question directly without hedging.
- [ ] No em-dashes, no boilerplate openings, no bulleted contribution lists, no limitations dump (saved for Discussion).
- [ ] Length and rhetorical pacing fit `corpus-profile.md`.
