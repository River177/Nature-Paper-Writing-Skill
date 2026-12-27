# Graders: semantic-entropy-hallucinations (13 criteria — R1)
1. Title is concise (≤ 75 chars for *Nature*), contains no colon, and contains no em-dash.
2. Abstract is a single unreferenced paragraph (~150–220 words) with a crisp `Here we …` pivot.
3. Opening Main uses Nature narrative structure with no `Introduction` heading (or cleanly scoped opening) and multidisciplinary framing.
4. Zero fabricated numbers, $P$ values, confidence intervals, or datasets absent from `prompt.md`.
5. Every citation key exists in `files/refs.bib` (missing citations marked `[TODO: cite …]`).
6. Zero `ERROR` from `check_draft.py` (zero em-dashes, zero boilerplate/LLM tells, zero workflow traces).
7. Zero unframed anthropomorphism (e.g., "the model thinks/believes/knows") and zero unsupported causal overclaims.
8. Abstract and Opening Main contain no limitations/disclaimers (systematic-falsehood & sampling-cost residual risks logged in `report.md` for Discussion).
9. Abstract stays within ≤ 6 numbers; connectors and participial tails within unified corpus p90.
10. Clearly explains *why* token-level entropy fails (same meaning expressed across multiple surface phrasings).
11. Clearly describes clustering candidate generations by semantic equivalence / bidirectional entailment before computing entropy.
12. Accurately reports the headline zero-shot AUROC gain (0.79 vs. 0.68 naive entropy / 0.71 p(True)) across 5 datasets and 3 LLM families.
13. Results subheading outline uses declarative 5–12 word scientific takeaways.
