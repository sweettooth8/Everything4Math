# Everything4Math

**简体中文** | [English](./README_en.md)

面向计算数学与应用数学研究者的 AI Agent 插件与技能集合，覆盖**顶刊论文写作与润色、AGY + Codex 权威文献协同学习、闭审顶刊审稿人反推与双审稿人模拟评审、出版级矢量图绘制**，以及**国家自然科学基金（NSFC 数理学部 A01）申报书写作**。

---

## 仓库内容

### 1. Plugins（插件包）

| 插件 | 版本 | 说明 | 文档 |
| :--- | :---: | :--- | :--- |
| **`comp-math-writing`** | `1.9.0` | 计算数学与应用数学论文写作、绘图和审稿插件，含 10 条全局规则和 24 个技能。**Inverse Problems、JCP、Math. Comp.、SIAP 与 SINUM** 各有独立的文献学习、写作与模拟审稿套件，其中 SINUM 统计样本为 72 篇，其余四个期刊各 36 篇。另含通用文献分析、写作和绘图工具。 | [中文](./plugins/comp-math-writing/README.md) / [EN](./plugins/comp-math-writing/README_en.md) |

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

## Inverse Problems 本地文献库

[Inverse Problems 套件](./plugins/comp-math-writing/skills/inverse-problems/SKILL.md) 面向 IOP 出版的同名期刊。可用 `inverse-problems-study` 查找权威论文，`inverse-problems-write` 对照证据改稿，`inverse-problems-referee` 做模拟审稿。例如，“用 `inverse-problems` 离线对比有限孔径散射的观测条件，检查我的稳定性估计和实验。”

[选文清单](./plugins/comp-math-writing/skills/inverse-problems-study/references/inverse-problems-sources.md)包括[36 篇近期论文](./plugins/comp-math-writing/skills/inverse-problems-study/references/inverse-problems-quant-baseline-2024-2026.md)和 12 篇经典论文，经典论文中 6 篇有本地全文。[18 组修订对照](./plugins/comp-math-writing/skills/inverse-problems-referee/references/inverse-problems-evidence-2024-2026.md)均来自近期样本。软链接安装自动定位 Git 忽略的 `local-library/ip/`，复制安装可设置 `IP_LIBRARY` 指向该目录。公开仓库只提供清单、分析和汇总统计。

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal ip --offline --topic "scattering"
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal ip --offline --years 1985-2019
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal ip --offline --discover-only
```

## JCP 本地文献库

[Journal of Computational Physics 套件](./plugins/comp-math-writing/skills/jcp/SKILL.md) 包含 `jcp-study`、`jcp-write` 和 `jcp-referee`。例如，“用 `jcp` 离线比较界面追踪论文中的质量漂移，修改我的验证算例，再做模拟审稿。”

[选文依据与 DOI 清单](./plugins/comp-math-writing/skills/jcp-study/references/jcp-sources.md)分列 12 篇经典文献索引和[36 篇近期作者稿](./plugins/comp-math-writing/skills/jcp-study/references/jcp-quant-baseline-2024-2026.md)。近期样本按正式发表记录、同年被引数和方法覆盖筛选，其中 18 篇有[修订对照](./plugins/comp-math-writing/skills/jcp-referee/references/jcp-evidence-2024-2026.md)。文献仅保存在 Git 忽略的 `local-library/jcp/`，软链接安装自动定位，复制安装可设置 `JCP_LIBRARY` 指向该目录。仓库只提供参考清单、统计和分析。

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal jcp --offline --topic "level set OR immersed boundary"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal jcp --offline --discover-only
```

## Math. Comp. 本地文献库

[Mathematics of Computation 套件](./plugins/comp-math-writing/skills/math-comp/SKILL.md) 串联 `math-comp-study`、`math-comp-write` 和 `math-comp-referee`。例如，“用 `math-comp` 离线比较有限元论文的网格假设和误差估计，修改我的证明，再检查结论的适用范围。”

[数值分析样本](./plugins/comp-math-writing/skills/math-comp-study/references/math-comp-quant-baseline-2024-2026.md)按第 93–95 卷各选 12 篇，共 36 篇。[18 组修订记录](./plugins/comp-math-writing/skills/math-comp-referee/references/math-comp-evidence-2024-2026.md)保留原有的录用或发表年份，其中 13 组与学习样本重叠。PDF、TeX 和版本文件仅保存在 Git 忽略的 `local-library/mcomp/`，索引为该目录下的 `README.md`。软链接安装自动定位，复制安装时可在仓库根目录执行 `export MCOMP_LIBRARY="$PWD/local-library/mcomp"` 后启动 Agent。

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal mcomp --offline --topic "finite element"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal mcomp --offline --discover-only
```

## SIAP 本地文献库

[SIAP 套件](./plugins/comp-math-writing/skills/siap/SKILL.md) 面向 *SIAM Journal on Applied Mathematics*。可直接说“用 `siap-study` 离线对比逆散射的观测条件、稳定性与重建图”，也可用 `siap-write` 基于学习结果改稿，用 `siap-referee` 独立预审。

项目内的 `local-library/siap/README.md` 汇总 36 篇论文和其中 18 组修订记录。原文与版本文件由 Git 忽略，克隆项目后仍可使用[统计基线](./plugins/comp-math-writing/skills/siap-study/references/siap-quant-baseline-2024-2026.md)和[修订分析](./plugins/comp-math-writing/skills/siap-referee/references/siap-evidence-2024-2026.md)。软链接安装自动定位本地库。复制安装时，在仓库根目录执行 `export SIAP_LIBRARY="$PWD/local-library/siap"` 后启动 Agent。

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal siap --offline --topic "inverse OR scattering"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal siap --offline --discover-only
```

## SINUM 本地文献库

[SINUM 统计基线](./plugins/comp-math-writing/skills/sinum-study/references/sinum-quant-baseline-2024-2026.md)含 72 篇论文，2024–2026 年每年 24 篇。另有 16 组修订稿，两库去重共 73 篇。`local-library/sinum/sinum-dossier.md` 汇总五个方向的比较和新增 36 篇的研读记录。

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
│           ├── math-comp/
│           ├── math-comp-study/
│           ├── math-comp-write/
│           ├── math-comp-referee/
│           ├── jcp/
│           ├── jcp-study/
│           ├── jcp-write/
│           ├── jcp-referee/
│           ├── inverse-problems/
│           ├── inverse-problems-study/
│           ├── inverse-problems-write/
│           └── inverse-problems-referee/
└── skills/
    └── nsfc-math-proposal/                # 2026 版国自然数理学部 A01 申报书写作 Skill
```
