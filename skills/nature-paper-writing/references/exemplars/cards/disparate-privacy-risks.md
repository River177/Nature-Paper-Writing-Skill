# Card: Disparate Privacy Risks from Medical AI (*Nature* 2026)

- **Title**: Disparate privacy risks from medical AI (39 chars, punchy 6-word noun phrase, no colon)
- **Journal**: *Nature* (2026) | **PMCID**: `PMC13442007` | **DOI**: `10.1038/s41586-026-10688-0`
- **Paper type**: R5 AI Governance, Privacy, Alignment & Policy Evaluation
- **Motivation type**: `failure` — standard aggregate privacy metrics severely mask near-perfect individual membership-inference vulnerability, which falls disproportionately on underrepresented patient subgroups
- **Route**: Promise of medical AI vs. patient privacy risk -> gap in aggregate vs. patient-level privacy auditing -> `Here we present` patient-level MIA audits across diverse datasets and open-source models -> scaling with model capacity + subgroup disparities -> Discussion of privacy-auditing governance and regulatory standards

## One-line claim
Patient-level membership inference audits across diverse medical diagnostic AI models reveal that individual patients can face near-perfect privacy leakage even when aggregate privacy metrics look near random guessing, with risk escalating sharply with model capacity and falling disproportionately on underrepresented subgroups.

## Structural arc
1. **Abstract (225 words)**: Balances diagnostic promise of medical AI against sensitive patient training data -> pinpoints the exact methodological blind spot (prior audits measure *aggregate* record-level risk, ignoring multi-record *patient-level* risk) -> `Here we present` patient-level membership inference attacks (MIAs) -> 3 stacked findings: (1) near-perfect attack success for individual patients despite near-random aggregate AUC; (2) higher model capacity increases vulnerable patient count; (3) underrepresented subgroups (disease status, race, insurance, sex, imaging protocol) suffer disproportionately -> concludes with open question and call for individual-level privacy governance.
2. **Introduction**: Connects medical AI deployment to regulatory privacy obligations (HIPAA/GDPR-style re-identification risks) and explains mathematically why averaging over records hides worst-case patient exposure.
3. **Results (6 crisp narrative subsections, 3 main figures + 5 Extended Data figures)**:
   - `Attacking AI by simple hypothesis tests` — transparent threat model and baseline attack formulation.
   - `From aggregate to patient-level risk` — core paradigm shift demonstrating how aggregate metrics conceal patient vulnerability.
   - `Attacking open-source models` — real-world verification on publicly released medical AI weights.
   - `Near-perfect success for some patients` — tail-risk quantification for high-exposure individuals.
   - `Larger models, greater risks` — capacity scaling law showing bigger models widen the vulnerable tail.
   - `Attack success varies by subgroup` — equity intersection: marginalized/underrepresented patient groups bear disproportionate privacy harm.
4. **Discussion**: Explicitly links privacy vulnerability to health equity and governance, acknowledges scope boundaries (extension beyond MIAs to reconstruction/extraction attacks remains open), and outlines actionable auditing standards before model release.
5. **Methods (at the end)**: Datasets, multi-record patient grouping, MIA hypothesis-test estimators, open-source model checkpoints, subgroup stratification, and statistical confidence intervals.

## Why it works for Responsible AI in *Nature*
1. **Bridges two Responsible AI pillars (Privacy + Equity)** in a single compelling insight: privacy failure is not uniformly distributed; it is an *inequality* problem.
2. **Audits real open-source models** in addition to controlled lab models, proving immediate real-world governance relevance.
3. **Crystal-clear Results progression** (threat model -> aggregate-vs-individual -> real models -> worst-case tail -> scaling -> subgroup disparity).
4. **Transferable R5 skeleton**:
```text
[High-stakes AI models] rely on [sensitive/regulated data], raising [privacy/copyright/governance risks].
However, standard [aggregate/average] audits obscure [individual/tail/subgroup vulnerability].
Here we present [patient/user-level audit or technical safeguard] across [datasets and open-weight models].
We show that [worst-case / subgroup risk] reaches [quantified level] even when [aggregate metric appears safe], scaling with [model capacity / factor] and disproportionately affecting [underrepresented groups].
These findings motivate [updated regulatory auditing standards and individual-level risk mitigation].
```
