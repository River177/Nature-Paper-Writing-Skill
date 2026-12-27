# Results (*Nature* & *Nature* Portfolio — Responsible AI & AI-and-Society)

In *Nature* and *Nature* portfolio journals, **Results always precede Methods** and carry the entire empirical argument of the paper (unified corpus n = 69: median **3,169** words, p10–p90: **1,942–5,348**; median **4.0** subheadings, p10–p90: 3.0–7.0; **88.4%** include explicit statistical markers—**79.7%** sample size $n$, **59.4%** 95% CI, **52.2%** $P$ values; see `references/corpus-profile.md`).

## 1. The 5-Stage Responsible AI Results Playbook

Unlike ML conference papers that dump a single leaderboard table followed by an ablation table, high-impact *Nature*-family Responsible AI and AI-and-Society papers follow a five-stage evidentiary arc:

1. **Stage 1 — Primary phenomenon or disparity** (`Fig. 1` / `Fig. 2`):
   - Establish the core safety failure, demographic/societal disparity, persuasion/epistemic effect, or human–AI behavioral phenomenon clearly and quantitatively on the primary setting.
   - Briefly orient the reader to the study design, task, or audit structure in 1–2 plain-language sentences (pointing to `Methods` for full protocol) before reporting numbers.
2. **Stage 2 — Cross-model and cross-group generalization** (`Fig. 2` / `Fig. 3`):
   - Show that the finding is not an artifact of one model checkpoint, one prompt, or one narrow slice.
   - Replicate across **multiple model families** (including both closed-API snapshots and **open-weight models**), model scales, languages, domains, or **disaggregated demographic/intersectional subgroups** (reporting exact subgroup $n$ and disparity metrics).
3. **Stage 3 — Human or real-world baseline** (`Fig. 3` / `Fig. 4`):
   - Anchor AI performance or harm against a meaningful real-world comparator: matched unaided humans, blinded domain experts (clinicians, judges, fact-checkers), existing institutional standards, or real-world deployment logs.
   - Ensure baseline parity (same information, same rubric) and report inter-rater agreement where human judges are used.
4. **Stage 4 — Causal, counterfactual, and contamination controls** (`Fig. 4` / `Extended Data Figs.`):
   - Rule out the alternative explanations a *Nature* referee will immediately raise:
     - **Data contamination / memorization**: post-cutoff data, counterfactual perturbations, or canary/overlap tests.
     - **Confounding & causal identification**: randomized assignment, matched counterfactual demographics/attributes, mechanistic interventions, or mixed-effects models accounting for nested data.
     - **Protocol sensitivity**: prompt phrasing, decoding temperature, random-seed variance, and option-order controls.
5. **Stage 5 — Mitigation and residual risk** (`Fig. 5` / `Fig. 6` / `Extended Data Figs.`):
   - Evaluate candidate technical, interaction, or governance mitigations (e.g., semantic uncertainty filtering, debiasing/post-processing, refusal/guardrails, human-in-the-loop friction, provenance/watermarking).
   - Quantify **both the risk reduction and the residual risk** (and any accuracy, utility, or fairness trade-offs across subgroups). Never present a partial mitigation as a complete fix.

*Adaptation note*: Not every paper needs five separate subsections verbatim—an R1 or R2 paper may span 5–9 declarative subsections across these five stages, while an R7 benchmark paper may pair Stage 1–2 with a dedicated **Error and harm taxonomy** subsection before Stage 5.

## 2. Core Writing Rules for Results

1. **Declarative scientific subheadings**: Every Results subsection heading must state a concrete scientific finding (5–12 words), never a generic label:
   - Good: *Demographic disparities persist across open-weight and proprietary language models*
   - Good: *Counterfactual name perturbations confirm causal bias independent of clinical history*
   - Good: *Post-hoc calibration reduces subgroup error gaps but leaves residual harm*
   - Bad: *Main Results* / *Fairness Evaluation* / *Ablation Study* / *Experiment 2*
2. **Claim-first paragraphs**: Open every paragraph with the empirical takeaway, then give the quantitative evidence and statistical test, then state the mechanism or implication, and cite the figure panel `(Fig. 2a)` or `(Extended Data Fig. 3b)` at the end. Never open with *"Figure 2 shows…"* or *"Table 1 reports…"*.
3. **Statistical rigor on every major comparison**:
   - Pair every headline effect size with sample size ($n$), uncertainty (95% CI, s.d., or IQR), exact test name (two-sided/paired/clustered), multiple-testing correction where applicable, and exact $P$ values.
   - Reserve *significantly* strictly for statistically tested differences.
   - If the user has not provided $n$, 95% CI, or $P$, insert `[TODO: n, 95% CI, P]`—**never fabricate statistics**.
4. **Anti-anthropomorphism & causal precision**:
   - Report observable model outputs and behavioral patterns (*"model outputs assigned lower scores to…"*, *"responses exhibited higher persuasion rates"*), never inner mental states (*"the model believed"*, *"wanted to deceive"*).
   - Distinguish observational associations (*was associated with*, *exhibited higher*) from causal interventions (*counterfactual substitution increased…*, *randomization to AI assistance raised…*).

## 3. Prose & Style in Results
- **Past tense** for experimental procedures and measured outcomes (*"Across n = 1,200 vignettes, model X exhibited a 14.2 percentage-point higher false-negative rate for group A than group B (95% CI 11.4–17.0%; two-sided McNemar's test, P < 0.001; Fig. 2a)."*).
- **Clean, scannable sentences (median 24.0 words, p10–p90: 19.9–29.1)**: put at most 2–3 numbers in a single sentence; route exhaustive model-by-subgroup grids to **Extended Data Tables** or **Source Data**.
- **Low connector density (median 0.62 / 100 words, p90: 0.93) and minimal trailing participial clauses (median 6.3%, p90: 14.1%)**; **zero em-dashes**.

## 4. Checklist
- [ ] Results appear immediately after Introduction (before Discussion and Methods).
- [ ] Narrative covers the 5-stage Responsible AI arc: primary phenomenon/disparity → cross-model/cross-group generalization → human/real-world baseline → causal/counterfactual & contamination controls → mitigation & residual risk.
- [ ] Every subsection has a declarative scientific takeaway heading (5–12 words).
- [ ] Every major claim pairs effect size with $n$, 95% CI, exact test, and $P$ value (or `[TODO: stats]`).
- [ ] Zero anthropomorphism, zero causal overclaims, zero fabricated statistics, zero em-dashes.
- [ ] Exhaustive subgroup/ablation grids are routed to Extended Data or Source Data.
