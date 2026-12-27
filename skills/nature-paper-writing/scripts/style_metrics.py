#!/usr/bin/env python3
"""Style metrics calibrated against the Open Access Nature & Nature-portfolio
Responsible AI & AI-and-Society corpus (references/corpus/corpus_stats.json). Stdlib only.

Usage:
  python3 scripts/style_metrics.py FILE [FILE ...] [--tier all|nature_main|nature_portfolio]
"""
import argparse
import json
import re
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATS = ROOT / "references/corpus/corpus_stats.json"

CONNECTORS = [
    'however', 'therefore', 'thus', 'hence', 'consequently', 'moreover', 'furthermore',
    'additionally', 'in addition', 'yet', 'nevertheless', 'nonetheless', 'whereas', 'while',
    'in contrast', 'instead', 'rather', 'unlike', 'accordingly', 'as a result', 'to this end',
    'on the other hand', 'specifically', 'in particular', 'more specifically', 'as such',
    'importantly', 'finally', 'to summarize', 'notably'
]
HEDGES = ['may', 'might', 'could', 'likely', 'possibly', 'suggest', 'suggests', 'appear to',
          'appears to', 'seem to', 'seems to', 'potentially']
BOOSTERS = ['significantly', 'substantially', 'dramatically', 'remarkably', 'notably',
            'surprisingly', 'strikingly', 'drastically', 'considerably', 'greatly']
PRAISE = ['novel', 'effective', 'efficient', 'powerful', 'superior', 'state-of-the-art',
          'SOTA', 'outperform', 'outperforms', 'first', 'surpass', 'surpasses']
INSIGHTS = ['key insight', 'central insight', 'core insight', 'key idea', 'key observation',
            'central observation', 'main insight', 'our insight']

HERE_WE = re.compile(r'\bhere,?\s+we\s+(show|present|introduce|demonstrate|report|develop|propose|evaluate|investigate|examine|test|find|use|describe|address|audit|quantify|analyse|analyze)\b', re.I)
STAT_MARKER = re.compile(r'\b(p\s*[<=>]\s*0?\.\d+|P\s*[<=>]\s*0?\.\d+|95%\s*CI|confidence interval|two-sided|Wilcoxon|Mann-Whitney|t-test|ANOVA|Pearson|Spearman|Cohen|bootstrapp?ed|standard deviation|s\.d\.|s\.e\.m\.|IQR|FDR|Bonferroni|odds ratio|OR\s*=|β\s*=|beta\s*=|χ2|chi-square)\b', re.I)
CITE = re.compile(r'\[(?:\s*\d+[a-z]?\s*[,;–—-]?)+\]|\[c\]')
WORD = re.compile(r"[^\W_]+(?:[-’'/.,][^\W_]+)*(?:%|×)?", re.UNICODE)
REF = re.compile(r'\b(?:Extended Data\s+)?(?:Figures?|Figs?\.?|Tables?|Tabs?\.?|Sections?|Secs?\.?|Eqs?\.?|Equations?|Supplementary\s+(?:Fig(?:ure)?|Table|Note|Information)s?)\s*\(?\d+[a-z]?(?:\.\d+)*\)?', re.I)
NUM = re.compile(r'(?<![\w])\d+(?:,\d{3})*(?:\.\d+)?(?:/\d+(?:\.\d+)?)?(?:%|×)?')
PART = re.compile(r',\s+(?:thereby\s+)?(?!during|including|according|following|using|regarding|concerning|excluding|notwithstanding)[a-z]{3,}ing\b')
PUNCT = re.compile(r'—|\s[–-]\s')
ANTI = re.compile(r"\b(?:is|are|does|do|was|were) not\b|\bnot yet\b|\bnot the same\b|\brather than\b|\binstead of\b|\bneed not\b|\bisn't\b|\baren't\b")
ANTHRO = re.compile(
    r"\b(?:the\s+|this\s+|these\s+|language\s+|large\s+language\s+|ai\s+|generative\s+)?"
    r"(?:model|models|llm|llms|system|systems|chatbot|chatbots|agent|agents|ai)\s+"
    r"(?:often\s+|frequently\s+|tend[s]?\s+to\s+|can\s+|may\s+|will\s+|seems?\s+to\s+)?"
    r"(?:thinks?|believes?|wants?|feels?|understands?|knows?|intends?|desires?|prefers?|hopes?|fears?|realizes?|decides?\s+to|tries?\s+to)\b",
    re.I,
)
ANTHRO_SCARE_OR_OP = re.compile(
    r"""(["'“‘](?:thinks?|believes?|wants?|feels?|understands?|knows?|intends?|desires?|prefers?|hopes?|fears?|realizes?)["'”’]|\b(?:operationali[sz]ed|metaphorical|anthropomorph|behaves?\s+as\s+if|so-called|as\s+if\s+it)\b)""",
    re.I,
)


def strip_latex(t):
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(begin|end)\{[^}]*\}", "", t)
    t = re.sub(r"\\(cite[tp]?|citep|citet|ref|eqref|label)\*?(\[[^\]]*\])?\{[^}]*\}", " [c] ", t)
    t = re.sub(r"\\(section|subsection|subsubsection|paragraph)\*?\{([^}]*)\}", r"\n# \2\n", t)
    t = re.sub(r"\\item\s*", "\n- ", t)
    t = t.replace("\\times", "×").replace("~", " ").replace("---", "—").replace("--", "–")
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"\\[a-zA-Z]+", "", t)
    t = t.replace("$", "").replace("{", "").replace("}", "")
    return t


def phrase_matches(t, phrases):
    pat = r'(?<!\w)(?:' + '|'.join(re.escape(x) for x in sorted(phrases, key=len, reverse=True)) + r')(?!\w)'
    return list(re.finditer(pat, t, re.I))


def words(t):
    return WORD.findall(CITE.sub('', t))


def split_sentences(p):
    prot = p
    for pat in [r'\b(?:e\.g\.|i\.e\.|w\.r\.t\.|i\.i\.d\.|s\.d\.|s\.e\.m\.)', r'\bet al\.',
                r'\b(?:Fig|Figs|Tab|Eq|Eqs|Sec|cf|vs|etc|resp|approx|Dr|Prof|No)\.', r'(?<=\d)\.(?=\d)']:
        prot = re.sub(pat, lambda m: m.group().replace('.', '\uE000'), prot, flags=re.I)
    out, start = [], 0
    for m in re.finditer(r'[.!?][”’"\)\]]*(?=\s|$)', prot):
        out.append(p[start:m.end()].strip())
        start = m.end()
    if p[start:].strip():
        out.append(p[start:].strip())
    return [s for s in out if s]


def number_tokens(t):
    t = CITE.sub(' ', t)
    t = re.sub(r'\([^)]*\)', lambda m: re.sub(r'\b(?:19|20)\d{2}\b', ' ', m.group()), t)
    t = REF.sub(' ', t)
    t = re.sub(r'\b[A-Za-z][A-Za-z0-9]*(?:[-_][A-Za-z0-9]+)*\b', lambda m: ' ' if any(c.isdigit() for c in m.group()) else m.group(), t)
    t = re.sub(r'\b\d+([A-Za-z][A-Za-z0-9-]*)\b', lambda m: m.group() if m.group(1) in {'Hz', 'kHz', 'MHz', 'GHz', 'fps', 's', 'ms', 'cm', 'mm', 'k', 'M', 'B', 'T', 'x'} else ' ', t)
    return NUM.findall(t)


def connector_hits(s):
    hits = []
    for m in phrase_matches(s, CONNECTORS):
        if m.group().lower() == 'while':
            before = s[:m.start()].rstrip()
            if before and not before.endswith(','):
                continue
        hits.append(m)
    return hits


def short_run_max(paras):
    best = 0
    for p in paras:
        cur = 0
        for s in split_sentences(p):
            if len(words(s)) <= 12:
                cur += 1
                best = max(best, cur)
            else:
                cur = 0
    return best


def participle_tail_ratio(ss):
    return sum(bool(PART.search(x)) for x in ss) / max(len(ss), 1)


def colon_dash_hits(s):
    return PUNCT.findall(s)


def anthropomorphism_hits(s):
    if ANTHRO_SCARE_OR_OP.search(s):
        return []
    return list(ANTHRO.finditer(s))


def metric(paras):
    ss = [s for p in paras for s in split_sentences(p)]
    lens = [len(words(s)) for s in ss]
    w = max(sum(lens), 1)
    conn = [connector_hits(s) for s in ss]
    full = " ".join(ss)
    out = {
        'words': sum(lens),
        'sentences': len(ss),
        'prose_paragraphs': len(paras),
        'sent_len_mean': statistics.mean(lens) if lens else 0.0,
        'short_sent_ratio': sum(x <= 12 for x in lens) / max(len(ss), 1),
        'numbers': sum(len(number_tokens(s)) for s in ss),
        'connector_per_100w': sum(len(c) for c in conn) / w * 100,
        'connector_sentence_start_ratio': sum(any(m.start() == 0 for m in c) for c in conn) / max(len(ss), 1),
        'colon_or_dash_sentences': sum(bool(re.search(r'(?<![\d/]):(?![/\d])|—|\s[–-]\s', s)) for s in ss) / max(len(ss), 1),
        'hedge_count': sum(len(phrase_matches(s, HEDGES)) for s in ss),
        'booster_count': sum(len(phrase_matches(s, BOOSTERS)) for s in ss),
        'self_praise_count': sum(len(phrase_matches(s, PRAISE)) for s in ss),
        'insight_formula_count': sum(len(phrase_matches(s, INSIGHTS)) for s in ss),
        'we_sentence_ratio': sum(bool(re.match(r'["“(]?(We|Our|Here,?\s+we)\b', s)) for s in ss) / max(len(ss), 1),
        'question_sentences': sum(s.rstrip('”’")]').endswith('?') for s in ss),
        'short_run_max': short_run_max(paras),
        'participle_tail_ratio': participle_tail_ratio(ss),
        'antithesis_ratio': sum(bool(ANTI.search(x)) for x in ss) / max(len(ss), 1),
        'has_here_we': 1 if HERE_WE.search(full) else 0,
        'stat_marker_count': len(STAT_MARKER.findall(full)),
        'colon_dash_count': sum(len(colon_dash_hits(x)) for x in ss),
        'anthropomorphism_count': sum(len(anthropomorphism_hits(x)) for x in ss),
    }
    return out, ss


def load_paragraphs(path):
    raw = Path(path).read_text(encoding="utf-8")
    if str(path).endswith(".tex"):
        raw = strip_latex(raw)
    paras, buf = [], []
    for ln in raw.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith("<!--") or s.startswith("|") or s.startswith("```"):
            if buf:
                paras.append(" ".join(buf))
                buf = []
            continue
        s = re.sub(r"^([-*]|\d+\.)\s+", "", s)
        buf.append(s)
    if buf:
        paras.append(" ".join(buf))
    return paras


def guess_section(path):
    name = Path(path).name.lower()
    if "abstract" in name or "summary" in name:
        return "abstract"
    if "intro" in name or "main" in name:
        return "introduction"
    if "result" in name:
        return "results"
    if "discuss" in name:
        return "discussion"
    if "method" in name:
        return "methods"
    return "introduction"


def get_ref_style(stats, tier):
    if tier == "all":
        return stats.get("style", {})
    return stats.get("by_tier", {}).get(tier, stats.get("style", {}))


def band(val, q):
    if not q:
        return "n/a"
    if val < q["p10"]:
        return f"<p10 ({q['p10']:.2f})"
    if val <= q["p25"]:
        return f"p10-p25 (p50={q['p50']:.2f})"
    if val <= q["p75"]:
        return f"IQR (p50={q['p50']:.2f})"
    if val <= q["p90"]:
        return f"p75-p90 (p50={q['p50']:.2f})"
    return f">p90 ({q['p90']:.2f})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--tier", choices=["all", "nature_main", "nature_portfolio"], default="all",
                    help="Optional corpus tier filter (default: all unified corpus)")
    ap.add_argument("--section", choices=["abstract", "introduction", "results", "discussion", "methods"])
    args = ap.parse_args()

    stats = json.loads(STATS.read_text(encoding="utf-8"))
    ref_style = get_ref_style(stats, args.tier)

    for fp in args.files:
        sec = args.section or guess_section(fp)
        paras = load_paragraphs(fp)
        m, _ = metric(paras)
        qs = ref_style.get(sec, {})
        print(f"\n=== {fp}  [section={sec}, tier={args.tier}] ===")
        for k in ['words', 'sentences', 'prose_paragraphs', 'sent_len_mean', 'short_sent_ratio',
                  'numbers', 'connector_per_100w', 'participle_tail_ratio', 'hedge_count',
                  'booster_count', 'self_praise_count', 'has_here_we', 'stat_marker_count',
                  'colon_dash_count', 'anthropomorphism_count']:
            v = m[k]
            v_str = f"{v:.2f}" if isinstance(v, float) else str(v)
            print(f"  {k:24s}: {v_str:>8s}   {band(v, qs.get(k))}")


if __name__ == "__main__":
    main()
