# Computational Math Writing & Figures

[简体中文](./README.md) | **English**

Top-journal writing standards, joint **Antigravity (AGY) + Codex** authoritative literature co-study, empirically distilled journal referee panels (from arXiv `v1 → vN` revision forensics), and publication-grade vector figure workflows for computational and applied mathematics manuscripts (*SIAP*, *SINUM*, *SISC*, *SIIMS*, *Inverse Problems*, *Math. Comp.*, *Numer. Math.*, *JCP*).

---

## Components

### Global Rules (`rules/AGENTS.md`)

Always active while the plugin is enabled. Enforces six manuscript & review invariants:

1. **No software or solver product names in prose** — describe only mathematical discretizations and numerical algorithms unless an implementation statement is explicitly requested.
2. **Unlabelled theorem-like environments** — omit explanatory `[...]` subtitles on `theorem`, `lemma`, `proposition`, `corollary`, and `assumption` blocks (reserve optional brackets strictly for classical names or literature citations).
3. **Concise 1–2 line captions** — keep figure and table captions limited to the subject and `(a)`–`(c)` subpanel mapping; place parameters and takeaways in body text.
4. **No submission-portal boilerplate** — avoid unrequested `Data availability`, `Competing interests`, `Ethical approval`, or `CRediT` sections in `.tex` manuscripts.
5. **Joint literature learning, quantitative profiling & style/figure workflows** — activate the target journal suite's study skill (`sinum` / `sinum-study`) or `math-literature-co-study` to run joint AGY + Codex learning plus 4-layer quantitative profiling into `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md`, then apply `math-paper-style-benchmark` and `math-publication-figures`.
6. **Empirically distilled journal suites & refereeing** — run target-journal suites (`sinum`, `sinum-study`, `sinum-referee`, `math-comp-referee`, or distill a new journal via `journal-referee-distiller`) for pre-submission audits and dual-referee AGY + Codex editorial panels.

### Skills (13 Coordinated Skills)

#### SINUM Journal Skill Suite (`sinum` / `sinum-study` / `sinum-write` / `sinum-referee`)
- **`sinum`** (`skills/sinum/`): Umbrella coordinator routing end-to-end *SIAM Journal on Numerical Analysis* manuscript preparation across `sinum-study` → `sinum-write` (+ `math-publication-figures`) → `sinum-referee`.
- **`sinum-study`** (`skills/sinum-study/`): Learns and quantitatively profiles confirmed accepted/published SINUM papers in any target subfield. Bundles a pre-mined **36-paper 2024–2026 SINUM Vol. 62–64 Tier-1 quantitative baseline** (`references/sinum-quant-baseline-2024-2026.md` + `sinum-baseline-2024-2026.json`) and runs on-demand Tier-2 subfield studies producing 4-layer quantitative budgets (Mean/Median/IQR for Abstract/Intro/section words, theorem density, figure/subpanel counts, visually verified 7-class figure-type shares & 3-class table shares, Subfield-vs-SINUM deltas, and user draft deviation audits) plus a reconciled AGY × Codex `sinum-dossier.md`.
- **`sinum-write`** (`skills/sinum-write/`): Study-grounded SINUM manuscript writer enforcing a mandatory **Study-Before-Write Gate** (requires `sinum-dossier.md` + `QUANT_PROFILE.md` before drafting/rewriting), building an explicit Study-to-Write Contract, proactively closing `sinum-referee`'s 7 hard bars while drafting, and running Before-vs.-After quantitative re-audits plus LaTeX guardrail verification and a Study-to-Write traceability report.
- **`sinum-referee`** (`skills/sinum-referee/`): Empirically distilled **SINUM** referee & Associate Editor expert grounded in 15 substantive 2024–2026 (`Vol. 62–64`) `v1 → vN` arXiv revisions jointly analyzed by AGY + Codex (7 empirical hard bars, recurring landmines, 5 referee instincts, single-referee & dual-referee AGY + Codex modes).

#### SIAP journal suite

- [`siap`](./skills/siap/SKILL.md) coordinates [SIAM Journal on Applied Mathematics](https://www.siam.org/publications/siam-journals/siam-journal-on-applied-mathematics/) studies, manuscript revision and review.
- [`siap-study`](./skills/siap-study/SKILL.md) compares a subfield and an optional draft against a [36-paper sample](./skills/siap-study/references/siap-quant-baseline-2024-2026.md). It produces `siap-dossier.md` and `QUANT_PROFILE.md`.
- [`siap-write`](./skills/siap-write/SKILL.md) uses the matching study to revise modeling, analysis, interpretation and visual evidence, with a before/after audit.
- [`siap-referee`](./skills/siap-referee/SKILL.md) uses [18 public revision pairs](./skills/siap-referee/references/siap-evidence-2024-2026.md) for single or dual simulated review.

Linked installs read `local-library/siap/`. Set `SIAP_LIBRARY` to its absolute path for copied installs. Both discovery scripts accept `--journal siap --offline`. Omitting `--offline` allows online supplementation.

#### Additional Journal Referees & Shared Core Engines
- **`math-comp-referee`** (`skills/math-comp-referee/`): Empirically distilled **AMS Mathematics of Computation (`Math. Comp.`)** referee & Associate Editor expert grounded in 18 verified `cat:math.NA` 2024–2026 (`Vol. 93–95`) `v1 → vN` arXiv revisions (17 substantive + 1 minor control) jointly analyzed by AGY + Codex (8 empirical hard bars, 5 AMS referee instincts, pure-theory anti-overreach calibration, single & dual-referee modes).
- **`math-literature-co-study`** (`skills/math-literature-co-study/`): Shared joint AGY + Codex literature co-study & 4-layer quantitative profiling engine (`prepare_corpus.py` with verified `--journal` + `--topic` discovery, `quant_profile_corpus.py`, `references/figure-taxonomy.md`, and `run_codex_study.py`).
- **`math-paper-style-benchmark`** (`skills/math-paper-style-benchmark/`): Consumes `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md` and `QUANT_PROFILE.md` IQR targets, polishes manuscripts and venue-calibrated abstracts, and runs automated pre-submission LaTeX audits.
- **`math-publication-figures`** (`skills/math-publication-figures/`): Consumes dossier figure-mix budgets and exemplars, enforces visual style curation, configures 1:1 journal `\textwidth` native LaTeX/PGF typography (`references/sinum-sisc-style-recipes.md`), and audits rendered outputs.
- **`journal-referee-distiller`** (`skills/journal-referee-distiller/`): Reverse-engineers closed-review computational mathematics journals via `mine_arxiv_revisions.py` and `run_codex_distill.py` to emit standalone `<journal>-referee` skills or full `<journal>` skill suites modeled on `sinum`.

---

## Installation

Copy this directory into your Antigravity global plugins directory:

- **Linux / macOS**: `~/.gemini/config/plugins/comp-math-writing/`
- **Windows**: `%USERPROFILE%\.gemini\config\plugins\comp-math-writing\`

> **Optional dependencies**: `python3`, OpenAI Codex CLI (`codex`, required for AGY + Codex joint study and dual-referee modes), and `poppler-utils` (`pdftotext`, `pdfinfo`, `pdftoppm`, for visual PDF figure extraction).

---

## Layout

```text
comp-math-writing/
├── plugin.json
├── README.md                              # Default (Simplified Chinese)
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
    ├── sinum/
    │   └── SKILL.md
    ├── sinum-study/
    │   ├── SKILL.md
    │   └── references/
    │       ├── sinum-quant-baseline-2024-2026.md
    │       └── sinum-baseline-2024-2026.json
    ├── sinum-write/
    │   └── SKILL.md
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
