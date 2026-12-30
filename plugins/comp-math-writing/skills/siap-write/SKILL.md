---
name: siap-write
description: >-
  Draft or revise a SIAM Journal on Applied Mathematics manuscript using
  subfield evidence, a model-to-result argument and a before/after audit.
  SIAP 写作、改稿、论文润色、建模与数学分析的衔接、基于文献修改手稿。
---

# Evidence-based SIAP writing

## Before editing

Find the matching `.comp-math-benchmark/siap-<topic>/siap-dossier.md`,
`corpus/manifest.json`, `corpus/QUANT_PROFILE.md` and `corpus/quant_metrics.json`.
Check that the scientific mechanism, accessible data and type of result
match the current draft. Verify arXiv IDs in the manifest against the dossier.
Use [siap-study](../siap-study/SKILL.md) to complete missing work first.
A general SIAP sample or another journal's dossier cannot stand in for the
topic study. If the author explicitly asks to skip the study, identify the
uncalibrated scope and use the [SIAP reference](../siap-study/references/siap-quant-baseline-2024-2026.md)
only as background.

Before revising, preserve a baseline of the actual draft. Resolve `PLUGIN`
to the installed plugin or repository plugin directory. Set `BENCH` to the
matching study and `MAIN` to the actual manuscript entry point.

```bash
PROFILE="$PLUGIN/skills/math-literature-co-study/scripts/quant_profile_corpus.py"
BASE="$PLUGIN/skills/siap-study/references/siap-baseline-2024-2026.json"
audit_siap_draft() {
  local flags=()
  if [ -f "$BENCH/corpus/fig_annotations.json" ]; then
    flags+=(--annotations "$BENCH/corpus/fig_annotations.json")
  fi
  python3 "$PROFILE" --corpus "$BENCH/corpus" --manuscript "$MAIN" \
    --baseline "$BASE" --out-dir "$BENCH/$1" "${flags[@]}"
}
audit_siap_draft before
```

For a new manuscript omit the initial measurement. Verify that
`target_manuscript` is populated when a draft was supplied. For multi-file
projects inspect the included sections and watch for unsupported macros.

## Map evidence to edits

For each major change, identify the draft location, a dossier precedent
(P ID and section or figure), the scientific reason and a check the reader
can perform. Retain existing notation and citations unless changing them
serves a documented purpose. Separate an editorial suggestion from a change
to a scientific assumption. Flag missing derivations or measurements.

| Passage | Writing decision | Check |
| --- | --- | --- |
| Title and abstract | State the phenomenon, the mathematical result, the regime and its consequence. | Can the reader tell which assertion was proved and which was observed? |
| Introduction | Explain the measurable or theoretical question, then distinguish prior results by assumptions or data; keep prose substantial and objective (zero `?` or subjective wording). | Name the closest comparable result and the precise change in scope. |
| Model | Define variables, units, scales, geometry, forcing, initial and boundary data at first use. Motivate each closure. For inverse problems, close the model with one 15--22 word single-clause sentence naming the inverse problem. | Recover dimensional meaning and test a limiting case or conservation law. |
| Analysis | Link assumptions to proof steps and state topology, uniformity, parameter dependence and quantifier order. Prefer `Theorem`/`Lemma`/`Corollary` (avoid `Proposition` spam and late isolated `Assumption` boxes), prove multi-part claims item by item, keep notation economical and collision-free, avoid `\asymp`/`\lesssim`/`\gtrsim` (use strict `\sim` for $X/Y\to1$ or explicit constant bounds), and never use italic paragraph pseudo-headings. | Check compatibility conditions, degeneracies and noncommuting limits. |
| Interpretation | Translate a bound or threshold back to the original quantity. | State what the result leaves undecided. |
| Evidence | Isolate the claim tested by each computation. Organize tests as upright bold `Example 1.`--`Example N.` environments (no per-example subsections), keep tables compact (typically $\le 3$), place complete reproducible setups inside `\begin{example}`, and keep post-example commentary brief and factual. | Distinguish solver error, model discrepancy, noise and sampling error. |
| Discussion | Explain which regimes or observations could change the conclusion. | Keep extrapolations and conjectures identifiable. |

For inverse problems, specify the map, observations and prior information.
Keep uniqueness, stability and algorithmic recovery separate. For dynamics,
connect the base state and perturbation class to the instability criterion.
For stochastic models distinguish path properties, expectations and
distributions. For asymptotic reductions identify what is held fixed, the
remainder and the time or spatial interval of validity. Include only the
checks relevant to the manuscript.

## Figures and final checks

Hand [math-publication-figures](../math-publication-figures/SKILL.md) the
matching dossier, rendered examples, target class width and a statement
of what each panel tests. Minimize line plots in favor of 2D/3D spatial,
heatmap, or schematic panels (retaining line curves only where irreplaceable),
enforce uniform centered `\textbf{(a)} Short title` subpanel headers across
all figures, preserve `siamart`'s native italic caption style, use shared scales
for direct comparisons, mark units and uncertainty, and keep methods and
interpretation in the text. Do not add a simulation solely to match the cohort.

Run `audit_siap_draft after` with the same corpus and annotation file.
Compare `before/quant_metrics.json` and `after/quant_metrics.json`, including
abstract, introduction, section allocation and captions. Explain justified
departures from the IQR. Apply [project rules](../../rules/AGENTS.md) and
[the LaTeX audit](../math-paper-style-benchmark/SKILL.md). Check the compiled
PDF, references, labels and figure readability if a build is available.
Report changed locations, supporting evidence, checks actually run and
remaining scientific questions. Pass the updated draft to
[siap-referee](../siap-referee/SKILL.md) if review is requested.
