# Everything4Math

[简体中文](./README.md) | **English**

A curated collection of AI agent plugins and skills for computational and applied mathematics research—covering **top-journal manuscript writing, joint AGY + Codex authoritative literature co-study, closed-review journal referee distillation & dual-referee review panels, publication-grade vector figures**, and **NSFC (A01 Mathematics) grant proposal drafting**.

---

## Contents

### 1. Plugins

| Plugin | Version | Description | Docs |
| :--- | :---: | :--- | :--- |
| **`comp-math-writing`** | `1.5.0` | End-to-end top-journal writing, literature co-study, 4-layer quantitative profiling, peer-review, and vector figure suite for *SINUM*, *SISC*, *SIIMS*, *Inverse Problems*, *Math. Comp.*, *Numer. Math.*, and *JCP*. Bundles 6 global guardrails and 9 coordinated skills: the full **`sinum` study-write-referee suite** (`sinum`, `sinum-study` with 36-paper 2024–2026 baseline, study-grounded `sinum-write`, `sinum-referee`), `math-comp-referee`, and shared engines (`math-literature-co-study`, `math-paper-style-benchmark`, `math-publication-figures`, `journal-referee-distiller`). | [中文](./plugins/comp-math-writing/README.md) / [EN](./plugins/comp-math-writing/README_en.md) |

### 2. Standalone Skills

| Skill | Description | Entry |
| :--- | :--- | :--- |
| **`nsfc-math-proposal`** | 2026-edition NSFC (Division A01, Computational & Applied Mathematics) grant proposal writing and review-audit skill, including the 2026 official outline, 4 math research archetypes, visual figure anchoring guidelines, a 25-item A01 panel checklist, and ready-to-fill templates. | [SKILL.md](./skills/nsfc-math-proposal/SKILL.md) |

---

## Quick Installation

Use the bundled cross-agent installer [install.sh](./install.sh) to install either a **full Antigravity plugin** or **any individual skill** (for Antigravity, project `.agents/skills`, Claude Code, Codex, or a custom directory):

```bash
git clone https://github.com/sweettooth8/Everything4Math.git
cd Everything4Math

# List all plugins and individually installable skills
./install.sh --list

# 1) Install full Antigravity plugin (copy mode)
./install.sh --plugin comp-math-writing

# 2) Contributor symlink mode (live reload directly from the repo)
./install.sh --plugin comp-math-writing --link

# 3) Install any individual skill (standalone or plugin-bundled)
./install.sh --skill sinum-referee --target antigravity    # ~/.gemini/config/skills/
./install.sh --skill sinum-referee --target claude         # ~/.claude/skills/
./install.sh --skill sinum-referee --target codex          # ~/.codex/skills/
./install.sh --skill nsfc-math-proposal --target workspace # ./.agents/skills/
```

> **Windows manual install**: copy `plugins/comp-math-writing` to `%USERPROFILE%\.gemini\config\plugins\comp-math-writing\`, or copy any individual skill folder into your agent's `skills/` directory.

---

## Repository Structure

```text
Everything4Math/
├── README.md                              # Default (Simplified Chinese)
├── README_en.md                           # English documentation
├── LICENSE                                # MIT License
├── .gitignore
├── install.sh                             # Portable installer (plugin / single skill / --link)
├── plugins/
│   └── comp-math-writing/                 # Computational math writing, co-study, referee & figures plugin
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
    └── nsfc-math-proposal/                # 2026 NSFC A01 math grant proposal skill
```
