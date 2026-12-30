---
name: math-comp-study
description: >-
  Study Mathematics of Computation (Math Comp, MCOMP) papers by numerical
  method or theorem. Reuse local manuscripts, profile a subfield and a draft
  against a 2024–2026 sample, inspect proofs and figures and build a dossier.
  Math Comp 文献学习、定理对标、定量统计、图表分析与手稿体检。
---

# Mathematics of Computation literature study

## Choose comparable results

Identify the mathematical object, approximation space, norm, error source
and claimed advance. Separate results on different discretizations, data
regularity or limiting regimes. A time-splitting bound for the exact spatial
flow and a fully discrete bound answer different questions.

Read the [sample report](references/math-comp-quant-baseline-2024-2026.md)
and use the [aggregate](references/math-comp-baseline-2024-2026.json) with
`--baseline`. The sample has 12 open manuscripts per volume for volumes
93–95. Use it for context. Its composition and the authors' preprint layouts
limit conclusions about the journal and its published typography.

## Select locally first

From the repository root, run the following example. In an installed copy,
set `PLUGIN` to the plugin directory and export `MCOMP_LIBRARY` pointing
to the checkout's `local-library/mcomp`. Keep `BENCH` in the manuscript
workspace, outside the archive.

```bash
PLUGIN="$PWD/plugins/comp-math-writing"
SCRIPTS="$PLUGIN/skills/math-literature-co-study/scripts"
BASE="$PLUGIN/skills/math-comp-study/references/math-comp-baseline-2024-2026.json"
LIB="${MCOMP_LIBRARY:-$PLUGIN/../../local-library/mcomp}"
CORPUS="$LIB/mcomp-baseline-2024-2026/corpus"
BENCH="$PWD/.comp-math-benchmark/math-comp-fem"
TOPIC="finite element"
python3 "$SCRIPTS/prepare_corpus.py" --journal mcomp --offline \
  --years 2024-2026 --topic "$TOPIC" --max-results 36 --json
```

- For the complete archive read `$LIB/README.md`, `$CORPUS/CORPUS_INDEX.md`,
  `manifest.json`, `QUANT_PROFILE.md` and `papers/` in place. For a full
  draft audit pass `--corpus "$CORPUS"`, `--annotations "$CORPUS/fig_annotations_visual_sample.json"`,
  `--manuscript "$MAIN"` and `--out-dir "$BENCH/full-audit"` to the profiler.
- Check the working manifest for an existing study with matching IDs,
  versions, years and scope. Reuse matching outputs. Use a fresh directory
  if the selection changes. P numbers depend on the working manifest.
  Match preprints to revisions by arXiv ID. The S series in the
  [referee evidence](../math-comp-referee/references/math-comp-evidence-2024-2026.md)
  retains historical acceptance or publication dates.
- Check title, abstract, venue, DOI and year. For online additions distinguish
  the issue year, acceptance and arXiv dates. Exclude submitted-only papers.
  Aim for 5–15 close comparisons where available. Report sparse coverage.
  If online supplementation is appropriate, omit `--offline` to fill gaps.
  Keep `--force` for a deliberate refresh. For hand-picked versions use
  `--offline --arxiv 2301.02992v3 2402.11266v2 --out "$BENCH"` instead of
  journal discovery. Verify venue separately for explicit and local inputs.

Build a working subset only after checking the preview. Here `--download`
creates local working copies while `--offline` prevents network requests.

```bash
python3 "$SCRIPTS/prepare_corpus.py" --journal mcomp --offline \
  --topic "$TOPIC" --years 2024-2026 --max-results 36 \
  --download --max-fig-pages 4 --dpi 150 --out "$BENCH"
python3 "$SCRIPTS/quant_profile_corpus.py" --corpus "$BENCH/corpus" \
  --title "Math. Comp. | $TOPIC" --baseline "$BASE"
```

## Read the argument and inspect the evidence

Add `--manuscript "$MAIN"` for an existing draft. Compare `quant_metrics.json`,
`QUANT_PROFILE.md` and `fig_inventory.json` with the PDF and TeX. Check
unrecognized macros, theorem environments, sections, appendices and zero
counts. Distinguish unavailable data from a genuine absence of experiments.

| Result | Trace in the proof | Inspect in the evidence |
| --- | --- | --- |
| Finite elements | Local degrees of freedom, mapping, boundary traces, conformity, stability, approximation | Mesh family, regularity and norm used for observed orders |
| Time discretization | Local defect, stability interval, step restrictions and propagation to final time | Fixed spatial error, reference solution and time window |
| Quadrature or approximation | Function class, singularities, node assumptions, uniformity and lower bounds | Precision floor, oscillation scale and sharpness example |
| Conditioning or complexity | Operator normalization, parameter dependence and work to reach tolerance | Setup, solves, precision, accuracy and comparisons at equal error |

Use the [reading rubric](../math-literature-co-study/references/learning-rubric.md).
For joint study run an independent reader where available and authorized,
then reconcile both readings at the cited theorem or rendered page. If only
one reader runs, label the study accordingly.

```bash
python3 "$SCRIPTS/run_codex_study.py" --mode study --corpus "$BENCH/corpus" \
  --venue "Mathematics of Computation | $TOPIC" \
  --focus "Trace hypotheses, constants and discrete realization to the main estimate. Check figures against the claimed norm and regime." \
  --max-images 10 --out "$BENCH/codex_study.md"
```

Use the [visual taxonomy](../math-literature-co-study/references/figure-taxonomy.md)
to annotate inspected entries in `$BENCH/corpus/fig_annotations.json`.
Record panel classes, page and visual evidence. Re-run the profiler with
`--annotations "$BENCH/corpus/fig_annotations.json"` and the same draft.
Report coverage. Never reuse full-sample annotations on a reordered subset.

## Deliver the study

Write `$BENCH/math-comp-dossier.md` for [math-comp-write](../math-comp-write/SKILL.md).

1. Record scope, working P IDs, versions, DOI or venue evidence, exclusions,
   reader mode and limitations.
2. Compare means, medians, IQRs and ranges for section lengths, theorem
   density, figures, panels and tables across the subset, baseline and draft.
3. Tabulate paper, theorem, assumptions, norm, parameter dependencies,
   conclusion, decisive proof step and limits. Cite exact locations.
4. Map transferable choices to draft passages. Identify the smallest
   computation or counterexample that could distinguish competing claims.
5. List unsupported claims, conflicting precedents, unresolved reader
   disagreements and [project rules](../../rules/AGENTS.md) affecting edits.
