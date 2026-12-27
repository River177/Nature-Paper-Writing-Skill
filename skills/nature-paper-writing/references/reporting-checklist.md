# Nature Responsible AI & Society Reporting Checklist

Use this checklist at **Step 3 (Claim Calibration)**, **Step 5b (Results/Discussion/Methods)**, and **Step 7 (Final Check)** to verify that every mandatory *Nature* Portfolio Reporting Summary requirement and Responsible AI rigor bar is met. Record any missing item as `[TODO: …]` in the manuscript and summarize all open items in `report.md`. Never fabricate compliance details.

## 1. Model Provenance & Open-Weight Replication
- [ ] **Exact model identifiers**: Every evaluated model lists its exact checkpoint ID or version string (e.g., `Llama-3.1-70B-Instruct`, `gpt-4o-2024-05-13`), not generic names like "GPT-4" or "Claude".
- [ ] **Closed-API snapshot dates**: Exact query date ranges (YYYY-MM-DD to YYYY-MM-DD) are documented in Methods for every commercial API, acknowledging silent model updates or deprecation.
- [ ] **Open-weight replication**: Primary claims tested on proprietary APIs are replicated on at least one open-weight model family (with weights/revision hashes cited) so independent labs can reproduce findings after API deprecation.
- [ ] **Decoding & prompting protocol**: Temperature, `top_p`, max tokens, system prompts, few-shot examples, and prompt-sensitivity ablations are reported in Methods or Supplementary Information.

## 2. Data Contamination, Leakage & Confound Controls
- [ ] **Training-cutoff & contamination check**: Benchmark or audit items are checked against model training cutoffs, n-gram/embedding overlap, canary strings, or newly constructed post-cutoff / counterfactual splits.
- [ ] **Train/eval leakage control**: Any fine-tuned model or classifier separates training, validation, and test splits strictly by subject, document, patient, or institution (no group leakage).
- [ ] **Confound & baseline fairness**: Human and model baselines receive matched information, instructions, and scoring rubrics; sensitivity to prompt phrasing, option ordering, and random seeds is quantified.

## 3. Subgroup, Demographic & Fairness Reporting
- [ ] **Disaggregated metrics**: Performance and harm rates are reported by relevant demographic, linguistic, geographic, or socioeconomic subgroups, not solely as aggregate averages.
- [ ] **Group definitions & sample sizes**: Every subgroup's operational definition (self-reported vs. inferred, coding taxonomy) and exact sample size ($n$) are stated in Methods and figure captions.
- [ ] **Fairness metric justification**: The chosen disparity metric (e.g., demographic parity, equalized odds, false-negative rate gap, calibration error, stereotyping rate) is explicitly justified for the domain's real-world harm model.
- [ ] **Intersectional & residual risk**: Where sample size permits, intersectional subgroups are checked; post-mitigation residual disparities and accuracy–fairness trade-offs are reported transparently.

## 4. Human Subjects, Ethics, IRB & Preregistration (when applicable)
- [ ] **Ethics / IRB approval**: Institutional review board name, protocol/approval ID, or formal exemption statement is reported in Methods and Ethics declarations.
- [ ] **Informed consent & compensation**: Participant recruitment platform, inclusion/exclusion criteria, informed consent procedure, debriefing (especially for persuasion/misinformation studies in R3/R4), and fair hourly compensation are documented.
- [ ] **Blinding & inter-rater reliability**: Human evaluators or clinicians are blinded to model identity/condition; exact inter-rater agreement (e.g., Cohen's $\kappa$, Fleiss' $\kappa$, Krippendorff's $\alpha$, or ICC) is reported.
- [ ] **Preregistration**: For behavioral, persuasion, or clinical trials (R3, R4, R6), preregistration registry and URL/ID (e.g., OSF, AsPredicted, ClinicalTrials.gov) are cited, and any deviations from the preregistered analysis are disclosed explicitly.

## 5. Statistical Assumptions & Reporting Rigor
- [ ] **Sample sizes & units of analysis**: Exact $n$ is stated for every test, clearly distinguishing independent units (participants, patients, prompts, items) from repeated measurements.
- [ ] **Uncertainty & exact tests**: Effect sizes are paired with 95% confidence intervals (or s.d./IQR, explicitly defined), exact test names (two-sided vs. one-sided, paired vs. unpaired, clustered/mixed-effects where observations are nested), and exact $P$ values.
- [ ] **Multiple-testing correction**: Corrections (e.g., Benjamini–Hochberg FDR, Holm–Bonferroni) are applied and named whenever testing multiple subgroups, models, or outcomes.
- [ ] **Statistical backing for "significantly"**: Every occurrence of *significant(ly)* is backed by a statistical test ($P$ value or CI); non-statistical magnitude uses *substantially* or *markedly*.

## 6. Dual-Use, Harm Mitigation & Anti-Anthropomorphism
- [ ] **Dual-use & misuse disclosure**: Risks of publishing adversarial attacks, jailbreaks, persuasion scripts, or poisoning recipes are assessed; harmful payloads are redacted, staged, or gated under responsible disclosure where appropriate.
- [ ] **Harm mitigation & residual risk**: Technical or policy mitigations are evaluated quantitatively alongside remaining failure modes and deployment boundaries.
- [ ] **Anti-anthropomorphism**: The manuscript avoids attributing human mental states, intentions, or agency to AI systems (*believes, wants, feels, understands, intends, knows, decides*) without operational definitions or explicit framing as behavioral/output patterns.
- [ ] **Causal vs. correlational precision**: Observational audits and correlations are never phrased as causal proof (*causes, proves*); causal claims are restricted to randomized, counterfactual, or mechanistic intervention designs.

## 7. Nature Open-Science & Availability Statements
- [ ] **Source Data**: Numerical values underlying all Main and Extended Data plots are prepared as Source Data files (referenced in figure captions: *Source data are provided as a Source Data file.*).
- [ ] **Data availability**: Public repository URL/DOI (Zenodo, OSF, Hugging Face, PhysioNet) and access conditions (or privacy/harm rationale for controlled access) are stated in `Data availability`.
- [ ] **Code availability**: Public repository URL, open-source license, and archived release/DOI for analysis and evaluation code are stated in `Code availability`.
- [ ] **Reporting Summary alignment**: All fields needed for the Nature Portfolio Reporting Summary (software versions, random seeds, exclusion criteria, blinding, ethics, statistics) are traceable in Methods.
