#!/usr/bin/env python3
"""Convert a naturepaper-intake/v2 (or v1) JSON export (from assets/intake_form.html)
into a structured brief.md (and optional refs.bib) for Responsible AI & AI-and-Society
Nature / Nature-portfolio manuscripts. Exit code 2 if a required field is missing.

Usage:
  python3 scripts/intake_to_brief.py intake.json --out brief.md [--bib refs.bib]
"""
import argparse
import json
import sys
from pathlib import Path

PAPER_TYPE_LABELS = {
    "R1": "R1 — AI Safety, Hallucination & Technical Reliability",
    "R2": "R2 — AI Inequality, Fairness, Bias & Disparate Impact",
    "R3": "R3 — Persuasion, Misinformation, Polarization & Epistemic Risk",
    "R4": "R4 — Human-AI Interaction, Cognition, Trust & Agency",
    "R5": "R5 — AI Governance, Privacy, Alignment & Policy Evaluation",
    "R6": "R6 — Clinical & High-Stakes Societal AI Safety/Equity Audits",
    "R7": "R7 — Responsible AI Benchmarks, Audits & Open Societal Resources",
}

REQUIRED = [
    ("one_line_claim", "Core scientific claim (一句话核心科学主张)"),
    ("broad_problem", "Broad societal/scientific problem & stakes (宏大社会或科学问题与利害关系)"),
    ("concrete_gap", "Concrete gap & root cause (现有局限与底层根因)"),
    ("core_method", "Core discovery / audit / study design (核心发现、审计设计或实验范式)"),
    ("headline_results", "Headline quantitative & statistical results (核心量化与统计结果)"),
]

RESPONSIBLE_AI_FIELDS = [
    ("affected_groups_dimensions", "Affected groups / fairness & safety dimensions (受影响群体与公平/安全维度)"),
    ("human_subjects_irb", "Human-subject / IRB / preregistration details (人类受试者、IRB 与预注册)"),
    ("mitigation_residual_risk", "Mitigation, residual risk & failure modes (缓解策略、残余风险与失败边界)"),
    ("why_nature_cover_letter", "Why Nature (not NeurIPS/FAccT) Cover Letter pitch (投稿 Nature 系核心论点)"),
]

RECOMMENDED = [
    ("target_journal", "Target Nature journal (optional)"),
    ("paper_type", "Paper type (R1–R7)"),
    ("closest_work", "Closest prior studies & checkable difference"),
    ("key_insight", "Key insight / mechanism"),
    ("handle", "Memorable handle"),
    ("broader_significance", "Broader societal / policy / scientific significance"),
    ("stats_and_controls", "Statistical tests, sample sizes (n), subgroup analyses & controls"),
    ("data_code_availability", "Data & Code availability / governance artifacts"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json_file")
    ap.add_argument("--out", default="brief.md")
    ap.add_argument("--bib", help="Optional path to write refs.bib if provided in JSON")
    args = ap.parse_args()

    data = json.loads(Path(args.json_file).read_text(encoding="utf-8"))

    # Backward compatibility with v1 JSON
    if not str(data.get("mitigation_residual_risk", "")).strip() and str(data.get("limitations_ethics", "")).strip():
        data["mitigation_residual_risk"] = data["limitations_ethics"]

    missing_req = [label for key, label in REQUIRED if not str(data.get(key, "")).strip()]
    missing_rai = [label for key, label in RESPONSIBLE_AI_FIELDS if not str(data.get(key, "")).strip()]
    missing_rec = [label for key, label in RECOMMENDED if key not in ("target_journal", "paper_type") and not str(data.get(key, "")).strip()]

    ptype = str(data.get("paper_type", "auto")).strip() or "auto"
    ptype_display = PAPER_TYPE_LABELS.get(ptype.upper(), ptype)
    journal = str(data.get("target_journal", "")).strip() or "Unified Nature / Nature-portfolio style (unspecified)"
    sections = data.get(
        "sections",
        ["Title", "Abstract", "Introduction", "Results", "Discussion", "Methods", "Figures", "Cover Letter"],
    )

    lines = [
        "# Nature-Paper Writing Brief (Responsible AI & AI-and-Society)",
        "",
        f"- **Schema**: `{data.get('schema', 'naturepaper-intake/v2')}`",
        f"- **Target Journal**: {journal}",
        f"- **Paper Type**: `{ptype_display}`",
        f"- **Sections Requested**: {', '.join(sections)}",
        "",
        "## Required Inputs",
        "",
    ]
    for key, label in REQUIRED:
        val = str(data.get(key, "")).strip() or "[MISSING]"
        lines.append(f"### {label}\n{val}\n")

    lines.append("## Responsible AI & Editorial Inputs\n")
    has_rai = False
    for key, label in RESPONSIBLE_AI_FIELDS:
        val = str(data.get(key, "")).strip()
        if val:
            has_rai = True
            lines.append(f"### {label}\n{val}\n")
    if not has_rai:
        lines.append("_None provided yet; ask once before drafting Discussion / Methods / Cover Letter._\n")

    lines.append("## Additional Scientific & Methodological Inputs\n")
    for key, label in RECOMMENDED:
        if key in ("target_journal", "paper_type"):
            continue
        val = str(data.get(key, "")).strip()
        if val:
            lines.append(f"### {label}\n{val}\n")

    extra = str(data.get("extra_materials", "")).strip()
    if extra:
        lines.append(f"## Supplementary Tables, Methods & Figure Notes\n{extra}\n")

    all_missing = missing_rai + missing_rec
    if all_missing:
        lines.append("## Missing Recommended Fields (Ask Once Before Drafting)\n")
        for m in all_missing:
            lines.append(f"- {m}")
        lines.append("")

    Path(args.out).write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {args.out}")

    bib = str(data.get("refs_bib", "")).strip()
    if bib and args.bib:
        Path(args.bib).write_text(bib + "\n", encoding="utf-8")
        print(f"Wrote {args.bib}")

    if missing_req:
        print("ERROR: Missing required fields:", file=sys.stderr)
        for m in missing_req:
            print(f"  - {m}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
