# Nature-Family Responsible AI & AI-and-Society Paper Corpus

Curated Open Access Responsible AI, AI safety, AI inequality/fairness, and AI-and-Society research articles (76 papers total, 2022–2026) across *Nature*, *Nature Machine Intelligence*, *Nature Human Behaviour*, *Nature Communications*, *Nature Medicine*, and *Nature Computational Science*: **71** used for unified corpus statistics and exemplar extraction, and **5** held out strictly for evaluation (`evals/`). No full-text XML or PDF files are stored in this repository.

## Taxonomy (R1–R7)
- **R1**: AI Safety, Hallucination & Technical Reliability
- **R2**: AI Inequality, Fairness, Bias & Disparate Impact
- **R3**: Persuasion, Misinformation, Polarization & Epistemic Risk
- **R4**: Human-AI Interaction, Cognition, Trust & Agency
- **R5**: AI Governance, Privacy, Alignment & Policy Evaluation
- **R6**: Clinical & High-Stakes Societal AI Safety/Equity Audits
- **R7**: Responsible AI Benchmarks, Audits & Open Societal Resources

## Training Corpus (Style, Structure & Exemplar Calibration)

| # | Short Name | Journal | Year | Type | Motivation | PMCID | DOI |
|---|---|---|---|---|---|---|---|
| 1 | Model Collapse | Nature | 2024 | R1 | failure | PMC11269175 | `10.1038/s41586-024-07566-y` |
| 2 | LLM Unreliability Scaling | Nature | 2024 | R1 | re-examination | PMC11446866 | `10.1038/s41586-024-07930-y` |
| 3 | Accuracy Incentivizes Hallucinations | Nature | 2026 | R1 | mechanism | PMC13216060 | `10.1038/s41586-026-10549-w` |
| 4 | Warmth Sycophancy Trade-off | Nature | 2026 | R1 | failure | PMC13128435 | `10.1038/s41586-026-10410-0` |
| 5 | Narrow-Task Broad Misalignment | Nature | 2026 | R1 | failure | PMC12804084 | `10.1038/s41586-025-09937-5` |
| 6 | Ethical Vulnerability Aligned LLMs | Nature Communications | 2026 | R1 | failure | PMC13172386 | `10.1038/s41467-026-70917-y` |
| 7 | Game-Theory Hallucination Mitigation | Nature Communications | 2026 | R1 | insight | PMC13736912 | `10.1038/s41467-026-78213-5` |
| 8 | Hyper-RAG Hallucination Mitigation | Nature Communications | 2026 | R1 | capability-gap | PMC13324469 | `10.1038/s41467-026-71411-1` |
| 9 | Hidden Behavioral Trait Transmission LLMs | Nature | 2026 | R1 | mechanism | PMC13083239 | `10.1038/s41586-026-10319-8` |
| 10 | Adversarial Prompt Attacks Medical LLMs | Nature Communications | 2025 | R1 | failure | PMC12511276 | `10.1038/s41467-025-64062-1` |
| 11 | Adversarial Robustness Pathology AI | Nature Communications | 2022 | R1 | failure | PMC9522657 | `10.1038/s41467-022-33266-0` |
| 12 | Online Images Amplify Gender Bias | Nature | 2024 | R2 | re-examination | PMC10901730 | `10.1038/s41586-024-07068-x` |
| 13 | Social Identity Biases LLMs | Nature Computational Science | 2025 | R2 | failure | PMC11774750 | `10.1038/s43588-024-00741-1` |
| 14 | Clinical Algorithmic Fairness DRL | Nature Machine Intelligence | 2023 | R2 | capability-gap | PMC10442224 | `10.1038/s42256-023-00697-3` |
| 15 | Generative Fairness Distribution Shifts | Nature Medicine | 2024 | R2 | capability-gap | PMC11031395 | `10.1038/s41591-024-02838-6` |
| 16 | Dataset Bias Economic Decision ML | Nature Human Behaviour | 2024 | R2 | mechanism | PMC11045447 | `10.1038/s41562-023-01784-6` |
| 17 | Intersectional Biases LLM Narratives | Nature Communications | 2026 | R2 | failure | PMC12864755 | `10.1038/s41467-025-68004-9` |
| 18 | Speciesist Bias in LLMs | Nature Communications | 2026 | R2 | re-examination | PMC13294348 | `10.1038/s41467-026-72297-9` |
| 19 | Equitable ML Ancestral Bias | Nature Communications | 2025 | R2 | failure | PMC11894161 | `10.1038/s41467-025-57216-8` |
| 20 | Sociotechnical Fairness Simulation | Nature Communications | 2025 | R2 | re-examination | PMC12824401 | `10.1038/s41467-025-67470-5` |
| 21 | Race Recognition Chest X-Ray Bias | Nature Communications | 2024 | R2 | mechanism | PMC11358468 | `10.1038/s41467-024-52003-3` |
| 22 | Implicit Fairness Sexism Ageism AI | Nature Communications | 2024 | R2 | capability-gap | PMC11150422 | `10.1038/s41467-024-48972-0` |
| 23 | Quasi-Pareto Fairness Prediction | Nature Communications | 2024 | R2 | insight | PMC10912763 | `10.1038/s41467-024-44906-y` |
| 24 | Attribute-Neutral Fairness Medical AI | Nature Communications | 2024 | R2 | capability-gap | PMC11464531 | `10.1038/s41467-024-52930-1` |
| 25 | Political Effects X Feed Algorithm | Nature | 2026 | R3 | re-examination | PMC13061628 | `10.1038/s41586-026-10098-2` |
| 26 | Misinformation Asymmetric Sanctions | Nature | 2024 | R3 | re-examination | PMC11485227 | `10.1038/s41586-024-07942-8` |
| 27 | Like-Minded Sources Facebook | Nature | 2023 | R3 | re-examination | PMC10396953 | `10.1038/s41586-023-06297-w` |
| 28 | LLM Policy Persuasion | Nature Communications | 2025 | R3 | re-examination | PMC12215518 | `10.1038/s41467-025-61345-5` |
| 29 | Polarization in LLM Agent Networks | Nature Communications | 2026 | R3 | mechanism | PMC13740318 | `10.1038/s41467-026-78228-y` |
| 30 | Opinion Dynamics Bias in LLMs | Nature Communications | 2026 | R3 | mechanism | PMC13597526 | `10.1038/s41467-026-77340-3` |
| 31 | AI Misinformation Detection Limits | Nature Communications | 2025 | R3 | failure | PMC12800167 | `10.1038/s41467-025-67145-1` |
| 32 | Community Fact-Checking on X | Nature Communications | 2026 | R3 | insight | PMC13144318 | `10.1038/s41467-026-72597-0` |
| 33 | AI Conspiracy Theory Beliefs | Nature Communications | 2024 | R3 | mechanism | PMC11362279 | `10.1038/s41467-024-51740-9` |
| 34 | Misinformation Interventions Scepticism | Nature Human Behaviour | 2024 | R3 | re-examination | PMC11343704 | `10.1038/s41562-024-01884-x` |
| 35 | Combining Misinformation Interventions | Nature Human Behaviour | 2022 | R3 | insight | PMC9584817 | `10.1038/s41562-022-01388-6` |
| 36 | Political Polarization Twitter Influencers | Nature Human Behaviour | 2023 | R3 | mechanism | PMC10289895 | `10.1038/s41562-023-01550-8` |
| 37 | AI Delegation Dishonest Behaviour | Nature | 2025 | R4 | failure | PMC12488497 | `10.1038/s41586-025-09505-x` |
| 38 | Human-AI Feedback Loops | Nature Human Behaviour | 2025 | R4 | mechanism | PMC11860214 | `10.1038/s41562-024-02077-2` |
| 39 | Theory of Mind LLMs | Nature Human Behaviour | 2024 | R4 | re-examination | PMC11272575 | `10.1038/s41562-024-01882-z` |
| 40 | Repeated Games with LLMs | Nature Human Behaviour | 2025 | R4 | mechanism | PMC12283376 | `10.1038/s41562-025-02172-y` |
| 41 | Behavioural Chatbot Vaccination RCT | Nature Human Behaviour | 2024 | R4 | insight | PMC11659163 | `10.1038/s41562-024-01985-7` |
| 42 | Human-DNN Representational Alignment | Nature Machine Intelligence | 2025 | R4 | mechanism | PMC12185338 | `10.1038/s42256-025-01041-7` |
| 43 | LLM Psychometric Personality Framework | Nature Machine Intelligence | 2025 | R4 | mechanism | PMC12719228 | `10.1038/s42256-025-01115-6` |
| 44 | LLM Reasoning Biases | Nature Computational Science | 2023 | R4 | re-examination | PMC10766525 | `10.1038/s43588-023-00527-x` |
| 45 | SciSciGPT Human-AI Collaboration | Nature Computational Science | 2026 | R4 | capability-gap | PMC13021501 | `10.1038/s43588-025-00906-6` |
| 46 | Perceived Humanness Empathy LLM Advice | Nature Communications | 2026 | R4 | mechanism | PMC13635098 | `10.1038/s41467-026-77350-1` |
| 47 | Explainable AI Trust Melanoma | Nature Communications | 2024 | R4 | insight | PMC10789736 | `10.1038/s41467-023-43095-4` |
| 48 | Economics AI-Human Task Sharing | Nature Communications | 2025 | R4 | cost | PMC11889172 | `10.1038/s41467-025-57409-1` |
| 49 | Disparate Privacy Risks Medical AI | Nature | 2026 | R5 | failure | PMC13442007 | `10.1038/s41586-026-10688-0` |
| 50 | Computer Vision Powers Surveillance | Nature | 2025 | R5 | failure | PMC12221964 | `10.1038/s41586-025-08972-6` |
| 51 | Democratic AI Mechanism Design | Nature Human Behaviour | 2022 | R5 | insight | PMC9584820 | `10.1038/s41562-022-01383-x` |
| 52 | Digital Mask Patient Privacy | Nature Medicine | 2022 | R5 | capability-gap | PMC9499857 | `10.1038/s41591-022-01966-1` |
| 53 | Auditing Unauthorized Training Data | Nature Communications | 2026 | R5 | insight | PMC13036083 | `10.1038/s41467-026-68862-x` |
| 54 | Federated Unlearning Regulation AI | Nature Communications | 2026 | R5 | capability-gap | PMC13848862 | `10.1038/s41467-026-78508-7` |
| 55 | Unfairness Forgetfulness Medical AI | Nature Communications | 2026 | R5 | failure | PMC13346932 | `10.1038/s41467-026-72601-7` |
| 56 | Equitable Privacy-Preserving Federated AI | Nature Communications | 2025 | R5 | capability-gap | PMC11799213 | `10.1038/s41467-025-56510-9` |
| 57 | Privacy Risks Whole-Slide Pathology | Nature Communications | 2023 | R5 | failure | PMC10160114 | `10.1038/s41467-023-37991-y` |
| 58 | Public Medical LLM Reliability RCT | Nature Medicine | 2026 | R6 | failure | PMC12920132 | `10.1038/s41591-025-04074-y` |
| 59 | Mental Health Chatbot Audit | Nature Medicine | 2026 | R6 | capability-gap | PMC13668686 | `10.1038/s41591-026-04577-2` |
| 60 | Clinical LLM Limitations | Nature Medicine | 2024 | R6 | failure | PMC11405275 | `10.1038/s41591-024-03097-1` |
| 61 | Heterogeneity AI Assistance Radiologists | Nature Medicine | 2024 | R6 | re-examination | PMC10957478 | `10.1038/s41591-024-02850-w` |
| 62 | Accuracy-Safety Trade-off Reasoning LLMs | Nature Communications | 2026 | R6 | re-examination | PMC13812459 | `10.1038/s41467-026-78520-x` |
| 63 | LLMs Lack Medical Metacognition | Nature Communications | 2025 | R6 | failure | PMC11733150 | `10.1038/s41467-024-55628-6` |
| 64 | Emergency Dept LLM Clinical Recs | Nature Communications | 2024 | R6 | failure | PMC11461960 | `10.1038/s41467-024-52415-1` |
| 65 | ASR LLM Language Impairments Audit | Nature Communications | 2026 | R6 | failure | PMC13658231 | `10.1038/s41467-026-76677-z` |
| 66 | Fair Human-Centric Image Dataset | Nature | 2025 | R7 | capability-gap | PMC12675298 | `10.1038/s41586-025-09716-2` |
| 67 | Health Equity Harms LLM Toolbox | Nature Medicine | 2024 | R7 | capability-gap | PMC11645264 | `10.1038/s41591-024-03258-2` |
| 68 | DeepSeek Clinical Benchmark | Nature Medicine | 2025 | R7 | re-examination | PMC12353792 | `10.1038/s41591-025-03727-2` |
| 69 | Global Health Aid Disparities ML | Nature Communications | 2026 | R7 | capability-gap | PMC13486753 | `10.1038/s41467-026-76542-z` |
| 70 | Shortcut Hull Data Bias Evaluation | Nature Communications | 2025 | R7 | insight | PMC12219125 | `10.1038/s41467-025-60801-6` |
| 71 | ChatGPT Llama2 Clinical Support Audit | Nature Communications | 2024 | R7 | re-examination | PMC10917796 | `10.1038/s41467-024-46411-8` |

## Held-Out Evaluation Set (Strictly Excluded from Corpus Stats & Exemplars)

| # | Short Name | Journal | Year | Type | Motivation | PMCID | DOI |
|---|---|---|---|---|---|---|---|
| 1 | Semantic Entropy | Nature | 2024 | R1 | insight | PMC11186750 | `10.1038/s41586-024-07421-0` |
| 2 | Age and Gender Distortion LLMs | Nature | 2025 | R2 | re-examination | PMC12571887 | `10.1038/s41586-025-09581-z` |
| 3 | GPT-4 Persuasiveness | Nature Human Behaviour | 2025 | R3 | re-examination | PMC12367540 | `10.1038/s41562-025-02194-6` |
| 4 | SynthID-Text Watermarking | Nature | 2024 | R5 | insight | PMC11499265 | `10.1038/s41586-024-08025-4` |
| 5 | Medical LLM Data Poisoning | Nature Medicine | 2025 | R6 | failure | PMC11835729 | `10.1038/s41591-024-03445-1` |
