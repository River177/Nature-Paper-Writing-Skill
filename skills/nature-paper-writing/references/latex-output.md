# Writing into the Springer Nature LaTeX Template

This repository ships a ready-to-compile Springer Nature manuscript template in `template/SpringerNature/` (`main.tex`, `preamble.tex`, `sec/0_abstract.tex`, `sec/1_intro.tex`, `sec/2_results.tex`, `sec/3_discussion.tex`, `sec/4_methods.tex`, `sec/5_declarations.tex`, `sec/X_extended_data.tex`, `main.bib`, `sn-nature-style.sty`).

## Steps
1. **Copy** `template/SpringerNature/` into the working folder (e.g., `paper/`). Never edit the original template in place.
2. **Title**: Set `\title{…}` in `main.tex`. Keep titles crisp and declarative (when targeting *Nature* main, aim for ≤ 75 chars with no colon; see `references/routing.md` and `references/corpus-profile.md`). No em-dashes.
3. **Section order (mandatory *Nature* order)**:
   - `sec/0_abstract.tex` — single unreferenced paragraph (`\begin{abstract} … \end{abstract}`).
   - `sec/1_intro.tex` — for *Nature* main, omit `\section*{Introduction}` so opening Main text flows directly into Results; for *Nature* portfolio journals, use `\section*{Introduction}`.
   - `sec/2_results.tex` — `\section*{Results}` followed by declarative `\subsection*{…}` headings (5–12 word scientific takeaways following the 5-stage Responsible AI Results playbook).
   - `sec/3_discussion.tex` — `\section*{Discussion}` (synthesis, cross-disciplinary implications, societal impact & equity, dual-use & governance, concrete limitations).
   - `sec/4_methods.tex` — `\section*{Methods}` (at the end, self-contained, past tense, covering model provenance/API snapshot dates, subgroup definitions, contamination controls, IRB/preregistration if applicable, and `\subsection*{Statistical analysis}`).
   - `sec/5_declarations.tex` — `\section*{Data availability}`, `\section*{Code availability}`, `\section*{Ethics declarations}` (IRB, competing interests, dual-use disclosure), `\section*{Acknowledgements}`, `\section*{Author contributions}`.
   - `sec/X_extended_data.tex` — Extended Data Figures and Extended Data Tables (placed after References).
4. **Cover Letter (separate file)**: When requested, write `cover_letter.md` (or `cover_letter.tex`) in the working folder following `references/cover-letter.md` (never inside `main.tex`).
5. **Citations**: Copy the user's `.bib` to `main.bib`. Use numbered superscript citations (`\cite{key}`, Nature style via `natbib` with `super,sort&compress`). Never cite a key absent from `main.bib`; mark missing references with `\TODO{cite …}`.
6. **Figures**: Copy `assets/figures/figures_preamble.tex` into `paper/` and `\input{figures_preamble}` in `preamble.tex`. Place each Main Figure in `fig/fig1.tex`, `fig/fig2.tex`, etc., using 89 mm (single) or 183 mm (full) widths, lowercase bold panel labels (`\textbf{a}`), `\FigPlan{…}` inside placeholder captions, and Source Data statements.
7. **Tables**: Use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`); mark missing cells with `\TODO{}`. Route exhaustive subgroup/model grids to Extended Data Tables.
8. **Compile**: `pdflatex main && bibtex main && pdflatex main && pdflatex main` (or `latexmk -pdf main.tex`). Fix all LaTeX errors and report any remaining undefined citations/references.
9. **Escape** `%`, `&`, `_`, `#` in prose; write `×`, `≥`, `±`, `P < 0.001` as `$\times$`, `$\geq$`, `$\pm$`, `$P < 0.001$`.

## Checks
- Whole-manuscript check (recommended for LaTeX): `python3 scripts/check_draft.py --manuscript paper/main.tex` — recursively expands `\input`/`\include` and verifies Nature section order (Methods after Results), Abstract-to-Results headline number consistency, mandatory `Data availability` / `Code availability` declarations, `Statistical analysis` subsection, Ethics/IRB notes, `.bib` citation integrity, and all section-level prose rules.
- Section-level check: `python3 scripts/check_draft.py paper/sec/0_abstract.tex paper/sec/1_intro.tex paper/sec/2_results.tex paper/sec/3_discussion.tex`
- Figures check: `python3 scripts/check_figures.py paper/main.tex`
- Verify against `references/reporting-checklist.md` and confirm the compiled PDF has clean *Nature* section order (Abstract → Main/Results → Discussion → Methods → Data/Code/Ethics Declarations → References → Extended Data) with no leftover template placeholder prose.
