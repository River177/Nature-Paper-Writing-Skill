# Nature & Nature-Portfolio Responsible AI Corpus Profile (71 Training Papers)

Source: full-text JATS XML analysis of **71 Open Access *Nature*-family Responsible AI & AI-and-Society research articles** (2022–2026; **76 papers curated in total**, with **5 held-out papers** strictly excluded from statistics and exemplars for `evals/`, see `PAPER_LIST.md` in the repository root). Machine-readable quantiles live in `references/corpus/corpus_stats.json`.

**Distribution by journal (n = 71 train)**: *Nature Communications* (34), *Nature* (14), *Nature Human Behaviour* (9), *Nature Medicine* (8), *Nature Machine Intelligence* (3), *Nature Computational Science* (3).

**Distribution by Responsible AI paper type (R1–R7, n = 71 train)**:
- **R1** AI Safety, Hallucination & Technical Reliability: **11**
- **R2** AI Inequality, Fairness, Bias & Disparate Impact: **13**
- **R3** Persuasion, Misinformation, Polarization & Epistemic Risk: **12**
- **R4** Human-AI Interaction, Cognition, Trust & Agency: **12**
- **R5** AI Governance, Privacy, Alignment & Policy Evaluation: **9**
- **R6** Clinical & High-Stakes Societal AI Safety/Equity Audits: **8**
- **R7** Responsible AI Benchmarks, Audits & Open Societal Resources: **6**

These statistics are descriptive calibration ranges for unified *Nature*-family Responsible AI manuscripts, not rigid rules. Aim near the median, and stay inside the p10–p90 band unless the science demands otherwise.

## 1. Title, Figures & Structure (n = 71 unified train)

| Metric | Median (p50) | p10–p90 | Notes |
|---|---|---|---|
| Title length (characters) | **81** | 57–110 | Crisp and declarative; *Nature* main typically ≤ 75 chars |
| Title length (words) | **10** | 7–15 | — |
| Title contains a colon (`:`) | **4.2%** | — | Rare across all *Nature*-family journals |
| Results subheadings count | **4.0** | 3.0–7.0 | n = 68; 307 total subheadings (17.6% explicitly declarative) |
| Main Figures | **4.0** | 2.0–8.0 | 336 main figures across 71 papers (39.6% multi-panel) |
| Extended Data Figures | **0.0** | p75 = 2.0, p90 = 6.0 | Up to 6–10 for complex audits and ablations |
| Main Tables | **1.0** | 0.0–3.0 | Route exhaustive subgroup/model grids to Extended Data |
| Figure caption words | **116.5** | 49.5–234 | Fig. 1 caption median **118** words (p10–p90: 49–286); first sentence median **27.5** words (15–50) |
| Statistical markers in captions | **24.7%** | — | 10.7% $P$ values, 24.1% 95% CIs, 28.6% sample size $n$ (aim higher on quantitative figures) |

## 2. Section Word, Sentence & Paragraph Budgets (n = 71 unified train)

| Section | n | Words (p50; p10–p90) | Sentences (p50; p10–p90) | Paragraphs (p50; p10–p90) |
|---|---|---|---|---|
| **Abstract** | 71 | **176** (146–216) | **7** (6–10) | **1** (1–1) |
| **Introduction / Opening Main** | 71 | **791** (507–1,355) | **32** (19–55) | **6** (4–10) |
| **Results** | 69 | **3,169** (1,942–5,348) | **135** (78–229) | **27** (14–50) |
| **Discussion** | 67 | **1,040** (560–2,229) | **45** (21–84) | **8** (4–14) |
| **Methods** | 70 | **2,652.5** (1,066–5,067) | **114.5** (50–176) | **24** (10–54) |

## 3. Prose & Style Ranges (n = 71 unified train; median; p90)

| Metric | Abstract | Introduction | Results | Discussion | Methods |
|---|---|---|---|---|---|
| Mean sentence length (words) | **24.6** (p90: 29.7) | **25.3** (p90: 29.4) | **24.0** (p90: 29.1) | **25.0** (p90: 29.1) | **23.3** (p90: 31.5) |
| Trailing participial clauses (`, making …`) | **11.1%** (p90: 33.3%) | **10.3%** (p90: 25.0%) | **6.3%** (p90: 14.1%) | **9.5%** (p90: 19.1%) | **5.1%** (p90: 11.8%) |
| Logical connectors / 100 words | **0.67** (p90: 1.72) | **0.95** (p90: 1.54) | **0.62** (p90: 0.93) | **1.13** (p90: 1.64) | **0.46** (p90: 0.81) |
| Numbers | **1.0** (p90: 5.0) | **4.0** (p90: 14.0) | **112.0** (p90: 283.6) | **4.0** (p90: 14.4) | **57.5** (p90: 168.4) |

## 4. Rhetorical Positions, Statistical Rigor & Open-Science Compliance

| Indicator | Corpus Value | Takeaway for Authors |
|---|---|---|
| `Here we …` pivot rate | **38.0%** Abstract · **12.7%** Intro · **42.3%** either | Standard *Nature* pivot introducing the study directly |
| Introduction **Gap** first-appearance position (0–1) | **0.133** (p10–p90: 0.023–0.500; n = 69) | Surface the concrete gap/risk early in the Introduction, not in the final paragraph |
| Introduction **Contrast** first-appearance position (0–1) | **0.310** (p10–p90: 0.136–0.768; n = 42) | Sharpen the tension against prior assumptions in the first third of the Introduction |
| Results statistical rigor coverage | **88.4%** any stat (**52.2%** $P$ value, **59.4%** 95% CI, **79.7%** sample size $n$) | Pair headline effect sizes with $n$, 95% CI, and exact $P$ values |
| Discussion **Limitations** coverage | **86.6%** | Candid, study-specific limitations are practically universal |
| Discussion **Ethics / Societal** coverage | **88.1%** | Explicitly discuss societal impact, equity, dual-use, and governance |
| **Data availability** statement | **100.0%** | Mandatory in every *Nature*-family submission |
| **Code availability** statement | **100.0%** | Mandatory in every *Nature*-family submission |
