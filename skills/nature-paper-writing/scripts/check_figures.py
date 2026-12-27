#!/usr/bin/env python3
"""Check Main Figures and Extended Data Figures of a Nature-style LaTeX manuscript.

Usage: python3 scripts/check_figures.py paper/main.tex
Reports:
  ERROR  figure without caption or label; unreferenced label; em-dash in caption;
         uppercase panel labels '(A)'/'(B)' instead of Nature lowercase bold 'a'/'b'
  WARN   >6 Main Figures (move extras to Extended Data); caption missing bold declarative title;
         quantitative figure caption missing statistical/error-bar definition; raster plot (.png/.jpg);
         absolute width > 183 mm
  NOTE   remaining placeholders / \\FigPlan{} items; Extended Data count
"""
import argparse
import os
import re
import sys

DASH = re.compile(r"—|---|\s–\s|\s--\s")
PLOTNAME = re.compile(r"(plot|curve|chart|graph|bar|loss|scaling|ablation|hist|roc|auc|forest|violin)", re.I)
STAT = re.compile(r"\b(n\s*=|P\s*[<=>]|95%\s*CI|s\.d\.|s\.e\.m\.|error bars?|two-sided|Wilcoxon|Mann-Whitney|t-test|bootstrap|IQR|Source data)\b", re.I)


def read_tree(path, seen=None, root=None):
    seen = seen if seen is not None else set()
    root = root or os.path.dirname(path)
    out = []
    if path in seen or not os.path.exists(path):
        return out
    seen.add(path)
    for i, line in enumerate(open(path, encoding="utf-8", errors="ignore"), 1):
        code = re.sub(r"(?<!\\)%.*", "", line)
        m = re.search(r"\\(?:input|include)\{([^}]+)\}", code)
        if m:
            p = os.path.join(root, m.group(1))
            if not p.endswith(".tex"):
                p += ".tex"
            if not os.path.exists(p):
                p2 = os.path.join(os.path.dirname(path), m.group(1))
                p = p2 if p2.endswith(".tex") else p2 + ".tex"
            out.append((path, i, code[:m.start()]))
            out += read_tree(p, seen, root)
            out.append((path, i, code[m.end():]))
        else:
            out.append((path, i, code))
    return out


def braced(s, start):
    depth = 0
    for j in range(start, len(s)):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[start + 1:j]
    return s[start + 1:]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("main")
    args = ap.parse_args()

    lines = read_tree(os.path.abspath(args.main))
    text = "\n".join(l for _, _, l in lines)

    refs = set()
    for m in re.finditer(r"\\(?:c|C|auto|eq)?ref\{([^}]+)\}", text):
        for lab in m.group(1).split(","):
            refs.add(lab.strip())

    errors, warns, notes = [], [], []
    main_figs, ext_figs, placeholders = 0, 0, 0

    for m in re.finditer(r"\\begin\{(figure\*?|table\*?)\}", text):
        env = m.group(1)
        end = text.find(f"\\end{{{env}}}", m.end())
        body = text[m.end():end if end > 0 else None]
        kind = "table" if env.startswith("table") else "figure"

        cm = re.search(r"\\caption\s*(\[[^\]]*\])?\s*\{", body)
        cap = braced(body, cm.end() - 1) if cm else ""
        lm = re.search(r"\\label\{([^}]+)\}", body)
        lab = lm.group(1).strip() if lm else ""

        is_ext = "extended" in lab.lower() or "extended data" in cap.lower()[:45]
        if kind == "figure":
            if is_ext:
                ext_figs += 1
            else:
                main_figs += 1

        if not cap:
            errors.append(f"{kind} ({lab or 'unlabeled'}) has no \\caption")
        if not lab:
            errors.append(f"{kind} has no \\label")
        elif lab not in refs:
            errors.append(f"{kind} label '{lab}' is never referenced in text")

        if cap:
            if DASH.search(cap):
                errors.append(f"caption for '{lab}' contains a punctuation dash")
            if re.search(r"\([A-F]\)|\\textbf\{[A-F]\}", cap):
                errors.append(f"caption for '{lab}' uses uppercase panel labels; Nature requires lowercase bold 'a', 'b', 'c'")
            if not re.match(r"\s*\\textbf\{", cap):
                warns.append(f"caption for '{lab}' does not start with a bold declarative title (\\textbf{{...}})")
            if kind == "figure" and "schematic" not in cap.lower() and "overview" not in cap.lower() and not STAT.search(cap):
                warns.append(f"caption for '{lab}' has no statistical/error-bar definition (n, 95% CI, P value, or Source Data)")

        if "\\figplaceholder" in body or "\\FigPlan" in cap:
            placeholders += 1
            notes.append(f"placeholder remaining in '{lab}'")

        # Check raster plots and absolute widths
        for ig in re.finditer(r"\\includegraphics(?:\[([^\]]*)\])?\{([^}]+)\}", body):
            opts, fname = ig.group(1) or "", ig.group(2)
            if fname.lower().endswith((".png", ".jpg", ".jpeg")) and PLOTNAME.search(fname):
                warns.append(f"raster plot '{fname}' in '{lab}'; Nature requires vector PDF/EPS for plots")
            wm = re.search(r"width\s*=\s*([\d.]+)\s*(mm|cm|in)", opts)
            if wm:
                val, unit = float(wm.group(1)), wm.group(2)
                mm = val * (10 if unit == "cm" else 25.4 if unit == "in" else 1)
                if mm > 185:
                    warns.append(f"width {val}{unit} in '{lab}' exceeds Nature double-column max (183 mm)")

    if main_figs > 6:
        warns.append(f"{main_figs} Main Figures found (Nature corpus p90 = 6); move secondary figures to Extended Data")
    notes.append(f"summary: {main_figs} Main Figures, {ext_figs} Extended Data Figures, {placeholders} placeholders")

    print(f"=== {args.main} ({len(errors)} ERROR, {len(warns)} WARN, {len(notes)} NOTE) ===")
    for e in errors:
        print(f"ERROR: {e}")
    for w in warns:
        print(f"WARN : {w}")
    for n in notes:
        print(f"NOTE : {n}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
