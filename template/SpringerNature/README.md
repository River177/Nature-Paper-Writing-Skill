# Springer Nature Manuscript Template (Nature & Nature Portfolio)

Clean, self-contained LaTeX manuscript template following *Nature* and *Nature* portfolio section order:
1. Title & Authors
2. Abstract (bold-lead Summary paragraph, unreferenced)
3. Opening Main / Introduction (`sec/1_intro.tex`)
4. Results (`sec/2_results.tex`, with declarative `\subsection*{...}` headings)
5. Discussion (`sec/3_discussion.tex`)
6. Methods (`sec/4_methods.tex`, placed at the end)
7. Data availability, Code availability & Declarations (`sec/5_declarations.tex`)
8. References (superscript numbered style)
9. Extended Data (`sec/X_extended_data.tex`)

## Compile
```bash
pdflatex main && bibtex main && pdflatex main && pdflatex main
```
Or `latexmk -pdf main.tex`.
