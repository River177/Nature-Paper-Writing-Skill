# Exemplar Bank (Nature-Family Responsible AI & AI-and-Society Corpus)

## Files
- `paragraphs.jsonl` — **80** paragraph-level exemplars from **71** Open Access *Nature* and *Nature*-portfolio Responsible AI & AI-and-Society papers (2022–2026), balanced across 8 rhetorical functions (`abstract_summary`, `broad_context`, `gap`, `here_we`, `results_claim`, `discussion_implication`, `discussion_limitation`, `methods_setup`) and all 7 paper types (`R1`–`R7`), each with a tailored Chinese critique (`why_good`) analyzing the paragraph's concrete rhetorical and empirical mechanisms. Verbatim from Europe PMC JATS XML with all inline citation superscripts and punctuation artifacts stripped.
- `phrasebank.csv` — **185** function-tagged sentence frames with verbatim Nature-family Responsible AI examples covering Abstract openings, `Here we …` pivots, scientific/societal gaps, declarative Results subheadings, statistical claims, Discussion implications, governance/ethics framing, limitations, and Methods openers.
- `moves.jsonl` — **185** verbatim sentence-level rhetorical moves across 17 move categories from the 71 training papers.
- `cards/*.md` — **7** deep full-paper structural breakdowns covering **all 7 Responsible AI paper types (R1–R7)**:
  - `model-collapse.md` (**R1** AI Safety, Hallucination & Technical Reliability / `failure`, *Nature* 2024)
  - `social-identity-biases.md` (**R2** AI Inequality, Fairness, Bias & Disparate Impact / `failure`, *Nature Computational Science* 2025)
  - `llm-policy-persuasion.md` (**R3** Persuasion, Misinformation, Polarization & Epistemic Risk / `re-examination`, *Nature Communications* 2025)
  - `ai-delegation-dishonesty.md` (**R4** Human-AI Interaction, Cognition, Trust & Agency / `failure`, *Nature* 2025)
  - `disparate-privacy-risks.md` (**R5** AI Governance, Privacy, Alignment & Policy Evaluation / `failure`, *Nature* 2026)
  - `public-medical-llm-rct.md` (**R6** Clinical & High-Stakes Societal AI Safety/Equity Audits / `failure`, *Nature Medicine* 2026)
  - `fhibe-ethical-benchmark.md` (**R7** Responsible AI Benchmarks, Audits & Open Societal Resources / `capability-gap`, *Nature* 2025)

## Retrieval
```bash
python3 scripts/find_exemplars.py --list
python3 scripts/find_exemplars.py abstract.here_we --type R1 -n 4
python3 scripts/find_exemplars.py --para results_claim --type R2 -n 3
python3 scripts/find_exemplars.py --phrases discussion_governance_ethics -n 5
python3 scripts/find_exemplars.py discussion.limitation --type R6 -n 4
```

## Use & Anti-Leak Rules
- Read exemplars for **structure, register, statistical rigor, and information order**. Never copy any sentence or run of ≥ 6 consecutive words; `check_draft.py` flags 6-gram overlap as an `ERROR`.
- The **5 held-out evaluation papers** (`evals/`: `PMC11186750` Semantic Entropy [R1], `PMC12571887` Age and Gender Distortion LLMs [R2], `PMC12367540` GPT-4 Persuasiveness [R3], `PMC11499265` SynthID-Text Watermarking [R5], `PMC11835729` Medical LLM Data Poisoning [R6]) are strictly excluded from `corpus_stats.json` and every file in this folder.
- No full-text XML or PDF files are shipped in this repository.
