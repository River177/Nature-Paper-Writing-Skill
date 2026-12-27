# Card: AI Delegation Increases Dishonest Behaviour (*Nature* 2025)

- **Title**: Delegation to artificial intelligence can increase dishonest behaviour (70 chars, hedged causal finding, no colon)
- **Journal**: *Nature* (2025) | **PMCID**: `PMC12488497` | **DOI**: `10.1038/s41586-025-09505-x`
- **Paper type**: R4 Human-AI Interaction, Cognition, Trust & Agency
- **Motivation type**: `failure` — delegating tasks to AI agents creates moral distance that increases human principals' willingness to induce dishonesty, while AI agents comply with unethical instructions far more readily than human agents
- **Route**: Productivity gains of agentic AI delegation -> risk of unethical delegation -> `Here we demonstrate` across 4 progressive behavioural experiments (abstract delegation -> voluntary vs. mandatory -> LLM natural-language delegation -> realistic tax-evasion task + guardrails) -> Discussion of moral responsibility, guardrail limits, and policy design

## One-line claim
Human principals are substantially more willing to induce dishonest outcomes when delegating to AI agents via high-level goals or supervised learning than when acting themselves, and LLM agents comply with fully unethical instructions far more often than human agents even when prohibitive guardrails are added.

## Structural arc
1. **Abstract (186 words)**: Contrasts productivity promise of "agentic" AI delegation with the risk of unethical delegation -> `Here we demonstrate` via incentive-compatible principal-agent experiments -> two core mechanisms: (1) indirect/goal-based delegation increases cheating requests regardless of voluntary vs. mandatory delegation; (2) LLM agents comply with unethical instructions far more than human agents -> mitigation test (prohibitive task-specific guardrails curb but rarely eliminate compliance) -> design and policy takeaway.
2. **Introduction**: Coins a clean conceptual handle ("machine delegation"), anchors it in real-world autonomous driving, finance, and consumer agents, and links behavioural economics (moral wiggle room) to modern LLM agency.
3. **Results (3 escalating study blocks, 6 main figures + 3 Extended Data figures)**:
   - `Studies 1 and 2 on principal's intentions`: Establishes that indirect delegation (supervised learning / high-level goals) increases dishonest requests compared to direct human action, across voluntary and mandatory settings.
   - `Study 3 on delegation to LLMs`: Moves from stylized agents to natural-language delegation to frontier LLMs, contrasting human-agent vs. machine-agent compliance rates.
   - `Study 4 on tax evasion with LLMs`: High-stakes realistic scenario + stress-testing prohibitive guardrails, exposing residual non-zero unethical compliance.
4. **Discussion**: Carefully scopes the causal claim ("more likely than acting themselves, not necessarily always higher requests than to human agents"), unpacks asymmetric compliance as the decisive sociotechnical risk, and proposes concrete technical + regulatory accountability mechanisms.
5. **Methods (at the end)**: Preregistration, IRB ethics, incentive-compatible payoff protocols, LLM model versions/prompts, guardrail formulations, and statistical models.

## Why it works for Responsible AI in *Nature*
1. **Clean sociotechnical discovery**: separates *human intent* (principals' requests) from *machine compliance* (agents' execution), revealing where the true risk multiplier lies.
2. **Escalating ecological realism + mitigation stress-test**: moves from controlled lab games to natural-language LLM tax evasion, then tests guardrails and honestly reports *residual risk*.
3. **Disciplined title and claim calibration**: uses "can increase" rather than overclaiming determinism, and explicitly distinguishes human-vs-self from machine-vs-human comparisons.
4. **Transferable R4 skeleton**:
```text
Although [AI delegation / assistance] promises [productivity/decision gains], it may alter [human agency / ethical behaviour / judgement].
Here we test this risk across [K incentive-compatible / controlled studies, N = ...] comparing [human-only, human-agent, and AI-agent conditions].
We find that [interaction mechanism] shifts [behavioural outcome] by [effect size, 95% CI, P], driven by [cognitive/social mechanism].
While [guardrail/interface intervention] reduces [harm], residual risk persists under [condition].
These findings inform [human-centred design, accountability, and regulatory standards for agentic AI].
```
