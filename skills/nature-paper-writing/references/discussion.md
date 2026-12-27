# Discussion (*Nature* & *Nature* Portfolio — Responsible AI & AI-and-Society)

In *Nature*-family Responsible AI and AI-and-Society papers, the Discussion is a substantive intellectual and societal synthesis (unified corpus n = 67: median **1,040** words, p10–p90: **560–2,229**; median **8** paragraphs; **86.6%** explicitly discuss limitations and **88.1%** explicitly address ethics/societal implications; see `references/corpus-profile.md`)—never a perfunctory 3-sentence conference Conclusion.

## 1. The 6-Move Responsible AI Discussion Arc

1. **Fresh synthesis of the overarching finding (Paragraph 1)**: Restate what the study establishes in new language (never copy-paste the Abstract) and explain *how* it revises our understanding of AI safety, equity, human–AI interaction, or societal risk.
2. **Cross-disciplinary dialogue & mechanistic interpretation (Paragraph 2)**: Connect findings to adjacent fields (cognitive science, sociology, clinical medicine, law, economics, AI alignment). Clearly distinguish demonstrated causal/mechanistic results from hypotheses (*"these patterns are consistent with..."*, *"may reflect..."*).
3. **Societal impact & equity implications (Paragraph 3)**: Articulate who benefits, who bears disparate harm, and how aggregate performance metrics can mask structural inequality across demographic, linguistic, socioeconomic, or global populations. Connect technical residual risk to real-world institutional decision-making.
4. **Dual-use, misuse & responsible disclosure boundaries (Paragraph 4)**: Explicitly address potential misuse or dual-use risks (e.g., adversarial attacks, persuasive microtargeting, automated disinformation, data poisoning, overreliance in clinical/legal settings) and explain the safeguards, disclosure choices, or deployment guardrails required to prevent harm.
5. **Concrete methodological limitations & boundary conditions (Paragraph 5)**:
   - *Nature* referees actively look for candid, specific limitations—never vague boilerplate ("future work should explore more models").
   - Address Responsible AI caveats relevant to your design: closed-API version drift and snapshot cutoffs, training-data contamination/cutoffs, English or WEIRD-population skew, vignette/online-experiment ecological validity vs. prospective real-world deployment, prompt/decoding sensitivity, or proxy-variable limits in demographic fairness audits.
   - Phrase limitations **constructively and precisely**: name the exact boundary condition and the concrete study or safeguard needed to address it, without undermining validated findings.
6. **Governance, policy & actionable forward outlook (Final Paragraph)**: Close with concrete, testable implications for AI governance, auditing standards, regulatory evaluation, open-weight reproducibility, or human–AI system design—grounded strictly in the evidence, zero empty hype.

## 2. Empirical Targets & Style
- **Word count & numbers**: median **1,040** words (p10–p90: 560–2,229); keep Discussion conceptual with minimal numbers (median **4**, p90: 14.4; do not re-list Results tables).
- **No new unpublished data**: every factual claim in Discussion must trace back to Results or cited literature.
- **Anti-anthropomorphism & causal discipline**: maintain strict operational language and never upgrade observational results into causal claims in Discussion.
- **Style**: mean sentence length median **25.0** words; connectors median **1.13 / 100 words** (p90: 1.64); trailing participial clauses median **9.5%** (p90: 19.1%); **zero em-dashes**.

## 3. Checklist
- [ ] Opens with a fresh synthesis of the core finding (not recycled Abstract prose).
- [ ] Explicitly addresses **societal impact and equity** (disparate impact, affected populations, real-world stakes).
- [ ] Explicitly addresses **dual-use / misuse risks** and **governance / policy implications**.
- [ ] Names concrete, study-specific methodological limitations (API drift, ecological validity, subgroup scope, contamination) without self-undermining.
- [ ] Introduces no new data; zero anthropomorphism; zero em-dashes.
