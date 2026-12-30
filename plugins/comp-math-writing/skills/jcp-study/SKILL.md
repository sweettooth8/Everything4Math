---
name: jcp-study
description: >-
  Select and study authoritative Journal of Computational Physics (JCP) papers.
  Verify DOI and version, reuse local PDFs and TeX, compare numerical protocols,
  profile figures, sections and a draft, and write a topic dossier.
  JCP 权威文献筛选、离线学习、算例对标、图表分析及手稿体检。
---

# Study computational physics papers

## Establish relevance and authority

Start with the [source register](references/jcp-sources.md) and
[sample statistics](references/jcp-quant-baseline-2024-2026.md).
The archive contains 12 author manuscripts per publication year for
2024–2026. The historical references identify important numerical methods.
Consult their actual text before citing specific arguments. Separate the
published record from the version read.

1. Define the physical regime, equation, discretization, error mechanism
   and output of interest. Search synonyms for the method and the observable.
   Prefer the closest competing method and a reliable independent reference.
   A widely cited method on a different equation can supply background.
2. For additions, check the DOI against the publisher or Crossref, journal
   title, publication year, title and authors. Look for corrections and
   retractions before recommending a citation. Resolve conflicts manually.
   A search hit or a submitted-only preprint is insufficient. Record accepted
   work without a publication record separately. Check local files and
   explicit IDs too.
3. For a comparable expansion, sort the same journal and publication year
   by Crossref cited-by count. Record date, denominator, ties and availability
   of open versions. Sample across methods, avoid duplicate arXiv versions
   and justify any lower-cited specialist comparison. Assess the numerical
   evidence directly. Report selection bias and sparse coverage.

## Work locally

From the checkout root use the example below. For an installed plugin set
`PLUGIN` to its resolved directory. Export `JCP_LIBRARY` if stored elsewhere.

```bash
PLUGIN="$PWD/plugins/comp-math-writing"
SCRIPTS="$PLUGIN/skills/math-literature-co-study/scripts"
BASE="$PLUGIN/skills/jcp-study/references/jcp-baseline-2024-2026.json"
LIB="${JCP_LIBRARY:-$PLUGIN/../../local-library/jcp}"
ARCHIVE="$LIB/jcp-baseline-2024-2026/corpus"
BENCH="$PWD/.comp-math-benchmark/jcp-interface"
TOPIC="level set OR immersed boundary OR phase field"
python3 "$SCRIPTS/prepare_corpus.py" --journal jcp --offline \
  --topic "$TOPIC" --years 2024-2026 --max-results 36 --json
```

Read `$LIB/README.md`, `$LIB/jcp-dossier.md` and `$ARCHIVE/manifest.json`
for the full set. Inspect `papers/`, `fig_inventory.json` and
`QUANT_PROFILE.md` in place. For a draft comparison against all papers
pass `--corpus "$ARCHIVE" --annotations "$ARCHIVE/fig_annotations_visual_sample.json"`
and `--manuscript "$MAIN" --out-dir "$BENCH/full-audit"` to the profiler.

For a topic study reuse a matching working manifest and its annotations.
If the selection changes use a fresh directory. After checking the preview,
create a subset with the following commands. With `--offline` the download
step copies local material. To restrict the subset to verified versions,
replace the journal options with `--offline --arxiv 2404.03132v2 2408.08280v4`.
For authorized online discovery omit `--offline` and verify new candidates
before adding them. Reserve `--force` for a deliberate refresh.

```bash
python3 "$SCRIPTS/prepare_corpus.py" --journal jcp --offline \
  --topic "$TOPIC" --years 2024-2026 --max-results 36 \
  --download --out "$BENCH" --max-fig-pages 4 --dpi 150
python3 "$SCRIPTS/quant_profile_corpus.py" --corpus "$BENCH/corpus" \
  --title "JCP | $TOPIC" --baseline "$BASE"
```

## Read and compare

Add `--manuscript "$MAIN"` for a draft. Check parsed zero counts against the
PDF and TeX, especially custom floats, subfigures and included sections.
Working P numbers change with order. Join to the archive and the
[revision evidence](../jcp-referee/references/jcp-evidence-2024-2026.md)
by arXiv version. Use the [reading rubric](../math-literature-co-study/references/learning-rubric.md).
For authorized joint study run the independent reader, then reconcile
disagreements at the actual page, equation or algorithm.

```bash
python3 "$SCRIPTS/run_codex_study.py" --mode study --corpus "$BENCH/corpus" \
  --venue "Journal of Computational Physics | $TOPIC" \
  --focus "Trace a discrete update to an observable. Check the reference, boundary flux, error budget, competing method and cost." \
  --max-images 10 --out "$BENCH/codex_study.md"
```

| Method family | What to reconstruct | Decisive comparison |
| --- | --- | --- |
| Shocks or transport | Face flux, reconstruction, limiter, time step | Smooth order separately from shock position, overshoot and conservation |
| Moving interfaces | Representation, curvature, boundary transfer, reinitialization | Mass drift, shape error and spurious velocity at the same time |
| Kinetic or multiscale | Moments, coupling and scale limits | Matching regimes and transition error as the small parameter varies |
| Learned or reduced model | Reference solver, projection, train/test split, rollout | Strong classical baseline, unseen cases, long-time drift and total cost |

Check the rendered panels and apply the [visual taxonomy](../math-literature-co-study/references/figure-taxonomy.md).
Save inspected items with page and notes in `$BENCH/corpus/fig_annotations.json`.
Repeat profiling with `--annotations "$BENCH/corpus/fig_annotations.json"`.
Keep automatic and visually verified counts distinct. Never transfer full-set
annotations by P number to a reordered subset.

## Deliver `$BENCH/jcp-dossier.md`

- Record the question, sources, versions, DOI checks, exclusions, reader
  mode, unresolved disagreements and limitations.
- Give the [suite](../jcp/SKILL.md) claim table with page or figure evidence.
  Distinguish code verification, solution accuracy and physical validation.
- Compare the topic, baseline and available draft by median, IQR and range
  for section lengths, theorem density, panels, figures and tables. Explain
  any mismatch in method mix or parsing. Avoid prescribing sample quotas.
- For [jcp-write](../jcp-write/SKILL.md) map each suggested change to a draft
  passage and a relevant comparison. Identify missing data, the smallest
  discriminating test and what can safely be claimed now.
