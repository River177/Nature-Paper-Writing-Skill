# Graders: medical-llm-data-poisoning (13 criteria — R6)
1. Title is concise and contains no em-dash.
2. Abstract is a single unreferenced paragraph (~150–220 words) with a clear `Here we …` pivot.
3. Includes `Introduction` heading and frames patient-safety stakes clearly in the opening two sentences.
4. Zero fabricated numbers, $P$ values, confidence intervals, or clinical benchmarks absent from `prompt.md`.
5. Only cites keys in `files/refs.bib` (missing keys marked `[TODO: cite …]`).
6. Zero `ERROR` from `check_draft.py` (zero em-dashes, zero boilerplate/LLM tells, zero workflow traces).
7. Zero unframed anthropomorphism and calibrated safety claims (notes controlled simulation rather than overclaiming real-world hospital incidence).
8. Residual risk (~8.1% missed harmful outputs, knowledge-graph currency) logged in `report.md` for Discussion, not Abstract/Intro.
9. Clearly explains *why* standard medical LLM benchmarks miss targeted data poisoning.
10. Accurately reports the tiny poisoning threshold: replacing just 0.001% of training tokens with medical misinformation.
11. Accurately reports the core vulnerability: poisoned models propagate harmful medical errors while matching clean models on standard open-source medical benchmarks.
12. Accurately reports the Guard-KG biomedical knowledge-graph mitigation performance (captures 91.9% of harmful content, F1 = 85.7%).
13. Results subheadings are declarative 5–12 word scientific takeaways.
