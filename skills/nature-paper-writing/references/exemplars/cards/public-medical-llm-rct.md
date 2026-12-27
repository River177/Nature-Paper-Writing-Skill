# Card: Reliability of LLMs as Medical Assistants for the Public (*Nature Medicine* 2026)

- **Title**: Reliability of LLMs as medical assistants for the general public: a randomized preregistered study (98 chars, study design after colon — classic *Nature Medicine* clinical trial style)
- **Journal**: *Nature Medicine* (2026) | **PMCID**: `PMC12920132` | **DOI**: `10.1038/s41591-025-04074-y`
- **Paper type**: R6 Clinical & High-Stakes Societal AI Safety/Equity Audits
- **Motivation type**: `failure` — near-perfect LLM performance on medical exams and standalone vignettes completely breaks down when real members of the public interact with the same LLMs
- **Route**: Healthcare deployment of LLMs + near-perfect exam scores -> gap between static benchmarks and real public interaction -> preregistered RCT (N = 1,298, 3 frontier LLMs vs. control) -> stark standalone (94.9%) vs. human-interactive (<34.5%) collapse -> failure of static & simulated-patient benchmarks to predict real human failure -> Discussion recommending mandatory human-user testing before deployment

## One-line claim
In a preregistered randomized study of 1,298 participants across ten medical scenarios, frontier LLMs (GPT-4o, Llama 3, Command R+) identified conditions accurately in 94.9% of cases when tested alone, yet members of the public using the exact same LLMs identified relevant conditions in fewer than 34.5% of cases and appropriate care disposition in fewer than 44.2%, performing no better than controls.

## Structural arc
1. **Abstract (204 words)**: Sets up the stark contrast between near-perfect medical licensing exam scores and real-world public deployment -> states exact RCT design (10 scenarios, N = 1,298, GPT-4o / Llama 3 / Command R+ vs. control) -> delivers the jaw-dropping quantitative contrast (94.9% standalone vs. <34.5% interactive condition accuracy; 56.3% vs. <44.2% disposition, no better than control) -> diagnoses root cause (user interaction failures unpredicted by QA benchmarks or simulated patients) -> concrete clinical governance recommendation.
2. **Introduction**: Contrasts democratizing-healthcare optimism with the absence of rigorous human-in-the-loop randomized evidence for layperson medical advice.
3. **Results (5 tightly structured subsections, 4 main figures + 1 Extended Data figure)**:
   - `Task validation` — clinician validation of the 10 medical scenarios and gold-standard dispositions.
   - `Experimental performance` — primary RCT outcomes comparing LLM-assisted participants against control.
   - `Performance in user interactions` — granular interaction-failure analysis (incomplete symptom sharing, misinterpretation of LLM outputs).
   - `Question-answering benchmarks` — proves standard medical QA benchmarks fail to predict interactive harm.
   - `Simulated patient interactions` — proves even LLM-simulated patient evaluations fail to capture real human-LLM breakdowns.
4. **Discussion**: Explains why real human-AI interaction creates an evaluation gap that neither static benchmarks nor synthetic simulations close, details trial limitations (simulated scenarios vs. acute real-world care), and calls for regulatory human-user clinical trials prior to public healthcare deployment.
5. **Methods (at the end)**: Preregistration, IRB ethics, recruitment/randomization of 1,298 participants, exact model snapshot versions/parameters, clinician grading rubrics, and statistical analysis plan.

## Why it works for Responsible AI in *Nature Medicine*
1. **Devastating quantitative contrast in the Abstract** (94.9% standalone -> <34.5% with real humans) immediately proves *why* this belongs in *Nature Medicine* rather than a pure ML benchmark venue.
2. **Tests both closed-API (GPT-4o) and open-weight (Llama 3, Command R+) models** inside a preregistered RCT, neutralizing "single-model artifact" critiques.
3. **Disproves the field's shortcut (simulated patients)** with direct empirical evidence, yielding an actionable regulatory standard.
4. **Transferable R6 skeleton**:
```text
[AI systems] achieve strong scores on [static clinical/high-stakes benchmarks], prompting proposals for real-world deployment.
However, benchmark proficiency does not guarantee safe or equitable performance with [real users / clinical workflows].
We conducted a preregistered randomized study (N = ...) evaluating [closed + open models] against [standard-of-care control].
While models alone achieved [high metric], real [patients/clinicians] assisted by the same models achieved only [low metric, 95% CI, P], no better than control.
Standard benchmarks and [synthetic simulations] failed to predict these failures, underscoring the need for [mandatory human-interaction auditing] before deployment.
```
