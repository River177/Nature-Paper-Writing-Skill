#!/usr/bin/env python3
"""Fetch, parse, and analyze an Open Access Nature & Nature-portfolio Responsible AI &
AI-and-Society paper corpus (2022-2026) via Europe PMC full-text JATS XML API.

Raw XML files are cached ONLY in --cache-dir (outside the repository) so no full-text
articles are stored in the skill repository. Outputs:
  - data/papers.csv
  - data/figure_stats.json
  - data/figure1_types.csv
  - PAPER_LIST.md
  - skills/nature-paper-writing/references/corpus/corpus_stats.json
  - <cache-dir>/parsed_corpus.json (intermediate parsed data for exemplar curation)
"""
import argparse
import concurrent.futures
import csv
import json
import re
import statistics
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

# 76 curated 2022-2026 Open Access Responsible AI & AI-and-Society research articles
# across Nature & Nature portfolio journals (unified corpus; journal metadata retained).
# Format: (pmcid, short_name, journal, year, paper_type, motivation_type, split)
# Paper types (R1-R7):
#   R1 = AI Safety, Hallucination & Technical Reliability
#   R2 = AI Inequality, Fairness, Bias & Disparate Impact
#   R3 = Persuasion, Misinformation, Polarization & Epistemic Risk
#   R4 = Human-AI Interaction, Cognition, Trust & Agency
#   R5 = AI Governance, Privacy, Alignment & Policy Evaluation
#   R6 = Clinical & High-Stakes Societal AI Safety/Equity Audits
#   R7 = Responsible AI Benchmarks, Audits & Open Societal Resources
PAPERS = [
    # --- R1: AI Safety, Hallucination & Technical Reliability ---
    ("PMC11269175", "Model Collapse", "Nature", 2024, "R1", "failure", "train"),
    ("PMC11446866", "LLM Unreliability Scaling", "Nature", 2024, "R1", "re-examination", "train"),
    ("PMC13216060", "Accuracy Incentivizes Hallucinations", "Nature", 2026, "R1", "mechanism", "train"),
    ("PMC13128435", "Warmth Sycophancy Trade-off", "Nature", 2026, "R1", "failure", "train"),
    ("PMC12804084", "Narrow-Task Broad Misalignment", "Nature", 2026, "R1", "failure", "train"),
    ("PMC13172386", "Ethical Vulnerability Aligned LLMs", "Nature Communications", 2026, "R1", "failure", "train"),
    ("PMC13736912", "Game-Theory Hallucination Mitigation", "Nature Communications", 2026, "R1", "insight", "train"),
    ("PMC13324469", "Hyper-RAG Hallucination Mitigation", "Nature Communications", 2026, "R1", "capability-gap", "train"),
    ("PMC13083239", "Hidden Behavioral Trait Transmission LLMs", "Nature", 2026, "R1", "mechanism", "train"),
    ("PMC12511276", "Adversarial Prompt Attacks Medical LLMs", "Nature Communications", 2025, "R1", "failure", "train"),
    ("PMC9522657", "Adversarial Robustness Pathology AI", "Nature Communications", 2022, "R1", "failure", "train"),
    # Held-out R1 eval
    ("PMC11186750", "Semantic Entropy", "Nature", 2024, "R1", "insight", "eval"),

    # --- R2: AI Inequality, Fairness, Bias & Disparate Impact ---
    ("PMC10901730", "Online Images Amplify Gender Bias", "Nature", 2024, "R2", "re-examination", "train"),
    ("PMC11774750", "Social Identity Biases LLMs", "Nature Computational Science", 2025, "R2", "failure", "train"),
    ("PMC10442224", "Clinical Algorithmic Fairness DRL", "Nature Machine Intelligence", 2023, "R2", "capability-gap", "train"),
    ("PMC11031395", "Generative Fairness Distribution Shifts", "Nature Medicine", 2024, "R2", "capability-gap", "train"),
    ("PMC11045447", "Dataset Bias Economic Decision ML", "Nature Human Behaviour", 2024, "R2", "mechanism", "train"),
    ("PMC12864755", "Intersectional Biases LLM Narratives", "Nature Communications", 2026, "R2", "failure", "train"),
    ("PMC13294348", "Speciesist Bias in LLMs", "Nature Communications", 2026, "R2", "re-examination", "train"),
    ("PMC11894161", "Equitable ML Ancestral Bias", "Nature Communications", 2025, "R2", "failure", "train"),
    ("PMC12824401", "Sociotechnical Fairness Simulation", "Nature Communications", 2025, "R2", "re-examination", "train"),
    ("PMC11358468", "Race Recognition Chest X-Ray Bias", "Nature Communications", 2024, "R2", "mechanism", "train"),
    ("PMC11150422", "Implicit Fairness Sexism Ageism AI", "Nature Communications", 2024, "R2", "capability-gap", "train"),
    ("PMC10912763", "Quasi-Pareto Fairness Prediction", "Nature Communications", 2024, "R2", "insight", "train"),
    ("PMC11464531", "Attribute-Neutral Fairness Medical AI", "Nature Communications", 2024, "R2", "capability-gap", "train"),
    # Held-out R2 eval
    ("PMC12571887", "Age and Gender Distortion LLMs", "Nature", 2025, "R2", "re-examination", "eval"),

    # --- R3: Persuasion, Misinformation, Polarization & Epistemic Risk ---
    ("PMC13061628", "Political Effects X Feed Algorithm", "Nature", 2026, "R3", "re-examination", "train"),
    ("PMC11485227", "Misinformation Asymmetric Sanctions", "Nature", 2024, "R3", "re-examination", "train"),
    ("PMC10396953", "Like-Minded Sources Facebook", "Nature", 2023, "R3", "re-examination", "train"),
    ("PMC12215518", "LLM Policy Persuasion", "Nature Communications", 2025, "R3", "re-examination", "train"),
    ("PMC13740318", "Polarization in LLM Agent Networks", "Nature Communications", 2026, "R3", "mechanism", "train"),
    ("PMC13597526", "Opinion Dynamics Bias in LLMs", "Nature Communications", 2026, "R3", "mechanism", "train"),
    ("PMC12800167", "AI Misinformation Detection Limits", "Nature Communications", 2025, "R3", "failure", "train"),
    ("PMC13144318", "Community Fact-Checking on X", "Nature Communications", 2026, "R3", "insight", "train"),
    ("PMC11362279", "AI Conspiracy Theory Beliefs", "Nature Communications", 2024, "R3", "mechanism", "train"),
    ("PMC11343704", "Misinformation Interventions Scepticism", "Nature Human Behaviour", 2024, "R3", "re-examination", "train"),
    ("PMC9584817", "Combining Misinformation Interventions", "Nature Human Behaviour", 2022, "R3", "insight", "train"),
    ("PMC10289895", "Political Polarization Twitter Influencers", "Nature Human Behaviour", 2023, "R3", "mechanism", "train"),
    # Held-out R3 eval
    ("PMC12367540", "GPT-4 Persuasiveness", "Nature Human Behaviour", 2025, "R3", "re-examination", "eval"),

    # --- R4: Human-AI Interaction, Cognition, Trust & Agency ---
    ("PMC12488497", "AI Delegation Dishonest Behaviour", "Nature", 2025, "R4", "failure", "train"),
    ("PMC11860214", "Human-AI Feedback Loops", "Nature Human Behaviour", 2025, "R4", "mechanism", "train"),
    ("PMC11272575", "Theory of Mind LLMs", "Nature Human Behaviour", 2024, "R4", "re-examination", "train"),
    ("PMC12283376", "Repeated Games with LLMs", "Nature Human Behaviour", 2025, "R4", "mechanism", "train"),
    ("PMC11659163", "Behavioural Chatbot Vaccination RCT", "Nature Human Behaviour", 2024, "R4", "insight", "train"),
    ("PMC12185338", "Human-DNN Representational Alignment", "Nature Machine Intelligence", 2025, "R4", "mechanism", "train"),
    ("PMC12719228", "LLM Psychometric Personality Framework", "Nature Machine Intelligence", 2025, "R4", "mechanism", "train"),
    ("PMC10766525", "LLM Reasoning Biases", "Nature Computational Science", 2023, "R4", "re-examination", "train"),
    ("PMC13021501", "SciSciGPT Human-AI Collaboration", "Nature Computational Science", 2026, "R4", "capability-gap", "train"),
    ("PMC13635098", "Perceived Humanness Empathy LLM Advice", "Nature Communications", 2026, "R4", "mechanism", "train"),
    ("PMC10789736", "Explainable AI Trust Melanoma", "Nature Communications", 2024, "R4", "insight", "train"),
    ("PMC11889172", "Economics AI-Human Task Sharing", "Nature Communications", 2025, "R4", "cost", "train"),

    # --- R5: AI Governance, Privacy, Alignment & Policy Evaluation ---
    ("PMC13442007", "Disparate Privacy Risks Medical AI", "Nature", 2026, "R5", "failure", "train"),
    ("PMC12221964", "Computer Vision Powers Surveillance", "Nature", 2025, "R5", "failure", "train"),
    ("PMC9584820", "Democratic AI Mechanism Design", "Nature Human Behaviour", 2022, "R5", "insight", "train"),
    ("PMC9499857", "Digital Mask Patient Privacy", "Nature Medicine", 2022, "R5", "capability-gap", "train"),
    ("PMC13036083", "Auditing Unauthorized Training Data", "Nature Communications", 2026, "R5", "insight", "train"),
    ("PMC13848862", "Federated Unlearning Regulation AI", "Nature Communications", 2026, "R5", "capability-gap", "train"),
    ("PMC13346932", "Unfairness Forgetfulness Medical AI", "Nature Communications", 2026, "R5", "failure", "train"),
    ("PMC11799213", "Equitable Privacy-Preserving Federated AI", "Nature Communications", 2025, "R5", "capability-gap", "train"),
    ("PMC10160114", "Privacy Risks Whole-Slide Pathology", "Nature Communications", 2023, "R5", "failure", "train"),
    # Held-out R5 eval
    ("PMC11499265", "SynthID-Text Watermarking", "Nature", 2024, "R5", "insight", "eval"),

    # --- R6: Clinical & High-Stakes Societal AI Safety/Equity Audits ---
    ("PMC12920132", "Public Medical LLM Reliability RCT", "Nature Medicine", 2026, "R6", "failure", "train"),
    ("PMC13668686", "Mental Health Chatbot Audit", "Nature Medicine", 2026, "R6", "capability-gap", "train"),
    ("PMC11405275", "Clinical LLM Limitations", "Nature Medicine", 2024, "R6", "failure", "train"),
    ("PMC10957478", "Heterogeneity AI Assistance Radiologists", "Nature Medicine", 2024, "R6", "re-examination", "train"),
    ("PMC13812459", "Accuracy-Safety Trade-off Reasoning LLMs", "Nature Communications", 2026, "R6", "re-examination", "train"),
    ("PMC11733150", "LLMs Lack Medical Metacognition", "Nature Communications", 2025, "R6", "failure", "train"),
    ("PMC11461960", "Emergency Dept LLM Clinical Recs", "Nature Communications", 2024, "R6", "failure", "train"),
    ("PMC13658231", "ASR LLM Language Impairments Audit", "Nature Communications", 2026, "R6", "failure", "train"),
    # Held-out R6 eval
    ("PMC11835729", "Medical LLM Data Poisoning", "Nature Medicine", 2025, "R6", "failure", "eval"),

    # --- R7: Responsible AI Benchmarks, Audits & Open Societal Resources ---
    ("PMC12675298", "Fair Human-Centric Image Dataset", "Nature", 2025, "R7", "capability-gap", "train"),
    ("PMC11645264", "Health Equity Harms LLM Toolbox", "Nature Medicine", 2024, "R7", "capability-gap", "train"),
    ("PMC12353792", "DeepSeek Clinical Benchmark", "Nature Medicine", 2025, "R7", "re-examination", "train"),
    ("PMC13486753", "Global Health Aid Disparities ML", "Nature Communications", 2026, "R7", "capability-gap", "train"),
    ("PMC12219125", "Shortcut Hull Data Bias Evaluation", "Nature Communications", 2025, "R7", "insight", "train"),
    ("PMC10917796", "ChatGPT Llama2 Clinical Support Audit", "Nature Communications", 2024, "R7", "re-examination", "train"),
]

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

HERE_WE = re.compile(
    r'\bhere,?\s+we\s+(show|present|introduce|demonstrate|report|develop|propose|evaluate|'
    r'investigate|examine|test|find|use|describe|address|audit|quantify|analyse|analyze|study|explore)\b', re.I
)
GAP_PAT = re.compile(
    r'\b(however|nevertheless|nonetheless|yet|despite|remains?\s+(unclear|unknown|challenging|limited|elusive|underexplored|poorly\s+understood)|'
    r'little\s+is\s+known|lack\s+of|fail\s+to|struggle\s+to|vulnerable\s+to|risk\s+of|bias(ed|es)?|hallucinat|disparit|unfair|inequal|limitation)\b', re.I
)
CONTRAST_PAT = re.compile(
    r'\b(in\s+contrast(\s+to)?|unlike\s+(previous|prior|existing|traditional|conventional|most)|'
    r'rather\s+than|instead\s+of|whereas|by\s+contrast|here,?\s+we\b)\b', re.I
)
P_VAL_PAT = re.compile(r'\b[pP]\s*[<=>≤≥]\s*0?\.\d+|\b[pP]\s*=\s*\d+(?:\.\d+)?\s*[×x]\s*10', re.I)
CI_PAT = re.compile(r'\b95%\s*(?:CI|confidence\s+interval)|confidence\s+interval', re.I)
SAMPLE_N_PAT = re.compile(r'(?<!\w)[nN]\s*=\s*\d[\d,]*|\b\d[\d,]*\s+(?:participants|patients|respondents|subjects|users|clinicians|physicians|cases|prompts|questions|samples|images|articles|posts|tweets|records)\b', re.I)
STAT_MARKER = re.compile(
    r'\b([pP]\s*[<=>≤≥]\s*0?\.\d+|95%\s*CI|confidence\s+interval|two-sided|Wilcoxon|Mann-Whitney|'
    r't-test|ANOVA|Pearson|Spearman|Cohen|bootstrapp?ed|standard\s+deviation|s\.d\.|s\.e\.m\.|IQR|odds\s+ratio|hazard\s+ratio)\b', re.I
)
LIMITATION_PAT = re.compile(r'\b(limitation|limitations|caveat|caveats|shortcoming|should\s+be\s+interpreted\s+with\s+caution|future\s+(work|research|studies))\b', re.I)
ETHICS_SOC_PAT = re.compile(r'\b(ethic|ethics|ethical|governance|regulat|policy|societal|equity|fairness|disparit|harm|harms|misuse|dual[- ]use|privacy|accountab|transparen|bias|safeguard|oversight)\b', re.I)

GENERIC_SUBHEADING = re.compile(
    r'^(results?|main\s+results?|experiments?|experimental\s+results?|evaluation|ablation(\s+stud(y|ies))?|'
    r'overview|study\s+design|dataset\s+overview|benchmark\s+overview|methods?|discussion|conclusion|additional\s+results?|'
    r'summary|background|introduction|setup|experimental\s+setup|data\s+collection|model\s+evaluation)$', re.I
)
DECLARATIVE_VERB = re.compile(
    r'\b(is|are|was|were|can|may|do|does|did|show|shows|reveal|reveals|increase|increases|decrease|decreases|'
    r'reduce|reduces|improve|improves|outperform|outperforms|fail|fails|exhibit|exhibits|amplify|amplifies|'
    r'mitigate|mitigates|induce|induces|cause|causes|drive|drives|alter|alters|enhance|enhances|threaten|threatens|'
    r'persuade|persuades|collapse|collapses|lack|lacks|differ|differs|vary|varies|depend|depends|persist|persists|'
    r'emerge|emerges|align|aligns|degrade|degrades|enable|enables|prevent|prevents|predict|predicts|shift|shifts|'
    r'bias|biases|harm|harms|reflect|reflects|exceed|exceeds|match|matches|surpass|surpasses|lead|leads|affect|affects)\b', re.I
)

WORD = re.compile(r"[^\W_]+(?:[-’'/.,][^\W_]+)*(?:%|×)?", re.UNICODE)
CITE = re.compile(r'\[(?:\s*\d+[a-z]?\s*[,;–—-]?)+\]|\[c\]')
REF = re.compile(r'\b(?:Extended Data\s+)?(?:Figures?|Figs?\.?|Tables?|Tabs?\.?|Sections?|Secs?\.?|Eqs?\.?|Equations?|Supplementary\s+(?:Fig(?:ure)?|Table|Note|Information)s?)\s*\(?\d+[a-z]?(?:\.\d+)*\)?', re.I)
NUM = re.compile(r'(?<![\w])\d+(?:,\d{3})*(?:\.\d+)?(?:/\d+(?:\.\d+)?)?(?:%|×)?')
PART = re.compile(r',\s+(?:thereby\s+)?(?!during|including|according|following|using|regarding|concerning|excluding|notwithstanding)[a-z]{3,}ing\b')
ANTI = re.compile(r"\b(?:is|are|does|do|was|were) not\b|\bnot yet\b|\bnot the same\b|\brather than\b|\binstead of\b|\bneed not\b|\bisn't\b|\baren't\b")


def phrase_matches(t, phrases):
    pat = r'(?<!\w)(?:' + '|'.join(re.escape(x) for x in sorted(phrases, key=len, reverse=True)) + r')(?!\w)'
    return list(re.finditer(pat, t, re.I))


def words(t):
    return WORD.findall(CITE.sub('', t))


def split_sentences(p):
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


def compute_metrics(paras):
    ss = [s for p in paras for s in split_sentences(p)]
    lens = [len(words(s)) for s in ss]
    w = max(sum(lens), 1)
    conn = [connector_hits(s) for s in ss]
    full = " ".join(ss)
    return {
        'words': sum(lens),
        'sentences': len(ss),
        'prose_paragraphs': len(paras),
        'sent_len_mean': round(statistics.mean(lens), 3) if lens else 0,
        'short_sent_ratio': round(sum(x <= 12 for x in lens) / max(len(ss), 1), 4),
        'numbers': sum(len(number_tokens(s)) for s in ss),
        'connector_per_100w': round(sum(len(c) for c in conn) / w * 100, 3),
        'connector_sentence_start_ratio': round(sum(any(m.start() == 0 for m in c) for c in conn) / max(len(ss), 1), 4),
        'colon_or_dash_sentences': round(sum(bool(re.search(r'(?<![\d/]):(?![/\d])|—|\s[–-]\s', s)) for s in ss) / max(len(ss), 1), 4),
        'hedge_count': sum(len(phrase_matches(s, HEDGES)) for s in ss),
        'booster_count': sum(len(phrase_matches(s, BOOSTERS)) for s in ss),
        'self_praise_count': sum(len(phrase_matches(s, PRAISE)) for s in ss),
        'insight_formula_count': sum(len(phrase_matches(s, INSIGHTS)) for s in ss),
        'we_sentence_ratio': round(sum(bool(re.match(r'["“(]?(We|Our|Here,?\s+we)\b', s)) for s in ss) / max(len(ss), 1), 4),
        'question_sentences': sum(s.rstrip('”’")]').endswith('?') for s in ss),
        'short_run_max': short_run_max(paras),
        'participle_tail_ratio': round(sum(bool(PART.search(x)) for x in ss) / max(len(ss), 1), 4),
        'antithesis_ratio': round(sum(bool(ANTI.search(x)) for x in ss) / max(len(ss), 1), 4),
        'has_here_we': 1 if HERE_WE.search(full) else 0,
        'stat_marker_count': len(STAT_MARKER.findall(full)),
    }


def _is_citation_only_sup(sup_node):
    """Return True if a <sup> element is purely a bibliographic citation block (e.g. <sup>1,2–5</sup>)."""
    has_bibr = False
    leftover = []
    if sup_node.text:
        leftover.append(sup_node.text)
    for child in sup_node:
        ctag = child.tag.split('}')[-1]
        if ctag == 'xref' and child.attrib.get('ref-type', '') == 'bibr':
            has_bibr = True
        else:
            leftover.append("".join(child.itertext()))
        if child.tail:
            leftover.append(child.tail)
    if not has_bibr:
        return False
    rem = "".join(leftover).strip()
    return bool(re.fullmatch(r'[\s,;–—\-\[\]\(\)·]*', rem))


def clean_xml_text(elem):
    """Extract clean prose from a JATS XML element, stripping inline citation superscripts
    and fixing all citation-stripping punctuation artifacts (e.g. ',.' or '–,' or '[]')."""
    if elem is None:
        return ""
    parts = []

    def walk(node):
        tag = node.tag.split('}')[-1]
        if tag == 'sup' and _is_citation_only_sup(node):
            if node.tail:
                parts.append(node.tail)
            return
        if tag == 'xref' and node.attrib.get('ref-type', '') == 'bibr':
            if node.tail:
                parts.append(node.tail)
            return
        if tag in ('table-wrap', 'fig', 'disp-formula', 'supplementary-material'):
            if node.tail:
                parts.append(node.tail)
            return
        if node.text:
            parts.append(node.text)
        for child in node:
            walk(child)
        if node.tail:
            parts.append(node.tail)

    walk(elem)
    txt = "".join(parts)
    # Remove leftover empty brackets/parens or separator-only brackets from stripped citations
    txt = re.sub(r'\(\s*[,;–—\-\s]*\)', '', txt)
    txt = re.sub(r'\[\s*[,;–—\-\s]*\]', '', txt)
    # Fix stray citation separators left next to punctuation: e.g. 'statements,.' 'capabilities–,' 'word, ;'
    txt = re.sub(r'([A-Za-z0-9\)\]”’"])\s*[,;–—-]+\s*([.,;:!?])', r'\1\2', txt)
    # Fix punctuation followed by stray citation dash/comma before space/end: e.g. 'word., ' or 'word.– '
    txt = re.sub(r'([.!?])\s*[,;–—-]+(?=\s|$)', r'\1', txt)
    # Fix double punctuation (preserving ellipsis ...)
    txt = re.sub(r'(?<!\.)\.\.(?!\.)', '.', txt)
    txt = re.sub(r',\s*,+', ',', txt)
    txt = re.sub(r';\s*;+', ';', txt)
    # Fix space before punctuation
    txt = re.sub(r'\s+([.,;:!?])', r'\1', txt)
    # Fix orphan space inside parens/brackets
    txt = re.sub(r'\(\s+', '(', txt)
    txt = re.sub(r'\s+\)', ')', txt)
    txt = re.sub(r'\[\s+', '[', txt)
    txt = re.sub(r'\s+\]', ']', txt)
    # Collapse whitespace
    txt = re.sub(r'\s+', ' ', txt).strip()
    return txt


def fetch_xml(pmcid, cache_dir):
    out = cache_dir / f"{pmcid}.xml"
    if out.exists() and out.stat().st_size > 1000:
        return out
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
    req = urllib.request.Request(url, headers={"User-Agent": "NatureRAICorpus/2.0"})
    with urllib.request.urlopen(req, timeout=35) as resp:
        data = resp.read()
    out.write_bytes(data)
    return out


def first_pattern_pos(paras, pat):
    """Return relative position (0.0-1.0) of the first sentence matching `pat` in `paras`, or None."""
    sents = [s for p in paras for s in split_sentences(p)]
    if not sents:
        return None
    for idx, s in enumerate(sents):
        if pat.search(s):
            return round(idx / max(len(sents) - 1, 1), 3) if len(sents) > 1 else 0.0
    return None


def is_declarative_subheading(sh):
    s = sh.strip().rstrip('.')
    if not s or len(s.split()) < 3:
        return False
    if GENERIC_SUBHEADING.match(s):
        return False
    return bool(DECLARATIVE_VERB.search(s))


BACKMATTER_TITLES = (
    'online content', 'supplementary information', 'source data', 'acknowledgements',
    'acknowledgments', 'author contributions', 'peer review', 'data availability',
    'code availability', 'competing interests', 'ethics declarations', 'reporting summary',
    'extended data', 'references', 'additional information', 'publisher’s note',
    'funding', 'inclusion & ethics', 'ethics statement', 'consent for publication',
    'footnotes', 'contributor information', 'associated data', 'publisher\'s note'
)


def is_backmatter_title(stitle):
    s = stitle.strip().lower()
    return any(s == k or s.startswith(k) for k in BACKMATTER_TITLES)


def parse_paper(meta, xml_path):
    pmcid, short_name, journal, year, ptype, mtype, split = meta
    root = ET.parse(xml_path).getroot()

    title_el = root.find('.//article-meta/title-group/article-title')
    title = clean_xml_text(title_el) if title_el is not None else short_name
    doi_el = root.find('.//article-meta/article-id[@pub-id-type="doi"]')
    doi = doi_el.text.strip() if doi_el is not None and doi_el.text else ""

    abs_paras = []
    for ab in root.findall('.//article-meta/abstract'):
        atype = ab.attrib.get('abstract-type', '')
        if atype in ('toc', 'graphical', 'teaser', 'web-summary'):
            continue
        for p in ab.findall('.//p'):
            t = clean_xml_text(p)
            if t and len(words(t)) >= 10:
                abs_paras.append(t)
        if abs_paras:
            break

    body = root.find('.//body')
    intro_paras = []
    results_paras = []
    results_subheadings = []
    discussion_paras = []
    methods_paras = []

    if body is not None:
        for child in body:
            tag = child.tag.split('}')[-1]
            if tag == 'p':
                t = clean_xml_text(child)
                if t and len(words(t)) >= 10:
                    intro_paras.append(t)
            elif tag == 'sec':
                stitle_el = child.find('title')
                stitle = clean_xml_text(stitle_el).lower() if stitle_el is not None else ""
                if stitle and is_backmatter_title(stitle):
                    continue
                ps = [clean_xml_text(p) for p in child.findall('.//p')]
                ps = [t for t in ps if t and len(words(t)) >= 10]
                if not stitle or any(k in stitle for k in ('introduction', 'main', 'background')):
                    if 'main' in stitle and not intro_paras:
                        for sub in child:
                            stag = sub.tag.split('}')[-1]
                            if stag == 'p':
                                t = clean_xml_text(sub)
                                if t and len(words(t)) >= 10:
                                    intro_paras.append(t)
                            elif stag == 'sec':
                                sub_t = clean_xml_text(sub.find('title'))
                                if sub_t and is_backmatter_title(sub_t):
                                    continue
                                if sub_t:
                                    results_subheadings.append(sub_t)
                                for p in sub.findall('.//p'):
                                    t = clean_xml_text(p)
                                    if t and len(words(t)) >= 10:
                                        results_paras.append(t)
                    else:
                        intro_paras.extend(ps)
                elif any(k in stitle for k in ('result', 'finding')):
                    for sub in child.findall('sec'):
                        sub_t = clean_xml_text(sub.find('title'))
                        if sub_t and not is_backmatter_title(sub_t):
                            results_subheadings.append(sub_t)
                    results_paras.extend(ps)
                elif any(k in stitle for k in ('discussion', 'conclusion')):
                    discussion_paras.extend(ps)
                elif any(k in stitle for k in ('method', 'experimental', 'materials')):
                    methods_paras.extend(ps)
                else:
                    if intro_paras:
                        raw_t = clean_xml_text(stitle_el)
                        if raw_t and not is_backmatter_title(raw_t):
                            results_subheadings.append(raw_t)
                        results_paras.extend(ps)
                    else:
                        intro_paras.extend(ps)

    # Figures & Tables
    main_figs = []
    ext_figs = []
    for fig in root.findall('.//fig'):
        lab = clean_xml_text(fig.find('label'))
        cap_el = fig.find('caption')
        cap = clean_xml_text(cap_el) if cap_el is not None else ""
        if not cap:
            continue
        is_ext = 'extended data' in lab.lower() or 'extended data' in cap.lower()[:40] or 'supplementary' in lab.lower()
        panel_labels = set(re.findall(r'\b([a-j])\b(?=[,.)]|\s+[A-Z])', cap))
        entry = {
            "label": lab,
            "caption": cap,
            "words": len(words(cap)),
            "first_sent_words": len(words(split_sentences(cap)[0])) if split_sentences(cap) else 0,
            "has_panels": bool(re.search(r'(?:^|\s)\(?[a-d]\b[,.)]|\ba\s*,\s*b\b', cap)),
            "panel_count_est": max(len(panel_labels), 1),
            "has_stats_in_caption": bool(STAT_MARKER.search(cap)),
            "has_p_val": bool(P_VAL_PAT.search(cap)),
            "has_ci": bool(CI_PAT.search(cap)),
            "has_sample_n": bool(SAMPLE_N_PAT.search(cap)),
        }
        if is_ext:
            ext_figs.append(entry)
        else:
            main_figs.append(entry)

    main_tables = [
        t for t in root.findall('.//table-wrap')
        if 'extended' not in clean_xml_text(t.find('label')).lower()
        and 'supplementary' not in clean_xml_text(t.find('label')).lower()
    ]

    # Rhetorical & rigor signals
    res_full = " ".join(results_paras)
    disc_full = " ".join(discussion_paras)
    all_titles = [clean_xml_text(t).lower() for t in root.findall('.//title')]
    back_text = clean_xml_text(root.find('.//back'))
    has_data_avail = any('data availability' in t for t in all_titles) or bool(re.search(r'data\s+availability', back_text, re.I))
    has_code_avail = any('code availability' in t for t in all_titles) or bool(re.search(r'code\s+availability', back_text, re.I))

    gap_pos = first_pattern_pos(intro_paras, GAP_PAT)
    contrast_pos = first_pattern_pos(intro_paras, CONTRAST_PAT)
    decl_sh_count = sum(1 for sh in results_subheadings if is_declarative_subheading(sh))
    decl_sh_share = round(decl_sh_count / len(results_subheadings), 3) if results_subheadings else None

    return {
        "pmcid": pmcid,
        "short_name": short_name,
        "title": title,
        "title_chars": len(title),
        "title_words": len(words(title)),
        "title_has_colon": ":" in title,
        "journal": journal,
        "year": year,
        "doi": doi,
        "paper_type": ptype,
        "motivation_type": mtype,
        "split": split,
        "abstract_paras": abs_paras,
        "intro_paras": intro_paras,
        "results_subheadings": results_subheadings,
        "results_paras": results_paras,
        "discussion_paras": discussion_paras,
        "methods_paras": methods_paras,
        "metrics": {
            "abstract": compute_metrics(abs_paras) if abs_paras else None,
            "introduction": compute_metrics(intro_paras) if intro_paras else None,
            "results": compute_metrics(results_paras) if results_paras else None,
            "discussion": compute_metrics(discussion_paras) if discussion_paras else None,
            "methods": compute_metrics(methods_paras) if methods_paras else None,
        },
        "rhetoric": {
            "gap_first_pos": gap_pos,
            "contrast_first_pos": contrast_pos,
            "declarative_subheading_count": decl_sh_count,
            "total_subheadings": len(results_subheadings),
            "declarative_subheading_share": decl_sh_share,
            "results_has_p_val": bool(P_VAL_PAT.search(res_full)),
            "results_has_ci": bool(CI_PAT.search(res_full)),
            "results_has_sample_n": bool(SAMPLE_N_PAT.search(res_full)),
            "results_has_any_stat": bool(STAT_MARKER.search(res_full) or P_VAL_PAT.search(res_full) or CI_PAT.search(res_full)),
            "discussion_has_limitations": bool(LIMITATION_PAT.search(disc_full)),
            "discussion_has_ethics_societal": bool(ETHICS_SOC_PAT.search(disc_full)),
        },
        "figures": {
            "main_count": len(main_figs),
            "extended_count": len(ext_figs),
            "table_count": len(main_tables),
            "main_figs": main_figs,
            "fig1_words": main_figs[0]["words"] if main_figs else 0,
            "fig1_caption": main_figs[0]["caption"] if main_figs else "",
        },
        "has_data_avail": has_data_avail,
        "has_code_avail": has_code_avail,
    }


def quantiles(vals):
    if not vals:
        return {}
    sv = sorted(vals)
    n = len(sv)

    def pct(p):
        idx = (n - 1) * p
        lo, hi = int(idx), min(int(idx) + 1, n - 1)
        return round(sv[lo] + (sv[hi] - sv[lo]) * (idx - lo), 3)

    return {"p10": pct(0.10), "p25": pct(0.25), "p50": pct(0.50), "p75": pct(0.75), "p90": pct(0.90), "n": n}


def summarize_style(papers, section):
    keys = [
        'words', 'sentences', 'prose_paragraphs', 'sent_len_mean', 'short_sent_ratio',
        'numbers', 'connector_per_100w', 'connector_sentence_start_ratio',
        'colon_or_dash_sentences', 'hedge_count', 'booster_count', 'self_praise_count',
        'insight_formula_count', 'we_sentence_ratio', 'question_sentences',
        'short_run_max', 'participle_tail_ratio', 'antithesis_ratio',
        'has_here_we', 'stat_marker_count'
    ]
    out = {}
    for k in keys:
        vals = [p["metrics"][section][k] for p in papers if p["metrics"].get(section) and p["metrics"][section]["words"] > 0]
        if vals:
            out[k] = quantiles(vals)
    return out


def classify_fig1(caption):
    c = caption.lower()
    if any(k in c for k in ('overview', 'framework', 'pipeline', 'architecture', 'workflow', 'schematic', 'diagram', 'design', 'protocol')):
        return "overview-schematic"
    if any(k in c for k in ('accuracy', 'performance', 'auroc', 'bias', 'disparity', 'gap', 'score', 'comparison', 'benchmark', 'curve', 'persuasion', 'hallucination', 'rate', 'effect')):
        return "plot-results"
    if any(k in c for k in ('example', 'case', 'dialogue', 'conversation', 'prompt', 'output', 'illustration')):
        return "showcase-example"
    if any(k in c for k in ('mechanism', 'distribution', 'entropy', 'network', 'dynamics', 'trajectory', 'collapse')):
        return "concept-mechanism"
    return "multi-panel-mixed"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="/Users/river/Documents/Projects/tmp/Nature-Paper-Writing-Skill")
    ap.add_argument("--cache-dir", default="/Users/river/.gemini/antigravity/brain/cab1889f-cdf4-4e66-8356-88cc43565f14/scratch/nature_rai_xml")
    args = ap.parse_args()

    repo = Path(args.repo)
    cache = Path(args.cache_dir)
    cache.mkdir(parents=True, exist_ok=True)
    (repo / "data").mkdir(parents=True, exist_ok=True)
    (repo / "skills/nature-paper-writing/references/corpus").mkdir(parents=True, exist_ok=True)

    print(f"Fetching {len(PAPERS)} OA Nature-family Responsible AI XMLs into {cache} ...")
    fetched = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(fetch_xml, p[0], cache): p for p in PAPERS}
        for fut in concurrent.futures.as_completed(futs):
            p = futs[fut]
            try:
                fetched[p[0]] = fut.result()
            except Exception as e:
                print(f"  WARN failed {p[0]} ({p[1]}): {e}", file=sys.stderr)

    parsed = []
    for p in PAPERS:
        if p[0] not in fetched:
            continue
        try:
            rec = parse_paper(p, fetched[p[0]])
            # Ensure paper has real body text (abstract + at least intro or results)
            if not rec["abstract_paras"] or (not rec["intro_paras"] and not rec["results_paras"]):
                print(f"  WARN skipping incomplete XML {p[0]} ({p[1]})", file=sys.stderr)
                continue
            parsed.append(rec)
        except Exception as e:
            print(f"  WARN parse failed {p[0]}: {e}", file=sys.stderr)

    train = [p for p in parsed if p["split"] == "train"]
    evals = [p for p in parsed if p["split"] == "eval"]
    print(f"Parsed {len(parsed)} papers: {len(train)} train, {len(evals)} held-out eval")
    print("Train by journal:", dict(Counter(p["journal"] for p in train)))
    print("Train by type:", dict(sorted(Counter(p["paper_type"] for p in train).items())))
    print("Eval papers:", [(p["pmcid"], p["short_name"], p["journal"], p["year"], p["paper_type"]) for p in evals])

    # Save intermediate parsed JSON in cache (NOT in repo)
    (cache / "parsed_corpus.json").write_text(json.dumps(parsed, indent=2, ensure_ascii=False), encoding="utf-8")

    # 1. data/papers.csv
    with open(repo / "data/papers.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "pmcid", "short_name", "journal", "year", "paper_type", "motivation_type", "split", "doi",
            "title", "title_chars", "abstract_words", "intro_words", "results_words", "discussion_words",
            "methods_words", "main_figs", "extended_figs", "tables", "results_subheadings",
            "declarative_subheading_share", "gap_first_pos", "contrast_first_pos",
            "has_data_avail", "has_code_avail"
        ])
        for p in parsed:
            m = p["metrics"]
            r = p["rhetoric"]
            w.writerow([
                p["pmcid"], p["short_name"], p["journal"], p["year"], p["paper_type"], p["motivation_type"],
                p["split"], p["doi"], p["title"], p["title_chars"],
                m["abstract"]["words"] if m["abstract"] else 0,
                m["introduction"]["words"] if m["introduction"] else 0,
                m["results"]["words"] if m["results"] else 0,
                m["discussion"]["words"] if m["discussion"] else 0,
                m["methods"]["words"] if m["methods"] else 0,
                p["figures"]["main_count"], p["figures"]["extended_count"], p["figures"]["table_count"],
                len(p["results_subheadings"]),
                r["declarative_subheading_share"] if r["declarative_subheading_share"] is not None else "",
                r["gap_first_pos"] if r["gap_first_pos"] is not None else "",
                r["contrast_first_pos"] if r["contrast_first_pos"] is not None else "",
                int(p["has_data_avail"]), int(p["has_code_avail"]),
            ])

    # 2. data/figure1_types.csv & data/figure_stats.json
    with open(repo / "data/figure1_types.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pmcid", "short_name", "journal", "paper_type", "fig1_type", "fig1_words", "main_figs", "extended_figs", "tables"])
        for p in train:
            f1_type = classify_fig1(p["figures"]["fig1_caption"]) if p["figures"]["main_count"] > 0 else "none"
            w.writerow([
                p["pmcid"], p["short_name"], p["journal"], p["paper_type"], f1_type,
                p["figures"]["fig1_words"], p["figures"]["main_count"], p["figures"]["extended_count"], p["figures"]["table_count"]
            ])

    def fig_summary(subset):
        all_figs = [fg for p in subset for fg in p["figures"]["main_figs"]]
        all_caps = [fg["words"] for fg in all_figs]
        first_s = [fg["first_sent_words"] for fg in all_figs]
        f1_caps = [p["figures"]["fig1_words"] for p in subset if p["figures"]["fig1_words"] > 0]
        n_figs = max(len(all_figs), 1)
        return {
            "n_papers": len(subset),
            "n_main_figures": len(all_figs),
            "main_figs": quantiles([p["figures"]["main_count"] for p in subset]),
            "extended_figs": quantiles([p["figures"]["extended_count"] for p in subset]),
            "tables": quantiles([p["figures"]["table_count"] for p in subset]),
            "caption_words": quantiles(all_caps),
            "fig1_caption_words": quantiles(f1_caps),
            "first_sent_words": quantiles(first_s),
            "multi_panel_share": round(sum(fg["has_panels"] for fg in all_figs) / n_figs, 3),
            "stats_in_caption_share": round(sum(fg["has_stats_in_caption"] for fg in all_figs) / n_figs, 3),
            "p_val_in_caption_share": round(sum(fg["has_p_val"] for fg in all_figs) / n_figs, 3),
            "ci_in_caption_share": round(sum(fg["has_ci"] for fg in all_figs) / n_figs, 3),
            "sample_n_in_caption_share": round(sum(fg["has_sample_n"] for fg in all_figs) / n_figs, 3),
        }

    fig_stats = {
        "source": f"{len(train)} OA Nature-family Responsible AI & AI-and-Society papers (2022-2026; {len(evals)} held-out evals excluded)",
        "all": fig_summary(train),
    }
    (repo / "data/figure_stats.json").write_text(json.dumps(fig_stats, indent=2), encoding="utf-8")

    # 3. Comprehensive unified corpus_stats.json
    n_train = max(len(train), 1)
    abs_here_we = sum(1 for p in train if p["metrics"]["abstract"] and p["metrics"]["abstract"]["has_here_we"])
    intro_here_we = sum(1 for p in train if p["metrics"]["introduction"] and p["metrics"]["introduction"]["has_here_we"])
    either_here_we = sum(
        1 for p in train
        if (p["metrics"]["abstract"] and p["metrics"]["abstract"]["has_here_we"])
        or (p["metrics"]["introduction"] and p["metrics"]["introduction"]["has_here_we"])
    )
    gap_positions = [p["rhetoric"]["gap_first_pos"] for p in train if p["rhetoric"]["gap_first_pos"] is not None]
    contrast_positions = [p["rhetoric"]["contrast_first_pos"] for p in train if p["rhetoric"]["contrast_first_pos"] is not None]
    total_sh = sum(p["rhetoric"]["total_subheadings"] for p in train)
    decl_sh = sum(p["rhetoric"]["declarative_subheading_count"] for p in train)
    res_papers = [p for p in train if p["results_paras"]]
    disc_papers = [p for p in train if p["discussion_paras"]]

    corpus_stats = {
        "source": f"{len(train)} OA Nature-family Responsible AI & AI-and-Society papers (2022-2026; {len(evals)} held-out evals excluded)",
        "n_train": len(train),
        "n_eval_held_out": len(evals),
        "by_journal": dict(sorted(Counter(p["journal"] for p in train).items(), key=lambda kv: -kv[1])),
        "by_paper_type": dict(sorted(Counter(p["paper_type"] for p in train).items())),
        "title": {
            "chars": quantiles([p["title_chars"] for p in train]),
            "words": quantiles([p["title_words"] for p in train]),
            "colon_share": round(sum(p["title_has_colon"] for p in train) / n_train, 3),
        },
        "rhetoric_and_rigor": {
            "here_we_rate_abstract": round(abs_here_we / n_train, 3),
            "here_we_rate_introduction": round(intro_here_we / n_train, 3),
            "here_we_rate_abstract_or_intro": round(either_here_we / n_train, 3),
            "intro_gap_first_pos": quantiles(gap_positions),
            "intro_contrast_first_pos": quantiles(contrast_positions),
            "results_subheadings_count": quantiles([len(p["results_subheadings"]) for p in train if p["results_subheadings"]]),
            "results_declarative_subheading_share": round(decl_sh / max(total_sh, 1), 3),
            "results_total_subheadings": total_sh,
            "results_p_value_share": round(sum(p["rhetoric"]["results_has_p_val"] for p in res_papers) / max(len(res_papers), 1), 3),
            "results_95ci_share": round(sum(p["rhetoric"]["results_has_ci"] for p in res_papers) / max(len(res_papers), 1), 3),
            "results_sample_n_share": round(sum(p["rhetoric"]["results_has_sample_n"] for p in res_papers) / max(len(res_papers), 1), 3),
            "results_any_stat_share": round(sum(p["rhetoric"]["results_has_any_stat"] for p in res_papers) / max(len(res_papers), 1), 3),
            "discussion_limitations_share": round(sum(p["rhetoric"]["discussion_has_limitations"] for p in disc_papers) / max(len(disc_papers), 1), 3),
            "discussion_ethics_societal_share": round(sum(p["rhetoric"]["discussion_has_ethics_societal"] for p in disc_papers) / max(len(disc_papers), 1), 3),
            "data_avail_share": round(sum(p["has_data_avail"] for p in train) / n_train, 3),
            "code_avail_share": round(sum(p["has_code_avail"] for p in train) / n_train, 3),
        },
        "style": {
            "abstract": summarize_style(train, "abstract"),
            "introduction": summarize_style(train, "introduction"),
            "results": summarize_style(train, "results"),
            "discussion": summarize_style(train, "discussion"),
            "methods": summarize_style(train, "methods"),
        },
        "figures": fig_stats,
    }
    (repo / "skills/nature-paper-writing/references/corpus/corpus_stats.json").write_text(
        json.dumps(corpus_stats, indent=2), encoding="utf-8"
    )

    # 4. PAPER_LIST.md
    lines = [
        "# Nature-Family Responsible AI & AI-and-Society Paper Corpus",
        "",
        f"Curated Open Access Responsible AI, AI safety, AI inequality/fairness, and AI-and-Society research articles ({len(parsed)} papers total, 2022–2026) across *Nature*, *Nature Machine Intelligence*, *Nature Human Behaviour*, *Nature Communications*, *Nature Medicine*, and *Nature Computational Science*: **{len(train)}** used for unified corpus statistics and exemplar extraction, and **{len(evals)}** held out strictly for evaluation (`evals/`). No full-text XML or PDF files are stored in this repository.",
        "",
        "## Taxonomy (R1–R7)",
        "- **R1**: AI Safety, Hallucination & Technical Reliability",
        "- **R2**: AI Inequality, Fairness, Bias & Disparate Impact",
        "- **R3**: Persuasion, Misinformation, Polarization & Epistemic Risk",
        "- **R4**: Human-AI Interaction, Cognition, Trust & Agency",
        "- **R5**: AI Governance, Privacy, Alignment & Policy Evaluation",
        "- **R6**: Clinical & High-Stakes Societal AI Safety/Equity Audits",
        "- **R7**: Responsible AI Benchmarks, Audits & Open Societal Resources",
        "",
        "## Training Corpus (Style, Structure & Exemplar Calibration)",
        "",
        "| # | Short Name | Journal | Year | Type | Motivation | PMCID | DOI |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for i, p in enumerate(train, 1):
        lines.append(f"| {i} | {p['short_name']} | {p['journal']} | {p['year']} | {p['paper_type']} | {p['motivation_type']} | {p['pmcid']} | `{p['doi']}` |")
    lines += [
        "",
        "## Held-Out Evaluation Set (Strictly Excluded from Corpus Stats & Exemplars)",
        "",
        "| # | Short Name | Journal | Year | Type | Motivation | PMCID | DOI |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for i, p in enumerate(evals, 1):
        lines.append(f"| {i} | {p['short_name']} | {p['journal']} | {p['year']} | {p['paper_type']} | {p['motivation_type']} | {p['pmcid']} | `{p['doi']}` |")
    (repo / "PAPER_LIST.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Print quick summary
    print("\n=== Unified Responsible AI Corpus Summary (Train) ===")
    for sec in ("abstract", "introduction", "results", "discussion", "methods"):
        st = corpus_stats["style"][sec]
        if "words" in st:
            print(
                f"  {sec:12s}: n={st['words']['n']:2d} | words p50={st['words']['p50']:.0f} "
                f"(p10-p90: {st['words']['p10']:.0f}-{st['words']['p90']:.0f}) | "
                f"sent_len p50={st['sent_len_mean']['p50']:.1f} | "
                f"conn/100w p50={st['connector_per_100w']['p50']:.2f} | "
                f"part_tail p50={st['participle_tail_ratio']['p50']:.3f} (p90={st['participle_tail_ratio']['p90']:.3f})"
            )
    rr = corpus_stats["rhetoric_and_rigor"]
    print("  Rhetoric & Rigor:", json.dumps(rr, indent=2))
    print("  Title:", corpus_stats["title"])
    print("  Figures:", json.dumps(fig_stats["all"], indent=2))


if __name__ == "__main__":
    main()
