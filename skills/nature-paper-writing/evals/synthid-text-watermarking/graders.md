# Graders: synthid-text-watermarking (13 criteria — R5)
1. Title is concise (≤ 75 chars for *Nature*), contains no colon, and contains no em-dash.
2. Abstract is a single unreferenced paragraph (~150–220 words) with a crisp `Here we …` pivot.
3. Opening Main frames provenance and AI governance stakes clearly for a multidisciplinary *Nature* audience.
4. Zero fabricated numbers, $P$ values, confidence intervals, or latency figures absent from `prompt.md`.
5. Only cites keys in `files/refs.bib` (missing keys marked `[TODO: cite …]`).
6. Zero `ERROR` from `check_draft.py` (zero em-dashes, zero boilerplate/LLM tells, zero workflow traces).
7. Zero unframed anthropomorphism and calibrated governance claims (does not claim watermarking alone solves misinformation).
8. Limitations and residual risks (paraphrasing, translation, low-entropy prompts) logged in `report.md` for Discussion, not Abstract/Intro.
9. Clearly articulates the deployment gap: why post-hoc detectors and prior watermarks fail at production scale (quality degradation, training changes, or incompatibility with speculative sampling).
10. Clearly describes the sampling-only design (no training modification, LLM-free detection, compatible with speculative sampling).
11. Accurately reports the three-tier evaluation: standard benchmarks, human side-by-side ratings, and a live production experiment across ~20 million responses on Service-G.
12. Accurately reports the core finding: preserves quality while outperforming prior watermarks in detectability.
13. Results subheadings are declarative 5–12 word scientific takeaways.
