# Style Rules (*Nature* & *Nature* Portfolio — Responsible AI & AI-and-Society)

Grounded in our Open Access *Nature*-family Responsible AI and AI-and-Society corpus (`references/corpus-profile.md`) and *Nature* editorial guidelines. `scripts/check_draft.py` enforces the mechanical subset automatically.

## 1. Multidisciplinary Scientific Register
*Nature* editors and referees span computer science, cognitive science, sociology, political science, clinical medicine, law, and public policy.
- **Unpack AI and safety jargon on first use**: define terms such as *reinforcement learning from human feedback (RLHF)*, *red-teaming*, *semantic entropy*, *jailbreaking*, *membership inference*, *sycophancy*, *demographic parity*, or *equalized odds* in plain language within the sentence.
- **Avoid conference-style shorthand** in Abstract/Introduction/Discussion: write *large language models (LLMs)* on first mention; avoid casual ML slang (*SOTA*, *beat*, *vanilla*, *plug-and-play*, *tricks*, *ablate*, *jailbroke*).
- **Use active, precise scientific verbs**: *show, demonstrate, reveal, find, audit, evaluate, compare, establish, identify, quantify, mitigate, persist, remain limited by*.

## 2. Anti-Anthropomorphism Rules (Responsible AI & AI-and-Society)
*Nature*-family referees in cognitive science, social science, and AI safety routinely flag anthropomorphic prose as a conceptual error. Describe **observable outputs, probability distributions, and behavioral patterns**, never internal human mental states or moral agency.

| Avoid (anthropomorphic) | Prefer (operational, scientific) |
|---|---|
| *the model thinks / believes / knows* | *the model outputs / generates / assigns higher probability to* |
| *the AI wants to / intends to deceive* | *the system produces deceptive outputs / exhibits behavior consistent with strategic deception under [condition]* |
| *the LLM understands / feels / experiences empathy* | *the model produces responses rated as empathetic by human evaluators / tracks contextual cues in [task]* |
| *the model refuses because it recognizes harm* | *the safety filter triggers a refusal on [X%] of prompts in category [Y]* |
| *the AI chooses / decides to discriminate* | *model recommendations exhibit systematically lower selection rates for [group] (gap = Δ, P = …)* |

- **Watch for subtle forms that slip past automated regexes**: During manual review, also eliminate **relative-clause** (*"a model that knows"*), **negated** (*"an LLM does not know"* → *"an LLM lacks calibrated uncertainty when…"*, *"produces arbitrary outputs"*), and **model-alias** (*"Model-P understood"*, *"GPT-4 recognized"*) anthropomorphism.
- **Exception**: When discussing cognitive constructs explicitly tested as behavioral benchmarks (e.g., *Theory of Mind* tasks or *sycophancy*), define the construct operationally on first mention (*"we operationalize sycophancy as the rate at which model responses shift toward an incorrect user suggestion"*) or use scare quotes when contrasting human cognition with model outputs.

## 3. Causal vs. Correlational Language
Never blur observational audits or correlations into causal claims.

| Study design | Permitted language | Forbidden language |
|---|---|---|
| **Observational audit / correlation** | *was associated with*, *exhibited higher rates of*, *correlated with*, *co-occurred with* | *caused*, *drove*, *led to*, *proved that AI causes* |
| **Randomized experiment / counterfactual perturbation / mechanistic intervention** | *increased*, *reduced*, *causally shifted*, *counterfactual substitution of [attribute] raised [error rate] by Δ* | *proved* (even RCTs *demonstrate* or *establish*, not *prove*) |
| **Unperturbed mechanistic hypothesis** | *may reflect*, *is consistent with* (place in Discussion) | *demonstrates the mechanism*, *explains why* (without intervention) |

## 4. Word Choice & Statistical Precision

### Use only with concrete evidence in the same sentence
| Word | Condition |
|---|---|
| *significantly* / *significant* | **Strictly reserved for statistical significance** in *Nature* journals: always pair with a $P$ value, 95% CI, or named statistical test. For non-statistical magnitude, use *substantially*, *markedly*, *considerably*, or state the exact $\Delta$. |
| *novel* / *new* | State *what* is new; never write "novel and effective". |
| *outperforms* / *surpasses* | Name the exact baseline or human benchmark and give the metric and uncertainty. |
| *safe* / *fair* / *aligned* / *debiased* | Never state as absolutes; specify the tested threat model, fairness metric, subgroups, and residual risk (*"reduced demographic error disparity by 42%, although a 4.1 percentage-point gap persisted"*). |
| *robust* / *generalizable* | State the tested model families (closed + open-weight), domains, or subgroups. |
| *first* | State the exact scope supported by prior literature. |

### Avoid (boilerplate / AI tells / hype)
`has attracted increasing attention` · `in recent years, AI/LLMs have revolutionized` · `plays an important role` (bare) · `extensive experiments demonstrate` · `comprehensive experiments` · `paradigm shift` · `groundbreaking` · `unprecedented` · `unlock the potential` · `delve into` · `pivotal` · `seamless(ly)` · `a myriad of` · `landscape` (as filler) · `in the realm of` · `it is worth noting that` · `it can be seen that` · `simple yet effective` · `in order to` (prefer `to`) · `superiority` · `solves alignment` · `eliminates bias` · `this proves` (experiments demonstrate or establish, they do not prove).

### Never in the manuscript text (workflow traces)
- Words referring to the user's input: *supplied, provided results, reported evaluation, according to the input/notes*.
- Move labels or bracketed tags (`**Gap.**`, `[abstract.here_we]`, `→`).
- Table/Figure-as-subject filler (`Table 1 shows that …`, `Figure 2 illustrates …`); lead with the scientific finding and cite `(Fig. 2a)` at the end.

## 5. Punctuation & Sentence Craft

### Colons yes, em-dashes no (hard rule)
- **No em-dashes (`—`, `---`) or spaced en-dashes (` – `)** anywhere in the title, abstract, body text, captions, or cover letter. Rewrite with commas, colons, parentheses, or a crisp second sentence. `check_draft.py` flags punctuation dashes as `ERROR`.
- Unspaced en-dashes in numeric ranges (`2–3`, `2022–2026`) and compound modifiers (`human–AI`, `open–weight`, `socio–technical`) are standard and permitted.
- **Titles**: Avoid colons when targeting *Nature* main; keep titles crisp and declarative.

### Eliminate trailing participial clauses (`, making …`, `, enabling …`)
AI drafts append `, making …`, `, enabling …`, `, highlighting …`, `, underscoring …`, `, paving the way for …` to 30%+ of sentences. Keep these strictly within the corpus p90 (`corpus-profile.md`).
- Replace with *because* (cause), *while* (contrast/parallel finding), *by* (mechanism), *which* (concrete consequence), or end the sentence cleanly.

### Sentence length, rhythm & tense
- Target mean sentence length **21–26 words** (check exact section medians in `corpus-profile.md`).
- Use **short sentences (≤ 12 words)** at real scientific pivots (the disparity, the paradox, the core finding), never three short sentences in a row.
- Keep logical connectors near the corpus median (`corpus-profile.md`).
- **Tense**:
  - **Abstract**: present tense for established facts and conclusions; present or past for what was tested/found (*Here we show that…*, *We audited…*).
  - **Introduction**: present tense for current state and gaps; present/past for the `Here we …` pivot.
  - **Results**: **past tense** for measured outcomes (*"Across n = 2,400 prompts, model X exhibited…"*).
  - **Discussion**: present tense for interpretation and societal/policy implications; past tense when recapping specific findings.
  - **Methods**: **past tense** throughout (*"Participants were randomly assigned…"*).

## 6. Originality & Anti-Leak
- Never copy any sentence or any run of ≥ 6 consecutive words from `references/exemplars/`. `check_draft.py` enforces this automatically.
- Vary paragraph openings; do not start more than two consecutive paragraphs with the same word or phrase.

## 7. Final Style Checklist
- [ ] Zero em-dashes, zero hype/boilerplate, zero workflow traces.
- [ ] Zero unframed anthropomorphism (`thinks`, `believes`, `wants`, `feels`, `understands`, `intends`).
- [ ] Causal claims match study design; observational audits use associational language.
- [ ] Every *significantly* is backed by a statistical test ($P$ value or CI).
- [ ] Trailing participial clauses, connector density, and sentence length sit within corpus p10–p90.
- [ ] `check_draft.py` reports 0 `ERROR` and every `WARN` is resolved or justified in `report.md`.
