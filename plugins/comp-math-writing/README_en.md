# Computational Math Writing & Figures

[简体中文](./README.md) | **English**

Top-journal writing standards, joint **Antigravity (AGY) + Codex** authoritative literature co-study, empirically distilled journal referee panels (from arXiv `v1 → vN` revision forensics), and publication-grade vector figure workflows for computational and applied mathematics manuscripts (*SINUM*, *SISC*, *SIIMS*, *Inverse Problems*, *Math. Comp.*, *Numer. Math.*, *JCP*).

---

## Components

### Global Rules (`rules/AGENTS.md`)

Always active while the plugin is enabled. Enforces seven manuscript & review invariants:

1. **No software or solver product names in prose** — describe only mathematical discretizations and numerical algorithms unless an implementation statement is explicitly requested.
2. **Unlabelled theorem-like environments** — omit explanatory `[...]` subtitles on `theorem`, `lemma`, `proposition`, `corollary`, and `assumption` blocks (reserve optional brackets strictly for classical names or literature citations).
3. **Concise 1–2 line captions** — keep figure and table captions limited to the subject and `(a)`–`(c)` subpanel mapping; place parameters and takeaways in body text.
4. **No submission-portal boilerplate** — avoid unrequested `Data availability`, `Competing interests`, `Ethical approval`, or `CRediT` sections in `.tex` manuscripts.
5. **Joint literature learning & dedicated style/figure workflows** — activate `math-literature-co-study` to learn authoritative target-journal papers jointly with Codex into a persisted project `style-dossier.md`, then apply `math-paper-style-benchmark` and `math-publication-figures`.
6. **Six-move abstract framework** — structure abstracts across Problem Background → Classical Methods → Recent Advances → Limitations → Proposed Method → Theory & Numerical Validation (~35–40% setup, ~60–65% contribution and evidence).
7. **Empirically distilled journal refereeing** — run target-journal referee skills (`sinum-referee`, `math-comp-referee`, or distill a new journal via `journal-referee-distiller`) for pre-submission audits and dual-referee AGY + Codex editorial panels.

### Skills

- **`journal-referee-distiller`** (`skills/journal-referee-distiller/`): Reverse-engineers closed-review computational mathematics journals by mining multi-version (`v1 → vN`) arXiv revision diffs of accepted/published papers and running joint AGY + Codex forensics to emit an evidence-backed `<journal>-referee` skill.
  - `scripts/mine_arxiv_revisions.py`: Discovers verified published/accepted multi-version arXiv cohorts (presets for `sinum`, `sisc`, `siims`, `ip`, `mcomp`, `nm`, `jcp` + custom queries), fetches `v1` and `vN` TeX/PDF sources, and generates LaTeX-aware semantic `revision_diff.md` reports while filtering cosmetic-only updates.
  - `scripts/run_codex_distill.py`: Runs `codex exec` in strict read-only ephemeral mode for both forensic referee distillation (`--mode distill`) and independent Referee #2 manuscript reviews (`--mode referee`).
- **`sinum-referee`** (`skills/sinum-referee/`): Empirically distilled **SIAM Journal on Numerical Analysis (SINUM)** referee & Associate Editor expert grounded in 15 substantive 2024–2026 (`Vol. 62–64`) `v1 → vN` arXiv revisions jointly analyzed by AGY + Codex. Encodes 7 empirical hard acceptance bars, high-frequency rejection/major-revision landmines, 5 core numerical-analysis referee instincts, non-compensatory decision rules, and both fast AGY single-referee and AGY + Codex dual-referee panel modes.
- **`math-comp-referee`** (`skills/math-comp-referee/`): Empirically distilled **AMS Mathematics of Computation (`Math. Comp.`)** referee & Associate Editor expert grounded in 18 verified `cat:math.NA` 2024–2026 (`Vol. 93–95`) `v1 → vN` arXiv revisions (17 substantive + 1 minor control) jointly analyzed by AGY + Codex. Encodes 8 empirical hard acceptance bars (functional/trace-dual validity, self-contained proof closure, quantified uniformity, continuous-to-discrete assembly, sharpness & scope boundaries, discriminating tests & manufactured-solution integrity, end-to-end cost/precision disclosure, theorem-level novelty), 5 AMS referee instincts, pure-theory anti-overreach calibration, and both single-referee and AGY + Codex dual-referee panel modes.
- **`math-literature-co-study`** (`skills/math-literature-co-study/`): Orchestrates joint AGY + Codex learning of 3–7 authoritative papers from a target journal or subfield into a persisted project `style-dossier.md` (`prepare_corpus.py` + `run_codex_study.py`).
- **`math-paper-style-benchmark`** (`skills/math-paper-style-benchmark/`): Consumes `style-dossier.md`, polishes manuscripts and 6-move abstracts (`references/abstract-framework.md`), and runs automated pre-submission LaTeX audits.
- **`math-publication-figures`** (`skills/math-publication-figures/`): Consumes figure/table style findings and exemplars from `style-dossier.md`, enforces visual style curation, configures 1:1 journal `\textwidth` native LaTeX/PGF typography (`references/sinum-sisc-style-recipes.md`), and audits rendered outputs.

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
