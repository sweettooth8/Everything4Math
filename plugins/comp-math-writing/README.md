# Computational Math Writing & Figures（计算数学顶刊写作、审稿与绘图插件）

**简体中文** | [English](./README_en.md)

面向计算数学与应用数学论文（*SINUM*、*SISC*、*SIAP*、*SIIMS*、*Inverse Problems*、*Math. Comp.*、*Numer. Math.*、*JCP*）的 Antigravity 插件套件，整合了 **AGY + Codex 联合权威文献学习**、**基于 arXiv `v1 → vN` 修订法证的顶刊审稿专家提炼与模拟评审**、**顶刊全文风格对标** 以及 **1:1 期刊版宽矢量绘图工作流**。

---

## 核心组件

### 全局写作与审稿硬约束（`rules/AGENTS.md`）

插件启用后自动在所有对话中生效，强制执行 10 条计算数学手稿护栏：

1. **正文禁用商业软件/求解器产品名**：仅描述数学离散格式与数值算法，不出现 `MATLAB`、`Python`、`SciPy`、`ode15s` 等工具名（除非明确要求软件声明）。
2. **定理环境不加解释性 `[...]` 副标题**：仅保留经典定理名或文献引用（如 `[Gauss--Bonnet]`、`[12, Theorem 3.1]`）。
3. **图表标题严格控制在 1–2 行**：仅说明对象与 `(a)`–`(c)` 子图映射，参数设置与结论分析放在正文段落中。
4. **不附加投稿系统样板章节**：不自动添加 `Data availability`、`Competing interests`、`Ethical approval`、`CRediT` 等尾部声明。
5. **联合文献学习、定量画像与写作/绘图联动**：改稿或画图前优先通过目标期刊套件的学习 Skill（如 `sinum` / `sinum-study`）或 `math-literature-co-study` 联合 Codex 学习权威文献并输出四维定量统计与 `inverse-problems-dossier.md` / `jcp-dossier.md` / `math-comp-dossier.md` / `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md`，再联动写作润色与绘图。
6. **基于实证的期刊套件与审稿专家评审**：投稿前调用对应期刊的套件与实证审稿 Skill（如 `sinum` 套件、`math-comp-referee`）做单/双审稿人预审，或使用 `journal-referee-distiller` 为新目标期刊提炼审稿专家/完整套件。
7. **客观引言**。反问题论文在观测模型后用一句话明确待求量和已知数据。
8. **定理层次**。前置假设，分项证明，避免斜体伪标题。
9. **精简符号**。排查同符异义，区分渐近等价与同阶估计。
10. **数值实验**。按编号算例组织可复现的设置，配合紧凑表格和简短分析。

---

### 内置 24 个 Skills（期刊套件组 + 通用底层引擎）

#### 1. `sinum` 期刊套件组（SINUM 学-写-审全流程闭环）

| Skill | 定位与能力 |
| :--- | :--- |
| **`sinum`** | **SINUM 总控路由入口**：按论文所处阶段串联“同领域文献定性+定量学习（`sinum-study`）→ 基于 Study 结果强约束执笔（`sinum-write` + `math-publication-figures`）→ 投稿前双审稿人模拟评审（`sinum-referee`）”。 |
| [`sinum-study`](./skills/sinum-study/SKILL.md) | 以[72 篇 SINUM 论文](./skills/sinum-study/references/sinum-quant-baseline-2024-2026.md)为基线，2024–2026 年每年 24 篇。按方向分析定理和图表，比较手稿与样本。`local-library/sinum/sinum-dossier.md` 含五个方向的对比、新增 36 篇的逐篇笔记和图表核验范围。 |
| **`sinum-write`** | **基于 Study 结果的 SINUM 写作与改稿引擎**：强制执行 **先学后写门控（Study-Before-Write Gate）**，无 `sinum-dossier.md` + `QUANT_PROFILE.md` 不泛泛动笔；动笔前构建显式 **Study-to-Write 写作契约**，将学到的定性叙事/定理编排/实验递进与定量 IQR 预算逐项绑定到各章节，并在执笔阶段前置规避 `sinum-referee` 的 7 条硬指标雷区；写完后强制重跑 `quant_profile_corpus.py` 输出写前后定量对比、LaTeX 护栏审计与 Study 溯源清单。 |
| **`sinum-referee`** | **SINUM 审稿专家与编委**：基于 **2024–2026 年 SINUM Vol. 62–64 的 15 篇实质修订多版本论文**由 AGY + Codex 联合提炼（[sinum-evidence-2024-2026.md](./skills/sinum-referee/references/sinum-evidence-2024-2026.md)），固化 7 条 SINUM 硬指标、高频拒稿/大修雷区、5 条数值分析审稿本能与非补偿性裁决规则，支持快速单审与 **AGY + Codex 双审稿人编委裁决模式**。 |

#### 2. `siap` 期刊套件组

面向 [SIAM Journal on Applied Mathematics](https://www.siam.org/publications/siam-journals/siam-journal-on-applied-mathematics/)，围绕科学问题、数学方法与模型可检验的结论组织论文。

| Skill | 用途 |
| --- | --- |
| [`siap`](./skills/siap/SKILL.md) | 协调文献学习、写作、绘图与模拟审稿。也可单独调用各阶段。 |
| [`siap-study`](./skills/siap-study/SKILL.md) | 本地优先筛选文献，将细分方向和手稿与[36 篇 SIAP 样本](./skills/siap-study/references/siap-quant-baseline-2024-2026.md)对照，产出 `siap-dossier.md` 和 `QUANT_PROFILE.md`。 |
| [`siap-write`](./skills/siap-write/SKILL.md) | 依据对应方向的学习结果修改模型、分析与解释，比较改写前后的定量指标。 |
| [`siap-referee`](./skills/siap-referee/SKILL.md) | 基于[18 组公开修订记录](./skills/siap-referee/references/siap-evidence-2024-2026.md)检查建模、证明、适用条件和证据，支持单审与双审。 |

#### 3. `math-comp` 期刊套件组

| Skill | 用途 |
| --- | --- |
| [`math-comp`](./skills/math-comp/SKILL.md) | 协调 Mathematics of Computation 数值分析论文的文献学习、写作、绘图和预审。 |
| [`math-comp-study`](./skills/math-comp-study/SKILL.md) | 对照[36 篇样本](./skills/math-comp-study/references/math-comp-quant-baseline-2024-2026.md)分析同方向定理、证明和图表，输出 `math-comp-dossier.md` 和 `QUANT_PROFILE.md`。 |
| [`math-comp-write`](./skills/math-comp-write/SKILL.md) | 依据学习结果核对函数空间、常数依赖、离散化与误差阶，并比较修改前后的指标。 |
| [`math-comp-referee`](./skills/math-comp-referee/SKILL.md) | 依据[18 组修订记录](./skills/math-comp-referee/references/math-comp-evidence-2024-2026.md)检查证明、尖锐性与计算证据，支持单审与双审。 |

两个检索脚本均支持 `--journal mcomp --offline`。软链接安装自动读取 `local-library/mcomp/`，复制安装可用 `MCOMP_LIBRARY` 指向该目录。Git 忽略论文原文和修订源码。

#### 4. `jcp` 期刊套件组

| Skill | 用途 |
| --- | --- |
| [`jcp`](./skills/jcp/SKILL.md) | 协调 Journal of Computational Physics 论文的文献对标、方法写作、绘图和预审。 |
| [`jcp-study`](./skills/jcp-study/SKILL.md) | 核实[选文依据与 DOI](./skills/jcp-study/references/jcp-sources.md)，对照[36 篇近期样本](./skills/jcp-study/references/jcp-quant-baseline-2024-2026.md)，输出 `jcp-dossier.md` 和 `QUANT_PROFILE.md`。 |
| [`jcp-write`](./skills/jcp-write/SKILL.md) | 核对离散更新、算例验证、物理量和等精度成本，比较修改前后的指标。 |
| [`jcp-referee`](./skills/jcp-referee/SKILL.md) | 参考样本中的[18 组修订记录](./skills/jcp-referee/references/jcp-evidence-2024-2026.md)进行单人或双人模拟审稿。 |

两个脚本都支持 `--journal jcp --offline`。软链接安装自动读取 `local-library/jcp/`，复制安装可用 `JCP_LIBRARY` 指向该目录。

#### 5. `inverse-problems` 期刊套件组

| Skill | 用途 |
| --- | --- |
| [`inverse-problems`](./skills/inverse-problems/SKILL.md) | 协调 IOP 反问题期刊的学习、写作、绘图与预审。 |
| [`inverse-problems-study`](./skills/inverse-problems-study/SKILL.md) | 对照[选文清单](./skills/inverse-problems-study/references/inverse-problems-sources.md)和[36 篇近期样本](./skills/inverse-problems-study/references/inverse-problems-quant-baseline-2024-2026.md)，输出 `inverse-problems-dossier.md` 和 `QUANT_PROFILE.md`。 |
| [`inverse-problems-write`](./skills/inverse-problems-write/SKILL.md) | 核对观测、唯一性、稳定性、正则化和重建误差，比较改稿前后的结果。 |
| [`inverse-problems-referee`](./skills/inverse-problems-referee/SKILL.md) | 依据[18 组修订对照](./skills/inverse-problems-referee/references/inverse-problems-evidence-2024-2026.md)进行单人或双人模拟审稿。 |

两个脚本都支持 `--journal ip --offline`。软链接安装自动读取 `local-library/ip/`，复制安装可用 `IP_LIBRARY` 指向该目录。查经典全文时为学习脚本添加 `--years 1985-2019`。

#### 6. 通用引擎

| Skill | 定位与能力 |
| :--- | :--- |
| **`math-literature-co-study`** | 通用 **AGY + Codex 联合权威文献学习 + 定量画像底层引擎**：内置已录用期刊定向检索脚本 [prepare_corpus.py](./skills/math-literature-co-study/scripts/prepare_corpus.py)、四维定量统计引擎 [quant_profile_corpus.py](./skills/math-literature-co-study/scripts/quant_profile_corpus.py)、7 类图片/3 类表格标准体系 [figure-taxonomy.md](./skills/math-literature-co-study/references/figure-taxonomy.md) 与 [run_codex_study.py](./skills/math-literature-co-study/scripts/run_codex_study.py)。 |
| **`math-paper-style-benchmark`** | 消费 `inverse-problems-dossier.md` / `jcp-dossier.md` / `math-comp-dossier.md` / `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md` 及 `QUANT_PROFILE.md` 定量合理带（IQR），对标权威文献重构摘要、引言与全文叙事节奏、定理-证明衔接与实验阐述，并执行投稿前 LaTeX 自动化审计（支持嵌套花括号的长 `\caption` 检测）。 |
| **`math-publication-figures`** | 消费 `inverse-problems-dossier.md` / `jcp-dossier.md` / `math-comp-dossier.md` / `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md` 的图表配比预算与样张，执行绘图前视觉风格选型、1:1 期刊 `\textwidth` 原生 LaTeX/PGF 排版（[sinum-sisc-style-recipes.md](./skills/math-publication-figures/references/sinum-sisc-style-recipes.md)）与后渲染视觉检查。 |
| **`journal-referee-distiller`** | 闭审顶刊审稿专家与全套件提炼引擎：通过 [mine_arxiv_revisions.py](./skills/journal-referee-distiller/scripts/mine_arxiv_revisions.py) 与 [run_codex_distill.py](./skills/journal-referee-distiller/scripts/run_codex_distill.py) 反推任意顶刊硬指标，可生成单个 `<journal>-referee` 或仿照 `sinum` 范式生成整套 `<journal>` / `<journal>-study` / `<journal>-referee` 套件。 |

---

## 快速安装与使用

### 安装到 Antigravity

将本目录复制到本机 Antigravity 全局插件目录即可自动热加载：

- **Linux / macOS**：`~/.gemini/config/plugins/comp-math-writing/`
- **Windows**：`%USERPROFILE%\.gemini\config\plugins\comp-math-writing\`

> 如需启用 AGY + Codex 联合学习与双审稿人模式，请确保本机已安装并登录 OpenAI Codex CLI（`codex`）以及 `python3`；如需渲染 PDF 图表页用于视觉对标，建议安装 `poppler-utils`（`pdftotext`、`pdfinfo`、`pdftoppm`）。

SIAP 资料存放在仓库的 `local-library/siap/`，复制安装时将环境变量 `SIAP_LIBRARY` 设为该目录的绝对路径。学习与修订检索脚本支持 `--journal siap --offline`，不带 `--offline` 时会在本地数量不足时联网补充。

### 常用对话示例

- **SIAP 论文写作与预审**
  > “请用 `siap` 套件分析逆散射论文的观测设置、定理条件和误差图，基于同方向样本修改我的引言，再用 `siap-referee` 预审。”

- **SINUM 领域权威文献定性学习 + 严格定量统计**：
  > “用 `sinum-study` 收集 SINUM 近五年关于【低正则时间分裂 / HHO / 反问题】的已录用论文，不仅学习写作和理论推导风格，还定量统计每篇的摘要字数、Introduction 字数、各章占比、每篇图数与 7 类图片占比，并与我的 `manuscript.tex` 做偏离度对比。”
- **按 `sinum` 套件全流程准备投稿**：
  > “按 `sinum` 套件推进我的 `manuscript.tex`：先用 `sinum-study` 建立同领域定量+定性基线，再用 `sinum-write` 严格基于学到的 Dossier 与定量预算改写正文（联动 `math-publication-figures` 重绘矢量图），最后跑 `sinum-referee` 双审稿人（AGY + Codex）预审。”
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
    ├── siap/
    │   └── SKILL.md
    ├── siap-study/
    │   ├── SKILL.md
    │   └── references/
    │       ├── siap-quant-baseline-2024-2026.md
    │       └── siap-baseline-2024-2026.json
    ├── siap-write/
    │   └── SKILL.md
    ├── siap-referee/
    │   ├── SKILL.md
    │   └── references/
    │       ├── siap-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── sinum/                             # SINUM 期刊套件总控路由
    │   └── SKILL.md
    ├── sinum-study/                       # SINUM 同领域录用文献学习 + 四维定量画像
    │   ├── SKILL.md
    │   └── references/
    │       ├── sinum-quant-baseline-2024-2026.md
    │       └── sinum-baseline-2024-2026.json
    ├── sinum-write/                       # 基于 Study 结果强约束的 SINUM 写作引擎
    │   └── SKILL.md
    ├── sinum-referee/                     # SINUM 审稿专家（v1->vN 实证）
    │   ├── SKILL.md
    │   └── references/
    │       ├── sinum-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── math-comp/
    │   └── SKILL.md
    ├── math-comp-study/
    │   ├── SKILL.md
    │   └── references/
    │       ├── math-comp-quant-baseline-2024-2026.md
    │       └── math-comp-baseline-2024-2026.json
    ├── math-comp-write/
    │   └── SKILL.md
    ├── math-comp-referee/                 # Math. Comp. 审稿专家（v1->vN 实证）
    │   ├── SKILL.md
    │   └── references/
    │       ├── math-comp-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── jcp/
    │   └── SKILL.md
    ├── jcp-study/
    │   ├── SKILL.md
    │   └── references/
    │       ├── jcp-sources.md
    │       ├── jcp-quant-baseline-2024-2026.md
    │       └── jcp-baseline-2024-2026.json
    ├── jcp-write/
    │   └── SKILL.md
    ├── jcp-referee/
    │   ├── SKILL.md
    │   └── references/
    │       ├── jcp-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── inverse-problems/
    │   └── SKILL.md
    ├── inverse-problems-study/
    │   ├── SKILL.md
    │   └── references/
    │       ├── inverse-problems-sources.md
    │       ├── inverse-problems-quant-baseline-2024-2026.md
    │       └── inverse-problems-baseline-2024-2026.json
    ├── inverse-problems-write/
    │   └── SKILL.md
    ├── inverse-problems-referee/
    │   ├── SKILL.md
    │   └── references/
    │       ├── inverse-problems-evidence-2024-2026.md
    │       └── referee-report-template.md
    ├── journal-referee-distiller/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── distillation-rubric.md
    │   │   └── referee-skill-template.md
    │   └── scripts/
    │       ├── mine_arxiv_revisions.py
    │       └── run_codex_distill.py
    ├── math-literature-co-study/
    │   ├── SKILL.md
    │   ├── references/
    │   │   ├── figure-taxonomy.md
    │   │   ├── learning-rubric.md
    │   │   └── codex-prompts.md
    │   └── scripts/
    │       ├── prepare_corpus.py
    │       ├── quant_profile_corpus.py
    │       └── run_codex_study.py
    ├── math-paper-style-benchmark/
    │   └── SKILL.md
    └── math-publication-figures/
        ├── SKILL.md
        └── references/
            └── sinum-sisc-style-recipes.md
```
