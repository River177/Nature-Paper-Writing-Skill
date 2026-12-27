# Figures: Main Figures & Extended Data (*Nature* & *Nature* Portfolio — Responsible AI)

*Nature* editors and referees routinely evaluate a manuscript by scanning the **Title, Abstract, and the Main Figures** first. In our 71-paper Responsible AI corpus (336 main figures), papers include a median of **4** Main Figures (p10–p90: **2–8**), up to **6.0** (p90) Extended Data Figures, and a median of **1** Main Table (p10–p90: 0–3); figure captions average **116.5** words (p10–p90: 49.5–234; Fig. 1 median **118** words; first sentence median **27.5** words), with statistical markers in **24.7%** of all captions (aim for 100% on quantitative figures). Every Main Figure must be a dense, self-contained, multi-panel scientific argument; exhaustive model-by-subgroup grids, prompt-sensitivity ablations, and secondary analyses move to **Extended Data Figures (up to 10)** and **Source Data**. See `references/corpus-profile.md`.

## 1. Step 5c: Main + Extended Data Figure Plan
Plan every figure from the Step 3 evidence map and 5-stage Results playbook before drawing anything:

```text
| ID | Placement | Core scientific claim | Panels | Material needed | Status | Bold caption title |
| Fig. 1 | Results §1, 183 mm | Audit/study design + primary risk/disparity | (a) study schematic (b) primary disparity/effect (c) baseline contrast | empirical CSVs for (b,c) | draw (a) now; (b,c) placeholder | "Overview of audit design and primary subgroup disparity." |
| Fig. 2 | Results §2, 183 mm | Disparity replicates across closed & open-weight models and subgroups | (a) cross-model forest plot (b) intersectional heatmap (c) scale trend | model/subgroup CSVs | placeholder | "Disparities persist across proprietary and open-weight models." |
| Fig. 3 | Results §3–4, 183 mm | Causal counterfactual & contamination controls vs. human baseline | (a) human vs. AI (b) counterfactual shift (c) post-cutoff control | RCT/control CSVs | placeholder | "Counterfactual perturbations isolate causal bias relative to human baselines." |
| Fig. 4 | Results §5, 183 mm | Mitigation reduces risk but leaves measurable residual harm | (a) pre/post mitigation (b) utility-fairness Pareto (c) residual gap | mitigation CSVs | placeholder | "Mitigations reduce disparity but leave significant residual risk." |
| Extended Data Fig. 1 | End / Online | Prompt phrasing, temperature & seed sensitivity | (a-d) sensitivity curves | ablation runs | placeholder | "Robustness across prompt templates and decoding settings." |
```

Rules:
1. **Main Figures (typically 4–6)**: carry the five-stage Responsible AI narrative arc cleanly from primary phenomenon to mitigation and residual risk.
2. **Extended Data Figures (up to 10)**: carry full subgroup tables/heatmaps, prompt/decoding ablations, contamination diagnostics, and qualitative harm examples.
3. **Draw now vs. Placeholder**: Draw schematics in TikZ (`assets/figures/figures_preamble.tex`) *only* for study designs or mechanisms the user explicitly described; leave all empirical plots, forest plots, subgroup bars, calibration curves, and qualitative examples as framed placeholders with `\FigPlan{…}` in the caption. **Never fabricate result curves or numbers.**

## 2. Responsible AI Visual Design Standards
| Property | *Nature* Standard |
|---|---|
| **Widths** | Single column: **89 mm** (`3.50 in`); Double / full width: **183 mm** (`7.20 in`); Intermediate: **120–136 mm** |
| **Panel labels** | **Lowercase bold sans-serif** (`a`, `b`, `c`, `d`) in the top-left of each panel, **without parentheses** on the graphic (in text/caption: `Fig. 1a`, **a**, …) |
| **Typography** | Sans-serif (Helvetica / Arial / DejaVu Sans), **5–7 pt** at final print size; panel labels **8 pt bold**; consistent across every figure |
| **Color palette** | Colorblind-safe (Nature / Okabe-Ito palette in `assets/figures/nature.mplstyle`); use neutral, non-stereotypical colors for demographic groups (avoid pink/blue gender cliches or stigmatizing color encodings); avoid rainbow colormaps (`viridis`/`cividis` for sequential, `RdBu_r` for diverging) |
| **Uncertainty & individual data** | Show 95% CIs, distributions (violin/box + jittered points where $n$ permits), and explicit baseline/parity reference lines (e.g., dashed parity line at $\Delta = 0$); define every error bar and shaded band in the caption |
| **Statistical annotations** | State exact $n$ (overall and per subgroup where applicable), exact statistical test name, multiple-testing correction, and exact $P$ values (`P = 0.003` or `P < 0.001`) |
| **Dual-use redaction** | For adversarial/jailbreak/misinformation qualitative panels, redact actionable exploit strings or harmful content safely while preserving analytical clarity |

## 3. *Nature* Figure Caption Template
```latex
\caption{\textbf{<Declarative takeaway title, 5–15 words>.}
\textbf{a}, <What panel a shows and its key takeaway>.
\textbf{b}, <What panel b shows; exact subgroup/model comparison>.
\textbf{c}, <What panel c shows; mitigation and residual risk>.
Data are presented as mean $\pm$ 95\% CI across $n = \TODO{}$ independent <units> (two-sided <test>, Benjamini--Hochberg FDR-adjusted exact $P$ values shown). Source data are provided as a Source Data file.}
```
- **First sentence is bold and declarative** (the figure's scientific takeaway).
- **Every panel (`a`, `b`, `c`…) is explained in order** using bold lowercase letters (`\textbf{a}, …`).
- **Statistical definition sentence** is mandatory for every quantitative figure (center measure, error bar/band definition, exact $n$ and unit of analysis, statistical test, multiple-testing correction).
- **Source Data sentence** included on every quantitative Main and Extended Data figure.
- **No em-dashes** in captions; no fabricated $n$ or $P$ values (use `\TODO{}`).

## 4. Toolkit (`assets/figures/`)
| File | Purpose |
|---|---|
| `figures_preamble.tex` | Nature colorblind-safe palette (`natBlue`, `natVermilion`, `natTeal`, `natAmber`, `natSlate`), TikZ styles, `\figplaceholder{w}{h}`, `\FigPlan{…}`, `\panellabel{a}` |
| `multipanel_template.tex` | 183 mm multi-panel `a`/`b`/`c` Nature figure layout (schematic + placeholder plots + Nature statistical caption) |
| `overview_tikz.tex` | Left-to-right study-design / audit schematic in Nature typography |
| `nature.mplstyle`, `plot_style.py` | Matplotlib style at 89 mm / 183 mm, 6–7 pt sans-serif, Okabe-Ito/NPG colors, clean axes, direct labels, CI shading helper |

## 5. Checklist
- [ ] 4–6 Main Figures covering the 5-stage Responsible AI narrative; exhaustive grids moved to Extended Data Figures.
- [ ] Panel labels use lowercase bold `a`, `b`, `c` (no uppercase `A/B/C`, no `(a)` on the graphic).
- [ ] Captions open with a bold declarative title, explain every panel in order, define error bars, $n$, statistical tests/corrections, and cite Source Data.
- [ ] Colorblind-safe, non-stereotypical demographic palettes; widths respect 89 mm / 183 mm; vector PDF for plots.
- [ ] Zero fabricated data; placeholders listed in `report.md`; `check_figures.py` reports 0 `ERROR`.
