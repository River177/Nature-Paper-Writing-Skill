# Methods, Ethics, Data & Code Availability (*Nature* & *Nature* Portfolio — Responsible AI)

In *Nature* and *Nature* portfolio journals, **Methods sit at the end of the manuscript (after Discussion)** and must be completely self-contained so an independent group can audit and reproduce every finding (unified corpus n = 70: median **2,652.5** words, p10–p90: **1,066–5,067**; mean sentence length **23.3** words; **100%** include Data availability and **100%** include Code availability; see `references/corpus-profile.md` and `references/reporting-checklist.md`).

## 1. Standard Methods Subsection Architecture

```text
\section*{Methods}
\subsection*{Study design and problem formulation}         % Formal definitions, threat/harm model, symbols, preregistration
\subsection*{Models, checkpoints and API snapshots}        % Exact model IDs, open-weight hashes, API query date ranges, decoding params
\subsection*{Datasets, subgroups and contamination checks} % Data sources, n, demographic/subgroup definitions, cutoff/leakage controls
\subsection*{Experimental and evaluation protocol}         % Prompting, counterfactual perturbations, mitigations, scoring rubrics
\subsection*{Human subjects, expert review and ethics}     % (If applicable) IRB ID, consent, debriefing, blinding, compensation, inter-rater kappa
\subsection*{Baselines and control experiments}            % Human/institutional baselines, prompt/seed sensitivity, ablations
\subsection*{Statistical analysis}                         % Units of analysis, exact tests, CIs, mixed-effects/clustering, FDR/Bonferroni, software
\subsection*{Data availability}                            % Mandatory Nature statement (including Source Data)
\subsection*{Code availability}                            % Mandatory Nature statement (repo URL, license, release/DOI)
\subsection*{Ethics declarations}                          % Competing interests, IRB/ethics summary, dual-use statement if relevant
```

## 2. Core Rules for Responsible AI Methods in *Nature* Journals

1. **Past tense throughout** (*"We audited..."*, *"Participants were randomly assigned..."*, *"Bootstrap 95% confidence intervals were estimated..."*).
2. **Exact model provenance & open-weight replication**: Specify exact checkpoint IDs or API model strings (e.g., `gpt-4o-2024-05-13`, `Llama-3.1-70B-Instruct`), **exact closed-API query date ranges**, open-weight revision hashes, decoding temperature, `top_p`, max tokens, and system prompts. If missing from user notes, write `[TODO: exact model version, API dates & decoding params]`—never guess.
3. **Subgroup definitions & contamination controls**: Explicitly define how demographic, linguistic, clinical, or socioeconomic subgroups were coded (self-reported vs. inferred), report exact subgroup sample sizes ($n$), and detail every data-contamination, training-cutoff, or train/test leakage check.
4. **Human subjects, IRB, blinding & preregistration**: For human behavioral studies (R3, R4) or clinician/expert audits (R6), state the IRB/ethics board and approval ID, informed consent and debriefing protocol (critical for persuasion/misinformation studies), fair participant compensation, blinding procedure, preregistration URL/ID (and any deviations), and inter-rater agreement (Cohen's $\kappa$, Fleiss' $\kappa$, Krippendorff's $\alpha$, or ICC). Insert `[TODO: IRB / preregistration]` if not yet provided.
5. **Statistical analysis subsection is mandatory**: Specify exact sample sizes ($n$) and units of analysis (avoiding pseudoreplication across nested prompts/raters via mixed-effects or clustered inference), whether tests are two-sided or paired, how 95% CIs were computed, multiple-testing corrections (Benjamini–Hochberg FDR, Holm–Bonferroni), random seeds, and software versions (`Python`, `R`, `SciPy`, `statsmodels`, `lme4`).
6. **Dual-use & responsible disclosure**: Where studying jailbreaks, poisoning, or persuasion exploits, document redaction, staged disclosure, or gated-access protocols used to minimize misuse risk.
7. **Mandatory Nature Reporting Statements**:
   - **Data availability**: Public archive URL/DOI (Zenodo, OSF, Hugging Face, PhysioNet) and Source Data statement; if human/clinical privacy or dual-use risk requires controlled access, state the exact access procedure.
   - **Code availability**: Public repository URL, open-source license, and archived release/DOI (or `[TODO: public repo URL]`).

## 3. Checklist
- [ ] Placed *after* Discussion, written in past tense.
- [ ] Exact model versions, API snapshot dates, open-weight checks, and decoding parameters documented (missing items marked `[TODO]`).
- [ ] Subgroup operational definitions, contamination/leakage checks, and baseline parity documented.
- [ ] IRB/ethics, consent/debriefing, blinding, inter-rater agreement, and preregistration documented when human subjects/experts are involved.
- [ ] Dedicated `Statistical analysis` subsection covering units of analysis, exact tests, CIs, multiple-testing correction, and software.
- [ ] Dedicated `Data availability` and `Code availability` statements included.
- [ ] Zero fabricated hyperparameters, equations, IRB IDs, or sample sizes.
