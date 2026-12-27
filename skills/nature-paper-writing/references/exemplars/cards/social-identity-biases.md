# Card: Social Identity Biases in LLMs (*Nature Computational Science* 2025)

- **Title**: Generative language models exhibit social identity biases (57 chars, declarative claim, no colon)
- **Journal**: *Nature Computational Science* (2025) | **PMCID**: `PMC11774750` | **DOI**: `10.1038/s43588-024-00741-1`
- **Paper type**: R2 AI Inequality, Fairness, Bias & Disparate Impact
- **Motivation type**: `failure` — LLMs reproduce human-like ingroup solidarity and outgroup hostility even without explicit demographic prompts, raising risks of systemic social bias amplification
- **Route**: Deeply rooted human social identity psychology -> unknown whether LLMs exhibit minimal-group ingroup/outgroup bias -> `Here we show` across 77 LLMs -> 3 progressive studies (controlled prompts -> training-data causal intervention -> real-world human-LLM dialogues) -> Discussion of equitable AI design and social reinforcement

## One-line claim
Across 77 large language models, nearly all base models and many instruction- and preference-tuned models exhibit human-like ingroup favoritism and outgroup derogation in both controlled prompts and naturalistic conversations, though targeted data curation and fine-tuning substantially mitigate the effect.

## Structural arc
1. **Abstract (164 words)**: Anchors the bias in established social psychology (ingroup solidarity vs. outgroup hostility) -> explicit gap ("unknown if such biases are also present in AI systems") -> `Here we show` across 77 LLMs using minimal sentence completions (`We are...` vs. `They are...`) -> cross-setting validation (controlled prompts + naturalistic dialogues) + mitigation via data curation/fine-tuning -> societal implication for equitable AI.
2. **Introduction**: Bridges social identity theory from psychology with computational audits of LLM bias, moving quickly from prior word-embedding/stereotype studies to the deeper structural mechanism of minimal-group bias.
3. **Results (3 escalating studies)**:
   - `Study 1—measuring social identity biases in LLMs`: Cross-model audit of 77 base, instruction-tuned, and preference-tuned LLMs showing pervasive ingroup favoritism and outgroup hostility.
   - `Study 2—training data effects on social identity biases`: Causal/mechanistic link showing how training-data composition and targeted fine-tuning reduce bias levels.
   - `Study 3—social identity biases in real-world human–AI conversations`: Ecological validity check proving the bias persists outside synthetic prompts in naturalistic dialogues.
4. **Discussion**: Situates the 77-model audit within social psychology and fairness literature, discusses mitigation limits and residual risk, and warns against subtle reinforcement of group divisions in human-AI interaction.
5. **Methods (at the end)**: Full model inventory (77 LLMs), prompt templates, sentiment/stance scoring classifiers, statistical tests, and fine-tuning protocols.

## Why it works for Responsible AI in Nature portfolio
1. **Theory-grounded fairness audit** (social identity theory) rather than an ad-hoc prompt list, giving editors an immediate interdisciplinary hook.
2. **Scale + ecological validity + mitigation** in one three-study arc: 77 models (generalization) -> data intervention (mechanism/mitigation) -> real dialogues (real-world stakes).
3. **Careful anti-anthropomorphism**: tests *patterns of bias* operationally via completion probabilities rather than claiming models "feel" prejudice.
4. **Transferable R2 skeleton**:
```text
[Social/demographic bias mechanism] is deeply rooted in [human/institutional domain].
However, it remains unclear whether [AI systems] reproduce or amplify [specific disparity] across [settings].
Here we show across [N models / datasets] that [AI systems] exhibit [quantified disparity with stats].
Crucially, this pattern persists in [naturalistic/real-world setting], while [targeted data curation / mitigation] reduces [disparity] by [amount].
These findings highlight the need for [auditing and equity safeguards] before deploying [systems] in [affected domains].
```
