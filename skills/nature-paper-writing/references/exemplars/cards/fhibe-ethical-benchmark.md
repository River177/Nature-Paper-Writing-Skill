# Card: Fair Human-Centric Image Benchmark (FHIBE) (*Nature* 2025)

- **Title**: Fair human-centric image dataset for ethical AI benchmarking (60 chars, crisp resource title, no colon)
- **Journal**: *Nature* (2025) | **PMCID**: `PMC12675298` | **DOI**: `10.1038/s41586-025-09716-2`
- **Paper type**: R7 Responsible AI Benchmarks, Audits & Open Societal Resources
- **Motivation type**: `capability-gap` — existing computer vision datasets lack informed consent, global demographic diversity, and granular annotations, blocking ethical and intersectional bias auditing
- **Route**: Centrality of computer vision + ethical/consent failures of scraped datasets -> gap in consensually collected, diverse fairness benchmarks -> `In response, we introduce` FHIBE (consent, privacy, compensation, safety, diversity) -> granular annotations across narrow + foundation models -> Discussion of responsible data governance as a new field standard

## One-line claim
FHIBE is a publicly available, consensually collected, globally diverse human-centric image benchmark with rich self-reported demographic, environmental, and pixel-level annotations that enables granular bias diagnosis across both narrow computer vision models and multimodal foundation models.

## Structural arc
1. **Abstract (225 words)**: Establishes the ubiquity of computer vision and the twin failures of web-scraped datasets (demographic bias + lack of consent) -> pinpoints the field-wide missing resource -> introduces **FHIBE** built around six explicit ethical pillars (consent, privacy, compensation, safety, diversity, utility) -> spans multiple tasks (pose estimation, segmentation, face detection/verification, VQA) with granular annotations -> positions FHIBE as both an auditing tool and a governance road map for responsible data curation.
2. **Introduction**: Contrasts ImageNet-era scraped datasets with modern legal, ethical, and scientific requirements for trustworthy AI evaluation, motivating why *how* a benchmark is curated is itself a scientific contribution.
3. **Results (4 clean subsections, 5 main figures + 8 Extended Data figures + 4 tables)**:
   - `FHIBE` — dataset composition, global geographic coverage, self-reported attributes, and task coverage.
   - `Ethical considerations to FHIBE design` — operationalizes informed consent, fair participant compensation, privacy protection, and ongoing data-subject rights (including revocation).
   - `Bias discovery in narrow models` — demonstrates concrete demographic and intersectional disparities uncovered in specialized CV models.
   - `Bias discovery in foundation models` — extends the audit to modern multimodal/foundation models, proving the resource's diagnostic power at the frontier.
4. **Discussion**: Frames FHIBE as an inflection point for ethical data stewardship, explicitly discusses residual limitations (cost, geographic/attribute coverage gaps, evaluation-only scope to prevent training misuse), and sets a replicable template for future Responsible AI resources.
5. **Methods (at the end)**: Global participant recruitment and compensation protocols, IRB/legal compliance, annotation taxonomy and inter-annotator agreement, model evaluation setups, and statistical disparity metrics.

## Why it works for Responsible AI in *Nature*
1. **Proves utility, not just curation**: a *Nature* resource paper cannot stop at "we collected a dataset" — FHIBE devotes half of Results to *discovering concrete biases* in both narrow and frontier foundation models.
2. **Operationalizes ethics as verifiable engineering**: consent, compensation, privacy, and revocation are documented with the same rigor as model accuracy.
3. **Heavy Extended Data & Table transparency** (5 main figs, 8 Extended Data figs, 4 tables) gives reviewers complete auditability without bloating Main Text.
4. **Transferable R7 skeleton**:
```text
[AI domain] relies heavily on [existing datasets/benchmarks] that suffer from [lack of consent / demographic skew / contamination / narrow metrics].
Although awareness of [bias/safety risks] is widespread, the field lacks [consensually curated / globally representative / contamination-resistant] evaluation resources.
Here we introduce [Resource Name], an open [benchmark/audit toolbox] built with [ethical governance & granular annotations] spanning [tasks/populations].
Applying [Resource Name] to [narrow and frontier foundation models] uncovers [concrete, quantified subgroup/safety disparities].
Together, [Resource Name] establishes a practical standard for [responsible AI auditing and data stewardship].
```
