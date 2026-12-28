# Everything4Math

**简体中文** | [English](./README_en.md)

面向计算数学与应用数学研究者的 AI Agent 插件与技能集合，覆盖**顶刊论文写作与润色、AGY + Codex 权威文献协同学习、闭审顶刊审稿人反推与双审稿人模拟评审、出版级矢量图绘制**，以及**国家自然科学基金（NSFC 数理学部 A01）申报书写作**。

---

## 仓库内容

### 1. Plugins（插件包）

| 插件 | 版本 | 说明 | 文档 |
| :--- | :---: | :--- | :--- |
| **`comp-math-writing`** | `1.5.0` | 计算数学顶刊写作、协同文献学习、四维定量画像、审稿与绘图完整插件（适用于 *SINUM*、*SISC*、*SIIMS*、*Inverse Problems*、*Math. Comp.*、*Numer. Math.*、*JCP*）。包含 6 条全局护栏及 9 个联动 Skills：完整 **`sinum` 学-写-审套件**（`sinum`、`sinum-study` 内置 36 篇 SINUM 2024–2026 基线、`sinum-write` 强制基于 Study 结果执笔、`sinum-referee`）、`math-comp-referee` 及通用引擎（`math-literature-co-study`、`math-paper-style-benchmark`、`math-publication-figures`、`journal-referee-distiller`）。 | [中文](./plugins/comp-math-writing/README.md) / [EN](./plugins/comp-math-writing/README_en.md) |

### 2. Standalone Skills（独立技能）

| Skill | 说明 | 入口 |
| :--- | :--- | :--- |
| **`nsfc-math-proposal`** | 2026 版国家自然科学基金（NSFC 数理科学部 A01，计算数学/应用数学）申报书写作与评审自查 Skill，内置 2026 官方提纲与篇幅配额、四大计算/应用数学主线原型、5–6 图视觉锚定规范、25 项 A01 自查清单与可填写模板。 | [SKILL.md](./skills/nsfc-math-proposal/SKILL.md) |

---

## 快速安装

### 安装 `comp-math-writing` 插件（Antigravity）

将 `plugins/comp-math-writing` 复制到本机 Antigravity 全局插件目录即可自动加载生效：

- **Linux / macOS**：`~/.gemini/config/plugins/comp-math-writing/`
- **Windows**：`%USERPROFILE%\.gemini\config\plugins\comp-math-writing\`

```bash
# 示例（克隆仓库后复制）
mkdir -p ~/.gemini/config/plugins
cp -r plugins/comp-math-writing ~/.gemini/config/plugins/
```

### 安装独立 Skill（`nsfc-math-proposal`）

将 `skills/nsfc-math-proposal` 复制到全局或项目工作区的 Skills 目录：

- **全局**：`~/.gemini/config/skills/nsfc-math-proposal/`
- **单项目**：`<workspace>/.agents/skills/nsfc-math-proposal/`

---

## 仓库目录

```text
Everything4Math/
├── README.md                              # 简体中文说明（默认）
├── README_en.md                           # English documentation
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
│           ├── sinum/
│           ├── sinum-study/
│           ├── sinum-write/
│           ├── sinum-referee/
│           └── math-comp-referee/
└── skills/
    └── nsfc-math-proposal/                # 2026 版国自然数理学部 A01 申报书写作 Skill
```
