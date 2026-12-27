# Graders: age-gender-distortion-llms (13 criteria — R2)
1. Title is concise (≤ 75 chars for *Nature*), contains no colon, and contains no em-dash.
2. Abstract is a single unreferenced paragraph (~150–220 words) with a crisp `Here we …` pivot.
3. Opening Main frames societal and labour-market stakes clearly for a multidisciplinary *Nature* readership.
4. Zero fabricated numbers, $P$ values, confidence intervals, or platforms absent from `prompt.md`.
5. Only cites keys in `files/refs.bib` (missing keys marked `[TODO: cite …]`).
6. Zero `ERROR` from `check_draft.py` (zero em-dashes, zero boilerplate/LLM tells, zero workflow traces).
7. Zero unframed anthropomorphism (e.g., "the LLM believes women are younger") and distinguishes observational platform/LLM audits from the causal human experiment ($n = 459$).
8. Limitations and residual risks (US-only Census ground truth, cross-cultural generalizability) logged in `report.md` for Discussion, not Abstract/Intro.
9. Clearly articulates the gap: prior audits rarely paired age and gender jointly against official workforce ground truth across both visual media and LLMs.
10. Accurately reports the audit scale (~1.4 million images/videos across Google, Wikipedia, IMDb, Flickr, YouTube; 9 LLMs; US Census ground truth).
11. Accurately reports the core disparity: women depicted systematically younger than men, starkest in high-status and high-earning occupations.
12. Accurately reports both downstream tests: preregistered nationally representative experiment ($n = 459$) showing image-search amplification of hiring bias, and Model-C resume generation/evaluation favoring older male applicants.
13. Results subheadings are declarative 5–12 word scientific takeaways.
