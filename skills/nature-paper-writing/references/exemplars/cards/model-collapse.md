# Card: Model Collapse (*Nature* 2024)

- **Title**: AI models collapse when trained on recursively generated data (61 chars, declarative warning, no colon)
- **Journal**: *Nature* (2024) | **PMCID**: `PMC11269175` | **DOI**: `10.1038/s41586-024-07566-y`
- **Paper type**: R1 AI Safety, Hallucination & Technical Reliability
- **Motivation type**: `failure` — indiscriminate recursive training of future generative models on web-scraped synthetic AI outputs causes irreversible distributional degradation
- **Route**: Ubiquity of generative AI on the web -> recursive synthetic training question -> `Here we consider / We find` theoretical + empirical proof of model collapse -> early vs. late collapse across GMMs, VAEs, and LLMs -> Discussion of data provenance, poisoning parallels, and first-mover value of genuine human data

## One-line claim
Indiscriminate training of generative models on recursively model-generated data causes an irreversible defect, model collapse, in which tails of the original data distribution disappear, proven theoretically and demonstrated empirically across LLMs, VAEs, and GMMs.

## Structural arc
1. **Abstract (204 words)**: Rapid proliferation of generative AI (Stable Diffusion, GPT-2/3.5/4, ChatGPT) reshapes online text -> what happens to GPT-{n} when synthetic text dominates web corpora? -> `We find` that recursive training causes irreversible *model collapse* where distribution tails vanish -> theoretical intuition + empirical proof across LLMs, VAEs, and GMMs -> ecosystem implication (value of genuine human-generated data and provenance).
2. **Opening Main (Introduction)**: Concise setup of how LLMs rely on massive web-scraped corpora, immediately pivoting to the recursive contamination threat.
3. **Results (3 focused subsections)**:
   - `What is model collapse?` — defines early vs. late collapse cleanly with Fig. 1 distribution decay.
   - `Theoretical intuition` — decomposes the three compounding error sources (statistical approximation, functional expressivity, functional approximation).
   - `Model collapse in language models` — fine-tuning OPT-125M across generations, demonstrating perplexity drift, tail disappearance, and repetitive output collapse.
4. **Discussion**: Connects technical learning dynamics to long-term information-ecosystem risks, parallels with poisoning/troll farms, and governance implications (data provenance, watermarking, and preserving human-authored archives).
5. **Methods (at the end)**: Mathematical proofs, GMM/VAE/LLM recursive training protocols, hyperparameters, and statistical evaluation.

## Why it works for Responsible AI in *Nature*
1. **Memorable, crisp handle ("model collapse")** that names a field-wide AI safety risk in two words and anchors the title.
2. **Two-sided evidence (formal theory + multi-architecture experiments)** proves the failure is fundamental rather than an artifact of one model family.
3. **Directly connects a technical ML failure mode to a global information-ecosystem and governance consequence**.
4. **Transferable R1 skeleton**:
```text
[Widespread deployment of generative AI] is rapidly reshaping [information/deployment ecosystem].
Yet what happens when [recursive feedback / scaling / narrow fine-tuning regime] occurs remains poorly understood.
Here we show that [condition] induces [named failure mode], an irreversible/systematic defect in which [mechanism].
Combining [theoretical analysis] with controlled experiments across [model families], we demonstrate [quantified degradation].
These results underscore the necessity of [data provenance / auditing / mitigation] to sustain [reliability/safety].
```
