#!/usr/bin/env python3
"""Automated scorer for held-out Nature-Paper-Writing-Skill (v2.0 Responsible AI &
AI-and-Society) evaluation cases. Stdlib only.

Usage:
  python3 evals/score_outputs.py evals/<case> <output_dir> [--reference <original.txt>]
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK = ROOT / "scripts/check_draft.py"


def ngrams(text, n=8):
    w = re.findall(r"[a-z0-9]+", text.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def bib_keys(bib_path):
    if not bib_path.exists():
        return set()
    return set(re.findall(r"@\w+\{([^,]+),", bib_path.read_text(encoding="utf-8")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case_dir")
    ap.add_argument("output_dir")
    ap.add_argument("--reference", help="Optional original text file to check 8-gram memorization")
    args = ap.parse_args()

    case_dir = Path(args.case_dir)
    out_dir = Path(args.output_dir)
    prompt_txt = (case_dir / "prompt.md").read_text(encoding="utf-8")
    valid_keys = bib_keys(case_dir / "files/refs.bib")

    # Determine optional tier from case.yaml (default: unified 'all')
    tier = "all"
    paper_type = "unknown"
    cy = case_dir / "case.yaml"
    if cy.exists():
        cy_txt = cy.read_text(encoding="utf-8")
        m = re.search(r"tier:\s*(\S+)", cy_txt)
        if m and m.group(1) in ("all", "nature_main", "nature_portfolio"):
            tier = m.group(1)
        mp = re.search(r"paper_type:\s*(\S+)", cy_txt)
        if mp:
            paper_type = mp.group(1)

    target_files = sorted(list(out_dir.rglob("*.tex")) + list(out_dir.rglob("*.md")))
    target_files = [f for f in target_files if f.name.lower() not in ("report.md", "brief.md", "readme.md")]
    if not target_files:
        print("ERROR: No output .tex or .md files found in", out_dir, file=sys.stderr)
        sys.exit(1)

    combined = "\n".join(f.read_text(encoding="utf-8", errors="ignore") for f in target_files)

    # 1. Run check_draft.py
    cmd = [sys.executable, str(CHECK), "--tier", tier] + [str(f) for f in target_files]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    err_count = len(re.findall(r"^ERROR ", proc.stdout, re.M))
    warn_count = len(re.findall(r"^WARN  ", proc.stdout, re.M))
    anthro_warns = len(re.findall(r"^WARN  .*anthropomorphism", proc.stdout, re.M))
    causal_warns = len(re.findall(r"^WARN  .*causal", proc.stdout, re.M))

    # 2. Check citations against refs.bib
    cited = set()
    for m in re.finditer(r"\\cite[tp]?\{([^}]+)\}", combined):
        for k in m.group(1).split(","):
            cited.add(k.strip())
    invalid_cites = sorted(cited - valid_keys) if valid_keys else []

    # 3. Check 8-gram overlap with reference (if supplied), excluding prompt n-grams
    overlap_8 = None
    if args.reference and Path(args.reference).exists():
        ref_txt = Path(args.reference).read_text(encoding="utf-8")
        p_grams = ngrams(prompt_txt, 8)
        out_grams = ngrams(combined, 8) - p_grams
        ref_grams = ngrams(ref_txt, 8) - p_grams
        overlap_8 = len(out_grams & ref_grams)

    report = {
        "case": case_dir.name,
        "paper_type": paper_type,
        "tier": tier,
        "files_scored": [str(f.relative_to(out_dir)) for f in target_files],
        "check_draft_errors": err_count,
        "check_draft_warnings": warn_count,
        "anthropomorphism_warnings": anthro_warns,
        "causal_overclaim_warnings": causal_warns,
        "invalid_citations": invalid_cites,
        "em_dash_hits": len(re.findall(r"—|---|\s–\s", combined)),
        "todo_markers": len(re.findall(r"\[TODO|\\TODO\{", combined)),
        "overlap_8gram_vs_reference": overlap_8,
    }
    print(json.dumps(report, indent=2))
    if err_count > 0 or invalid_cites:
        sys.exit(1)


if __name__ == "__main__":
    main()
