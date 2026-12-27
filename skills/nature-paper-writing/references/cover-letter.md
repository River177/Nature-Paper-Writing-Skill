# Cover Letter & Desk-Review Survival Guide (*Nature* & *Nature* Portfolio)

Most Responsible AI and AI-and-Society manuscripts submitted to *Nature* and *Nature* portfolio journals are rejected at **desk review** (before external peer review) because editors see a strong NeurIPS/ICLR/FAccT paper rather than a broad scientific or societal discovery. A sharp Cover Letter answers the editor's single decisive question in under 60 seconds: **why does this finding belong in *Nature* / a *Nature* portfolio journal rather than a specialist AI venue?**

## 1. Passing Nature Desk Review: "Why Nature, Not NeurIPS / ICLR / FAccT?"

| Specialist AI Venue (NeurIPS / ICLR / ACL / FAccT) | *Nature* & *Nature* Portfolio Standard |
|---|---|
| Optimizes a benchmark metric (+2.3% on TruthfulQA or BBQ) | Exposes a generalizable scientific phenomenon, systemic societal harm, or causal mechanism that changes how scientists, clinicians, or policymakers understand or deploy AI |
| Evaluates one architecture or closed API snapshot | Replicates across model families (closed + open-weight), tests human or real-world baselines, and rules out contamination and prompt artifacts |
| Frames safety/fairness as an isolated ML sub-problem | Connects technical AI behavior directly to human cognition, social inequality, clinical safety, democratic discourse, or governance |
| Treats mitigation as "solved" | Quantifies both mitigation gains and **residual risk**, defining concrete deployment or policy boundaries |

Before drafting the Cover Letter, verify that your pitch clears three desk-review gates:
1. **The Non-Specialist Hook**: Could a biologist, neuroscientist, or health-policy editor immediately grasp why the finding matters in two sentences?
2. **The Causal / Generalizability Bar**: Does the paper go beyond a single prompt-engineering observation to show cross-model robustness, human/real-world grounding, and confound controls?
3. **The Editorial Fit**: Does the Cover Letter explicitly match the target journal's scope (e.g., *Nature* for field-defining discovery, *Nat. Hum. Behav.* for human–AI behavioral mechanisms, *Nat. Med.* for clinical safety/equity, *NMI* for foundational technical safety/alignment)?

## 2. Four-Paragraph *Nature* Cover Letter Template

Keep the Cover Letter to **one page (~350–450 words)**, plain scientific prose, zero hype, zero em-dashes, and zero fabricated statistics.

```markdown
Dear Editor,

[Paragraph 1 — The Broad Scientific/Societal Stake & Core Discovery (3–4 sentences)]
We are pleased to submit our manuscript entitled "[Exact Manuscript Title]" for consideration as an Article in *[Target Journal]*. [One sentence stating the broad scientific, clinical, or societal stake of AI deployment in this domain, intelligible to any scientist.] However, [one sentence isolating the concrete failure mode, disparity, or unresolved mechanism that existing work misses]. Here we show that [core discovery/mechanism/audit finding], supported by [headline scale/design: e.g., evaluations across K model families, n = X human participants / clinical cases, and causal counterfactual controls].

[Paragraph 2 — Why This Belongs in Target Journal, Not a Specialist AI Venue (3–4 sentences)]
Unlike prior machine-learning benchmarks that focus on [narrow technical metric / single-model observation in prior work], our study demonstrates [what changes for broader science, human behavior, clinical safety, equity, or AI governance]. Specifically, we establish [key mechanistic or causal finding with 1–2 headline numbers, exact scope, and baseline/human comparison], and show that [standard mitigation / residual risk insight]. These findings directly address a cross-disciplinary challenge relevant to researchers in [2–3 disciplines, e.g., computer science, cognitive science, and public policy], making *[Target Journal]* the ideal venue.

[Paragraph 3 — Rigor, Reproducibility & Responsible AI Safeguards (2–3 sentences)]
To ensure reproducibility and editorial rigor, we replicated all primary findings across [open-weight and closed-API models with exact snapshot dates], controlled for [data contamination / prompt variance / demographic confounds], and [state IRB approval / preregistration / blinded expert review if applicable]. All anonymized data, evaluation scripts, and Source Data will be made publicly available upon publication [or state controlled-access / responsible dual-use disclosure protocol].

[Paragraph 4 — Standard Editorial Declarations & Reviewer Suggestions (2–3 sentences)]
This manuscript is original, has not been published previously, and is not under consideration elsewhere. [If posted as a preprint: A preprint version is available at [arXiv/OSF URL].] All authors have approved the manuscript and declare [no competing interests / competing interests as detailed in the manuscript]. [Optional: We suggest the following independent experts with complementary domain expertise: Name (Institution, expertise); ...]

Sincerely,
[Corresponding Author Name, Title, Affiliation, Email]
```

## 3. Anti-Desk-Reject Checklist (Responsible AI & AI-and-Society)

Run this checklist before finalizing any manuscript and Cover Letter:

- [ ] **Broad significance in sentence 1**: The Cover Letter and Abstract open with a real-world scientific, clinical, cognitive, or societal stake, never with "LLMs have achieved remarkable progress."
- [ ] **Clear "Why Nature?" differentiation**: Explicitly explains why the finding transcends an incremental ML benchmark or single-model red-teaming report.
- [ ] **No hype or anthropomorphism**: Zero words like *groundbreaking*, *unprecedented*, *paradigm shift*, *solves alignment*, or *the model believes/understands/wants*.
- [ ] **Reproducibility & closed-API defense**: If closed commercial APIs are tested, exact snapshot dates are logged AND core claims are replicated on open-weight models so the paper does not expire before publication.
- [ ] **Causal vs. correlational honesty**: Observational audits are framed as disparities/associations; causal claims are backed by randomized, counterfactual, or controlled intervention designs.
- [ ] **Human-subject & dual-use readiness**: IRB/ethics approval, preregistration (where applicable), and responsible dual-use disclosure (e.g., not releasing weaponizable jailbreak payloads verbatim) are stated upfront.
- [ ] **Consistent numbers**: Every number in the Cover Letter matches the Abstract, Results, and Figure captions verbatim.
- [ ] **One-page discipline**: Cover Letter is 350–450 words; no pasted Abstract; no defensive tone.
