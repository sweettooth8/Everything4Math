---
name: math-literature-co-study
description: >-
  Orchestrate joint Antigravity (AGY) + Codex learning of authoritative papers
  from a target journal or computational/applied mathematics subfield before
  drafting, revising, or plotting a manuscript. Extracts and cross-synthesizes
  conventions across narrative structure, mathematical theory & proofs,
  numerical experiment design, result tables, and figure visual style into a
  persisted project Style Dossier, with an optional post-revision Codex referee
  check (联合 Codex 学习顶刊/同领域权威文献、写作风格与理论推导和绘图对标).
---

# Joint AGY + Codex Authoritative Literature Co-Study

Before making major revisions to a manuscript or designing a new figure suite,
combine **Antigravity (AGY)** and **Codex (`codex exec`)** to study 3--7
authoritative papers from the target journal (e.g., *Inverse Problems*,
*Math. Comp.*, *SIAP*, *SINUM*, *SISC*, *SIIMS*, *JCP*) or exact research subfield. Produce a single
persisted **Style Dossier** that both `math-paper-style-benchmark` and
`math-publication-figures` consume.

Do not let Codex merely summarize what AGY already concluded: run both lenses
independently on the same evidence-rich corpus (`.tex` sources, PDF text, and
rendered figure/table pages), then explicitly reconcile consensus conventions,
complementary insights, and trade-offs.

## Stage 1: Curate & Prepare the Authoritative Corpus

For Inverse Problems, JCP, Math. Comp., SIAP or SINUM, use `inverse-problems-study`, `jcp-study`, `math-comp-study`, `siap-study` or
`sinum-study` respectively. Preview with `--offline` and the corresponding
`--journal ip`, `--journal jcp`, `--journal mcomp`, `--journal siap` or `--journal sinum` preset first. The preparation script reuses matching local arXiv versions
and can supplement missing papers online when `--offline` is omitted.

1. Identify the target journal, subfield, and the user's manuscript path (if
   revising an existing `.tex` draft).
2. Gather **3--7 authoritative reference papers** from:
   - Local PDFs or `.tex` sources already provided by the user, and/or
   - Recent, confirmed published/accepted papers from a target journal and
     subfield via verified-venue discovery (or general arXiv search):
     ```bash
     SCRIPTS="$HOME/.gemini/config/plugins/comp-math-writing/skills/math-literature-co-study/scripts"
     # Verified journal + subfield discovery (rejects submitted-only preprints)
     python3 "$SCRIPTS/prepare_corpus.py" \
       --journal sinum --years 2023-2026 --topic "inverse problem OR Calderon" --max-results 10
     # Or ad-hoc arXiv search
     python3 "$SCRIPTS/prepare_corpus.py" \
       --search 'cat:math.NA AND all:"inverse problem"' --max-results 8
     ```
   Confirm the shortlist with the user when the user has not yet specified
   reference papers.
3. Build a structured, self-contained corpus inside the project (recommended
   path: `<workspace>/.comp-math-benchmark/<venue-slug>/`) using
   [scripts/prepare_corpus.py](./scripts/prepare_corpus.py):
   ```bash
   BENCH="<workspace>/.comp-math-benchmark/<venue-slug>"
   python3 ~/.gemini/config/plugins/comp-math-writing/skills/math-literature-co-study/scripts/prepare_corpus.py \
     --out "$BENCH" \
     --arxiv 2401.12345 2405.67890 \
     --local path/to/local_ref.pdf
   ```
   This downloads arXiv `.tex` sources (when available) + PDFs, extracts text
   and TeX structural digests (`tex_excerpt.md`), detects figure/table pages,
   renders representative pages to PNGs (`figures/page_XXX.png`), and generates
   `corpus/manifest.json` plus `corpus/CORPUS_INDEX.md`.
4. **Compute the 4-layer deterministic quantitative profile** using
   [scripts/quant_profile_corpus.py](./scripts/quant_profile_corpus.py) (see
   [references/figure-taxonomy.md](./references/figure-taxonomy.md) for the exact
   metric schema, 7-class figure taxonomy, 3-class table taxonomy, and
   anti-dogmatism rules):
   ```bash
   python3 "$SCRIPTS/quant_profile_corpus.py" \
     --corpus "$BENCH/corpus" \
     --title "<Target Journal / Subfield>" \
     --manuscript "<optional/path/to/draft.tex>"
   ```
   This outputs `QUANT_PROFILE.md` (Mean, Median, IQR P25–P75, Min–Max for
   Abstract/Intro/section word budgets, theorem density, figure/subpanel/table
   counts, 7-class figure-type shares, 3-class table shares, and optional
   target-manuscript deviation audit), `quant_metrics.json`, and
   `fig_inventory.json`.

## Stage 2: Parallel Independent Study (AGY + Codex)

Read [references/learning-rubric.md](./references/learning-rubric.md) to align
on the 5 required analysis dimensions:

1. **Structure & Narrative Style** (行文结构与叙事风格)
2. **Mathematical Theory & Derivation** (数学理论的提出与推导)
3. **Numerical Experiment Design & Organization** (数值实验的设计和组织)
4. **Result Presentation, Tables & Plotting Style** (数值结果的展示和绘图风格)
5. **Venue & Domain Conventions** (记号、引文定位与期刊体例)

Run both lenses **independently** on `$BENCH/corpus`:

- **Launch Codex in the background** via
  [scripts/run_codex_study.py](./scripts/run_codex_study.py) (uses `codex exec`
  in read-only ephemeral mode with `--ignore-user-config --no-read-memories`,
  attaching rendered figure/table PNGs via `-i`):
  ```bash
  python3 ~/.gemini/config/plugins/comp-math-writing/skills/math-literature-co-study/scripts/run_codex_study.py \
    --mode study \
    --corpus "$BENCH/corpus" \
    --venue "<Target Journal / Subfield>" \
    --manuscript "<path/to/manuscript.tex>" \
    --effort high \
    --out "$BENCH/codex_study.md"
  ```
  Wait for completion asynchronously (do not poll in a shell loop; use
  `run_command` background execution with `NotificationTimeoutSeconds`).
- **While Codex runs, execute AGY's independent lens**:
  - Read `$BENCH/corpus/CORPUS_INDEX.md` and each paper's `tex_excerpt.md` /
    key sections of `text.txt`.
  - Visually inspect the rendered figure/table PNGs (`figures/page_XXX.png`)
    with `read_file` to extract exact visual grammar AND verify/correct each
    figure's 7-class type and subpanel composition against `fig_inventory.json`.
  - After Codex finishes, reconcile AGY + Codex visual classifications into
    `fig_annotations.json` and re-run `quant_profile_corpus.py --annotations
    fig_annotations.json` so final figure-type and subpanel proportions are
    100% visually verified rather than heuristic-only.
  - If revising an existing manuscript, map concrete gaps between the user's
    draft and the corpus across all 5 dimensions.

## Stage 3: Cross-Synthesize the Persisted Style Dossier

Once `$BENCH/codex_study.md` finishes, read it in full and synthesize it with
AGY's independent notes into **`$BENCH/style-dossier.md`** following the exact
schema in [references/learning-rubric.md](./references/learning-rubric.md):

1. **Corpus & Quantitative Snapshot**: Papers studied, sources (`.tex`/PDF),
   observed caption lengths, theorem-header conventions, section counts.
2. **Dimension-by-Dimension Learned Playbook (Dimensions 1--5)**: Concrete,
   citation-backed rules (`[P1 §3]`, `[P2 Fig. 4]`, `[P3 Table 2]`) rather than
   vague advice.
3. **AGY × Codex Reconciliation Matrix**:
   - **Consensus Rules** (confirmed independently by both agents)
   - **Complementary Findings** (insights uniquely spotted by AGY or Codex)
   - **Trade-offs / Open Choices** (divergences across reference papers or
     between agents for the user to confirm)
4. **Actionable Revision & Figure Blueprint**: Section-by-section edit plan for
   the user's manuscript and figure-by-figure visual spec ready for
   `math-paper-style-benchmark` and `math-publication-figures`.

Present a concise executive summary of `style-dossier.md` and any open
trade-offs to the user before applying large-scale manuscript rewrites or
regenerating the figure suite.

## Stage 4: Post-Revision Codex Referee Verification (Recommended)

After AGY applies manuscript edits and/or regenerates figures, run Codex in
independent **`review`** mode against the agreed dossier to catch style drift,
weakened theorem-to-experiment links, or visual flaws:

```bash
python3 ~/.gemini/config/plugins/comp-math-writing/skills/math-literature-co-study/scripts/run_codex_study.py \
  --mode review \
  --dossier "$BENCH/style-dossier.md" \
  --manuscript "<path/to/revised_manuscript.tex>" \
  --images path/to/fig1.png path/to/fig2.png \
  --venue "<Target Journal / Subfield>" \
  --effort high \
  --out "$BENCH/codex_review.md"
```

Read `$BENCH/codex_review.md`, fix every substantive defect, and summarize the
resolved items alongside the LaTeX style audit (`math-paper-style-benchmark`)
and post-render visual audit (`math-publication-figures`).

## Guardrails & Fallback

- **Always obey plugin hard rules** (`rules/AGENTS.md`): never introduce
  software/solver product names into manuscript prose, explanatory `[...]`
  theorem titles, verbose captions, or submission-portal boilerplate even if a
  reference arXiv preprint contains them—flag such exceptions explicitly in the
  dossier instead of imitating them.
- **Keep Codex strictly read-only**: `run_codex_study.py` enforces
  `codex exec -c 'approval_policy="never"' -s read-only --ephemeral --ignore-user-config --no-read-memories --no-subagents`.
  Codex produces analysis and review reports; AGY reconciles and edits
  workspace files.
- **Graceful fallback**: If `codex` is unavailable, unauthenticated, or times
  out, report the exact failure from `<out>.log`, preserve AGY's independent
  dossier clearly marked as single-agent, and offer to retry Codex once the
  issue is resolved.
