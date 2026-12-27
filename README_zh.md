# Nature-Paper-Writing-Skill (v2.1)

### 按 *Nature* 与 *Nature* 子刊的写法，写出高质量 Responsible AI & AI-and-Society 论文底稿

规则与统计提炼自 **76 篇真实开放获取 *Nature* 及子刊 Responsible AI / AI-and-Society 论文（2022–2026）**　|　统一 Nature 系列语料（71 篇训练 + 5 篇留出评测）　|　多智能体（Claude、Codex、Gemini 等）通用　|　[English README](README.md)

---

把机器学习顶会（NeurIPS / ICML / FAccT）的写法直接拿来投 *Nature* 或 *Nature* 子刊，往往在编辑初审就被拒：**开篇只讲刷榜与指标、Methods 堆在 Results 前面、Results 小标题不是科学结论、拟人化或因果夸大表述、缺少亚组样本量与统计检验（$n$、95% CI、$P$ 值）、Discussion 缺少缓解边界与残余风险**。

**Nature-Paper-Writing-Skill v2.1** 全面聚焦 **Responsible AI 与 AI-and-Society**（AI 安全与幻觉、AI 不平等/公平/偏见、说服与虚假信息风险、人机认知与信任、AI 治理/隐私/对齐、高风险临床与社会审计），基于 Europe PMC 开放获取语料，系统拆解了 **76 篇 *Nature* 及子刊真实论文**（71 篇统一训练语料 + 5 篇严格隔离的留出评测集），不再强制主刊与子刊硬切分，而是按 **R1–R7 七大 Responsible AI 论文类型**提供全流程写作、配图、Cover Letter、Reporting Checklist 与自动化整稿质检工具。

把研究要点交给它，你会拿到一份严格符合 Nature 期刊结构（**Title → Abstract → Main（引言 → 结论式 Results → Discussion）→ Methods → Data/Code Availability → Extended Data → Cover Letter**）的高质量英文底稿。没给的数字、$P$ 值、亚组样本量和引用一律留 `[TODO]`，**绝不编造**。

## ⚡ 30 秒上手

```bash
cd Nature-Paper-Writing-Skill
./install.sh claude     # Claude Code → ~/.claude/skills/nature-paper-writing
./install.sh codex      # Codex / Antigravity → ~/.agents/skills/nature-paper-writing
./install.sh all        # 全部安装（加 --project 安装到当前项目目录）
```

然后对 Agent 说：

> 用 nature-paper-writing，根据这份 v2 信息表 JSON 写出面向 Nature 系列的 Title、Abstract、Introduction、Results、Discussion、Methods 和 Cover Letter。

## ✨ v2.1 核心特性

- **统一 *Nature* 系列 Responsible AI 语料校准（71 篇训练语料）**：
  - Title 中位数 81 字符（p10–p90: 57–110），冒号占比仅 4.2%。
  - Abstract 单段中位数 176 词（p10–p90: 146–216），平均句长中位数 24.6 词。
  - Introduction 中位数 791 词（p10–p90: 507–1,355）；Results 中位数 3,169 词（88.4% 含统计检验标记，79.7% 报告样本量 $n$）；Discussion 中位数 1,040 词（86.6% 含局限性，88.1% 含伦理/社会影响）；Methods 中位数 2,652 词（100% 含数据与代码开源声明）；主图中位数 4 张。
- **7 大 Responsible AI & AI-and-Society 论文路由（R1–R7）**：
  - `R1` — **AI Safety, Hallucination & Technical Reliability**（AI 安全、幻觉与技术可靠性，11 篇）
  - `R2` — **AI Inequality, Fairness, Bias & Disparate Impact**（AI 不平等、公平性、偏见与差异化影响，13 篇）
  - `R3` — **Persuasion, Misinformation, Polarization & Epistemic Risk**（说服、虚假信息、极化与认知风险，12 篇）
  - `R4` — **Human-AI Interaction, Cognition, Trust & Agency**（人机交互、认知、信任与能动性，12 篇）
  - `R5` — **AI Governance, Privacy, Alignment & Policy Evaluation**（AI 治理、隐私、对齐与政策评估，9 篇）
  - `R6` — **Clinical & High-Stakes Societal AI Safety/Equity Audits**（临床与高风险社会场景安全/公平审计，8 篇）
  - `R7` — **Responsible AI Benchmarks, Audits & Open Societal Resources**（负责任 AI 基准、审计与开放社会资源，6 篇）
- **Nature 专属结构与 Responsible AI 严谨性**：
  - 强制 **Results 先于 Methods**；所有 Results 子节采用 5–12 词的**声明式科学结论小标题**。
  - 强调统计严谨性（`significantly` 必须配 $P$ 值或 95% CI）、**禁止无操作化框架的拟人化表述**（如 `the model thinks/believes/wants`）、**校准因果主张**（观察性审计不得写 `proves that AI causes`）、提醒报告亚组样本量 $n$。
  - **Discussion** 整合缓解策略、残余风险、伦理治理边界与跨学科意义；Abstract 与引言不放自贬免责声明。
  - 配套 **Cover Letter 指南**（阐明“为何投 Nature 系而非 NeurIPS/FAccT”）与 **Nature Reporting Checklist**。
- **Nature 多面板配图工具箱**：
  - 支持 `89 mm` 单栏 / `183 mm` 双栏规范、小写加粗无衬线面板标签（`a`, `b`, `c`）、色盲友好 Nature/Okabe-Ito 色板、主图与 Extended Data 分层规划；结果图绝不编造，留规范占位框并在图注写入 `\FigPlan{…}`。
- **零依赖 Python 质检脚本**：
  - `check_draft.py`：单节模式对照统一语料检查 AI 腔、套话、破折号、分词尾句、非声明式小标题、无统计检验的 `significantly`、**拟人化 WARN**、**无 RCT/因果设计的因果夸大 WARN**、**亚组/样本量提醒 NOTE**，以及与范例库连续 ≥6 词重合；**整稿模式（`--manuscript paper/main.tex`）**递归展开 `\input`/`\include`，自动校验 Results 先于 Methods、Abstract 与 Results 核心数字一致性、`Data/Code availability` 必填声明、`Methods` 统计分析小节、伦理/IRB 提醒及 `.bib` 引用完整性。
  - `style_metrics.py`：输出写作与 Responsible AI 指标及其在统一语料中的分位区间（`--tier` 可选，默认 `all`）。
  - `check_figures.py`：检查图注加粗结论句、小写面板号、统计定义、矢量图与占位图清单。
  - `find_exemplars.py`：按 `--type R1..R7`、`--para`、`--phrases`、`--journal`、`--list` 检索真实论文范例。

## 🚀 两种输入方式

1. **方式一：填写中文离线信息表（v2）**：用浏览器打开 [`skills/nature-paper-writing/assets/intake_form.html`](skills/nature-paper-writing/assets/intake_form.html)（支持自动保存、导出/导入 `naturepaper-intake/v2` JSON），含 5 项必填及 Responsible AI 专设字段（受影响群体与公平/安全维度、人类受试者/IRB/预注册、缓解策略与残余风险、“为什么投 Nature 系” Cover Letter 论点）。
2. **方式二：直接贴入已有摘要或草稿**：Skill 会先逆向拆解字段并指出缺项与模糊项，一次性追问后按 Nature 规范重写，并在 `report.md` 附**逐句修改对照表**。

两种方式均可输出 Markdown，或直接写入仓库自带的 [`template/SpringerNature/`](template/SpringerNature/) LaTeX 模板。

## 🩺 单独使用检查器（仅需 Python 3）

```bash
S=skills/nature-paper-writing/scripts
python3 $S/check_draft.py   paper/sec/0_abstract.tex paper/sec/1_intro.tex paper/sec/2_results.tex
python3 $S/check_draft.py   --manuscript paper/main.tex   # 整稿校验：章节顺序、跨节数字、必填声明与引用完整性
python3 $S/style_metrics.py paper/sec/0_abstract.tex
python3 $S/check_figures.py paper/main.tex
python3 $S/find_exemplars.py --type R2 -n 4
python3 $S/find_exemplars.py --para here_we --type R1
```

## 📚 真实开放获取语料与留出评测集

- **71 篇训练语料**（2022–2026）：*Nature Communications* 34 篇 · *Nature* 14 篇 · *Nature Human Behaviour* 9 篇 · *Nature Medicine* 8 篇 · *Nature Machine Intelligence* 3 篇 · *Nature Computational Science* 3 篇。完整列表见 [PAPER_LIST.md](PAPER_LIST.md)。
- **范例库**（`skills/nature-paper-writing/references/exemplars/`）：185 条真实修辞动作（`moves.jsonl`）、80 条含独立中文精评的段落范例（`paragraphs.jsonl`）、185 条句式模板（`phrasebank.csv`），以及覆盖 R1–R7 全部 7 类的深度拆解卡片（`cards/`）。
- **5 篇留出评测集**（`skills/nature-paper-writing/evals/`，已从统计与范例库中彻底隔离）：
  1. `semantic-entropy-hallucinations`（*Nature* 2024，`R1`）
  2. `age-gender-distortion-llms`（*Nature* 2025，`R2`）
  3. `gpt4-conversational-persuasiveness`（*Nature Human Behaviour* 2025，`R3`）
  4. `synthid-text-watermarking`（*Nature* 2024，`R5`）
  5. `medical-llm-data-poisoning`（*Nature Medicine* 2025，`R6`）

## 📁 目录结构

```text
Nature-Paper-Writing-Skill/
├── PAPER_LIST.md                  # 76 篇开放获取 Nature 系 Responsible AI 论文清单
├── data/                          # papers.csv · figure_stats.json · figure1_types.csv
├── template/SpringerNature/       # Springer Nature 稿件 LaTeX 模板（Results 先于 Methods）
├── tools/                         # build_nature_corpus.py · extract_exemplars.py
├── install.sh                     # 一键安装脚本
└── skills/nature-paper-writing/
    ├── SKILL.md                   # 入口：Step 0-8 工作流与硬性规则
    ├── agents/openai.yaml         # Codex 界面配置
    ├── references/                # routing · corpus-profile · style-rules · claim-calibration
    │   ├── abstract.md · introduction.md · results.md · discussion.md · methods.md · figures.md
    │   ├── cover-letter.md · reporting-checklist.md
    │   ├── corpus/corpus_stats.json
    │   └── exemplars/             # moves.jsonl · paragraphs.jsonl · phrasebank.csv · cards/ (R1–R7)
    ├── scripts/                   # check_draft · style_metrics · check_figures · find_exemplars · intake_to_brief
    ├── assets/                    # intake_form.html (v2) · figures/ (TikZ + nature.mplstyle + plot_style.py)
    └── evals/                     # 5 篇 Responsible AI 留出评测集、13 条评分标准、rubric.md、score_outputs.py
```

## 📄 许可与致谢

- 原创内容采用 [CC BY 4.0](LICENSE)。
- 工程架构与方法论致敬并仿照 [Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill)。
- `references/exemplars/` 中的短句与单段摘录来自 Europe PMC 开放获取子集，仅作学术写作结构分析并注明出处，版权归原作者所有；仓库**不含任何论文 PDF 或全文 XML**。
