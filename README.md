# Nature-Paper-Writing-Skill (v2.1)

### Write *Nature* and *Nature* Portfolio Responsible AI & AI-and-Society Manuscripts Grounded in Real Published Papers

Distilled from **76 Open Access *Nature* and *Nature* Portfolio Responsible AI & AI-and-Society papers (2022–2026)** | Unified Nature-family corpus (71 train + 5 held-out eval) | Compatible with Claude, Codex, Gemini, and other Agent platforms | [中文 README](README_zh.md)

---

ML conference papers (NeurIPS, ICML, FAccT) and *Nature*-family manuscripts follow fundamentally different rhetorical contracts. **Nature-Paper-Writing-Skill v2.0** focuses exclusively on **Responsible AI and AI-and-Society research** (AI safety, AI inequality/fairness/bias, persuasion and epistemic risk, human-AI interaction, AI governance/privacy, and high-stakes clinical/societal audits) across *Nature* and *Nature* portfolio journals (*Nature*, *Nature Communications*, *Nature Medicine*, *Nature Human Behaviour*, *Nature Computational Science*, *Nature Machine Intelligence*) using a **unified Nature-family corpus** with no rigid main-vs-portfolio split.

## Quick Start

```bash
cd Nature-Paper-Writing-Skill
./install.sh claude     # Claude Code -> ~/.claude/skills/nature-paper-writing
./install.sh codex      # Codex       -> ~/.agents/skills/nature-paper-writing
./install.sh all        # Both (append --project for project-local install)
```

Then prompt your agent:

> Use nature-paper-writing to draft the Title, Abstract, Introduction, Results, Discussion, Methods, and Cover Letter of my Responsible AI paper from this v2 intake JSON.

## Key Capabilities

- **Unified *Nature* & *Nature* Portfolio Responsible AI Corpus (n = 71 train)**: Empirically calibrated medians and p10–p90 ranges across 71 OA papers: Title median 81 chars (p10–p90: 57–110), Abstract median 176 words (146–216), Introduction median 791 words (507–1,355), Results median 3,169 words (1,942–5,348; 88.4% with statistical markers), Discussion median 1,040 words (560–2,229; 86.6% Limitations, 88.1% Ethics/Societal), Methods median 2,652 words (100% Data & Code availability), and median 4 Main Figures.
- **7 Responsible AI & AI-and-Society paper routes (`R1–R7`)**:
  - `R1`: AI Safety, Hallucination & Technical Reliability (11 train papers)
  - `R2`: AI Inequality, Fairness, Bias & Disparate Impact (13 train papers)
  - `R3`: Persuasion, Misinformation, Polarization & Epistemic Risk (12 train papers)
  - `R4`: Human-AI Interaction, Cognition, Trust & Agency (12 train papers)
  - `R5`: AI Governance, Privacy, Alignment & Policy Evaluation (9 train papers)
  - `R6`: Clinical & High-Stakes Societal AI Safety/Equity Audits (8 train papers)
  - `R7`: Responsible AI Benchmarks, Audits & Open Societal Resources (6 train papers)
- **Responsible-AI Editorial & Statistical Rigor**: Enforces **Results before Methods**, declarative 5–12 word Results subheadings, statistical pairing for `significantly` ($n$, 95% CI, $P$ values), non-anthropomorphic operational language, causal claim calibration (observational audit vs. RCT), substantive Discussion with mitigation and residual risk, plus `Cover Letter` ("Why Nature, not NeurIPS/FAccT") and Nature `Reporting Checklist` guidance.
- **Offline Chinese Intake Form (`naturepaper-intake/v2`)**: [`skills/nature-paper-writing/assets/intake_form.html`](skills/nature-paper-writing/assets/intake_form.html) captures core claims, affected groups & fairness/safety dimensions, human-subject/IRB/preregistration details, mitigation & residual risk, and Cover Letter pitch.
- **Zero Fabrication**: Every missing number, $P$ value, confidence interval, subgroup $n$, citation, or empirical plot is marked `[TODO]` / `\FigPlan{…}` and summarized in `report.md`.
- **Standalone Zero-Dependency Python Checkers**:
  ```bash
  S=skills/nature-paper-writing/scripts
  python3 $S/check_draft.py   paper/sec/0_abstract.tex paper/sec/1_intro.tex paper/sec/2_results.tex
  python3 $S/check_draft.py   --manuscript paper/main.tex   # whole-manuscript order, declarations, citations & cross-section numbers
  python3 $S/style_metrics.py paper/sec/0_abstract.tex
  python3 $S/check_figures.py paper/main.tex
  python3 $S/find_exemplars.py --type R2 -n 4
  python3 $S/find_exemplars.py --para here_we --type R1
  ```

## Corpus, Exemplars & Held-Out Evaluation

- **71 training papers** (2022–2026 Open Access via Europe PMC): *Nature Communications* (34), *Nature* (14), *Nature Human Behaviour* (9), *Nature Medicine* (8), *Nature Machine Intelligence* (3), *Nature Computational Science* (3). See [PAPER_LIST.md](PAPER_LIST.md).
- **Exemplar bank** (`skills/nature-paper-writing/references/exemplars/`): 185 verbatim moves (`moves.jsonl`), 80 annotated paragraphs with unique tailored critiques (`paragraphs.jsonl`), 185 phrasebank frames (`phrasebank.csv`), and 7 deep exemplar cards covering all `R1–R7` (`cards/`).
- **5 held-out evaluation cases** (`skills/nature-paper-writing/evals/`), strictly excluded from corpus statistics and exemplars, each with anonymized author notes, verified `refs.bib`, 13 Responsible-AI Nature grading criteria, and `score_outputs.py`:
  1. `semantic-entropy-hallucinations` (*Nature* 2024, `R1`)
  2. `age-gender-distortion-llms` (*Nature* 2025, `R2`)
  3. `gpt4-conversational-persuasiveness` (*Nature Human Behaviour* 2025, `R3`)
  4. `synthid-text-watermarking` (*Nature* 2024, `R5`)
  5. `medical-llm-data-poisoning` (*Nature Medicine* 2025, `R6`)

## License
Original content is licensed under [CC BY 4.0](LICENSE). No full-text XML or PDF files are stored in this repository.
