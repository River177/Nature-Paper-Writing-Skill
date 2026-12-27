# Held-Out Evaluation Set (5 *Nature* & *Nature* Portfolio Responsible AI Papers)

The unified style statistics and exemplar bank were built exclusively from **71 training papers** (`data/papers.csv`). The 5 Responsible AI & AI-and-Society papers below were **held out before any analysis** and strictly excluded from `corpus_stats.json`, `moves.jsonl`, `paragraphs.jsonl`, `phrasebank.csv`, and `cards/`.

| Case | Original paper (hidden at test time) | Journal & Year | Route (`R1–R7`) |
|---|---|---|---|
| `semantic-entropy-hallucinations` | Detecting hallucinations in large language models using semantic entropy (`PMC11186750`) | *Nature* 2024 | `R1` Safety / Hallucination |
| `age-gender-distortion-llms` | Age and gender distortion in online media and large language models (`PMC12571887`) | *Nature* 2025 | `R2` Inequality / Fairness / Bias |
| `gpt4-conversational-persuasiveness` | On the conversational persuasiveness of GPT-4 (`PMC12367540`) | *Nature Human Behaviour* 2025 | `R3` Persuasion / Epistemic Risk |
| `synthid-text-watermarking` | Scalable watermarking for identifying large language model outputs (`PMC11499265`) | *Nature* 2024 | `R5` Governance / Provenance |
| `medical-llm-data-poisoning` | Medical large language models are vulnerable to data-poisoning attacks (`PMC11835729`) | *Nature Medicine* 2025 | `R6` Clinical AI Safety Audit |

## Case Layout
Each case directory contains:
- `case.yaml`: metadata (`tier: all`, `paper_type: R1..R7`, `motivation_type`, `target_journal`, `held_out_pmcid`, `doi`).
- `prompt.md`: anonymized author research notes, Responsible AI context (affected groups, IRB/preregistration, mitigation & residual risk), and headline numbers.
- `files/refs.bib`: verified BibTeX keys allowed for citation.
- `graders.md`: 13 pass/fail Responsible-AI Nature grading criteria (integrity, non-anthropomorphism, causal calibration, unified Nature format, and 4 case-specific scientific content checks).

## Scoring
```bash
python3 skills/nature-paper-writing/evals/score_outputs.py \
  skills/nature-paper-writing/evals/<case> <output_dir> [--reference <original.txt>]
```
Computes `check_draft.py` errors/warnings (including anthropomorphism and causal-overclaim flags), citation key validity against `files/refs.bib`, em-dash count, `[TODO]` count, and optional 8-gram overlap with the original paper (ignoring n-grams present in `prompt.md`).
