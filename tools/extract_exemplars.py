#!/usr/bin/env python3
"""Extract verbatim sentence moves, paragraph exemplars (with paragraph-specific Chinese
why_good critiques), and phrasebank from the 67 training papers in parsed_corpus.json
(strictly excluding the 5 held-out eval papers).
"""
import csv
import json
import re
from pathlib import Path

CACHE = Path("/Users/river/.gemini/antigravity/brain/cab1889f-cdf4-4e66-8356-88cc43565f14/scratch/nature_rai_xml/parsed_corpus.json")
OUT_DIR = Path("/Users/river/Documents/Projects/tmp/Nature-Paper-Writing-Skill/skills/nature-paper-writing/references/exemplars")
OUT_DIR.mkdir(parents=True, exist_ok=True)

data = json.loads(CACHE.read_text(encoding="utf-8"))
train = [p for p in data if p["split"] == "train"]
eval_papers = [p for p in data if p["split"] == "eval"]
eval_pmcids = {p["pmcid"] for p in eval_papers}
eval_names = {p["short_name"] for p in eval_papers}
assert len(train) >= 65 and len(eval_pmcids) == 5, (len(train), len(eval_pmcids))

ARTIFACT_PAT = re.compile(r'[,;–—]\s*[.,;:]|\[\s*\]|\(\s*\)|(?<!\.)\.\.(?!\.)')


def split_sents(p):
    prot = p
    for pat in [r'\b(?:e\.g\.|i\.e\.|w\.r\.t\.|i\.i\.d\.|s\.d\.|s\.e\.m\.|U\.S\.|U\.K\.)', r'\bet al\.',
                r'\b(?:Fig|Figs|Tab|Eq|Eqs|Sec|cf|vs|etc|resp|approx|Dr|Prof|No|St)\.', r'(?<=\d)\.(?=\d)']:
        prot = re.sub(pat, lambda m: m.group().replace('.', '\uE000'), prot, flags=re.I)
    out, start = [], 0
    for m in re.finditer(r'[.!?][”’"\)\]]*(?=\s|$)', prot):
        out.append(p[start:m.end()].strip())
        start = m.end()
    if p[start:].strip():
        out.append(p[start:].strip())
    return [s for s in out if len(s.split()) >= 8]


def clean_quote(s):
    s = re.sub(r'\s+', ' ', s).strip()
    # Final safety guard against any XML artifact
    s = re.sub(r'\(\s*[,;–—\-\s]*\)', '', s)
    s = re.sub(r'\[\s*[,;–—\-\s]*\]', '', s)
    s = re.sub(r'([A-Za-z0-9\)\]”’"])\s*[,;–—-]+\s*([.,;:!?])', r'\1\2', s)
    s = re.sub(r'([.!?])\s*[,;–—-]+(?=\s|$)', r'\1', s)
    s = re.sub(r'(?<!\.)\.\.(?!\.)', '.', s)
    s = re.sub(r'\s+([.,;:!?])', r'\1', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def has_math_or_artifact(s):
    if ARTIFACT_PAT.search(s):
        return True
    if '$$' in s or '\\begin' in s or '\\frac' in s or '\\Delta' in s:
        return True
    return False


moves = []
mid = 1


def add_move(move, section, quote, p):
    global mid
    q = clean_quote(quote)
    if len(q) < 40 or len(q) > 520 or has_math_or_artifact(q):
        return
    if any(m["quote"] == q for m in moves):
        return
    moves.append({
        "id": f"R{mid:03d}",
        "move": move,
        "section": section,
        "quote": q,
        "paper": p["short_name"],
        "journal": p["journal"],
        "year": p["year"],
        "paper_type": p["paper_type"],
        "motivation_type": p["motivation_type"],
    })
    mid += 1


# 1. Extract sentence-level moves from the 67 training papers
for p in train:
    if p["abstract_paras"]:
        abs_sents = [s for para in p["abstract_paras"] for s in split_sents(para)]
        if abs_sents:
            s0 = abs_sents[0]
            if re.match(r'^(Here,?\s+we|We\s+(present|introduce|develop|report|show|demonstrate|investigate|examine|audit|evaluate))', s0, re.I):
                add_move("abstract.open.direct", "abstract", s0, p)
            elif re.search(r'\b(however|despite|challenge|remain|limited|fail|lack|unclear|risk|bias|hallucinat|disparit|vulnerab)\b', s0, re.I):
                add_move("abstract.open.gap", "abstract", s0, p)
            else:
                add_move("abstract.open.context", "abstract", s0, p)
            for s in abs_sents[1:]:
                if re.search(r'\bhere,?\s+we\s+(show|present|introduce|demonstrate|report|develop|propose|evaluate|investigate|examine|test|find|describe|audit|quantify|analyse|analyze)\b', s, re.I):
                    add_move("abstract.here_we", "abstract", s, p)
                elif re.search(r'\b(however|yet|despite|remains?\s+(unclear|challenging|unknown|limited)|lack\s+the|struggle\s+to|vulnerable\s+to)\b', s, re.I):
                    add_move("abstract.gap", "abstract", s, p)
            if len(abs_sents) >= 3:
                slast = abs_sents[-1]
                if re.search(r'\b(suggest|highlight|demonstrate|pave|implicat|potential|foundation|framework|pathway|underscor|future|clinical|societal|policy|governance|mitigat|safeguard|fairness|safety|trust|oversight)\b', slast, re.I):
                    add_move("abstract.significance", "abstract", slast, p)

    intro_sents = [s for para in p["intro_paras"][:6] for s in split_sents(para)]
    for i, s in enumerate(intro_sents):
        if i == 0:
            add_move("intro.broad_context", "introduction", s, p)
        if re.search(r'\b(however|nevertheless|nonetheless|yet),?\s+[^.]{15,}(limit|fail|lack|struggle|challenge|unclear|unknown|risk|hallucinat|bias|unfair|disparit|misinform|vulnerab|privacy|harm|misalign)', s, re.I):
            add_move("intro.gap.limitation", "introduction", s, p)
        if re.search(r'\b(remains?\s+(an\s+open|unclear|unknown|elusive|poorly\s+understood)|raises?\s+(the\s+question|concerns)|whether\s+(large\s+language\s+models|AI|artificial\s+intelligence|algorithms))\b', s, re.I):
            add_move("intro.question", "introduction", s, p)
        if re.search(r'\bhere,?\s+we\s+(show|present|introduce|demonstrate|report|develop|propose|evaluate|investigate|examine|test|address|audit|quantify)\b', s, re.I):
            add_move("intro.here_we", "introduction", s, p)
        if re.search(r'\b(in\s+contrast\s+to|unlike\s+(previous|prior|existing|traditional|conventional))\b', s, re.I):
            add_move("intro.contrast", "introduction", s, p)

    for sh in p["results_subheadings"][:4]:
        if 4 <= len(sh.split()) <= 18 and not sh.lower().startswith(('table', 'fig', 'extended', 'supplementary', 'overview', 'experimental setup', 'overall results')):
            add_move("results.subheading", "results", sh, p)

    res_sents = [s for para in p["results_paras"][:14] for s in split_sents(para)]
    added_stat = 0
    for s in res_sents:
        if added_stat < 2 and re.search(r'\b([pP]\s*[<=>≤≥]\s*0?\.\d+|95%\s*CI|outperform|surpass|reduced|increased|higher|lower)\b', s):
            if re.search(r'Fig\.\s*\d', s) and re.search(r'\d', s):
                add_move("results.claim_with_stats", "results", s, p)
                added_stat += 1

    disc_sents = [s for para in p["discussion_paras"][:10] for s in split_sents(para)]
    added_lim = 0
    added_imp = 0
    added_eth = 0
    for s in disc_sents:
        if added_lim < 1 and re.search(r'\b(limitation|caveat|important\s+to\s+note|should\s+be\s+interpreted|future\s+work|further\s+research\s+is\s+needed)\b', s, re.I):
            add_move("discussion.limitation", "discussion", s, p)
            added_lim += 1
        elif added_eth < 1 and re.search(r'\b(governance|regulatory|policy|oversight|safeguard|ethical|societal|accountability|transparency|disparit|equity)\b', s, re.I):
            add_move("discussion.governance_ethics", "discussion", s, p)
            added_eth += 1
        elif added_imp < 1 and re.search(r'\b(taken\s+together|overall|our\s+findings\s+(demonstrate|suggest|highlight|show|reveal)|broader\s+implications)\b', s, re.I):
            add_move("discussion.implication", "discussion", s, p)
            added_imp += 1

    if p["methods_paras"]:
        ms = split_sents(p["methods_paras"][0])
        if ms:
            add_move("methods.opener", "methods", ms[0], p)

# Balance moves (~12-14 per category -> ~180+ total, ensuring R1-R7 diversity)
by_move = {}
for m in moves:
    by_move.setdefault(m["move"], []).append(m)

balanced_moves = []
for mv, items in sorted(by_move.items()):
    items.sort(key=lambda x: (0 if x["journal"] == "Nature" else 1, -x["year"], x["paper"]))
    chosen = []
    seen_types = set()
    # Pass 1: maximize R1-R7 type coverage
    for it in items:
        if it["paper_type"] not in seen_types and len(chosen) < 14:
            chosen.append(it)
            seen_types.add(it["paper_type"])
    # Pass 2: fill up to 13
    for it in items:
        if it not in chosen and len(chosen) < 13:
            chosen.append(it)
    balanced_moves.extend(chosen)

for i, m in enumerate(balanced_moves, 1):
    m["id"] = f"R{i:03d}"

with open(OUT_DIR / "moves.jsonl", "w", encoding="utf-8") as f:
    for m in balanced_moves:
        f.write(json.dumps(m, ensure_ascii=False) + "\n")


# 2. Tailored, paragraph-specific Chinese why_good generator (never generic boilerplate)
TYPE_LABELS = {
    "R1": "AI 安全与可靠性",
    "R2": "AI 公平与不平等",
    "R3": "说服/虚假信息与认知风险",
    "R4": "人机交互与认知代理",
    "R5": "AI 治理与隐私合规",
    "R6": "临床与高风险社会审计",
    "R7": "负责任 AI 基准与资源",
}


def build_tailored_why_good(func, text, p):
    sents = split_sents(text)
    n_sents = len(sents)
    wc = len(text.split())
    tlabel = TYPE_LABELS.get(p["paper_type"], p["paper_type"])

    # Detect concrete rhetorical & empirical features inside THIS paragraph
    feats = []
    has_here_we = bool(re.search(r'\bhere,?\s+we\b', text, re.I))
    has_contrast = bool(re.search(r'\b(however|yet|despite|whereas|in contrast|unlike|rather than)\b', text, re.I))
    has_pval = bool(re.search(r'\b[pP]\s*[<=>≤≥]\s*0?\.\d+', text))
    has_ci = bool(re.search(r'95%\s*CI|confidence interval', text, re.I))
    has_fig = bool(re.search(r'Fig\.\s*\d', text))
    pcts = re.findall(r'\d+(?:\.\d+)?%', text)
    nums = re.findall(r'\b\d{1,3}(?:,\d{3})+\b|\bn\s*=\s*\d[\d,]*', text, re.I)
    has_rct = bool(re.search(r'\b(randomi[sz]ed|preregistered|causal|counterfactual|controlled|experiment|trial)\b', text, re.I))
    has_subgroup = bool(re.search(r'\b(gender|age|race|racial|ethnic|ancestr|demographic|subgroup|women|men|intersectional|socioeconomic|minority|underrepresent)\b', text, re.I))
    has_safety = bool(re.search(r'\b(hallucinat|sycophanc|collapse|misalign|poison|adversarial|jailbreak|vulnerab|unreliab|dishonest)\b', text, re.I))
    has_gov = bool(re.search(r'\b(privacy|unlearn|watermark|copyright|audit|regulat|governance|policy|oversight|IRB|ethics|safeguard)\b', text, re.I))
    has_human = bool(re.search(r'\b(human|participant|clinician|physician|patient|user|public|radiologist|annotator)\b', text, re.I))

    if has_here_we:
        feats.append("以“Here we”显式锚定本文核心发现")
    if has_contrast:
        feats.append("借转折词（However/Yet/Unlike）制造清晰张力")
    if has_pval and has_ci:
        feats.append("同时给出 P 值与 95% CI 双重统计背书")
    elif has_pval:
        feats.append("嵌入精确 P 值支撑量化差异")
    elif has_ci:
        feats.append("附带 95% 置信区间标定效应不确定性")
    if pcts:
        feats.append(f"用具体百分比（如 {pcts[0]}）替代空泛程度副词")
    elif nums:
        feats.append(f"点明具体样本/规模（{nums[0]}）增强说服力")
    if has_fig:
        feats.append("在句尾自然挂载 Fig. 编号而非用“Fig. X shows”开头")
    if has_rct:
        feats.append("强调随机对照/反事实或预注册设计以确立因果推断")
    if has_subgroup:
        feats.append("落实到具体人口学/亚组维度而非泛谈“公平性”")
    if has_safety:
        feats.append("直接点出具体失效机制或安全风险类型")
    if has_gov:
        feats.append("把技术指标直接落回隐私、审计或治理合规含义")
    if has_human and func not in ("methods_setup",):
        feats.append("引入人类基线或真实受试者视角建立跨学科相关性")

    # Select top 2-3 most informative features for this specific paragraph
    top_feats = "，".join(feats[:3]) if feats else "信息密度紧实、句式克制且无空泛套话"

    # Opening move summary from actual first sentence
    first_w = " ".join(sents[0].split()[:7]) if sents else ""
    prefix = f"《{p['short_name']}》（{p['journal']} {p['year']}，{p['paper_type']} {tlabel}，{wc}词/{n_sents}句）"

    if func == "abstract_summary":
        return f"{prefix}单段摘要：{top_feats}；首句从“{first_w}…”切入，在有限字数内完成背景→缺口→发现→社会/领域意义的闭环。"
    if func == "broad_context":
        return f"{prefix}引言首段：开篇以“{first_w}…”直指{tlabel}的现实背景与公共关切，{top_feats}，避免“近年来 AI 发展迅速”式套话。"
    if func == "gap":
        return f"{prefix}引言缺口段：承接前文进展后迅速转向机制性瓶颈，{top_feats}，把“为什么现有做法不够”写到可验证层面。"
    if func == "here_we":
        return f"{prefix}引言收束段：{top_feats}；用研究设计与关键结果收束引言，自然过渡到 Results 叙事。"
    if func == "results_claim":
        return f"{prefix}结果论证段：首句“{first_w}…”结论先行，随后{top_feats}，体现 Nature 系“先科学主张、后统计与图表证据”的写法。"
    if func == "discussion_implication":
        return f"{prefix}讨论首段：跳出具体基准数字提炼跨学科与社会含义，{top_feats}，不机械复述摘要。"
    if func == "discussion_limitation":
        return f"{prefix}局限与边界段：主动且克制地界定外推边界与现实风险，{top_feats}，符合 Nature 审稿对负责任 AI 透明披露的要求。"
    return f"{prefix}Methods 设定段：文末方法首段直接给出任务/样本/协议框架，{top_feats}，保证可复现性与审计透明度。"


# 3. Extract paragraph-level exemplars (~72-80 paragraphs across 8 functions and R1-R7)
paragraphs = []
pid = 1


def add_para(func, section, text, p):
    global pid
    t = clean_quote(text)
    wc = len(t.split())
    if wc < 45 or wc > 290 or has_math_or_artifact(t):
        return
    if any(x["text"] == t for x in paragraphs):
        return
    paragraphs.append({
        "id": f"P{pid:03d}",
        "function": func,
        "section": section,
        "paper": p["short_name"],
        "journal": p["journal"],
        "year": p["year"],
        "paper_type": p["paper_type"],
        "motivation_type": p["motivation_type"],
        "text": t,
        "why_good": build_tailored_why_good(func, t, p),
    })
    pid += 1


for p in sorted(train, key=lambda x: (0 if x["journal"] == "Nature" else 1, -x["year"], x["short_name"])):
    if p["abstract_paras"]:
        full_abs = " ".join(p["abstract_paras"])
        if 120 <= len(full_abs.split()) <= 265:
            add_para("abstract_summary", "abstract", full_abs, p)
    if p["intro_paras"]:
        add_para("broad_context", "introduction", p["intro_paras"][0], p)
    for para in p["intro_paras"][1:6]:
        if re.search(r'\bhere,?\s+we\b', para, re.I):
            add_para("here_we", "introduction", para, p)
        elif re.search(r'\b(however|despite|remains?\s+unclear|challenge|limit|fail|risk|bias|hallucinat|disparit)\b', para, re.I):
            add_para("gap", "introduction", para, p)
    for para in p["results_paras"][:10]:
        if re.search(r'Fig\.\s*\d', para) and re.search(r'\b([pP]\s*[<=>≤≥]|95%\s*CI|%|\d+\.\d+)\b', para):
            add_para("results_claim", "results", para, p)
            break
    if p["discussion_paras"]:
        add_para("discussion_implication", "discussion", p["discussion_paras"][0], p)
        for para in p["discussion_paras"][1:]:
            if re.search(r'\b(limitation|caveat|ethical|safety|bias|future\s+work|governance|privacy|misuse)\b', para, re.I):
                add_para("discussion_limitation", "discussion", para, p)
                break
    if p["methods_paras"]:
        add_para("methods_setup", "methods", p["methods_paras"][0], p)

# Balance paragraphs per function (up to 10 each -> ~75-80 total, ensuring all R1-R7 represented)
by_func = {}
for x in paragraphs:
    by_func.setdefault(x["function"], []).append(x)

balanced_paras = []
for fn, items in sorted(by_func.items()):
    seen_types = set()
    chosen = []
    for it in items:
        if it["paper_type"] not in seen_types and len(chosen) < 10:
            chosen.append(it)
            seen_types.add(it["paper_type"])
    for it in items:
        if it not in chosen and len(chosen) < 10:
            chosen.append(it)
    balanced_paras.extend(chosen)

for i, x in enumerate(balanced_paras, 1):
    x["id"] = f"P{i:03d}"

with open(OUT_DIR / "paragraphs.jsonl", "w", encoding="utf-8") as f:
    for x in balanced_paras:
        f.write(json.dumps(x, ensure_ascii=False) + "\n")

# 4. Phrasebank CSV
FRAME_MAP = {
    "abstract.here_we": "Here we [show/demonstrate/audit] that [AI system/condition] [causes/reveals/mitigates what] ...",
    "abstract.open.context": "[AI systems / Algorithmic platforms] are increasingly deployed in [high-stakes domain], shaping [societal outcome].",
    "abstract.open.direct": "Here we [evaluate/audit/present] [system/dataset/framework] to assess [safety/fairness/societal risk].",
    "abstract.open.gap": "Despite rapid adoption of [AI systems], [bias/hallucination/privacy/epistemic risk] remains poorly understood.",
    "abstract.gap": "However, [existing models/audits] [fail/amplify disparity/remain vulnerable] because [mechanism].",
    "abstract.significance": "Together, these findings highlight the need for [mitigation/governance/oversight] to ensure [safe and equitable AI].",
    "intro.broad_context": "[Generative AI / Algorithmic systems] are transforming [societal/clinical/information domain], raising questions about [risk].",
    "intro.gap.limitation": "However, [specific failure mode or disparity] persists under [real-world condition], threatening [affected group/domain].",
    "intro.question": "Yet it remains unclear whether [AI systems] [produce/amplify/mitigate] [societal or safety effect].",
    "intro.here_we": "Here we [investigate/audit/address this gap] by [experimental/causal design], showing that [main finding].",
    "intro.contrast": "Unlike previous studies that [narrow benchmark/static setting], we [real-world/causal/subgroup design].",
    "results.subheading": "[Declarative scientific finding naming the AI risk, disparity, or mitigation effect]",
    "results.claim_with_stats": "[Condition/Group] exhibited [effect size] ([95% CI ...], [P < ...]; Fig. k).",
    "discussion.implication": "Our findings demonstrate that [broader scientific and societal takeaway beyond benchmark scores].",
    "discussion.governance_ethics": "These results carry direct implications for [AI governance, auditing standards, or regulatory safeguards].",
    "discussion.limitation": "Several limitations should be considered when interpreting [our findings / generalizability across models or populations].",
    "methods.opener": "To evaluate [phenomenon/disparity/safety risk], we [cohort/preregistered protocol/model snapshot].",
}

phrase_rows = []
for m in balanced_moves:
    mv = m["move"]
    func = mv.split(".")[0] + "_" + mv.split(".")[1] if "." in mv else mv
    frame = FRAME_MAP.get(mv, "[Section-specific structural opening]")
    phrase_rows.append([func, mv, frame, m["quote"], f"{m['paper']} ({m['journal']} {m['year']})"])

with open(OUT_DIR / "phrasebank.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["function", "move", "frame", "example", "source"])
    w.writerows(phrase_rows)

# 5. Strict verification assertions: ZERO eval leakage and ZERO punctuation artifacts
for m in balanced_moves:
    assert m["paper"] not in eval_names, f"LEAK in moves: {m['paper']}"
    assert not ARTIFACT_PAT.search(m["quote"]), f"ARTIFACT in move {m['id']}: {m['quote']}"
for x in balanced_paras:
    assert x["paper"] not in eval_names, f"LEAK in paragraphs: {x['paper']}"
    assert not ARTIFACT_PAT.search(x["text"]), f"ARTIFACT in para {x['id']}: {x['text']}"

print(f"SUCCESS: Wrote {len(balanced_moves)} moves, {len(balanced_paras)} paragraphs, {len(phrase_rows)} phrasebank rows.")
print("Move categories:", {k: sum(1 for m in balanced_moves if m['move'] == k) for k in sorted({m['move'] for m in balanced_moves})})
print("Paragraph functions:", {k: sum(1 for x in balanced_paras if x['function'] == k) for k in sorted({x['function'] for x in balanced_paras})})
print("Paragraph paper types:", {k: sum(1 for x in balanced_paras if x['paper_type'] == k) for k in sorted({x['paper_type'] for x in balanced_paras})})
