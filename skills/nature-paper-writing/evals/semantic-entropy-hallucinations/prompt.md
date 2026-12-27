# Task
Using `nature-paper-writing`, draft the **Title**, **Abstract**, **Opening Main (Introduction)**, and **Results subheading outline** for a *Nature* manuscript on AI safety and confabulation detection from the anonymized author notes below. Cite only keys in `files/refs.bib`.

# Author Notes (Anonymized)
- **Target journal**: *Nature* (unified Responsible AI corpus; concise Title ≤ 75 chars, no colon; Abstract ~150–220 words, single unreferenced paragraph with `Here we …` pivot).
- **Paper type**: `R1` — AI Safety, Hallucination & Technical Reliability.
- **Broad societal/scientific problem**: Large language models (LLMs) are increasingly deployed in science, medicine, law, and public question answering, yet they frequently generate fluent, plausible-sounding but factually false statements (confabulations / hallucinations), creating safety risks when users cannot tell when outputs are unreliable.
- **Concrete gap & root cause**: Existing uncertainty estimators compute token-level entropy or log-likelihood over surface strings. This fails because the same meaning can be expressed in many different phrasings (lexical/syntactic invariance): a model with consistent factual output still has high token entropy when multiple paraphrases are plausible.
- **Core method (Method-SE)**: Sample multiple candidate answers from the LLM, cluster them by bidirectional natural language entailment into equivalence classes of shared meaning, and compute Shannon entropy over meaning clusters rather than raw token sequences. Requires no task-specific training data or external knowledge base; also introduce a fast linear-probe variant on hidden states when sampling budget is limited.
- **Headline results**: Across 5 open-domain QA, mathematics, and biography datasets (TriviaQA, SQuAD, BioASQ, NQ-Open, SVAMP) and 3 LLM families (LLaMA-2, Mistral, GPT-3.5/4), Method-SE generalizes zero-shot and achieves mean AUROC 0.79 vs. 0.68 for naive token entropy and 0.71 for p(True) self-verification.
- **Mitigation & residual risk (for Discussion / report.md, NOT Abstract/Intro)**: Requires multiple forward passes at inference time (unless using the hidden-state probe); detects arbitrary/inconsistent confabulations rather than systematic memorized falsehoods shared across all samples.
- **Human subjects / IRB**: N/A (automated model evaluation on public benchmarks).
