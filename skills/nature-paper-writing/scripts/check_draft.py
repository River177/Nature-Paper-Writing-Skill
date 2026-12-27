#!/usr/bin/env python3
"""Mechanical, Nature-editorial, Responsible-AI, and whole-manuscript checks for
Nature / Nature-portfolio Responsible AI & AI-and-Society drafts (.tex, .md, .txt).

Compares single-section drafts against the unified Open Access Nature & Nature-portfolio
Responsible AI corpus (references/corpus/corpus_stats.json) and supports whole-manuscript
LaTeX verification via --manuscript <main.tex> (recursively expanding \\input/\\include).

Levels:
  ERROR  must fix (boilerplate/LLM tells, workflow traces, em-dashes, 6-gram exemplar overlap,
         disclaimers in Abstract/Intro; in --manuscript mode: Methods before Results, missing
         Data/Code availability, undefined \\cite{} keys)
  WARN   outside 90% corpus range, non-declarative Results subheadings, 'significantly' without
         statistical marker, anthropomorphism without operational framing, causal overclaims
         without RCT/causal design, AI-conference habits; in --manuscript mode: Abstract headline
         numbers missing from Results, missing Statistical analysis subsection in Methods,
         citations inside Abstract
  NOTE   informational (TODO count, statistical marker density, subgroup/sample-size reminders;
         in --manuscript mode: human-subject/clinical terms without Ethics/IRB mention)

Usage:
  python3 scripts/check_draft.py FILE [FILE ...] [--tier all|nature_main|nature_portfolio]
  python3 scripts/check_draft.py --manuscript paper/main.tex
Exit code 1 if any ERROR is found.
"""
import argparse
import csv
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import style_metrics as sm

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / "references/exemplars/moves.jsonl"
PARAS_BANK = ROOT / "references/exemplars/paragraphs.jsonl"
PHRASES_BANK = ROOT / "references/exemplars/phrasebank.csv"
STATS = ROOT / "references/corpus/corpus_stats.json"

ERROR_PHRASES = {
    # boilerplate / hype / LLM tells
    r"has attracted (increasing|growing|more and more|much) attention": "boilerplate opening",
    r"hot topic": "boilerplate",
    r"plays an? (important|vital|key|crucial|significant) role\s*(in [^.,;]*)?[.;]": "bare 'plays an important role'",
    r"extensive experiments (demonstrate|show|verify|validate) the (effectiveness|superiority)": "boilerplate ML-conference claim",
    r"comprehensive experiments": "boilerplate claim",
    r"\bsuperiority\b": "self-praise",
    r"\bdelve": "LLM tell ('delve')",
    r"\bpivotal\b": "LLM tell ('pivotal')",
    r"paradigm shift": "hype / LLM tell ('paradigm shift')",
    r"\bgroundbreaking\b": "hype ('groundbreaking')",
    r"\bunprecedented\b": "hype ('unprecedented')",
    r"unlock(s|ing)? the (full )?potential": "LLM tell",
    r"\bseamless(ly)?\b": "LLM tell ('seamless')",
    r"a myriad of": "LLM tell",
    r"\blandscape\b": "LLM tell ('landscape'; prefer concrete noun unless literal)",
    r"in the realm of": "LLM tell",
    r"it is worth noting that": "filler",
    r"it can be seen that": "filler",
    r"simple yet effective": "cliché",
    r"\bthis proves\b": "empirical experiments demonstrate/show; only mathematics proves",
    # workflow traces
    r"\bsupplied\b": "workflow trace ('supplied')",
    r"\bprovided (results|evaluation|numbers|data|facts|input)\b|\bthe provided\b": "workflow trace ('provided …')",
    r"\bthe reported (evaluation|results|experiments)\b|\bin the reported\b": "workflow trace ('reported …')",
    r"according to the (input|user|notes)": "workflow trace",
    r"\[(intro|abstract|results|discussion|methods)\.[a-z_\-.]+\]": "move tag left in text",
    r"→": "arrow (likely a move label) in text",
}

ABS_INTRO_ONLY_ERRORS = {
    r"does not (establish|imply|guarantee|isolate|prove)\b|do not (establish|imply|isolate)\b": "defensive disclaimer in Abstract/Intro (move to Discussion)",
    r"remains? to be (evaluated|tested|seen|explored)": "disclaimer in Abstract/Intro (move to Discussion)",
    r"\bone limitation\b|\blimitations? of (our|this)\b": "limitation in Abstract/Intro (move to Discussion)",
    r"\bleave [^.]* (for|to) future work\b": "future-work disclaimer in Abstract/Intro (move to Discussion)",
    r"\bour hypothesis is\b|\bwe take the view\b|\bwe conjecture\b": "core idea downgraded; state directly",
}

WARN_PHRASES = {
    r"\bto the best of our knowledge\b": "use only with a precisely scoped claim",
    r"\btables? \d+ (reports|shows)\b|\btab\.\s*\d+ (reports|shows)\b": "state the scientific finding first and cite the table",
    r"\bfig(ure)?\.?\s*\d+[a-z]?\s+(shows|illustrates|presents|depicts)\b": "state the scientific finding first and cite (Fig. k) at the end",
    r"\bSOTA\b|state[- ]of[- ]the[- ]art": "conference shorthand; name the concrete baselines/human benchmark in Nature style",
    r"\bvanilla\b|\bplug-and-play\b|\btrick(s)?\b": "informal ML jargon; use plain scientific language",
    r"\bin order to\b": "'to' is cleaner",
}

GENERIC_SUBHEADING = re.compile(
    r"^(main results|results|experiments?|evaluation|ablation stud(y|ies)|additional results|benchmark results|dataset \d+|task \d+|experiment \d+)$",
    re.I,
)

CAUSAL_PROOF = re.compile(
    r"\b(?:proves?|proved|proving)\s+that\b",
    re.I,
)
CAUSAL_CLAIM = re.compile(
    r"\b(?:ai|llms?|models?|systems?|algorithms?|chatbots?|automation|generative\s+ai)\s+(?:directly\s+)?(?:causes?|caused|causing)\b",
    re.I,
)
CAUSAL_DESIGN = re.compile(
    r"\b(randomi[sz]ed|rct|randomly\s+assigned|random\s+assignment|controlled\s+trial|instrumental\s+variable|difference-in-differences|regression\s+discontinuity|counterfactual\s+intervention|propensity\s+score|causal\s+identification)\b",
    re.I,
)
SUBGROUP_TOPIC = re.compile(
    r"\b(fairness|bias|disparit(?:y|ies)|inequalit(?:y|ies)|equity|subgroup|demographic|race|racial|gender|sex|age\s+group|socioeconomic|participants?|respondents?|patients?|clinicians?|annotators?|human\s+evaluators?)\b",
    re.I,
)
SAMPLE_SIZE_MARKER = re.compile(
    r"\b[nN]\s*=\s*\d[\d,]*\b|\b\d[\d,]*\s+(?:participants|patients|respondents|clinicians|raters|annotators|subjects|cases|samples|individuals|users)\b"
)
HUMAN_CLINICAL_TERMS = re.compile(
    r"\b(participants?|human\s+subjects?|patients?|clinical\s+trial|clinicians?|crowdsourc\w*|prolific|mturk|survey\s+respondents?|human\s+evaluators?|human\s+raters?)\b",
    re.I,
)
ETHICS_IRB_TERMS = re.compile(
    r"\b(irb|institutional\s+review\s+board|ethics\s+(?:committee|approval|board|statement|review)|ethical\s+approval|informed\s+consent|declaration\s+of\s+helsinki)\b",
    re.I,
)


def ngrams(s, n=6):
    w = re.findall(r"[a-z0-9]+", s.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def load_bank_ngrams():
    grams = set()
    if BANK.exists():
        for ln in BANK.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                grams |= ngrams(json.loads(ln).get("quote", ""))
    if PARAS_BANK.exists():
        for ln in PARAS_BANK.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                grams |= ngrams(json.loads(ln).get("text", ""))
    if PHRASES_BANK.exists():
        with open(PHRASES_BANK, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                grams |= ngrams(row.get("example", ""))
    return grams


def read_tex_tree(path, seen=None, root=None):
    """Recursively expand \\input and \\include directives, stripping LaTeX comments."""
    seen = seen if seen is not None else set()
    abs_path = os.path.abspath(path)
    root = root or os.path.dirname(abs_path)
    out = []
    if abs_path in seen or not os.path.exists(abs_path):
        return out
    seen.add(abs_path)
    with open(abs_path, encoding="utf-8", errors="ignore") as f:
        for i, line in enumerate(f, 1):
            code = re.sub(r"(?<!\\)%.*", "", line)
            m = re.search(r"\\(?:input|include)\{([^}]+)\}", code)
            if m:
                target = m.group(1).strip()
                p = os.path.join(root, target)
                if not p.endswith(".tex"):
                    p += ".tex"
                if not os.path.exists(p):
                    p2 = os.path.join(os.path.dirname(abs_path), target)
                    p = p2 if p2.endswith(".tex") else p2 + ".tex"
                out.append((abs_path, i, code[:m.start()]))
                out.extend(read_tex_tree(p, seen, root))
                out.append((abs_path, i, code[m.end():]))
            else:
                out.append((abs_path, i, code))
    return out


def _normalize_num_text(t):
    t = t.replace("\\%", "%").replace("~", " ").replace("\\,", "").replace("$", "")
    # Remove thousands commas inside numbers so 1,200 matches 1200
    t = re.sub(r"(?<=\d),(?=\d{3}\b)", "", t)
    return t


def _extract_abstract_headline_numbers(abs_raw):
    """Extract percentages, decimals, and sample sizes (n = X) from Abstract text."""
    clean = _normalize_num_text(sm.strip_latex(abs_raw))
    # Ignore 95% CI boilerplate token
    clean_no_ci = re.sub(r"\b95%\s*(?:CI|confidence\s+interval)", " ", clean, flags=re.I)

    found = []
    seen = set()

    # 1. Sample sizes: n = 459 / N = 900
    for m in re.finditer(r"\b[nN]\s*=\s*(\d+(?:\.\d+)?)\b", clean_no_ci):
        val = m.group(1)
        key = ("n", val)
        if key not in seen:
            seen.add(key)
            found.append(("n", val, f"n = {val}"))

    # 2. Percentages: 64.4%, 81.2%, 0.001%, 62%
    pct_spans = []
    for m in re.finditer(r"(?<![\w.])(\d+(?:\.\d+)?)\s*%", clean_no_ci):
        val = m.group(1)
        pct_spans.append(m.span())
        key = ("pct", val)
        if key not in seen:
            seen.add(key)
            found.append(("pct", val, f"{val}%"))

    # 3. Decimals (not already part of a percentage, and not P-value thresholds like P < 0.01)
    for m in re.finditer(r"(?<![\w.])(\d+\.\d+)(?![\w.%])", clean_no_ci):
        if any(s <= m.start() < e for s, e in pct_spans):
            continue
        before = clean_no_ci[max(0, m.start() - 10):m.start()]
        if re.search(r"\b[pP]\s*[<=>]\s*$", before):
            continue
        val = m.group(1)
        key = ("dec", val)
        if key not in seen:
            seen.add(key)
            found.append(("dec", val, val))

    return found


def check_manuscript(main_path):
    """Whole-manuscript LaTeX checks across recursively expanded \\input/\\include files."""
    errors, warns, notes = [], [], []
    abs_main = os.path.abspath(main_path)
    main_dir = os.path.dirname(abs_main)

    if not os.path.exists(abs_main):
        errors.append((0, f"manuscript file not found: {main_path}"))
        return errors, warns, notes

    lines = read_tex_tree(abs_main)
    full_tex = "\n".join(txt for _, _, txt in lines)

    # Isolate body after \begin{document} if present
    doc_m = re.search(r"\\begin\{document\}", full_tex)
    body = full_tex[doc_m.end():] if doc_m else full_tex
    end_m = re.search(r"\\end\{document\}", body)
    if end_m:
        body = body[:end_m.start()]

    # Locate top-level \section / \section* headings
    sections = []
    for m in re.finditer(r"\\section\*?\{([^}]+)\}", body):
        title = sm.strip_latex(m.group(1)).strip()
        sections.append((title, m.start(), m.end()))

    def find_section(pattern):
        for idx, (title, s, e) in enumerate(sections):
            if re.search(pattern, title, re.I):
                next_s = sections[idx + 1][1] if idx + 1 < len(sections) else len(body)
                return title, s, body[e:next_s]
        return None, None, ""

    _, res_pos, res_body = find_section(r"\bresults\b")
    _, met_pos, met_body = find_section(r"\bmethods\b")

    # 1. Section order: Results must precede Methods
    if res_pos is not None and met_pos is not None:
        if met_pos < res_pos:
            errors.append((0, "section order: 'Methods' appears before 'Results' (Nature requires Results before Methods)"))
    else:
        if res_pos is None:
            warns.append((0, "section order: no '\\section{Results}' heading found"))
        if met_pos is None:
            warns.append((0, "section order: no '\\section{Methods}' heading found"))

    # 2. Cross-section number consistency (Abstract vs. Results)
    abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, re.S)
    abs_raw = abs_m.group(1) if abs_m else ""
    if abs_raw and res_body:
        res_norm = _normalize_num_text(sm.strip_latex(res_body))
        for kind, val, label in _extract_abstract_headline_numbers(abs_raw):
            if kind == "pct":
                pat = rf"(?<![\w.]){re.escape(val)}\s*(?:%|percent\b)"
            else:
                pat = rf"(?<![\w.]){re.escape(val)}(?![\w.])"
            if not re.search(pat, res_norm, re.I):
                warns.append((0, f"cross-section number consistency: Abstract headline number '{label}' not found in Results"))

    # 3. Mandatory Nature declarations & Methods statistical analysis & Ethics/IRB note
    has_data_avail = bool(re.search(r"\\(?:sub)?section\*?\{[^}]*data\s+availability[^}]*\}|\bdata\s+availability\b", body, re.I))
    has_code_avail = bool(re.search(r"\\(?:sub)?section\*?\{[^}]*code\s+availability[^}]*\}|\bcode\s+availability\b", body, re.I))
    if not has_data_avail:
        errors.append((0, "mandatory declaration missing: 'Data availability' section not found"))
    if not has_code_avail:
        errors.append((0, "mandatory declaration missing: 'Code availability' section not found"))

    if met_pos is not None:
        has_stat_sub = bool(re.search(
            r"\\(?:sub|subsub)?section\*?\{[^}]*statistical\s+(?:analysis|analyses|methods|testing)[^}]*\}|"
            r"\\paragraph\*?\{[^}]*statistical\s+(?:analysis|analyses|methods)[^}]*\}",
            met_body,
            re.I,
        ))
        if not has_stat_sub:
            warns.append((0, "Methods: 'Statistical analysis' subsection is missing"))

    body_plain = sm.strip_latex(body)
    if HUMAN_CLINICAL_TERMS.search(body_plain) and not ETHICS_IRB_TERMS.search(body_plain):
        notes.append((0, "ethics reminder: human-subject or clinical study terms appear without Ethics / IRB mention; document ethics approval and consent in Methods"))

    # 4. Citation integrity (.bib lookup + Abstract citation check)
    if abs_raw and re.search(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{[^}]+\}", abs_raw):
        warns.append((0, "Abstract contains '\\cite{...}' (Nature Summary Abstracts are typically unreferenced)"))

    bib_targets = []
    for bm in re.finditer(r"\\bibliography\{([^}]+)\}", full_tex):
        for item in bm.group(1).split(","):
            name = item.strip()
            if name:
                bib_targets.append(name if name.endswith(".bib") else name + ".bib")
    for bm in re.finditer(r"\\addbibresource(?:\[[^\]]*\])?\{([^}]+)\}", full_tex):
        name = bm.group(1).strip()
        if name:
            bib_targets.append(name if name.endswith(".bib") else name + ".bib")

    bib_keys = set()
    for bt in bib_targets:
        bp = bt if os.path.isabs(bt) else os.path.join(main_dir, bt)
        if not os.path.exists(bp):
            errors.append((0, f"bibliography file not found: '{bt}' (resolved to {bp})"))
        else:
            btxt = Path(bp).read_text(encoding="utf-8", errors="ignore")
            bib_keys |= set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", btxt))

    cited_keys = []
    cited_seen = set()
    for cm in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", body):
        for k in cm.group(1).split(","):
            key = k.strip()
            if key and key not in cited_seen:
                cited_seen.add(key)
                cited_keys.append(key)

    if cited_keys:
        if not bib_targets:
            warns.append((0, f"{len(cited_keys)} citation key(s) used but no \\bibliography{{...}} found in manuscript"))
        else:
            for key in cited_keys:
                if key not in bib_keys:
                    errors.append((0, f"undefined citation key '\\cite{{{key}}}' (not found in {', '.join(bib_targets)})"))

    todos = len(re.findall(r"\[TODO|\\TODO\{", body))
    if todos:
        notes.append((0, f"{todos} [TODO] / \\TODO placeholder(s) remaining across manuscript"))

    return errors, warns, notes


def check_file(path, tier, stats, bank_g):
    raw = Path(path).read_text(encoding="utf-8")
    sec = sm.guess_section(path)
    errors, warns, notes = [], [], []

    # Check title if present in main.tex or markdown # Title
    tm = re.search(r"\\title\{([^}]+)\}", raw) or re.search(r"^#\s+(.+)$", raw, re.M)
    if tm and sec in ("abstract", "introduction") and "main" in Path(path).name.lower():
        title = sm.strip_latex(tm.group(1)).strip()
        if tier == "nature_main":
            if len(title) > 75:
                warns.append((0, f"Nature main title is {len(title)} chars (guideline <= 75)"))
            if ":" in title:
                warns.append((0, "Nature main title contains a colon (avoid colons in Nature main titles)"))
        elif len(title) > 120:
            warns.append((0, f"title is {len(title)} chars (keep concise, typically <= 95 chars)"))

    # Check Results subheadings for declarative phrasing
    if sec == "results":
        subs = re.findall(r"\\subsection\*?\{([^}]+)\}", raw) + re.findall(r"^##+\s+(.+)$", raw, re.M)
        for sh in subs:
            clean_sh = sm.strip_latex(sh).strip()
            if GENERIC_SUBHEADING.match(clean_sh) or len(clean_sh.split()) <= 2:
                warns.append((0, f"non-declarative Results subheading '{clean_sh}'; use a 5-12 word scientific takeaway"))

    text = sm.strip_latex(raw) if str(path).endswith(".tex") else raw
    has_causal_design_doc = bool(CAUSAL_DESIGN.search(text))
    lines = text.splitlines()

    # Line-by-line phrase, dash, and Responsible-AI checks
    for i, ln in enumerate(lines, 1):
        s = ln.strip()
        if not s or s.startswith("#") or s.startswith("<!--") or s.startswith("|") or s.startswith("```"):
            continue
        # Em-dash / spaced en-dash check
        if re.search(r"—|\s[–-]\s", s):
            errors.append((i, f"punctuation dash (no dashes allowed): {s[:90]}"))
        for pat, msg in ERROR_PHRASES.items():
            if re.search(pat, s, re.I):
                errors.append((i, f"{msg}: {s[:90]}"))
        if sec in ("abstract", "introduction"):
            for pat, msg in ABS_INTRO_ONLY_ERRORS.items():
                if re.search(pat, s, re.I):
                    errors.append((i, f"{msg}: {s[:90]}"))
        for pat, msg in WARN_PHRASES.items():
            if re.search(pat, s, re.I):
                warns.append((i, f"{msg}: {s[:90]}"))

        for sent in sm.split_sentences(s):
            # 'significantly' without statistical marker in same sentence
            if re.search(r"\bsignificant(ly)?\b", sent, re.I) and not sm.STAT_MARKER.search(sent) and "TODO" not in sent:
                warns.append((i, f"'significantly' without statistical test/CI in sentence: {sent[:90]}"))

            # Responsible AI: Anthropomorphism check
            anthro = sm.anthropomorphism_hits(sent)
            if anthro:
                warns.append((i, f"anthropomorphism ('{anthro[0].group()}'); use operational behavioral language or scare quotes: {sent[:90]}"))

            # Responsible AI: Causal overclaim check
            if CAUSAL_PROOF.search(sent) and not re.search(r"\bthis proves\b", sent, re.I):
                warns.append((i, f"causal/proof overclaim ('proves that'); use evidence-calibrated verb (shows/indicates): {sent[:90]}"))
            elif CAUSAL_CLAIM.search(sent) and not (CAUSAL_DESIGN.search(sent) or has_causal_design_doc):
                warns.append((i, f"causal overclaim without RCT/causal design ('{CAUSAL_CLAIM.search(sent).group()}'); soften to association or specify causal identification: {sent[:90]}"))

            # 6-gram exemplar overlap
            ov = ngrams(sent, 6) & bank_g
            if ov:
                errors.append((i, f">=6-word overlap with exemplar bank ('{next(iter(ov))}')"))

    # Corpus range checks
    paras = sm.load_paragraphs(path)
    m, _ = sm.metric(paras)
    ref_style = sm.get_ref_style(stats, tier)
    qs = ref_style.get(sec, {})

    def check_hi(key, label, fallback_hi=None):
        q = qs.get(key, {})
        hi = q.get("p90", fallback_hi)
        if hi is not None and m[key] > hi:
            warns.append((0, f"{sec}: {label} ({m[key]:.2f}; 90% of {tier} corpus <= {hi:.2f})"))

    def check_range(key, label):
        q = qs.get(key, {})
        if q and (m[key] < q["p10"] or m[key] > q["p90"]):
            warns.append((0, f"{sec}: {label} ({m[key]:.1f}; p10-p90 for {tier} is {q['p10']:.0f}-{q['p90']:.0f})"))

    if sec in ("abstract", "introduction", "discussion"):
        check_range("words", "word count outside corpus p10-p90")
    check_hi("connector_per_100w", "logical connectors per 100 words")
    check_hi("participle_tail_ratio", "trailing participial clauses (', making ...', ', enabling ...')")
    if sec in ("abstract", "introduction"):
        check_hi("numbers", "number count in prose")
    if m["sent_len_mean"] > 30:
        warns.append((0, f"{sec}: mean sentence length is high ({m['sent_len_mean']:.1f} words; target 21-26)"))
    elif m["sent_len_mean"] < 16 and m["sentences"] >= 4:
        warns.append((0, f"{sec}: mean sentence length is choppy ({m['sent_len_mean']:.1f} words; target 21-26)"))
    if m["short_run_max"] >= 3:
        warns.append((0, f"{sec}: run of {m['short_run_max']} consecutive short sentences (<=12 words)"))
    if sec == "abstract" and tier == "nature_main" and m["has_here_we"] == 0:
        warns.append((0, "abstract: Nature abstracts typically include a 'Here we ...' pivot sentence"))

    # Notes
    todos = len(re.findall(r"\[TODO|\\TODO\{", raw))
    if todos:
        notes.append((0, f"{todos} [TODO] placeholder(s) remaining"))
    if sec == "results" and m["stat_marker_count"] == 0 and m["words"] > 200:
        notes.append((0, "results: no statistical markers (P value, 95% CI, test name) detected; verify rigor"))
    if SUBGROUP_TOPIC.search(text) and not SAMPLE_SIZE_MARKER.search(text) and m["words"] >= 80:
        notes.append((0, "subgroup/sample-size reminder: fairness, demographic, or human-subject terms appear without explicit sample size (n = ...); report subgroup n and uncertainty"))

    return errors, warns, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*", help="Single-section draft files (.tex, .md, .txt)")
    ap.add_argument("--manuscript", help="Whole-manuscript main.tex (recursively expands \\input/\\include)")
    ap.add_argument("--tier", choices=["all", "nature_main", "nature_portfolio"], default="all",
                    help="Optional corpus tier filter (default: all unified corpus)")
    args = ap.parse_args()

    if not args.files and not args.manuscript:
        ap.error("provide at least one FILE or --manuscript <main.tex>")

    total_err = 0

    if args.manuscript:
        errs, warns, notes = check_manuscript(args.manuscript)
        total_err += len(errs)
        print(f"=== MANUSCRIPT {args.manuscript} ({len(errs)} ERROR, {len(warns)} WARN, {len(notes)} NOTE) ===")
        for ln, msg in errs:
            print(f"ERROR line {ln}: {msg}")
        for ln, msg in warns:
            print(f"WARN  line {ln}: {msg}")
        for ln, msg in notes:
            print(f"NOTE  line {ln}: {msg}")

    if args.files:
        stats = json.loads(STATS.read_text(encoding="utf-8"))
        bank_g = load_bank_ngrams()
        for fp in args.files:
            errs, warns, notes = check_file(fp, args.tier, stats, bank_g)
            total_err += len(errs)
            print(f"=== {fp} ({len(errs)} ERROR, {len(warns)} WARN, {len(notes)} NOTE) ===")
            for ln, msg in errs:
                print(f"ERROR line {ln}: {msg}")
            for ln, msg in warns:
                print(f"WARN  line {ln}: {msg}")
            for ln, msg in notes:
                print(f"NOTE  line {ln}: {msg}")

    sys.exit(1 if total_err else 0)


if __name__ == "__main__":
    main()
