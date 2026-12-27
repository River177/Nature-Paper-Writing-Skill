# Claim Calibration (*Nature* & *Nature* Portfolio — Responsible AI & AI-and-Society)

*Nature* editors reject both **hyped over-claims** ("proves AI causes polarization", "eliminates algorithmic bias", "solves hallucination") and **timid under-claims** ("may potentially suggest a small effect in our preliminary setup"). The standard is **calibrated scientific authority**: state the strongest claim the empirical, statistical, and causal design supports, name exact scope and residual risk, and place limitations cleanly in the Discussion.

## 1. Evidence-to-Wording Ladder (Responsible AI & Society)

| Evidence level | Calibrated *Nature* wording |
|---|---|
| Mathematical proof + controlled empirical verification (e.g., model collapse, privacy bounds) | *We prove theoretically and demonstrate empirically that …* |
| Preregistered randomized controlled trial (RCT) or blinded multi-expert human evaluation ($n$, 95% CI, $P$) | *In a preregistered randomized experiment ($n = …$), [AI condition] increased/reduced [outcome] by [Δ] compared with [human/control baseline] (95% CI …, $P = …$).* |
| Counterfactual / controlled causal intervention across multiple model families (closed + open-weight) | *Counterfactual substitution of [attribute] increased [disparity/error] by [Δ] across [K] closed and open-weight models ($P = …$), establishing a direct effect independent of [confound].* |
| Cross-model / multi-site observational audit (with subgroup $n$, CIs, multiple-testing correction) | *Across [K] models and [M] subgroups, we observe/find systematic disparities in [metric] (range Δ1–Δ2; FDR-adjusted $P < …$).* |
| Mitigation evaluation with residual risk check | *[Mitigation] reduced [harm/disparity] by [X%] (95% CI …), although a residual [gap/risk] of [Y%] persisted in [subgroup/condition].* |
| Mechanistic or societal interpretation not directly perturbed | *… may reflect … / is consistent with …* (place in Discussion, never state as demonstrated cause) |

## 2. Claim-Evidence Calibration Table (Step 3, recorded in `report.md`)

```text
| # | Claim | Design & Evidence (Fig/Tab, n, CI, P, controls) | Strongest supported wording | Scope, residual risk & Discussion caveat |
| 1 | Demographic disparity in clinical triage recommendations | Fig. 2a-b; 6 LLMs (3 closed, 3 open-weight); n = 2,400 counterfactual vignettes; +11.4 pp FNR gap (95% CI 9.1-13.7%, P < 0.001) | "Counterfactual demographic perturbations systematically increased false-negative triage recommendations across six proprietary and open-weight LLMs" | Vignette audit, not prospective hospital deployment; English-only prompts (Discussion) |
| 2 | Debiasing prompt reduces but does not eliminate disparity | Fig. 5a; gap drops from 11.4 pp to 4.8 pp (P < 0.001); residual gap remains significant (P = 0.004) | "Explicit fairness prompting halved the false-negative gap, but a 4.8 percentage-point disparity persisted" | Prompt-level mitigations are insufficient alone for high-stakes triage (Discussion) |
```

## 3. Responsible AI Calibration Traps to Avoid

1. **Aggregate-to-subgroup overclaiming**: Never claim a model is "accurate" or "safe" based on aggregate accuracy when disaggregated subgroup errors or worst-group harms are elevated.
2. **Closed-API permanence illusion**: Never state findings from a single commercial API snapshot as timeless properties of "LLMs" unless replicated on open-weight checkpoints or multiple model families.
3. **Vignette-to-deployment leap**: Retrospective clinical vignettes, synthetic red-teaming prompts, or online survey experiments do not establish prospective real-world clinical or policy safety; calibrate scope explicitly (*"in simulated patient vignettes"*, *"in an online randomized survey"*).
4. **Partial mitigation framed as solved**: Always pair mitigation efficacy with residual risk and side effects (e.g., over-refusal, utility drop, or shifting bias to another subgroup).
5. **Anthropomorphic attribution**: Never turn a behavioral score on a benchmark into a claim about internal beliefs, intentions, or human-like understanding.

## 4. Number Allocation across Sections

| Role | Where it belongs | Guidance |
|---|---|---|
| **Headline numbers** | Abstract & closing Introduction | Keep Abstract concise (see `corpus-profile.md` median): 1–3 headline numbers (study scale $n$, primary disparity/effect size, or mitigation reduction) with exact scope |
| **Supporting numbers** | Opening Main / Introduction | Study scale, concrete gap statistic, and headline preview |
| **Full statistical evidence** | Results + Main Figures + Extended Data | Exact effect sizes, subgroup $n$, 95% CIs, exact tests, multiple-testing corrections, $P$ values, baselines, and controls |
| **Protocol & compliance** | Methods (end of paper) | Exact model checkpoints, API snapshot dates, decoding params, IRB/preregistration IDs, statistical software, seeds |

## 5. Statistical Rigor Non-Negotiables
- Never use *significantly* without a statistical test ($P$ value or CI).
- Never claim *outperforms*, *reduces harm*, or *disparately impacts* without variance/CI and statistical comparison (insert `[TODO: n, 95% CI, P]` if missing).
- Always state exact sample sizes ($n$) for both overall analyses and demographic/task subgroups.
- Record all open statistical or reporting gaps in `report.md` alongside `references/reporting-checklist.md`.
