---
name: sinum-study
description: >-
  Learn and quantitatively profile confirmed accepted/published papers from
  SIAM Journal on Numerical Analysis (SINUM) in any user-specified subfield.
  Combines a pre-mined 36-paper 2024--2026 SINUM Tier-1 baseline with an
  on-demand Tier-2 subfield corpus (AGY + Codex qualitative study + 4-layer
  deterministic & visually verified quantitative telemetry: Abstract/Intro/
  section word budgets, theorem density, figure/subpanel counts, 7-class figure
  type shares, 3-class table shares, Subfield-vs-SINUM delta, and user draft
  deviation audit) (学习 SINUM 领域权威文献、SINUM 论文定量统计、摘要引言字数与图片类型占比分析).
---

# SINUM Accepted-Literature Study & Quantitative Profiler (`sinum-study`)

Part of the **`sinum` Skill Suite** (`sinum` → `sinum-study` → `sinum-write` [+
`math-publication-figures`] → `sinum-referee`).

Use this skill whenever the user wants to study **confirmed accepted/published
SINUM papers** in a specific mathematical subfield—extracting **both**
qualitative craft (narrative arc, theorem-proof choreography, experiment
design, visual plotting grammar) **and** exact 4-layer quantitative benchmarks
(Abstract/Introduction/section word budgets, theorem density, figure/subpanel
counts, and 7-class figure-type proportions).

---

## 1. Tier-1 Empirical SINUM Baseline (36 Verified Vol. 62–64 Papers, 2024–2026)

Before running a subfield query, use these pre-mined SINUM-wide empirical
priors (full breakdown in
[references/sinum-quant-baseline-2024-2026.md](./references/sinum-quant-baseline-2024-2026.md);
machine-readable JSON at
[references/sinum-baseline-2024-2026.json](./references/sinum-baseline-2024-2026.json)):

- **Macro scale**: Mean **5,979** / Median **5,771** prose words (IQR `4,943–6,735`);
  Median **25.0 PDF pages** (IQR `23–28`); Median **6.5 top-level sections**.
- **Abstract**: Mean **137.1** / Median **128.0 words** (IQR `89–169`, range `60–247`);
  Median **5.5 sentences** (IQR `4.0–7.25`).
- **Introduction**: Mean **1,160** / Median **1,144 words** (IQR `854–1,419`),
  accounting for Median **17.5%** (Mean `20.0%`, IQR `15.3%–23.8%`) of body
  prose and citing a Median **24 references** right in Section 1; Main Theorem
  previewed inside Section 1 in **8.3%** of papers.
- **Section word budget (Median share)**: Theoretical Analysis & Proofs **33.3%**
  (IQR `23.4%–48.6%`) | Introduction **17.5%** | Numerical Experiments **16.1%**
  (IQR `8.4%–24.9%`) | Method / Discretization **8.4%** | Preliminaries **2.4%**
  | Conclusion **1.3%** | Appendix present in **19.4%** of papers.
- **Mathematical rigor density**: Median **18.0** theorem-like environments
  (`3.23` per 1k words; medians: `4` Theorems, `5` Lemmas, `4` Remarks), Median
  **50.5** numbered equations, **Theory / Numerics word ratio** Median **1.81**
  (Mean `3.02`, IQR `1.03–3.71`).
- **Figures & Tables** (169 figures, 393 subpanels, 37 tables across 36 papers):
  - **Figures / paper**: Mean **4.69** / Median **4.0** (IQR `2.0–6.25`; zero-figure
    pure-theory papers = `5.6%`).
  - **Subpanels / figure**: Mean **2.30** / Median **2.0** (IQR `1.27–2.86`;
    **69.2%** of SINUM figures are multi-panel).
  - **Tables / paper**: Mean **1.03** / Median **0.0** (IQR `0.0–1.25`); when
    present, **67.6%** are Convergence/EOC tables and **13.5%** are
    Performance/Cost tables.
  - **7-Class Figure-Type Shares (SINUM-Wide Baseline)**:
    `convergence` **62.1%** (`63.6%` subpanels) | `field_mesh` **8.9%** |
    `time_evolution` **8.9%** (`9.9%` subpanels) | `spectral_conditioning`
    **7.7%** | `schematic_diagram` **4.7%** | `cost_efficiency` **2.4%** |
    `statistical_ablation` **1.8%** | `other` **3.6%**.

---

## 2. Tier-2 Subfield Workflow (4 Stages)

### Stage 1: Select verified subfield SINUM papers (5–15 papers)

Start with the read-only local collection. With the linked plugin, `LIB`
below resolves to `<Everything4Math>/local-library/sinum`. For a copied
installation, set `SINUM_LIBRARY` to that directory. For journal-wide work,
read `$CORPUS/CORPUS_INDEX.md`, `manifest.json`, `QUANT_PROFILE.md` and the
paper files directly. Preserve the original P identifiers for visual
annotations. When recomputing the full baseline use
`--annotations "$CORPUS/fig_annotations_visual_sample.json"` and a separate
`--out-dir` under the working benchmark. Do not reuse P labels on a subset.

```bash
PLUGIN="$HOME/.gemini/config/plugins/comp-math-writing"
SCRIPTS="$PLUGIN/skills/math-literature-co-study/scripts"
LIB="${SINUM_LIBRARY:-$PLUGIN/../../local-library/sinum}"
CORPUS="$LIB/sinum-baseline-2024-2026/corpus"
BENCH="<workspace>/.comp-math-benchmark/sinum-<subfield-slug>"

# Preview local titles, abstracts and author matches
python3 "$SCRIPTS/prepare_corpus.py" \
  --offline --journal sinum --years 2022-2026 --topic "<keyword1 OR keyword2>" --max-results 12

# Build an independent working corpus from the selected local papers
python3 "$SCRIPTS/prepare_corpus.py" \
  --offline --journal sinum --years 2022-2026 --topic "<keyword1 OR keyword2>" \
  --max-results 10 --download --max-fig-pages 4 --dpi 150 --out "$BENCH"
```
With `--offline`, `--download` prepares a working copy without network access.
For an exact shortlist use `--offline --arxiv <ids...> --out "$BENCH"`.
If coverage is insufficient and online discovery is appropriate, omit
`--offline`. Local hits take priority and arXiv fills the remaining slots.
Use `--force` only for an intentional refresh. If there is no local library,
the bundled Tier-1 statistics remain available.

You may also mix `--arxiv <id1> <id2>` or `--local <path.pdf>` if the user
provides specific SINUM papers. Confirm the shortlist with the user when they
have not pre-selected exact papers.

### Stage 2: Compute 4-Layer Quantitative Profile & Target-Draft Deviation Audit
Run the shared deterministic profiler against the Tier-1 SINUM baseline JSON
(and the user's draft `.tex`, if available):

```bash
BASELINE="$HOME/.gemini/config/plugins/comp-math-writing/skills/sinum-study/references/sinum-baseline-2024-2026.json"
python3 "$SCRIPTS/quant_profile_corpus.py" \
  --corpus "$BENCH/corpus" \
  --title "SINUM Subfield: <Subfield Name>" \
  --baseline "$BASELINE" \
  --manuscript "<optional/path/to/user_manuscript.tex>"
```
This emits:
- `$BENCH/corpus/QUANT_PROFILE.md` (Mean / Median / IQR P25–P75 / Range across
  all 4 layers + **Subfield vs. SINUM-Wide Delta** + **User Draft Deviation Audit**)
- `$BENCH/corpus/quant_metrics.json`
- `$BENCH/corpus/fig_inventory.json` (per-figure caption, subpanels, markup,
  and initial heuristic class ready for multimodal visual verification)

### Stage 3: Parallel AGY + Codex Study & Multimodal Figure-Type Verification
Read `math-literature-co-study/references/figure-taxonomy.md` and
`math-literature-co-study/references/learning-rubric.md`.

1. **Launch Codex in the background** via `run_codex_study.py --mode study`
   (automatically injects `QUANT_PROFILE.md`, attaches rendered figure/table
   PNGs, and requests a Visual Taxonomy Verification Table):
   ```bash
   python3 "$SCRIPTS/run_codex_study.py" \
     --mode study \
     --corpus "$BENCH/corpus" \
     --venue "SIAM Journal on Numerical Analysis (SINUM) — <Subfield Name>" \
     --manuscript "<optional/path/to/user_manuscript.tex>" \
     --max-images 10 \
     --effort high \
     --out "$BENCH/codex_study.md"
   ```
2. **Simultaneously execute AGY's independent lens**:
   - Read `CORPUS_INDEX.md`, `QUANT_PROFILE.md`, `fig_inventory.json`, and each
     paper's `tex_excerpt.md`.
   - Visually inspect rendered figure/table PNGs (`corpus/papers/*/figures/page_*.png`)
     via `read_file` to audit visual aesthetics AND classify every inspected
     figure/subpanel into the 7 canonical classes (`convergence`, `field_mesh`,
     `time_evolution`, `spectral_conditioning`, `cost_efficiency`,
     `statistical_ablation`, `schematic_diagram`, `other`) and tables into the
     3 canonical classes (`convergence_eoc`, `performance_cost`,
     `comparison_summary`).
3. **Reconcile visual taxonomy & recompute exact verified proportions**:
   - After Codex completes, reconcile AGY + Codex figure/table labels into
     `$BENCH/corpus/fig_annotations.json` (schema in `figure-taxonomy.md`) and
     re-run `quant_profile_corpus.py --annotations "$BENCH/corpus/fig_annotations.json"`
     so the final figure-type and subpanel percentages are **100% visually
     verified** with zero manual arithmetic errors.

### Stage 4: Emit Persisted `sinum-dossier.md` & Hand Off
Synthesize the reconciled quantitative profile (`QUANT_PROFILE.md`) and
AGY × Codex qualitative study into **`$BENCH/sinum-dossier.md`** containing:
1. **Verified Quantitative Budget & Figure-Type Mix** (Subfield Mean/Median/IQR,
   Subfield vs. SINUM-Wide 36-Paper Delta, and User Manuscript Deviation Table)
2. **Qualitative SINUM Craft Playbook across 5 Dimensions** (Structure &
   Narrative, Theory & Proofs, Experiment Design, Tables & Visual Figure Grammar,
   Venue Conventions & `rules/AGENTS.md` Guardrail Conflict Flags)
3. **AGY × Codex Reconciliation** (Consensus, Complementary Catches, Open Trade-Offs)
4. **Actionable Revision & Figure-Mix Blueprint** ready for direct consumption
   by **`sinum-write`** (mandatory Study-to-Write Contract),
   **`math-publication-figures`**, and **`sinum-referee`**.

---

## 3. Non-Negotiable Guardrails

- **Anti-Dogmatism Rule**: Always present Mean + Median + IQR (P25–P75) as
  diagnostic bands, NEVER rigid quotas. Never inflate an abstract or force
  plots into a pure-theory paper merely to hit a numerical mean.
- **Confirmed-Acceptance Discipline**: Do not mix unrefereed arXiv preprints
  into SINUM statistics unless explicitly labeled as supplemental user inputs.
- **Hard Manuscript Guardrails (`rules/AGENTS.md`)**: Flag—never imitate—any
  arXiv preprint habit that mentions commercial software names, explanatory
  `[...]` theorem titles, >2-line captions, or portal boilerplate.
