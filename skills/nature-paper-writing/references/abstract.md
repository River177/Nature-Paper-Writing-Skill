# Abstract (*Nature* Bold-Lead Summary & Portfolio Abstract — Responsible AI & Society)

Grounded in our unified *Nature*-family Responsible AI and AI-and-Society corpus (`references/corpus-profile.md`) and *Nature*'s classic bold-lead Summary paragraph structure.

## 1. Empirical Targets (n = 71 Unified Corpus)

Use the unified *Nature*-family Responsible AI corpus (`references/corpus-profile.md`) as your primary calibration target:
- **Word count**: median **176** words (p10–p90: **146–216**), **1 single unreferenced paragraph** (when targeting *Nature* main, aim toward the richer ~185–216 word bold-lead Summary band; for portfolio journals, ~150–190 words is typical).
- **Sentences**: median **7** (p10–p90: **6–10**); mean sentence length median **24.6** words (p10–p90: 18.6–29.7).
- **Numbers**: median **1** (p90: **5**) — anchor scale, primary effect/disparity, and baseline or mitigation. *(Exception for R3/R4/R6 preregistered RCTs: reporting a full `95% CI [a, b], P < c` block contributes 4 numeric tokens on its own; exceeding p90 = 5 for mandatory RCT statistical precision is a justifiable `WARN` when logged in `report.md`.)*
- **Style**: logical connectors median **0.67 / 100 words** (p90: 1.72); trailing participial clauses median **11.1%** (p90: 33.3%).
- **`Here we …` pivot**: appears in **38.0%** of Abstracts (**42.3%** of Abstracts or Introductions) across the corpus.

## 2. Sentence-by-Sentence *Nature* Summary Blueprint

*Nature*'s annotated Summary paragraph follows a disciplined 7–10 sentence progression that any scientist outside computer science can follow without jargon:

| Sentence(s) | Rhetorical Move | Responsible AI & AI-and-Society Execution |
|---|---|---|
| **S1** | **Broad scientific or societal context** | State the real-world domain stake (clinical care, democratic discourse, public trust, equitable decision-making, scientific integrity) in plain language. Zero ML jargon; never open with "In recent years, LLMs have attracted attention." |
| **S2** | **Specific background & current state** | Note how AI systems are now deployed in this setting and what prior evaluations or safeguards assume. |
| **S3** | **Concrete gap, risk, or tension** | Isolate the unresolved failure mode, hidden subgroup disparity, epistemic risk, or causal uncertainty—and *why* existing evaluations or mitigations miss it. |
| **S4** | **The `Here we …` pivot** | State directly what the study discovers, audits, tests, or introduces: *Here we show that…* / *Here we audit…* / *Here we test in a preregistered randomized experiment whether…* / *Here we introduce [Name], a…*. |
| **S5–S6** | **Primary empirical findings & scale** | Report the core effect size or disparity across model families (closed + open-weight), subgroups, or human/real-world baselines with 1–2 headline numbers and exact scope. |
| **S7** | **Mechanism, causal control, or nuance** | State what causal/counterfactual or contamination controls establish (or where human vs. AI behavior diverges). |
| **S8** | **Mitigation & residual risk (if tested)** | State quantitatively how much a technical, interaction, or governance intervention reduces the risk—and what residual risk persists. |
| **S9–S10** | **Broader scientific, clinical, or policy significance** | Close with a concrete, non-hype statement of what changes for AI deployment, safety standards, equity auditing, human–AI design, or governance. |

*(For a tighter 6–7 sentence portfolio abstract, merge S1+S2 and S7+S8 while keeping every logical link intact.)*

## 3. Arc Variations by Responsible AI Paper Type (R1–R7)

| Type | Recommended Abstract Arc |
|---|---|
| **R1 (`safety`)** | Rapid AI deployment → unexamined technical failure/harm → `Here we show` → cross-model mechanism & scale → mitigation & residual risk → safety standard |
| **R2 (`fairness`)** | Societal/institutional allocation stakes → aggregate metrics hide disparity → `Here we audit/show` → disaggregated disparities + causal controls → debiasing limits → equity governance |
| **R3 (`epistemic`)** | Information ecosystem / democratic stakes → unresolved debate on AI persuasion/misinfo → `Here we test` → randomized behavioral effects vs. humans → countermeasures → epistemic resilience |
| **R4 (`human-ai`)** | Human judgment & agency stakes → static benchmarks miss interactive dynamics → `Here we compare/investigate` → matched human–AI interaction findings & mechanism → trust-calibrated design |
| **R5 (`governance`)** | Deployment outpacing oversight → unproven assumptions in privacy/alignment/policy → `Here we evaluate/show` → empirical compliance/leakage audit → actionable regulatory/technical standard |
| **R6 (`high-stakes`)** | High-stakes clinical/societal need → safety & equity bar missed by ML benchmarks → `Here we audit/evaluate` → blinded expert & subgroup harm findings → safe, equitable deployment bar |
| **R7 (`benchmark`)** | Systemic evaluation bottleneck → saturated/contaminated prior evals → `Here we introduce/conduct` → cross-model risk landscape & harm taxonomy → open community auditing standard |

## 4. Hard Rules for the Abstract
- **One single paragraph**, unreferenced (no `\cite{}`).
- **No em-dashes**, no anthropomorphism, no causal overclaims, no defensive limitation lists, and no implementation trivia (learning rates, prompt lengths, hardware).
- **Consistent claims**: every headline number, subgroup scope, and claim in the Abstract must match the Introduction, Results, Cover Letter, and Figure captions verbatim.

## 5. Checklist
- [ ] Single unreferenced paragraph within the *Nature*-family word budget (`corpus-profile.md`).
- [ ] Sentences 1–2 are intelligible to a non-CS *Nature* editor.
- [ ] Isolates a concrete Responsible AI gap/tension before a crisp `Here we …` pivot.
- [ ] Reports 1–3 headline numbers with baselines, model/human scope, and calibrated wording.
- [ ] Ends with concrete scientific, clinical, or societal significance (not generic hype).
- [ ] `check_draft.py` reports 0 `ERROR`.
