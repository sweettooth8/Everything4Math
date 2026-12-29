---
name: siap-study
description: >-
  Study accepted SIAM Journal on Applied Mathematics papers by scientific
  mechanism or subfield. Reuse local SIAP PDFs, TeX and an empirical 2024–2026
  baseline, quantify sections and figures, audit a draft and prepare a writing
  dossier. SIAP 文献学习、同领域论文对标、定量统计、图表与模型分析。
---

# SIAP literature study

## Define the comparison

Name the system, mathematical question, observable and evidence type. Search
for both the phenomenon and the technical claim. Inverse scattering,
for example, can mean identifiability, stability or reconstruction under
noise. Match the observation operator and data regime before pooling them.

Use the [36-paper report](references/siap-quant-baseline-2024-2026.md) for
context and the [aggregate](references/siap-baseline-2024-2026.json) for
`--baseline`. These give reference distributions for a sample of open
manuscripts. They cannot establish the editorial policy or a subfield norm.

## Reuse and select papers

Take `PLUGIN` from the directory containing `skills/` and `plugin.json`.
The following example assumes the linked Antigravity install. With a copy,
export `SIAP_LIBRARY` pointing at the checkout's `local-library/siap`.

```bash
PLUGIN="$HOME/.gemini/config/plugins/comp-math-writing"
SCRIPTS="$PLUGIN/skills/math-literature-co-study/scripts"
BASE="$PLUGIN/skills/siap-study/references/siap-baseline-2024-2026.json"
LIB="${SIAP_LIBRARY:-$PLUGIN/../../local-library/siap}"
CORPUS="$LIB/siap-baseline-2024-2026/corpus"
BENCH="$PWD/.comp-math-benchmark/siap-inverse-scattering"
TOPIC="inverse scattering OR inverse obstacle scattering"

python3 "$SCRIPTS/prepare_corpus.py" --journal siap --offline \
  --years 2024-2026 --topic "$TOPIC" --max-results 36 --json
```

- For the full archived sample read `$CORPUS/CORPUS_INDEX.md`, `manifest.json`,
  `QUANT_PROFILE.md` and `papers/` directly. For a draft comparison use
  `--corpus "$CORPUS" --annotations "$CORPUS/fig_annotations_visual_sample.json"`
  and a separate `--out-dir "$BENCH/full-audit"`. Never apply full-sample P
  numbers or annotations to a reordered subset.
- Check any existing `$BENCH/corpus/manifest.json` against the intended IDs,
  versions, topic and years. Reuse it when suitable. If the cohort changes,
  give the new run its own directory. Retain earlier reports.
- For a new subfield, aim for 5–15 comparable articles when available.
  Review title, abstract, venue evidence and date. Exclude submitted-only
  preprints. Distinguish the journal year from the arXiv date. Report small
  samples and separate supplemental papers. Verify an ambiguous venue or year
  against a DOI record before including it.
- The example below builds a small inverse scattering subset. For the
  archived sample this gives two articles, enough for a case comparison.
  Avoid inferring subfield-wide targets from that pair. For an exact list
  replace the journal and topic query with
  `--offline --arxiv 2410.06105v1 2412.19724v2 --out "$BENCH"`. Explicit IDs and
  `--local` inputs bypass automatic venue checks. When coverage is inadequate
  and online access is appropriate, omit `--offline` to fill missing slots.
  Use `--force` only for an intentional refresh.

```bash
python3 "$SCRIPTS/prepare_corpus.py" --journal siap --offline \
  --years 2024-2026 --topic "$TOPIC" --max-results 12 \
  --download --max-fig-pages 4 --dpi 150 --out "$BENCH"
python3 "$SCRIPTS/quant_profile_corpus.py" --corpus "$BENCH/corpus" \
  --title "SIAP | $TOPIC" --baseline "$BASE"
```

## Quantify and read

Add `--manuscript path/to/main.tex` when a draft exists. Read `quant_metrics.json`,
`QUANT_PROFILE.md` and `fig_inventory.json` alongside the primary texts.
Check zero counts, unrecognized sections, custom theorem environments,
appendices and combined figure panels against the PDF. Report means, medians,
IQRs and ranges for prose, abstracts, introductions, sections, theorem density
and visual evidence. Distinguish a missing measurement from a real zero.

Use [the shared rubric](../math-literature-co-study/references/learning-rubric.md)
and [visual taxonomy](../math-literature-co-study/references/figure-taxonomy.md).
For each paper record where it defines the physical quantity, which assumptions
close the model, what the decisive argument establishes and how the result
is checked. Compare the following as applicable.

| Problem | Read closely | Check visually |
| --- | --- | --- |
| Continuum model or asymptotics | scales, closure, balance laws, boundary conditions, small parameter, uniformity | geometry, limiting regimes and deviations |
| Inverse or imaging problem | forward operator, accessible data, nullspace, stability modulus, reconstruction assumptions | sensor layout, matched scales, truth and residual |
| Dynamics or pattern formation | base state, linear versus nonlinear stability, thresholds, finite-domain effects | parameter axes, modes, branches and snapshots |
| Stochastic or data-driven model | probability law, conditioning, estimand, calibration versus prediction | uncertainty, sample size, observed versus simulated quantities |

In joint mode use the independent reader below when available. Read the
same files separately, then reconcile disagreements against the source.
If only one reader ran, disclose that limit.

```bash
python3 "$SCRIPTS/run_codex_study.py" --mode study --corpus "$BENCH/corpus" \
  --venue "SIAM Journal on Applied Mathematics (SIAP) | $TOPIC" \
  --focus "Trace model assumptions through mathematical claims to observable consequences. Check panel types against rendered pages." \
  --max-images 10 --out "$BENCH/codex_study.md"
```

For inspected figures and tables only, write `corpus/fig_annotations.json`
using the taxonomy schema, including panel classes and page notes. Repeat
the profiler command with `--annotations "$BENCH/corpus/fig_annotations.json"`
and the same draft if supplied. State actual coverage. Label phase portraits
and parameter sweeps by what their axes show. Preserve `other` for unmatched
plots and record scientific purpose separately.

## Hand off

Write `$BENCH/siap-dossier.md` with these sections.

1. **Scope and provenance**. List working P IDs, arXiv versions, DOI or venue
   evidence, exclusions, source modes and sample limitations.
2. **Quantitative comparison**. Summarize the subfield, SIAP reference and
   optional draft, including classification coverage and uncertain counts.
3. **Scientific argument**. Link each transferable choice to a paper and
   section, theorem or figure. Cover framing, model, analysis, observable
   and validation. Preserve competing approaches and exceptions.
4. **Writing and figure plan**. Map draft locations to proposed edits,
   evidence and checks. Include caption and notation conflicts with
   [project rules](../../rules/AGENTS.md).
5. **Unresolved questions**. Distinguish reviewer disagreements, unsupported
   scientific claims and author decisions. Hand the dossier and the matching
   corpus to [siap-write](../siap-write/SKILL.md).
