# Everything4Math

[简体中文](./README.md) | **English**

A curated collection of AI agent plugins and skills for computational and applied mathematics research—covering **top-journal manuscript writing, joint AGY + Codex authoritative literature co-study, closed-review journal referee distillation & dual-referee review panels, publication-grade vector figures**, and **NSFC (A01 Mathematics) grant proposal drafting**.

---

## Contents

### 1. Plugins

| Plugin | Version | Description | Docs |
| :--- | :---: | :--- | :--- |
| **`comp-math-writing`** | `1.9.0` | Computational and applied mathematics writing, figures and review. Ten rules and 24 skills include **Inverse Problems, JCP, Math. Comp., SIAP and SINUM** suites with separate baselines (36, 36, 36, 36 and 72 papers respectively), literature study, writing and simulated review, plus shared engines. | [中文](./plugins/comp-math-writing/README.md) / [EN](./plugins/comp-math-writing/README_en.md) |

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

## Local Inverse Problems library

The [Inverse Problems suite](./plugins/comp-math-writing/skills/inverse-problems/SKILL.md) targets the IOP journal. Use `inverse-problems-study` for evidence, `inverse-problems-write` for drafting and `inverse-problems-referee` for simulated review. Try comparing partial-aperture scattering papers and checking the observations required for stability.

The [source register](./plugins/comp-math-writing/skills/inverse-problems-study/references/inverse-problems-sources.md) covers [36 recent manuscripts](./plugins/comp-math-writing/skills/inverse-problems-study/references/inverse-problems-quant-baseline-2024-2026.md) plus 12 historical references, six with local full text. The [18 revision pairs](./plugins/comp-math-writing/skills/inverse-problems-referee/references/inverse-problems-evidence-2024-2026.md) belong to the recent sample. Linked installs find the Git-ignored `local-library/ip/`. For copied installs set `IP_LIBRARY` to that directory. The public checkout includes only the register, analysis and aggregate statistics.

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal ip --offline --topic "scattering"
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal ip --offline --years 1985-2019
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal ip --offline --discover-only
```

## Local JCP library

The [Journal of Computational Physics suite](./plugins/comp-math-writing/skills/jcp/SKILL.md) connects `jcp-study`, `jcp-write` and `jcp-referee`. Ask it to compare interface mass drift, revise the numerical tests and run a simulated review.

The [source register](./plugins/comp-math-writing/skills/jcp-study/references/jcp-sources.md) separates 12 historical DOI references from [36 recent author manuscripts](./plugins/comp-math-writing/skills/jcp-study/references/jcp-quant-baseline-2024-2026.md) selected by publication record, within-year citations and method coverage. [18 revision pairs](./plugins/comp-math-writing/skills/jcp-referee/references/jcp-evidence-2024-2026.md) come from the same 36 papers. Linked installs read the Git-ignored `local-library/jcp/`. For copied installs set `JCP_LIBRARY` to that directory. The checkout includes only the register, analysis and aggregate data.

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal jcp --offline --topic "level set OR immersed boundary"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal jcp --offline --discover-only
```

## Local Math. Comp. library

The [Mathematics of Computation suite](./plugins/comp-math-writing/skills/math-comp/SKILL.md) connects `math-comp-study`, `math-comp-write` and `math-comp-referee`. For example, ask it to compare finite element error estimates under different mesh assumptions, revise a proof and check its scope.

The [numerical analysis baseline](./plugins/comp-math-writing/skills/math-comp-study/references/math-comp-quant-baseline-2024-2026.md) covers 36 papers from volumes 93–95. The [18 revision pairs](./plugins/comp-math-writing/skills/math-comp-referee/references/math-comp-evidence-2024-2026.md) use their original dates. Thirteen papers overlap. PDFs, source files and revision archives stay under the Git-ignored `local-library/mcomp/`. Start at its `README.md`. Linked installs resolve this directory automatically. For a copied plugin, run `export MCOMP_LIBRARY="$PWD/local-library/mcomp"` from the checkout before starting the agent.

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal mcomp --offline --topic "finite element"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal mcomp --offline --discover-only
```

## Local SIAP library

The [SIAP suite](./plugins/comp-math-writing/skills/siap/SKILL.md) covers *SIAM Journal on Applied Mathematics*. Use `siap-study` to compare observation regimes and evidence, `siap-write` to revise a draft and `siap-referee` for a simulated review.

The private index at `local-library/siap/README.md` covers 36 papers and 18 revision pairs from that sample. Git excludes the library. The [quantitative baseline](./plugins/comp-math-writing/skills/siap-study/references/siap-quant-baseline-2024-2026.md) and [revision analysis](./plugins/comp-math-writing/skills/siap-referee/references/siap-evidence-2024-2026.md) ship with the plugin. Linked installs locate the library automatically. For a copy, set `export SIAP_LIBRARY="$PWD/local-library/siap"` at the repository root before starting the agent.

```bash
SKILLS=plugins/comp-math-writing/skills
python3 "$SKILLS/math-literature-co-study/scripts/prepare_corpus.py" --journal siap --offline --topic "inverse OR scattering"
python3 "$SKILLS/journal-referee-distiller/scripts/mine_arxiv_revisions.py" --journal siap --offline --discover-only
```

## Local SINUM library

The [SINUM baseline](./plugins/comp-math-writing/skills/sinum-study/references/sinum-quant-baseline-2024-2026.md) includes 72 papers, 24 per year from 2024 to 2026. The local archive also contains 16 revision pairs, covering 73 distinct articles across both collections. Read `local-library/sinum/sinum-dossier.md` for notes on the 36 additions and five topic comparisons.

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
    └── nsfc-math-proposal/                # 2026 NSFC A01 math grant proposal skill
```
