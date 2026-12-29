# Everything4Math

**简体中文** | [English](./README_en.md)

面向计算数学与应用数学研究者的 AI Agent 插件与技能集合，覆盖**顶刊论文写作与润色、AGY + Codex 权威文献协同学习、闭审顶刊审稿人反推与双审稿人模拟评审、出版级矢量图绘制**，以及**国家自然科学基金（NSFC 数理学部 A01）申报书写作**。

---

## 仓库内容

### 1. Plugins（插件包）

| 插件 | 版本 | 说明 | 文档 |
| :--- | :---: | :--- | :--- |
| **`comp-math-writing`** | `1.6.0` | 计算数学与应用数学论文写作、绘图和审稿插件，含 6 条全局规则和 13 个技能。**SIAP 与 SINUM** 各有独立的文献学习、写作与模拟审稿套件，分别内置 36 篇论文的统计基线。另含 Math. Comp. 审稿及通用文献分析、写作和绘图工具。 | [中文](./plugins/comp-math-writing/README.md) / [EN](./plugins/comp-math-writing/README_en.md) |

### 2. Standalone Skills（独立技能）

| Skill | 说明 | 入口 |
| :--- | :--- | :--- |
| **`nsfc-math-proposal`** | 2026 版国家自然科学基金（NSFC 数理科学部 A01，计算数学/应用数学）申报书写作与评审自查 Skill，内置 2026 官方提纲与篇幅配额、四大计算/应用数学主线原型、5–6 图视觉锚定规范、25 项 A01 自查清单与可填写模板。 | [SKILL.md](./skills/nsfc-math-proposal/SKILL.md) |

---

## 快速安装

仓库内置跨 Agent 安装脚本 [install.sh](./install.sh)，同时支持 **整包插件安装**（Antigravity）与 **单 Skill 按需安装**（Antigravity / 项目 `.agents/skills` / Claude Code / Codex）：

```bash
git clone https://github.com/sweettooth8/Everything4Math.git
cd Everything4Math

# 查看全部可用插件与技能
./install.sh --list

# 1) 安装完整 Antigravity 插件（普通复制模式）
./install.sh --plugin comp-math-writing

# 2) 开发者软链接模式（改仓库即刻热加载生效，推荐）
./install.sh --plugin comp-math-writing --link

# 3) 按需单独安装任意一个 Skill（如只装 sinum-referee 或 nsfc-math-proposal）
./install.sh --skill sinum-referee --target antigravity   # ~/.gemini/config/skills/
./install.sh --skill sinum-referee --target claude        # ~/.claude/skills/
./install.sh --skill sinum-referee --target codex         # ~/.codex/skills/
./install.sh --skill nsfc-math-proposal --target workspace # ./.agents/skills/
```

> **Windows 手动安装**：直接将 `plugins/comp-math-writing` 复制到 `%USERPROFILE%\.gemini\config\plugins\comp-math-writing\`，或将单个 Skill 目录复制到对应工具的 `skills/` 目录。

---

## SIAP 本地文献库

[SIAP 套件](./plugins/comp-math-writing/skills/siap/SKILL.md) 面向 *SIAM Journal on Applied Mathematics*。可直接说“用 `siap-study` 离线对比逆散射的观测条件、稳定性与重建图”，也可用 `siap-write` 基于学习结果改稿，用 `siap-referee` 独立预审。

项目内的 `local-library/siap/README.md` 汇总 36 篇论文和其中 18 组修订记录。原文与版本文件由 Git 忽略，克隆项目后仍可使用[统计基线](./plugins/comp-math-writing/skills/siap-study/references/siap-quant-baseline-2024-2026.md)和[修订分析](./plugins/comp-math-writing/skills/siap-referee/references/siap-evidence-2024-2026.md)。软链接安装自动定位本地库。复制安装时，在仓库根目录执行 `export SIAP_LIBRARY="$PWD/local-library/siap"` 后启动 Agent。

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal siap --offline --topic "inverse OR scattering"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal siap --offline --discover-only
```

## SINUM 本地文献库

项目根目录下的 `local-library/` 已被 Git 忽略。完整文献、修订源码和原始分析记录仅保存在本机，克隆仓库不会取得这些文件。软链接安装会自动定位文献库。复制安装时，可在仓库根目录执行 `export SINUM_LIBRARY="$PWD/local-library/sinum"` 后启动 Agent。

| 用途 | 相对 `local-library/sinum/` 的路径 |
| --- | --- |
| 查看学习文献和分析结果 | `sinum-baseline-2024-2026/corpus/CORPUS_INDEX.md`、`QUANT_PROFILE.md` |
| 查看修订稿和版本差异 | `sinum-2024-2026-cohort/COHORT_INDEX.md`、`papers/` |

在仓库根目录运行以下命令可离线检索。新报告和工作副本放到 `.comp-math-benchmark/`，保留原始文献不变。

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" \
  --journal sinum --offline --topic "finite element OR splitting"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" \
  --journal sinum --offline --discover-only
```

`--offline` 禁止这两个脚本联网。默认先用本地结果，数量不足时联网补齐。`--force` 会跳过本地复用。`prepare_corpus.py --arxiv` 支持指定版本，省略版本时优先使用本地存档。期刊检索使用基线库，修订库中的初稿仅供单独指定或版本对照。

## 仓库目录

```text
Everything4Math/
├── README.md                              # 简体中文说明（默认）
├── README_en.md                           # English documentation
├── LICENSE                                # MIT License
├── .gitignore
├── install.sh                             # 一键安装脚本（支持插件整包 / 单 Skill / --link 软链）
├── plugins/
│   └── comp-math-writing/                 # 计算数学顶刊写作、协同文献学习、审稿与绘图插件
│       ├── plugin.json
│       ├── README.md
│       ├── README_en.md
│       ├── rules/AGENTS.md
│       └── skills/
│           ├── math-literature-co-study/
│           ├── math-paper-style-benchmark/
│           ├── math-publication-figures/
│           ├── journal-referee-distiller/
│           ├── siap/
│           ├── siap-study/
│           ├── siap-write/
│           ├── siap-referee/
│           ├── sinum/
│           ├── sinum-study/
│           ├── sinum-write/
│           ├── sinum-referee/
│           └── math-comp-referee/
└── skills/
    └── nsfc-math-proposal/                # 2026 版国自然数理学部 A01 申报书写作 Skill
```
