# Intake Form (*Nature* & *Nature* Portfolio — Responsible AI & AI-and-Society)

Authors can fill the same fields in `assets/intake_form.html` (Chinese UI, works offline, auto-saves draft, exports/imports JSON schema `naturepaper-intake/v2`); `scripts/intake_to_brief.py` converts the JSON into a structured `brief.md` and `refs.bib`.

Only **5 fields are strictly required** (core scientific/societal claim, broad domain & stakes, concrete gap/failure/disparity & cause, study/audit/method design, headline quantitative & statistical evidence); **10 recommended fields** make the manuscript, Cover Letter, and Nature Reporting Checklist airtight.

## Required Fields

| # | Field | What a strong answer looks like | Why it matters |
|---|---|---|---|
| R1 | **Core scientific/societal claim** | One sentence: what your Responsible AI / AI-and-Society study discovers, audits, or establishes | Anchors Title, Abstract `Here we …`, Claim Map, and Cover Letter |
| R2 | **Broad problem & societal/scientific stakes** | Why this risk, disparity, epistemic shift, or human–AI dynamic matters beyond an ML leaderboard | Opening sentences of Abstract, Introduction, and Cover Letter |
| R3 | **Concrete gap, failure, or disparity & cause** | What fails, who is affected, under which condition, and **why** prior evaluations/safeguards miss it | Creates the scientific tension |
| R4 | **Study / audit / method design** | Named experimental, counterfactual, auditing, or mitigation design (models tested, closed + open-weight, baselines, controls) | `Here we …` pivot, Results §1, Methods |
| R5 | **Headline evidence & statistics** | Primary effect sizes/disparities, human/real-world baselines, exact $n$, 95% CI, statistical tests, and $P$ values | Abstract, Results, Claim Calibration |

## Strongly Recommended Fields (Responsible AI & *Nature* Desk-Review Edge)

| # | Field | Notes |
|---|---|---|
| S1 | **Target *Nature* journal (optional)** | *Nature*, *Nature Machine Intelligence*, *Nature Human Behaviour*, *Nature Medicine*, *Nature Communications*, or *Nature Computational Science* — tunes editorial nuance without rigid gating |
| S2 | **Paper type (R1–R7)** | `R1` Safety/Hallucination/Reliability · `R2` Inequality/Fairness/Bias · `R3` Persuasion/Misinfo/Epistemic · `R4` Human–AI Interaction/Cognition/Trust · `R5` Governance/Privacy/Alignment/Policy · `R6` Clinical/High-Stakes Audits · `R7` Responsible AI Benchmarks/Resources |
| S3 | **Affected groups & fairness/safety dimensions** | Specific demographic, linguistic, clinical, socioeconomic, or user populations and harm/fairness metrics audited |
| S4 | **Closest prior work (1–3) & checkable difference** | Specific prior studies and one checkable difference (open-weight replication, causal counterfactual, blinded experts, ecological validity) |
| S5 | **Controls, contamination & human/real-world baselines** | Data contamination/cutoff checks, prompt/seed controls, counterfactuals, matched human or clinician/expert baselines |
| S6 | **Mitigation & residual risk** | Candidate technical, interaction, or policy mitigations tested, risk reduction achieved, and what residual risk or trade-off remains |
| S7 | **Human subjects, IRB & preregistration** | IRB approval ID/exemption, informed consent/debriefing, blinding, inter-rater reliability, preregistration URL/ID (if applicable) |
| S8 | **"Why *Nature* (not NeurIPS/ICLR/FAccT)?" pitch** | 2–3 sentences explaining why this transcends a specialist AI venue and matters across disciplines (feeds `cover-letter.md`) |
| S9 | **Limitations, dual-use & governance implications** | Concrete boundary conditions, API drift, ecological validity, misuse/dual-use safeguards, and policy takeaways (for Discussion) |
| S10 | **Data, Code & Source Data availability** | Public archive/repo URLs (Zenodo, OSF, Hugging Face, GitHub), open-weight checkpoints, or controlled-access rationale |

## Quick Copy-Paste Template (Free-Text Mode)

```markdown
**Target journal (optional)**: [Nature / Nature Machine Intelligence / Nature Human Behaviour / Nature Medicine / Nature Communications / Nature Computational Science]
**Paper type**: [R1 safety / R2 fairness / R3 epistemic / R4 human-ai / R5 governance / R6 high-stakes / R7 benchmark]
**Core claim**: Here we show that [finding/audit/mitigation] [reveals/establishes what], across [models/groups/settings].
**Broad problem & stakes**: [Why this matters to society, science, health, or governance.]
**Prior work & concrete gap**: [Specific prior work]; however, [what fails/who is affected] when [condition] because [cause].
**Closest work**: [Paper A] — differs in [checkable difference]; [Paper B] — ...
**Study / audit design**: Models (closed API snapshots + open-weight): [...]; affected groups/dimensions: [...]; baselines & causal/contamination controls: [...].
**Headline results & stats**: Across [n=...], [primary effect/disparity] vs [baseline/human] ([95% CI], [test, P value]); controls: [...].
**Mitigation & residual risk**: [Intervention] reduced [risk] by [Δ], leaving [residual risk / trade-off].
**Human subjects / IRB / Preregistration**: [IRB ID, blinding, preregistration URL, or N/A.]
**Why Nature (not NeurIPS/ICLR/FAccT)**: [Cross-disciplinary scientific or societal significance.]
**Limitations, dual-use & governance (for Discussion)**: [Boundary conditions, misuse safeguards, policy implications.]
**Data / Code / Source Data**: [Availability statements.]
```
