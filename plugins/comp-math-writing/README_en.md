# Computational Math Writing & Figures

[简体中文](./README.md) | **English**

Top-journal writing standards, joint **Antigravity (AGY) + Codex** authoritative literature co-study, empirically distilled journal referee panels (from arXiv `v1 → vN` revision forensics), and publication-grade vector figure workflows for computational and applied mathematics manuscripts (*SIAP*, *SINUM*, *SISC*, *SIIMS*, *Inverse Problems*, *Math. Comp.*, *Numer. Math.*, *JCP*).

---

## Components

### Global Rules (`rules/AGENTS.md`)

Always active while the plugin is enabled. Enforces ten manuscript & review invariants:

1. **No software or solver product names in prose** — describe only mathematical discretizations and numerical algorithms unless an implementation statement is explicitly requested.
2. **Unlabelled theorem-like environments** — omit explanatory `[...]` subtitles on `theorem`, `lemma`, `proposition`, `corollary`, and `assumption` blocks (reserve optional brackets strictly for classical names or literature citations).
3. **Concise 1–2 line captions** — keep figure and table captions limited to the subject and `(a)`–`(c)` subpanel mapping; place parameters and takeaways in body text.
4. **No submission-portal boilerplate** — avoid unrequested `Data availability`, `Competing interests`, `Ethical approval`, or `CRediT` sections in `.tex` manuscripts.
5. **Joint literature learning, quantitative profiling & style/figure workflows** — activate the target journal suite's study skill (`sinum` / `sinum-study`) or `math-literature-co-study` to run joint AGY + Codex learning plus 4-layer quantitative profiling into `inverse-problems-dossier.md` / `jcp-dossier.md` / `math-comp-dossier.md` / `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md`, then apply `math-paper-style-benchmark` and `math-publication-figures`.
6. **Empirically distilled journal suites & refereeing** — run target-journal suites (`sinum`, `sinum-study`, `sinum-referee`, `math-comp-referee`, or distill a new journal via `journal-referee-distiller`) for pre-submission audits and dual-referee AGY + Codex editorial panels.
7. **Objective introductions** — state an inverse problem concisely after its observation model.
8. **Theorem structure** — state assumptions early, prove parts separately and avoid italic pseudo-headings.
9. **Notation** — avoid symbol collisions and distinguish asymptotic equivalence from order bounds.
10. **Numerical tests** — group reproducible setups in numbered examples with compact tables and brief observations.

### Skills (24 Coordinated Skills)

#### SINUM Journal Skill Suite (`sinum` / `sinum-study` / `sinum-write` / `sinum-referee`)
- **`sinum`** (`skills/sinum/`): Umbrella coordinator routing end-to-end *SIAM Journal on Numerical Analysis* manuscript preparation across `sinum-study` → `sinum-write` (+ `math-publication-figures`) → `sinum-referee`.
- [`sinum-study`](./skills/sinum-study/SKILL.md) profiles a topic and an optional manuscript against a [72-paper SINUM baseline](./skills/sinum-study/references/sinum-quant-baseline-2024-2026.md) with 24 papers per year from 2024 to 2026. The private `local-library/sinum/sinum-dossier.md` records five topic comparisons, 36 new paper notes and visual verification coverage.
- **`sinum-write`** (`skills/sinum-write/`): Study-grounded SINUM manuscript writer enforcing a mandatory **Study-Before-Write Gate** (requires `sinum-dossier.md` + `QUANT_PROFILE.md` before drafting/rewriting), building an explicit Study-to-Write Contract, proactively closing `sinum-referee`'s 7 hard bars while drafting, and running Before-vs.-After quantitative re-audits plus LaTeX guardrail verification and a Study-to-Write traceability report.
- **`sinum-referee`** (`skills/sinum-referee/`): Empirically distilled **SINUM** referee & Associate Editor expert grounded in 15 substantive 2024–2026 (`Vol. 62–64`) `v1 → vN` arXiv revisions jointly analyzed by AGY + Codex (7 empirical hard bars, recurring landmines, 5 referee instincts, single-referee & dual-referee AGY + Codex modes).

#### SIAP journal suite

- [`siap`](./skills/siap/SKILL.md) coordinates [SIAM Journal on Applied Mathematics](https://www.siam.org/publications/siam-journals/siam-journal-on-applied-mathematics/) studies, manuscript revision and review.
- [`siap-study`](./skills/siap-study/SKILL.md) compares a subfield and an optional draft against a [36-paper sample](./skills/siap-study/references/siap-quant-baseline-2024-2026.md). It produces `siap-dossier.md` and `QUANT_PROFILE.md`.
- [`siap-write`](./skills/siap-write/SKILL.md) uses the matching study to revise modeling, analysis, interpretation and visual evidence, with a before/after audit.
- [`siap-referee`](./skills/siap-referee/SKILL.md) uses [18 public revision pairs](./skills/siap-referee/references/siap-evidence-2024-2026.md) for single or dual simulated review.

Linked installs read `local-library/siap/`. Set `SIAP_LIBRARY` to its absolute path for copied installs. Both discovery scripts accept `--journal siap --offline`. Omitting `--offline` allows online supplementation.

#### Mathematics of Computation suite

- [`math-comp`](./skills/math-comp/SKILL.md) coordinates a study, manuscript revision, figures and simulated review.
- [`math-comp-study`](./skills/math-comp-study/SKILL.md) builds `math-comp-dossier.md` and `QUANT_PROFILE.md` using a topic study and a [36-paper numerical analysis sample](./skills/math-comp-study/references/math-comp-quant-baseline-2024-2026.md).
- [`math-comp-write`](./skills/math-comp-write/SKILL.md) traces assumptions through the proof to the final estimate and audits the draft before and after revision.
- [`math-comp-referee`](./skills/math-comp-referee/SKILL.md) uses [18 revision pairs](./skills/math-comp-referee/references/math-comp-evidence-2024-2026.md) to guide single or dual simulated reviews.

Use `--journal mcomp --offline` with both scripts. Linked installs read `local-library/mcomp/`. Set `MCOMP_LIBRARY` to that directory for copied installs. Git ignores the manuscripts and revision sources.

#### Journal of Computational Physics suite

- [`jcp`](./skills/jcp/SKILL.md) connects physical observables, numerical algorithms, figures and simulated review.
- [`jcp-study`](./skills/jcp-study/SKILL.md) uses the [source register](./skills/jcp-study/references/jcp-sources.md) and [36-paper baseline](./skills/jcp-study/references/jcp-quant-baseline-2024-2026.md) to build `jcp-dossier.md` and `QUANT_PROFILE.md`.
- [`jcp-write`](./skills/jcp-write/SKILL.md) checks the discrete update, verification, validation and accuracy versus cost before and after revision.
- [`jcp-referee`](./skills/jcp-referee/SKILL.md) uses [18 overlapping revision pairs](./skills/jcp-referee/references/jcp-evidence-2024-2026.md) to guide single or dual simulated reviews.

Use `--journal jcp --offline` with both scripts. Linked installs find `local-library/jcp/` automatically. For copied installs set `JCP_LIBRARY` to that directory.

#### Inverse Problems suite

- [`inverse-problems`](./skills/inverse-problems/SKILL.md) coordinates the IOP journal workflow.
- [`inverse-problems-study`](./skills/inverse-problems-study/SKILL.md) uses the [source register](./skills/inverse-problems-study/references/inverse-problems-sources.md) and [36-paper baseline](./skills/inverse-problems-study/references/inverse-problems-quant-baseline-2024-2026.md) to build `inverse-problems-dossier.md` and `QUANT_PROFILE.md`.
- [`inverse-problems-write`](./skills/inverse-problems-write/SKILL.md) traces the data model to stability, regularization and reconstruction error.
- [`inverse-problems-referee`](./skills/inverse-problems-referee/SKILL.md) uses [18 public revision pairs](./skills/inverse-problems-referee/references/inverse-problems-evidence-2024-2026.md) for simulated review.

Use `--journal ip --offline` with both scripts. Linked installs read `local-library/ip/`. Set `IP_LIBRARY` for copied installs. Add `--years 1985-2019` to the study query for the separate historical collection.

#### Shared core engines

- **`math-literature-co-study`** (`skills/math-literature-co-study/`): Shared joint AGY + Codex literature co-study & 4-layer quantitative profiling engine (`prepare_corpus.py` with verified `--journal` + `--topic` discovery, `quant_profile_corpus.py`, `references/figure-taxonomy.md`, and `run_codex_study.py`).
- **`math-paper-style-benchmark`** (`skills/math-paper-style-benchmark/`): Consumes `inverse-problems-dossier.md` / `jcp-dossier.md` / `math-comp-dossier.md` / `siap-dossier.md` / `sinum-dossier.md` / `style-dossier.md` and `QUANT_PROFILE.md` IQR targets, polishes manuscripts and venue-calibrated abstracts, and runs automated pre-submission LaTeX audits.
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
    ├── math-comp/
    │   └── SKILL.md
    ├── math-comp-study/
    │   ├── SKILL.md
    │   └── references/
    │       ├── math-comp-quant-baseline-2024-2026.md
    │       └── math-comp-baseline-2024-2026.json
    ├── math-comp-write/
    │   └── SKILL.md
    ├── math-comp-referee/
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
