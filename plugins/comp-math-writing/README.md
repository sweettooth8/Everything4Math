# Computational Math Writing & Figures（计算数学顶刊写作、审稿与绘图插件）

**简体中文** | [English](./README_en.md)

面向计算数学与应用数学论文（*SINUM*、*SISC*、*SIIMS*、*Inverse Problems*、*Math. Comp.*、*Numer. Math.*、*JCP*）的 Antigravity 插件套件，整合了 **AGY + Codex 联合权威文献学习**、**基于 arXiv `v1 → vN` 修订法证的顶刊审稿专家提炼与模拟评审**、**六步摘要与全文风格对标** 以及 **1:1 期刊版宽矢量绘图工作流**。

---

## 核心组件

### 全局写作与审稿硬约束（`rules/AGENTS.md`）

插件启用后自动在所有对话中生效，强制执行 7 条计算数学手稿护栏：

1. **正文禁用商业软件/求解器产品名**：仅描述数学离散格式与数值算法，不出现 `MATLAB`、`Python`、`SciPy`、`ode15s` 等工具名（除非明确要求软件声明）。
2. **定理环境不加解释性 `[...]` 副标题**：仅保留经典定理名或文献引用（如 `[Gauss--Bonnet]`、`[12, Theorem 3.1]`）。
3. **图表标题严格控制在 1–2 行**：仅说明对象与 `(a)`–`(c)` 子图映射，参数设置与结论分析放在正文段落中。
4. **不附加投稿系统样板章节**：不自动添加 `Data availability`、`Competing interests`、`Ethical approval`、`CRediT` 等尾部声明。
5. **联合文献学习与写作/绘图联动**：改稿或画图前优先通过 `math-literature-co-study` 联合 Codex 学习 3–7 篇目标期刊权威文献并沉淀 `style-dossier.md`，再联动写作润色与绘图。
6. **六步学术摘要框架**：严格按“问题背景 → 成熟方法 → 新进展 → 新方法不足 → 本文最新方法 → 理论与数值验证”组织摘要（前 4 步占 ~35–40%，后 2 步占 ~60–65%）。
7. **基于实证的期刊审稿专家评审**：投稿前调用对应期刊的实证审稿 Skill（如 `sinum-referee`、`math-comp-referee`）做单/双审稿人预审，或使用 `journal-referee-distiller` 为新目标期刊提炼审稿专家。

---

### 内置 6 个 Skills

| Skill | 定位与能力 |
| :--- | :--- |
| **`math-literature-co-study`** | 编排 **AGY + Codex** 独立双视角学习 3–7 篇目标期刊/细分领域权威文献，覆盖行文结构、数学理论与推导、数值实验设计、表格与绘图视觉规范（自动渲染 PDF 图表页 PNG 供双模型视觉审阅），交叉沉淀为项目级 `style-dossier.md`。内置 [prepare_corpus.py](./skills/math-literature-co-study/scripts/prepare_corpus.py) 与 [run_codex_study.py](./skills/math-literature-co-study/scripts/run_codex_study.py)。 |
| **`math-paper-style-benchmark`** | 读取 `style-dossier.md`，对标权威文献重构叙事节奏、定理-证明衔接与实验阐述，按六步摘要框架（[abstract-framework.md](./skills/math-paper-style-benchmark/references/abstract-framework.md)）润色摘要，并执行投稿前 LaTeX 自动化审计（支持嵌套花括号的长 `\caption` 检测）。 |
| **`math-publication-figures`** | 消费 `style-dossier.md` 与权威文献图表样张，强制执行绘图前视觉风格选型，配置 1:1 期刊 `\textwidth` 的原生 LaTeX/PGF 字体排版（内置 `L2+L3` / `B1+B2` / `S1+S3` 配方 [sinum-sisc-style-recipes.md](./skills/math-publication-figures/references/sinum-sisc-style-recipes.md)）与后渲染矢量 PDF/PNG 边距及视觉检查。 |
| **`journal-referee-distiller`** | 通用闭审顶刊审稿人反推引擎：通过 [mine_arxiv_revisions.py](./skills/journal-referee-distiller/scripts/mine_arxiv_revisions.py) 挖掘目标期刊近几年 arXiv 多版本（`v1 → vN`）已发表论文并做 LaTeX 语义 diff，再由 [run_codex_distill.py](./skills/journal-referee-distiller/scripts/run_codex_distill.py) 联合 AGY + Codex 反推硬指标与高频雷区，生成新的 `<journal>-referee` Skill。 |
| **`sinum-referee`** | 基于 **2024–2026 年 SINUM Vol. 62–64 的 15 篇实质修订多版本论文**，由 AGY + Codex 联合提炼的 SINUM 审稿专家与编委 Skill（实证证据见 [sinum-evidence-2024-2026.md](./skills/sinum-referee/references/sinum-evidence-2024-2026.md)）。固化 7 条 SINUM 硬指标、高频拒稿/大修雷区、5 条数值分析审稿本能与非补偿性裁决规则，支持快速单审与 **AGY + Codex 双审稿人编委裁决模式**。 |
| **`math-comp-referee`** | 基于 **2024–2026 年 AMS *Mathematics of Computation* Vol. 93–95 的 18 篇 `math.NA` 多版本论文（17 篇实质修订 + 1 篇小修对照）**，由 AGY + Codex 联合提炼的 *Math. Comp.* 审稿专家与编委 Skill（实证证据见 [math-comp-evidence-2024-2026.md](./skills/math-comp-referee/references/math-comp-evidence-2024-2026.md)）。固化 8 条 *Math. Comp.* 硬指标（泛函/迹对偶严谨性、定量收敛阶与锐度、隐含参数依赖、离散相容性与装配闭环、人造解核验与算法成本/精度披露）、5 条 AMS 数值分析审稿本能，支持单审与 **AGY + Codex 双审稿人编委裁决模式**。 |

---

## 快速安装与使用

### 安装到 Antigravity

将本目录复制到本机 Antigravity 全局插件目录即可自动热加载：

- **Linux / macOS**：`~/.gemini/config/plugins/comp-math-writing/`
- **Windows**：`%USERPROFILE%\.gemini\config\plugins\comp-math-writing\`

> 如需启用 AGY + Codex 联合学习与双审稿人模式，请确保本机已安装并登录 OpenAI Codex CLI（`codex`）以及 `python3`；如需渲染 PDF 图表页用于视觉对标，建议安装 `poppler-utils`（`pdftotext`、`pdfinfo`、`pdftoppm`）。

### 常用对话示例

- **联合学习文献并改稿**：
  > “用 `math-literature-co-study` 联合 Codex 学习 4 篇 *SINUM* / *Inverse Problems* 相关权威文献，生成 `style-dossier.md`，确认后按该标准修改我的 `manuscript.tex`。”
- **SINUM / Math. Comp. 投稿前双审稿人模拟评审**：
  > “用 `math-comp-referee`（或 `sinum-referee`）的双审稿人模式（AGY + Codex）审查我的 `manuscript.tex` 和 `figs/*.png`，输出编委裁决信、共识硬伤和逐条修改清单。”
- **为其他顶刊提炼审稿专家**：
  > “用 `journal-referee-distiller` 挖掘 *SISC*（或 *Inverse Problems*）近三年多版本 arXiv 论文，联合 Codex 提炼生成对应的 `<journal>-referee` Skill。”
- **顶刊矢量重绘**：
  > “用 `math-publication-figures` 结合 `style-dossier.md` 先给出视觉风格选项，再按期刊 1:1 版宽重绘本文插图并做后渲染检查。”

---

## 目录结构

```text
comp-math-writing/
├── plugin.json
├── README.md                              # 简体中文说明（默认）
├── README_en.md                           # English documentation
├── rules/
│   └── AGENTS.md
└── skills/
    ├── journal-referee-distiller/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── distillation-rubric.md
    │   │   └── referee-skill-template.md
    │   └── scripts/
    │       ├── mine_arxiv_revisions.py
    │       └── run_codex_distill.py
    ├── sinum-referee/
    │   ├── SKILL.md
    │   └── references/
    │       ├── sinum-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── math-comp-referee/
    │   ├── SKILL.md
    │   └── references/
    │       ├── math-comp-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── math-literature-co-study/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── learning-rubric.md
    │   │   └── codex-prompts.md
    │   └── scripts/
    │       ├── prepare_corpus.py
    │       └── run_codex_study.py
    ├── math-paper-style-benchmark/
    │   ├── SKILL.md
    │   └── references/
    │       └── abstract-framework.md
    └── math-publication-figures/
        ├── SKILL.md
        └── references/
            └── sinum-sisc-style-recipes.md
```
