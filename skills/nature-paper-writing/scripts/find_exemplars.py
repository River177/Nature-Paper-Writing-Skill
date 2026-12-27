#!/usr/bin/env python3
"""Retrieve verbatim Nature & Nature-portfolio Responsible AI & AI-and-Society exemplars
by move, paragraph function, phrasebank function, paper type (R1-R7), or journal. Stdlib only.

Examples:
  python3 scripts/find_exemplars.py abstract.here_we -n 4
  python3 scripts/find_exemplars.py --type R1 -n 4
  python3 scripts/find_exemplars.py --para here_we --type R2 -n 3
  python3 scripts/find_exemplars.py --phrases results_subheading -n 6
  python3 scripts/find_exemplars.py --journal "Human Behaviour" -n 4
  python3 scripts/find_exemplars.py --list
"""
import argparse
import csv
import json
from pathlib import Path

EX_DIR = Path(__file__).resolve().parent.parent / "references/exemplars"


def load_jsonl(p):
    if not p.exists():
        return []
    return [json.loads(ln) for ln in p.read_text(encoding="utf-8").splitlines() if ln.strip()]


def load_phrases(p):
    if not p.exists():
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("move", nargs="?", help="Move prefix, e.g. abstract.here_we, intro.gap, results.subheading")
    ap.add_argument("--para", help="Paragraph function: abstract_summary, broad_context, gap, here_we, results_claim, discussion_implication, discussion_limitation, methods_setup")
    ap.add_argument("--phrases", help="Phrasebank function or move prefix")
    ap.add_argument("--type", dest="ptype", help="Paper type R1..R7")
    ap.add_argument("--journal", help="Substring match on journal name, e.g. 'Nature' or 'Human Behaviour'")
    ap.add_argument("-n", type=int, default=4, help="Max results")
    ap.add_argument("--list", action="store_true", help="List available moves, paragraph functions, phrasebank functions, paper types, and journals")
    args = ap.parse_args()

    moves = load_jsonl(EX_DIR / "moves.jsonl")
    paras = load_jsonl(EX_DIR / "paragraphs.jsonl")
    phrases = load_phrases(EX_DIR / "phrasebank.csv")

    if args.list:
        print("Moves:", sorted({m["move"] for m in moves}))
        print("Paragraph functions:", sorted({p["function"] for p in paras}))
        print("Phrasebank functions:", sorted({r["function"] for r in phrases if r.get("function")}))
        print("Paper types:", sorted({m["paper_type"] for m in moves} | {p["paper_type"] for p in paras}))
        print("Journals:", sorted({m["journal"] for m in moves} | {p["journal"] for p in paras}))
        return

    ptype_norm = args.ptype.upper() if args.ptype else None

    if args.para:
        hits = [p for p in paras if p["function"].startswith(args.para)]
        if ptype_norm:
            hits = [p for p in hits if p.get("paper_type", "").upper() == ptype_norm]
        if args.journal:
            hits = [p for p in hits if args.journal.lower() in p.get("journal", "").lower()]
        for p in hits[:args.n]:
            print(f"[{p['id']} | {p['function']} | {p['paper_type']} | {p['paper']} ({p['journal']} {p['year']})]")
            print(p["text"])
            print(f"  Why it works: {p['why_good']}\n")
        if not hits:
            print("No matching paragraph exemplars.")
        return

    if args.phrases:
        rows = [
            r for r in phrases
            if r.get("function", "").startswith(args.phrases) or r.get("move", "").startswith(args.phrases)
        ]
        if ptype_norm:
            rows = [r for r in rows if not r.get("paper_type") or r["paper_type"].upper() == ptype_norm]
        if args.journal:
            rows = [r for r in rows if args.journal.lower() in r.get("source", "").lower()]
        for r in rows[:args.n]:
            print(f"[{r['move']}] Frame: {r['frame']}")
            print(f"  Example: {r['example']}")
            print(f"  Source : {r['source']}\n")
        if not rows:
            print("No matching phrasebank rows.")
        return

    if args.move or ptype_norm or args.journal:
        hits = moves
        if args.move:
            hits = [m for m in hits if m["move"].startswith(args.move)]
        if ptype_norm:
            hits = [m for m in hits if m.get("paper_type", "").upper() == ptype_norm]
        if args.journal:
            hits = [m for m in hits if args.journal.lower() in m.get("journal", "").lower()]
        for m in hits[:args.n]:
            print(f"[{m['id']} | {m['move']} | {m['paper_type']} | {m['paper']} ({m['journal']} {m['year']})]")
            print(f"  {m['quote']}\n")
        if not hits:
            print("No matching move exemplars.")
        return

    ap.print_help()


if __name__ == "__main__":
    main()
