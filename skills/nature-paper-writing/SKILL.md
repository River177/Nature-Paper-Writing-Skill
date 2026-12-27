---
name: nature-paper-writing
description: Draft or rewrite the Title, Abstract, Main (Introduction, Results, Discussion), Methods, Data/Code/Ethics Declarations, Figures (Main + Extended Data), and Cover Letter of a Responsible AI or AI-and-Society research paper (AI safety, AI inequality/fairness/bias, persuasion/misinformation, human-AI interaction, governance/privacy/alignment, high-stakes audits, benchmarks) in the style of Nature and Nature portfolio journals (Nature, Nature Machine Intelligence, Nature Human Behaviour, Nature Medicine, Nature Communications, Nature Computational Science), grounded in an Open Access Nature-family Responsible AI corpus. Use when the user either (A) fills in the intake form (assets/intake_form.html JSON, naturepaper-intake/v2) or describes their Responsible AI research problem, audit/experiment, and findings, or (B) pastes an existing abstract/manuscript draft to elevate it to Nature-family editorial standards. Can write directly into the Springer Nature LaTeX template (template/SpringerNature/). Not for peer-review writing, rebuttals, or pure copyediting.
---

# Nature-Paper Writing (v2.0): Responsible AI & AI-and-Society for *Nature* & *Nature* Portfolio

Turn a Responsible AI or AI-and-Society research project (or an existing draft) into a manuscript—and desk-review Cover Letter—that reads like a recent *Nature* or *Nature* portfolio (*Nature Machine Intelligence*, *Nature Human Behaviour*, *Nature Medicine*, *Nature Communications*, *Nature Computational Science*) article.

This skill is grounded in a unified corpus analysis of **71 Open Access *Nature* and *Nature* portfolio Responsible AI & AI-and-Society** research articles (2022–2026; **76 papers curated in total**, with **5 held-out papers** reserved strictly for `evals/`, see `references/corpus-profile.md` and `PAPER_LIST.md`). *Nature*-family Responsible AI papers persuade multidisciplinary editors and referees through:

1. **Broad scientific or societal significance first** — open with why the AI risk, disparity, epistemic shift, or human–AI dynamic matters beyond an ML leaderboard, credit specific prior work, then isolate the concrete failure mode, disparity, or unresolved causal question.
2. **A crisp `Here we …` pivot** — state directly what the study audits, discovers, tests, or mitigates across model families, subgroups, or human baselines.
3. **Results-first storytelling with the 5-stage Responsible AI playbook** — **Results always precede Methods**; every Results subsection heading states a declarative scientific finding, moving from primary phenomenon/disparity → cross-model & cross-group generalization → human/real-world baseline → causal/counterfactual & contamination controls → mitigation & residual risk.
4. **Calibrated, non-anthropomorphic scientific authority** — match claims strictly to study design (causal vs. correlational), avoid attributing human mental states to AI systems, pair every statistical claim with $n$, 95% CI, exact tests, and $P$ values, and address societal impact, equity, dual-use, and governance candidly in the **Discussion**.
5. **Plain, multidisciplinary prose & zero fabrication** — unpack AI/safety jargon at first use; avoid trailing `, making …` participial clauses; **no em-dashes** (author preference); zero fabricated numbers, citations, IRB IDs, or results.

Scope: Title, Abstract (Summary), Main text (Introduction, Results, Discussion), Methods (at the end, self-contained), Data/Code/Ethics Declarations, Figures (Main Figures 1–6 + Extended Data Figures 1–10), Cover Letter, and Nature Reporting Checklist audit for all seven Responsible AI paper types (**R1–R7**, `references/routing.md`) under a unified *Nature*-family standard (with per-journal editorial nuances for *Nature*, *NMI*, *Nat. Hum. Behav.*, *Nat. Med.*, *Nat. Commun.*, and *Nat. Comput. Sci.*).

## Workflow

Do not write manuscript prose before Step 4.

### Step 0 — Intake (two input modes)
**Mode A: intake form.** If the user provides an intake JSON (exported from `assets/intake_form.html`, schema `naturepaper-intake/v2`), run `python3 scripts/intake_to_brief.py <file.json> --out brief.md --bib refs.bib` (paths relative to this skill folder) and work from `brief.md`; exit code 2 means a required field is missing. If the user describes the work in free text, load `references/intake-form.md` and map the description onto it. When a user has no material ready, point them to `assets/intake_form.html` (an offline Chinese form that exports JSON).

**Mode B: existing abstract or draft in.** If the user pastes an existing abstract (or abstract + introduction/results), do not rewrite it blindly. First reverse-engineer it into the intake fields of `references/intake-form.md` (target journal if any, R1–R7 paper type, societal/scientific stakes, concrete gap/disparity, study/audit design, affected groups, key statistical results, mitigation/residual risk, broader significance) and show the user a compact table: field, what the draft says, status (`present` / `vague` / `missing`). Facts, numbers, statistical tests, and terminology in the draft are the user's and are kept verbatim; never invent a result, $P$ value, confidence interval, baseline, IRB ID, or citation. Continue with Steps 1–8 and include a **change table** in `report.md` (original sentence → revised sentence → reason citing the Nature-family pattern).

In both modes:
- Note the **target *Nature* journal** (optional; unified *Nature*-family standard applies across all journals, with journal-specific editorial nuances from `references/routing.md`).
- If a **required** field is missing (core claim, broad societal/scientific stakes, concrete gap/failure/disparity & cause, study/audit/method design, headline quantitative/statistical results), ask once in a compact list **before drafting**. In the same message, ask for high-impact Responsible AI fields that are empty (affected demographic/societal groups, closed-API snapshot dates + open-weight replication, human/real-world baseline, IRB/preregistration, mitigation & residual risk, "Why *Nature* and not NeurIPS/ICLR/FAccT?" pitch, data/code availability). If the user cannot answer now, continue with `[TODO: …]` placeholders. Ask in plain text; do not depend on any agent-specific question tool.
- Never invent numbers, $P$ values, confidence intervals, sample sizes, model versions, IRB IDs, baselines, datasets, or citations.

### Step 1 — Scientific claim, tension, scope, "Why Nature?", headline numbers
Write these for yourself (they go into `report.md`, not the paper):
- **Core scientific/societal claim**: `Here we show that [AI phenomenon/disparity/audit/mitigation] [reveals/establishes what] [across which models/groups/settings], because [key mechanism/control].`
- **Target journal (optional)** & **Paper type**: `R1`–`R7` (`references/routing.md`).
- **Motivation / tension type**: `failure` / `disparity` / `mechanism` / `re-examination` / `mitigation` / `audit-gap` / `governance`.
- **"Why *Nature* (not NeurIPS/ICLR/FAccT)?" pitch**: 1–2 sentences on why this finding matters to broader science, health, cognition, equity, or governance.
- **Closest prior work**: 1–3 prior studies and one checkable difference (open-weight replication, causal counterfactual, blinded experts, subgroup disaggregation, ecological validity).
- **Headline evidence & residual risk**: 1–3 key results with exact metrics, human/real-world baselines, statistical support, and mitigation/residual-risk scope (or `[TODO: stats]`).

### Step 2 — Route
Load `references/routing.md`. Choose the Responsible AI paper type (**R1–R7**) and motivation type, note any per-journal editorial nuances, and record the Abstract arc, Introduction plan, 5-stage Results subheading plan, Discussion arc, Figure 1 type, and matched exemplar card.

### Step 3 — Claim calibration, evidence map & reporting pre-check
Load `references/claim-calibration.md` and `references/reporting-checklist.md`.
- Build the **claim-evidence calibration table**: pair every claim with its study design (RCT, counterfactual, observational audit, proof), quantitative/statistical evidence, **strongest supported wording** (strictly distinguishing causal vs. correlational and avoiding anthropomorphism), and residual-risk caveat.
- Flag any missing Nature Responsible AI reporting items (open-weight replication, API snapshot dates, contamination check, subgroup $n$, IRB/preregistration, multiple-testing correction, Source Data, dual-use disclosure) as `[TODO: …]` for `report.md`.

### Step 4 — Skeleton & claim index
Load `references/abstract.md` and `references/introduction.md` (plus `references/results.md`, `references/discussion.md`, `references/methods.md`, and `references/cover-letter.md` for requested sections).
- Draft a one-line-per-paragraph skeleton and a list of **declarative Results subheadings** (5–12 word scientific takeaways following the 5-stage Responsible AI Results playbook).
- Build a **claim index**: assign every claim (gap, design, each finding, mitigation, residual risk, each limitation) to its single home section/paragraph so nothing is repeated across Introduction, Results, and Discussion.
- Check unified *Nature*-family budgets and rhetorical timing in `references/corpus-profile.md`: Title median **81** chars (p10–p90: 57–110; ≤ 75 chars, no colon for *Nature* main), Abstract median **176** words (p10–p90: 146–216; 1 paragraph, ~7 sentences), Introduction median **791** words (p10–p90: 507–1,355; Gap first appears around 0.13 of Intro), Results median **3,169** words (p10–p90: 1,942–5,348), Discussion median **1,040** words (p10–p90: 560–2,229), Methods median **2,652.5** words (p10–p90: 1,066–5,067) at the end.

### Step 5 — Draft Abstract & Introduction with exemplars
For each paragraph, inspect 2–3 real *Nature*-family Responsible AI exemplars with the same function and paper type:
`python3 scripts/find_exemplars.py --para <function> --type <R*>`
For sentence moves: `python3 scripts/find_exemplars.py <move>` or `--phrases <function>` (filter optionally by `--journal`).
For full-paper arcs: read the route's card in `references/exemplars/cards/`.
Learn their information order and register; **never copy a sentence or any run of ≥ 6 consecutive words** (also paraphrase cited paper titles rather than reproducing ≥ 6 consecutive words verbatim, which can trigger 6-gram overlap against corpus papers). Follow the sentence-by-sentence *Nature* Summary blueprint in `references/abstract.md` and write in the authors' voice ("we", "our"); never refer to the user's input as "supplied", "provided", or "reported".

### Step 5b — Results, Discussion, Methods & Cover Letter (when requested)
1. **Results** (`references/results.md`): Write Results *before* Methods using the 5-stage Responsible AI playbook (primary phenomenon/disparity → cross-model & cross-group generalization → human/real-world baseline → causal/counterfactual & contamination controls → mitigation & residual risk). Open each subsection with a **declarative scientific heading** and claim-first paragraphs citing `Fig. 1a` and `Extended Data Fig. 1`, with exact effect sizes, $n$, 95% CIs, exact tests, and $P$ values (or `\TODO{}` where missing).
2. **Discussion** (`references/discussion.md`): Open with a fresh synthesis (never copy-paste the Abstract), connect across disciplines, then explicitly cover **societal impact & equity**, **dual-use & misuse boundaries**, **concrete methodological limitations** (API drift, ecological validity, contamination, subgroup scope), and **governance/policy implications**.
3. **Methods** (`references/methods.md`): Placed **after Discussion**. Self-contained, past tense: model checkpoints & closed-API snapshot dates, open-weight replication, subgroup operational definitions, contamination/leakage checks, human-subject IRB/consent/debriefing/blinding/preregistration (when applicable), statistical analysis (units of analysis, exact tests, CIs, multiple-testing corrections, seeds), followed by **Data availability**, **Code availability**, and **Ethics declarations**.
4. **Cover Letter** (`references/cover-letter.md`, whenever preparing a submission package or when asked): Draft a one-page (350–450 word) 4-paragraph *Nature* Cover Letter answering "Why *Nature* / *Nature* portfolio and not NeurIPS/ICLR/FAccT?" and pass the anti-desk-reject checklist.

### Step 5c — Figure plan, Main Figures, and Extended Data (whenever Results/Methods are written, or when asked)
Load `references/figures.md`.
1. Build the **figure plan** from the evidence map: split cleanly into **Main Figures (typically 4–6)** and **Extended Data Figures (up to 10)**, assigning one core claim per figure and listing panels (`a`, `b`, `c`, `d`), material needed, status (`draw now` vs `placeholder`), and the bold takeaway caption opener.
2. **Draw now** only schematics whose study design/mechanism the user stated, using `assets/figures/figures_preamble.tex` (Nature 89 mm / 183 mm widths, colorblind-safe non-stereotypical palette, lowercase bold panel labels `a`, `b`, `c`). **Leave as framed placeholders** all data plots, subgroup bars, forest plots, and qualitative examples until the user supplies data, putting the full plan inside `\FigPlan{…}` in the caption.
3. Plots with user-supplied data use `assets/figures/nature.mplstyle` and `assets/figures/plot_style.py` (5–7 pt sans-serif, vector PDF, error bars/CIs, $n$, exact tests, and Source Data statement in caption).

### Step 6 — Output
- **LaTeX template given** (or requested): copy `template/SpringerNature/` into a working folder (e.g., `paper/`) and follow `references/latex-output.md`. Put the Cover Letter in a separate `cover_letter.md` (or `cover_letter.tex`).
- **No template**: write clean Markdown (`# Title`, `## Abstract`, `## Main` / `## Introduction`, `## Results`, `## Discussion`, `## Methods`, `## Data availability`, `## Code availability`, `## Ethics declarations`, plus `cover_letter.md` if requested).
- Keep the manuscript free of move labels, workflow comments, or bracketed notes other than `[TODO: …]` / `\TODO{…}`.

### Step 7 — Check
1. Run `python3 scripts/check_draft.py <files>` (defaults to unified `--tier all`) on individual sections, and for LaTeX projects run whole-manuscript validation with `python3 scripts/check_draft.py --manuscript paper/main.tex` (which recursively expands `\input`/`\include` and checks Nature section order [Methods after Results], cross-section Abstract-to-Results number consistency, mandatory Data/Code availability declarations, `Statistical analysis` subsection, Ethics/IRB notes, and `.bib` citation integrity). Fix every `ERROR` (em-dashes, boilerplate/AI tells, 6-gram exemplar overlap—including verbatim cited titles, Methods-before-Results, missing Data/Code availability, undefined citations). Review every `WARN` (out-of-range length/connectors/participials, non-declarative Results subheadings, unsupported `significantly`, anthropomorphism, causal overclaims, Abstract citations, missing Abstract numbers in Results) and either revise or justify it in `report.md` (for example, in R3/R4/R6 RCT abstracts, a full `95% CI [a, b], P < c` block adds 4 numeric tokens and is a justifiable `number count` WARN). Run `python3 scripts/style_metrics.py <files>` to inspect all metrics and corpus percentiles.
2. If the manuscript has figures, run `python3 scripts/check_figures.py paper/main.tex` to verify labels, cross-references, panel lettering, statistical caption markers, vector plots, and remaining placeholders.
3. Run the **Nature Responsible AI & Society Reporting Checklist** (`references/reporting-checklist.md`) and **Anti-Desk-Reject Checklist** (`references/cover-letter.md`):
   - Broad societal/scientific significance is clear to a non-CS *Nature* editor in sentences 1–2.
   - Results precede Methods, follow the 5-stage Responsible AI playbook, and use declarative subheadings.
   - Zero anthropomorphism, zero causal overclaims, zero unsupported `significantly`, zero em-dashes.
   - Discussion explicitly addresses societal impact, equity, dual-use, concrete limitations, and governance.
   - Zero fabricated numbers, $P$ values, sample sizes, API dates, IRB IDs, baselines, or citations; every citation key exists in `refs.bib`.
   - Zero 6-gram overlap with the exemplar bank (`check_draft.py`).

### Step 8 — Deliver
1. The manuscript files (Springer Nature LaTeX project or Markdown), plus `cover_letter.md` (when requested).
2. `report.md` for the authors: target journal (if specified), R1–R7 route, "Why *Nature*?" pitch, claim-evidence calibration table, `check_draft` & `style_metrics` summary, **Nature Responsible AI Reporting Checklist audit** (with `[TODO]` items for missing API dates, open-weight checks, subgroup $n$, IRB/preregistration, stats, citations, Source Data), **Anti-Desk-Reject audit**, **Discussion & Dual-Use/Equity checklist**, and (when figures are planned) the **Main + Extended Data figure plan** and `check_figures` summary.

## Hard rules
- **Never fabricate** numbers, $P$ values, confidence intervals, sample sizes, model versions, API snapshot dates, IRB IDs, baselines, datasets, citations, or result plots.
- **Never cite a key not in the user's bibliography**; mark missing citations as `[TODO: cite …]`.
- **Follow *Nature* section order**: Abstract → Main (Introduction → Results → Discussion) → Methods → Data/Code/Ethics Declarations → References → Extended Data. Never put Methods before Results.
- **No anthropomorphism & strict causal precision**: describe observable outputs and behavioral patterns, never inner mental states (`thinks`, `believes`, `wants`, `feels`, `understands`); reserve causal verbs for randomized, counterfactual, or mechanistic intervention designs.
- **Statistical backing for `significantly`**: never write *significant(ly)* without a $P$ value, 95% CI, or named statistical test.
- **No generic openings or hype** ("has attracted increasing attention", "in recent years, LLMs have revolutionized", "paradigm shift", "groundbreaking", "unprecedented", "solves alignment", "eliminates bias", "delve into", "seamless").
- **No em-dashes** in the manuscript or Cover Letter (author preference): no `—`, `---`, or spaced en-dashes. Rewrite with commas, colons, parentheses, or a crisp second sentence. Unspaced en-dashes in numeric ranges (`2–3`) and compound modifiers (`human–AI`) are fine. `check_draft.py` flags punctuation dashes as `ERROR`.
- **Do not end sentences with trailing participial clauses** ("…, making X possible", "…, enabling Y", "…, highlighting Z") beyond the corpus p90.
- **Keep Abstract and opening Main crisp and non-defensive**: state scope and residual risk accurately, and place detailed limitations, dual-use boundaries, and governance caveats in Discussion.
- **Never copy exemplars**: any ≥ 6-word run matching `references/exemplars/` is an `ERROR`.

## Files
| File | Load at |
|---|---|
| `references/intake-form.md`, `assets/intake_form.html`, `scripts/intake_to_brief.py` | Step 0 |
| `references/routing.md` | Step 2 |
| `references/claim-calibration.md`, `references/reporting-checklist.md` | Steps 3, 7 |
| `references/abstract.md`, `references/introduction.md` | Steps 4–5 |
| `references/corpus-profile.md` | whenever checking unified *Nature*-family empirical ranges |
| `references/exemplars/` (`paragraphs.jsonl`, `phrasebank.csv`, `moves.jsonl`, `cards/`), `scripts/find_exemplars.py` | Step 5 |
| `references/style-rules.md` | Steps 5, 7 |
| `references/results.md`, `references/discussion.md`, `references/methods.md`, `references/cover-letter.md` | Step 5b |
| `references/figures.md`, `assets/figures/` (`figures_preamble.tex`, `multipanel_template.tex`, `overview_tikz.tex`, `nature.mplstyle`, `plot_style.py`) | Step 5c |
| `references/latex-output.md` | Step 6 (LaTeX) |
| `scripts/check_draft.py`, `scripts/style_metrics.py`, `references/corpus/corpus_stats.json`, `scripts/check_figures.py` | Step 7 |

Use `python3`. Attribution and licences: `NOTICE.md`.
