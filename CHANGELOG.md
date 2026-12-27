# Changelog

## v2.1.0 (2026-12-27)
- **Corpus Audit & Journal-Balance Upgrade (76 OA papers total = 71 train + 5 held-out eval)**: Removed 5 borderline non-core papers, reclassified 1 paper (`R6 -> R5`), and added 9 flagship *Nature* (2), *Nature Human Behaviour* (6), and *Nature Machine Intelligence* (1) Responsible AI papers (bringing *Nature Communications* share down from 57% to 48%, *Nature Human Behaviour* 3× higher, and exemplar bank to 185 moves / 80 paragraphs / 185 phrasebank frames / 7 cards).
- **Whole-Manuscript Checker (`check_draft.py --manuscript <main.tex>`)**: Recursively expands `\input` / `\include` trees across a full LaTeX manuscript to verify:
  - **Section order**: ERROR if `Methods` appears before `Results`.
  - **Cross-section numerical consistency**: extracts Abstract headline numbers (percentages, decimals, sample sizes `n`) and WARNs if any are missing from `Results`.
  - **Mandatory Nature declarations**: ERROR if `Data availability` or `Code availability` is missing; WARN if `Statistical analysis` subsection is missing in `Methods`; NOTE if human-subject or clinical terms appear without Ethics/IRB mention.
  - **Citation integrity**: locates `\bibliography{...}` / `\addbibresource{...}` `.bib` files relative to `main.tex`, ERRORs on any undefined `\cite{...}` key, and WARNs if `\cite{...}` appears inside `\begin{abstract}...\end{abstract}`.

## v2.0.0 (2026-12-27)
- **Focused exclusively on Responsible AI & AI-and-Society**: Rebuilt the entire corpus, exemplar bank, writing guides, intake form, checkers, and held-out evaluations around AI safety, AI inequality/fairness/bias, persuasion and epistemic risk, human-AI interaction, AI governance/privacy, and high-stakes clinical/societal AI audits across *Nature* and *Nature* portfolio journals (unified corpus, no rigid main-vs-portfolio split).
- **Expanded OA Corpus (72 papers, 2022–2026)**: 67 training papers (*Nature Communications* 38, *Nature* 13, *Nature Medicine* 8, *Nature Human Behaviour* 3, *Nature Computational Science* 3, *Nature Machine Intelligence* 2) + 5 strictly held-out Responsible AI evaluation cases (`semantic-entropy-hallucinations` R1, `age-gender-distortion-llms` R2, `gpt4-conversational-persuasiveness` R3, `synthid-text-watermarking` R5, `medical-llm-data-poisoning` R6).
- **New R1–R7 Paper-Type Taxonomy**: `R1` AI Safety, Hallucination & Technical Reliability; `R2` AI Inequality, Fairness, Bias & Disparate Impact; `R3` Persuasion, Misinformation, Polarization & Epistemic Risk; `R4` Human-AI Interaction, Cognition, Trust & Agency; `R5` AI Governance, Privacy, Alignment & Policy Evaluation; `R6` Clinical & High-Stakes Societal AI Safety/Equity Audits; `R7` Responsible AI Benchmarks, Audits & Open Societal Resources.
- **Upgraded Exemplar Bank**: 182 verbatim moves, 80 paragraphs with unique tailored Chinese critiques, 182 phrasebank frames, and 7 deep exemplar cards covering all `R1–R7` with zero XML punctuation artifacts and zero eval leakage.
- **Upgraded Tooling & Intake Form (`naturepaper-intake/v2`)**:
  - `assets/intake_form.html` and `scripts/intake_to_brief.py`: added optional target Nature journal, R1–R7 selector, affected groups & fairness/safety dimensions, human-subject/IRB/preregistration details, mitigation & residual risk, and "Why Nature (not NeurIPS/FAccT)" Cover Letter pitch.
  - `scripts/check_draft.py` and `scripts/style_metrics.py`: unified `--tier all` default, added Responsible AI checks for unframed anthropomorphism (WARN), causal overclaims without RCT/causal design (WARN), and subgroup/sample-size reminders (NOTE).
  - `scripts/find_exemplars.py`: clean filtering by `--type R1..R7`, `--para`, `--phrases`, `--journal`, and `--list`.
  - `evals/`: replaced non-RAI eval cases with 5 Responsible AI held-out cases, updated `rubric.md`, `README.md`, and `score_outputs.py`.

## v1.0.0 (2026-12-27)
- Initial release of **Nature-Paper-Writing-Skill** modeled after the architecture of `Best-Paper-Writing-Skill`.
- Curated 50 Open Access *Nature* and *Nature* portfolio LLM papers (2023–2026) via Europe PMC: 45 training papers + 5 held-out evaluation cases (`evals/`).
- Added dual-tier support (`nature_main` vs. `nature_portfolio`), 7 LLM paper routes (`N1–N7`), section guides, offline Chinese `intake_form.html`, Nature multi-panel TikZ/Matplotlib toolkit, Springer Nature LaTeX template, and zero-dependency Python checkers.
