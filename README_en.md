# Everything4Math

[简体中文](./README.md) | **English**

A curated collection of AI agent plugins and skills for computational and applied mathematics research—covering **top-journal manuscript writing, joint AGY + Codex authoritative literature co-study, closed-review journal referee distillation & dual-referee review panels, publication-grade vector figures**, and **NSFC (A01 Mathematics) grant proposal drafting**.

---

## Contents

### 1. Plugins

| Plugin | Version | Description | Docs |
| :--- | :---: | :--- | :--- |
| **`comp-math-writing`** | `1.6.0` | Computational and applied mathematics writing, figures and review. Six rules and 13 skills include **SIAP and SINUM** suites with separate 36-paper baselines, literature study, writing and simulated review, plus Math. Comp. refereeing and shared engines. | [中文](./plugins/comp-math-writing/README.md) / [EN](./plugins/comp-math-writing/README_en.md) |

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

## Local SIAP library

The [SIAP suite](./plugins/comp-math-writing/skills/siap/SKILL.md) covers *SIAM Journal on Applied Mathematics*. Use `siap-study` to compare observation regimes and evidence, `siap-write` to revise a draft and `siap-referee` for a simulated review.

The private index at `local-library/siap/README.md` covers 36 papers and 18 revision pairs from that sample. Git excludes the library. The [quantitative baseline](./plugins/comp-math-writing/skills/siap-study/references/siap-quant-baseline-2024-2026.md) and [revision analysis](./plugins/comp-math-writing/skills/siap-referee/references/siap-evidence-2024-2026.md) ship with the plugin. Linked installs locate the library automatically. For a copy, set `export SIAP_LIBRARY="$PWD/local-library/siap"` at the repository root before starting the agent.

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal siap --offline --topic "inverse OR scattering"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal siap --offline --discover-only
```

## Local SINUM library

Git ignores `local-library/`. Cloning the project does not fetch the papers.
Linked installs resolve the checkout automatically. For copied installs,
run `export SINUM_LIBRARY="$PWD/local-library/sinum"` at the repository root
before starting the agent. Use `sinum-baseline-2024-2026/corpus/` for study
and `sinum-2024-2026-cohort/` for revision pairs within that directory.
Keep working copies under `.comp-math-benchmark/`.

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" \
  --journal sinum --offline --topic "finite element OR splitting"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" \
  --journal sinum --offline --discover-only
```

Both commands prioritize local results and can fill gaps online. Use
`--offline` to disable network access or `--force` for a deliberate refresh.
`prepare_corpus.py --arxiv` honors explicit versions and prefers archived
versions for bare IDs. Journal searches use the baseline corpus. Initial
drafts from the revision cohort are available separately by version.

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
    └── nsfc-math-proposal/                # 2026 NSFC A01 math grant proposal skill
```
