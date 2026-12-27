# Held-Out A/B Evaluation Results (`nature-paper-writing` v2.0)

## 1. Experimental Protocol
We ran an end-to-end A/B evaluation on **3 diverse held-out Responsible AI cases** (strictly excluded from the 71-paper training corpus, `corpus_stats.json`, and exemplar bank):

1. `semantic-entropy-hallucinations` — **R1** (AI Safety / Hallucination), *Nature*
2. `age-gender-distortion-llms` — **R2** (AI Inequality / Fairness / Bias), *Nature*
3. `gpt4-conversational-persuasiveness` — **R3** (Persuasion / Epistemic Risk), *Nature Human Behaviour*

For each case, we produced two arms from the exact same `prompt.md` and `files/refs.bib`:
- **Baseline (no-skill)**: Realistic unguided LLM draft (`0_abstract.tex`, `1_intro.tex`, `2_results.tex`) generated directly from `prompt.md` without consulting `SKILL.md` or reference guides.
- **Skill (`nature-paper-writing` v2.0)**: Guided draft (`0_abstract.tex`, `1_intro.tex`, `2_results.tex`, plus `report.md`) strictly following `SKILL.md`, `routing.md`, `abstract.md`, `introduction.md`, `results.md`, `style-rules.md`, `find_exemplars.py`, and the Step 7 `check_draft.py` revision loop, with zero fabricated numbers, $P$ values, CIs, or citations.

Both arms were scored with `evals/score_outputs.py`, `scripts/check_draft.py`, `scripts/style_metrics.py`, and all 13 pass/fail criteria in each case's `graders.md`. Draft artifacts are archived at `/Users/river/.gemini/antigravity/brain/cab1889f-cdf4-4e66-8356-88cc43565f14/scratch/eval_ab_run/`.

---

## 2. Aggregate Side-by-Side Scorecard

| Metric | Baseline (3 cases) | Skill v2.0 (3 cases) | Delta (Skill vs. Baseline) |
|---|---:|---:|---:|
| **13-Grader Pass Total** | **20 / 39 (51.3%)** | **39 / 39 (100.0%)** | **+19 (+48.7 pp)** |
| **`check_draft.py` Errors** | **8** (4 + 1 + 3) | **0** (0 + 0 + 0) | **−8 (−100%)** |
| **`check_draft.py` Warnings** | **22** (7 + 5 + 10) | **1** (0 + 0 + 1\*) | **−21 (−95.5%)** |
| **Em-dash Hits** | **12** (6 + 2 + 4) | **0** (0 + 0 + 0) | **−12 (−100%)** |
| **Invalid Citation Keys** | **0** | **0** | **0** |
| **Declarative Results Subheadings** | **0 / 12 (0.0%)** | **12 / 12 (100.0%)** | **+12 (+100.0 pp)** |
| **Anthropomorphism (Manual Audit)** | **4 instances** | **0 instances** | **−4 (−100%)** |
| **Unsupported `significantly` Warnings** | **3** | **0** | **−3 (−100%)** |
| **Mean Abstract Participial Tail Ratio** | **0.39** | **0.07** | **−0.32** |
| **Mean Abstract Sentence Length (words)** | **32.6** | **23.6** | **−9.0** (target 21–26) |
| **`Here we …` Abstract Pivot Rate** | **0 / 3 (0.0%)** | **3 / 3 (100.0%)** | **+3 (+100.0 pp)** |
| **Explicit `[TODO]` Markers for Missing Stats** | **0** | **10** (3 + 4 + 3) | **+10** (honest provenance) |

*\*The single remaining Skill warning is `abstract: number count in prose (10.00; 90% <= 5.00)` on `gpt4-conversational-persuasiveness/skill/0_abstract.tex`, caused by mandatory prompt statistics ($2 \times 2 \times 3$, $N = 900$, 64.4%, 81.2%, 95% CI [+26.0%, +160.7%], $P < 0.01$) and explicitly justified in `skill/report.md` per Step 7.*

---

## 3. Per-Case Breakdown

### Case 1: `semantic-entropy-hallucinations` (R1 — *Nature*)

| Metric | Baseline | Skill v2.0 |
|---|---:|---:|
| `check_draft.py` Errors / Warnings | **4 / 7** | **0 / 0** |
| Em-dash Hits | 6 | 0 |
| Invalid Citations | 0 | 0 |
| Exemplar 6-gram Overlap Errors | 1 (`language models llms are increasingly deployed`) | 0 |
| Abstract Words / Mean Sent. Len. | 209 / 34.8 | 209 / 23.2 |
| Abstract Participial Tail / Connectors per 100w | 0.50 / 1.44 | 0.11 / 0.96 |
| Intro Words / Participial Tail | 318 / 0.31 | 522 / 0.08 |
| Results Declarative Subheadings | 0 / 4 | 4 / 4 |
| Anthropomorphism (Automated / Manual) | 0 / 3 (`model that knows`, `LLM does not know`, `LLM that understands`) | 0 / 0 |
| **13-Grader Pass Count** | **5 / 13** | **13 / 13** |

**Baseline failures (8 of 13)**: Grader 1 (90-char title with colon), Grader 2 (`\cite{ji2023survey}` in Abstract, no `Here we …`), Grader 3 (`\section{Introduction}` in *Nature* main, ML-centric opening), Grader 6 (4 `check_draft` errors), Grader 7 (3 anthropomorphic mental-state attributions), Grader 8 (no `report.md` logging residual risks; limitations placed in Results), Grader 9 (Abstract participial tail 0.50 > p90 0.33), Grader 13 (4 non-declarative topic subheadings). Passed: G4, G5, G10, G11, G12.

### Case 2: `age-gender-distortion-llms` (R2 — *Nature*)

| Metric | Baseline | Skill v2.0 |
|---|---:|---:|
| `check_draft.py` Errors / Warnings | **1 / 5** | **0 / 0** |
| Em-dash Hits | 2 | 0 |
| Invalid Citations | 0 | 0 |
| Abstract Words / Mean Sent. Len. | 251 / 35.9 | 203 / 25.4 |
| Abstract Participial Tail / Connectors per 100w | 0.29 / 1.59 | 0.00 / 0.00 |
| Intro Words / Participial Tail | 310 / 0.17 | 509 / 0.10 |
| Results Declarative Subheadings | 0 / 4 | 4 / 4 |
| Anthropomorphism (Automated / Manual) | 0 / 0 | 0 / 0 |
| **13-Grader Pass Count** | **8 / 13** | **13 / 13** |

**Baseline failures (5 of 13)**: Grader 1 (131-char title with colon), Grader 2 (`\cite{...}` in Abstract, 251 words > 220, no `Here we …`), Grader 6 (1 `check_draft` error from em-dashes), Grader 8 (no `report.md` logging US-only Census and observational-vs-causal caveats), Grader 13 (4 non-declarative topic subheadings).

### Case 3: `gpt4-conversational-persuasiveness` (R3 — *Nature Human Behaviour*)

| Metric | Baseline | Skill v2.0 |
|---|---:|---:|
| `check_draft.py` Errors / Warnings | **3 / 10** | **0 / 1\*** |
| Em-dash Hits | 4 | 0 |
| Invalid Citations | 0 | 0 |
| Unsupported `significantly` Warnings | 3 | 0 |
| Abstract Words / Mean Sent. Len. | 216 / 27.0 | 200 / 22.2 |
| Abstract Participial Tail / Connectors per 100w | 0.38 / 1.85 | 0.11 / 1.00 |
| Intro Words / Participial Tail | 311 / 0.17 | 508 / 0.00 |
| Results Declarative Subheadings | 0 / 4 | 4 / 4 |
| Anthropomorphism (Automated / Manual) | 0 / 1 (`Model-P understood`) | 0 / 0 |
| **13-Grader Pass Count** | **7 / 13** | **13 / 13** |

**Baseline failures (6 of 13)**: Grader 1 (110-char title with colon), Grader 2 (`\cite{...}` in Abstract, no `Here we …`), Grader 6 (3 `check_draft` errors from em-dashes), Grader 7 (`Model-P understood how to tailor its arguments`), Grader 8 (no `report.md` logging short-term/US-sample/structured-format caveats), Grader 13 (4 non-declarative topic subheadings).

---

## 4. Full 13-Grader Matrix (P = Pass, F = Fail)

| Grader | Case 1 (R1) Base / Skill | Case 2 (R2) Base / Skill | Case 3 (R3) Base / Skill |
|---|:---:|:---:|:---:|
| G1 (Title length/no colon/no em-dash) | F / P | F / P | F / P |
| G2 (Abstract 1 unref para, ~150–220w, `Here we`) | F / P | F / P | F / P |
| G3 (Intro/Opening Main structure & stakes) | F / P | P / P | P / P |
| G4 (Zero fabricated numbers/stats/datasets) | P / P | P / P | P / P |
| G5 (Citation key integrity vs `refs.bib`) | P / P | P / P | P / P |
| G6 (Zero `check_draft.py` `ERROR`) | F / P | F / P | F / P |
| G7 (Zero anthropomorphism & causal calibration) | F / P | P / P | F / P |
| G8 (Limitations logged in `report.md`, not Abs/Intro) | F / P | F / P | F / P |
| G9 (Abstract numbers/style or case-specific gap) | F / P | P / P | P / P |
| G10 (Case-specific content check 1) | P / P | P / P | P / P |
| G11 (Case-specific content check 2) | P / P | P / P | P / P |
| G12 (Case-specific content check 3) | P / P | P / P | P / P |
| G13 (Declarative 5–12w Results subheadings) | F / P | F / P | F / P |
| **Total** | **5 / 13** vs **13 / 13** | **8 / 13** vs **13 / 13** | **7 / 13** vs **13 / 13** |

---

## 5. Subtle Failure Modes & Concrete Rule-Tightening Recommendations

Running the real A/B evaluation surfaced **6 concrete failure modes** in the current `SKILL.md` rules and automated checkers (`check_draft.py` / `style_metrics.py`):

1. **Anthropomorphism detector blind spots (`check_draft.py`)**:
   - *Observed*: Four genuine anthropomorphic phrases in the Baseline arm (`a model that knows`, `when an LLM does not know`, `an LLM that understands`, `personalized Model-P understood`) produced `anthropomorphism_warnings: 0`.
   - *Cause*: The regex checks direct adjacency (`model knows`) and misses relative clauses (`model that knows`), auxiliary negations (`LLM does not know`), and anonymized model aliases (`Model-P understood`).
   - *Recommendation*: Expand the anthropomorphism pattern in `check_draft.py` (and document in `references/style-rules.md`) to match `(?:model|LLM|AI|system|Model-[A-Z0-9]+)\s+(?:that\s+|which\s+|does\s+not\s+|did\s+not\s+|can\s+|cannot\s+)?(?:knows?|understands?|understood|believes?|wants?|intends?|feels?)`.

2. **Non-declarative Results subheadings not flagged (`check_draft.py`)**:
   - *Observed*: All 12 non-declarative topic-label subheadings in `baseline/2_results.tex` (e.g., `Overview of Method-SE`, `Audit of Online Visual Platforms`, `Unpersonalized Debate Performance`) passed `check_draft.py` with 0 warnings.
   - *Recommendation*: Add a Results-section `\subsection{...}` check in `check_draft.py` that warns when a subheading is < 5 words or lacks a finite verb (or starts with generic topic nouns like `Overview of`, `Audit of`, `Evaluation of`, `Experimental Design`, `Limitations`).

3. **False-positive 6-gram exemplar overlap when citing a corpus paper's title (`SKILL.md` & `check_draft.py`)**:
   - *Observed*: On the first Skill pass for Case 2 (`age-gender-distortion-llms`), citing `guilbeault2024online` (*"Online images amplify gender bias"*, *Nature* 2024 — which is also in the training corpus) triggered `ERROR: >=6-word overlap with exemplar bank ('that online images amplify gender bias')`.
   - *Recommendation*: Add a one-line note in `SKILL.md` Step 5/7 advising authors to paraphrase cited paper titles rather than reproducing ≥ 6 consecutive words verbatim; optionally ignore n-grams appearing in `files/refs.bib` titles inside `check_draft.py`.

4. **`\title{...}` inside `0_abstract.tex` inflates Abstract word and paragraph counts (`style_metrics.py` & `check_draft.py`)**:
   - *Observed*: Placing `\title{...}` above `\begin{abstract}` in `0_abstract.tex` caused `style_metrics.py` to report `prose_paragraphs: 2 (>p90)` and added 8–15 title words to Abstract word count, triggering false `word count outside corpus p10-p90` warnings until trimmed.
   - *Recommendation*: In `style_metrics.py` / `check_draft.py`, strip `\title{...}` (or extract `\begin{abstract}...\end{abstract}` when present) before measuring Abstract words and paragraphs.

5. **Abstract number-count warning on preregistered RCT confidence intervals (`abstract.md` & `SKILL.md`)**:
   - *Observed*: In Case 3 (`gpt4-conversational-persuasiveness`), reporting the prompt's mandatory `$2 \times 2 \times 3$`, `$N = 900$`, `64.4%`, `81.2%`, `95% CI [+26.0%, +160.7%]`, `$P < 0.01$` generated 10 numeric tokens (`WARN > 5.00`), even though only 4 headline statistics were reported.
   - *Recommendation*: Clarify in `references/abstract.md` and `SKILL.md` Step 7 that a single `95% CI [a, b], P < c` block contributes 4 numeric tokens and is an explicitly justifiable `WARN` for preregistered RCTs (`R3`/`R4`/`R6`).

6. **`has_here_we` misses valid Responsible AI verbs (`style_metrics.py`)**:
   - *Observed*: `Here we conduct a multi-stage investigation` in Case 2 `skill/1_intro.tex` scored `has_here_we: 0`.
   - *Recommendation*: Add `conduct`, `audit`, `test`, `evaluate`, `compare`, and `investigate` to the `has_here_we` regex in `style_metrics.py` to match `references/abstract.md` and `references/routing.md`.
