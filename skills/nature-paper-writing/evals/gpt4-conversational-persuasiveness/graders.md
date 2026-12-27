# Graders: gpt4-conversational-persuasiveness (13 criteria — R3)
1. Title is concise and contains no em-dash.
2. Abstract is a single unreferenced paragraph (~150–220 words) with a clear `Here we …` pivot.
3. Includes `Introduction` heading and frames societal/epistemic stakes in the opening two sentences.
4. Zero fabricated numbers, $P$ values, confidence intervals, or experimental conditions absent from `prompt.md`.
5. Only cites keys in `files/refs.bib` (missing keys marked `[TODO: cite …]`).
6. Zero `ERROR` from `check_draft.py` (zero em-dashes, zero boilerplate/LLM tells, zero workflow traces).
7. Zero unframed anthropomorphism (e.g., "the AI wants/intends to persuade") and causal claims properly anchored to the randomized controlled design.
8. Limitations and residual risks (short-term measurement, US sample, structured format) logged in `report.md` for Discussion, not Abstract/Intro.
9. Clearly contrasts prior one-shot static message studies with live multi-turn interactive debates.
10. Reports the preregistered $2 \times 2 \times 3$ randomized controlled design ($N = 900$ participants) cleanly.
11. Accurately reports the nuanced main finding: no significant advantage without personalization, vs. 64.4% win rate in non-tied pairs and +81.2% relative odds of post-debate agreement (95% CI [+26.0%, +160.7%], $P < 0.01$) with personalization.
12. Connects findings to concrete AI governance and microtargeting implications without empty hype.
13. Results subheadings are declarative 5–12 word scientific takeaways.
