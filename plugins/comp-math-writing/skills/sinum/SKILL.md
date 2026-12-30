---
name: sinum
description: >-
  Umbrella coordinator for the SIAM Journal on Numerical Analysis (SINUM) Skill
  Suite inside comp-math-writing. Orchestrates end-to-end SINUM manuscript
  preparation by routing across (1) sinum-study (subfield accepted-literature
  qualitative co-study + 4-layer quantitative profiling of abstracts, intros,
  sections, figures, and figure-type shares), (2) sinum-write (mandatory
  study-grounded SINUM manuscript drafting/polishing backed by sinum-dossier.md
  and QUANT_PROFILE.md) + math-publication-figures (1:1 vector figure alignment),
  and (3) sinum-referee (empirically distilled AGY + Codex dual-referee peer
  review) (SINUM 期刊套件、SINUM 论文全流程对标、学习 SINUM 领域文献并量化分析、
  基于学习结果写 SINUM 论文、SINUM 写作绘图与模拟审稿).
---

# SINUM Journal Skill Suite Coordinator

This skill is the unified entry point for the **`sinum` Skill Suite** targeting
*SIAM Journal on Numerical Analysis* (**SINUM**). Rather than treating peer
review, literature study, writing, and figure design as isolated tasks, it
coordinates three tightly linked stages backed by empirical 2024–2026 SINUM
evidence:

| Stage | Skill Activated | Core Deliverable |
| :--- | :--- | :--- |
| **1. Study & Quantify** | **`sinum-study`** | Verified subfield SINUM accepted corpus → 4-layer quantitative profile (`QUANT_PROFILE.md`, exact word/section/figure/subpanel budgets + visually verified 7-class figure-type shares + Subfield-vs.-SINUM-wide delta + target draft deviation audit) + AGY × Codex qualitative `sinum-dossier.md`. |
| **2. Write & Plot (Study-Grounded)** | **`sinum-write`** + **`math-publication-figures`** | Enforces a hard **Study-Before-Write Gate**: builds a Study-to-Write Contract from `sinum-dossier.md` + `QUANT_PROFILE.md`, drafts/polishes the manuscript (proactively closing SINUM's 7 hard bars under `rules/AGENTS.md`), re-audits Before-vs.-After quantitative alignment, and builds 1:1 SIAM `\textwidth` (`5.1 in`) native LaTeX/PGF vector figures matching the subfield's visual grammar and figure-type mix. |
| **3. Pre-Submission Review** | **`sinum-referee`** | Audits the manuscript (and rendered figure PNGs) against SINUM's 7 empirical hard acceptance bars, recurring `v1 → vN` landmines, and 5 numerical-analysis referee instincts via fast AGY review or AGY + Codex Dual-Referee Editorial Panel. |

---

## Local evidence

Check `$SINUM_LIBRARY` or `<Everything4Math>/local-library/sinum/` first.
Resolve symlinks on the installed plugin to find the checkout. Use
`sinum-baseline-2024-2026/corpus/` for papers and `sinum-2024-2026-cohort/`
for revision evidence. Start with `sinum-dossier.md` in the library root
for the 72-paper profile and the 36 new paper notes. Match notes by arXiv
version when constructing a topic-specific dossier. For a
subset, start with `--offline` in the relevant preparation script. Supplement
only missing material when needed. Keep new work under the manuscript's
`.comp-math-benchmark/` and keep library contents out of Git.

## Routing Protocol

Inspect the user's request and enter at the exact stage needed (do not force
unnecessary stages if the user asks for a single targeted step):

1. **User wants to learn / benchmark / quantify SINUM papers in a subfield**
   (e.g., *"学习 SINUM 上反问题/低正则时间分裂/HHO 的文章并量化统计摘要、引言、图片数量与类型占比"*):
   - Activate **`sinum-study`** directly.
   - Produce both the **quantitative telemetry** (`QUANT_PROFILE.md` +
     `quant_metrics.json`, with AGY + Codex multimodal figure-type verification)
     and the **qualitative style dossier** (`sinum-dossier.md`).
2. **User wants to draft, revise, or replot a manuscript for SINUM**:
   - Activate **`sinum-write`** (which enforces the mandatory **Study-Before-Write Gate**: checks `<workspace>/.comp-math-benchmark/sinum*/sinum-dossier.md` and `QUANT_PROFILE.md`, triggers **`sinum-study`** first if missing, writes strictly from the learned Study-to-Write Contract, and runs Before-vs.-After quantitative + LaTeX audits).
   - Hand off the figure-mix blueprint from `sinum-dossier.md` to
     **`math-publication-figures`** (visual style curation + 1:1 SIAM width
     vector plots + post-render audit).
   - Optionally finish with **`sinum-referee`** (Mode B Dual-Referee Panel) as
     a final submission gate.
3. **User wants pre-submission SINUM peer review / landmine screening**:
   - Activate **`sinum-referee`** directly (recommend **Mode B: AGY + Codex
     Dual-Referee Panel** before final submission).
   - If a `sinum-dossier.md` or `QUANT_PROFILE.md` already exists in the
     workspace, pass it as secondary structural context while keeping
     mathematical validity strictly non-compensatory.

---

## Suite Guardrails

- **Always enforce `rules/AGENTS.md`**: zero commercial software/solver product
  names in prose, no explanatory `[...]` theorem titles, 1–2 line captions, and
  no submission-portal boilerplate sections.
- **Anti-Dogmatism Rule**: Quantitative metrics from `sinum-study` (Mean,
  Median, IQR P25–P75, figure-type shares) are empirical diagnostic bands—never
  pad prose to match an average word count, and never force plots into a purely
  theoretical numerical-analysis manuscript.
- **Evidence Provenance**: Keep Tier-1 SINUM-wide baseline statistics
  (`sinum-study/references/sinum-quant-baseline-2024-2026.md`) clearly
  distinguished from Tier-2 subfield cohort statistics and `v1 → vN` referee
  evidence (`sinum-referee/references/sinum-evidence-2024-2026.md`).
