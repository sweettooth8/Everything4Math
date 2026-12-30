---
name: inverse-problems-study
description: >-
  Find authoritative IOP Inverse Problems papers by topic, DOI and arXiv
  version. Compare identifiability, conditional stability, regularization,
  uncertainty and reconstruction experiments. Profile a draft and build a
  dossier. Inverse Problems 权威文献检索、反问题理论对标与图表学习。
---

# Study IOP Inverse Problems papers

## Select evidence

Read the [source register](references/inverse-problems-sources.md) and
[quantitative report](references/inverse-problems-quant-baseline-2024-2026.md).
Use the 36 recent author manuscripts for writing patterns. Consult the
separate historical collection for methods and proof techniques. Six of
12 historical references have local manuscripts. Check the version before
attributing any theorem or experiment.

Define the forward map, unknown, admissible class, observation geometry,
noise model and target norm. Start with the closest prior result and a
credible competing method. A full-boundary theorem cannot directly justify
a partial-view experiment. Record precisely which observation was lost or
which assumption was weakened.

For additions verify title, authors, journal and DOI against IOP or Crossref.
Check updates, errata and retractions. Exclude near-name venues, topic-only
mentions and submitted-only papers. Keep accepted-only evidence separate.
Use within-year citations as a discovery aid, keep ties visible and explain
why each source fits. Distinguish publication, issue and arXiv dates.
Never infer validity from citation counts.

## Reuse the local library

Run from the checkout root or set `PLUGIN` to the resolved plugin directory.
Keep the topic directory outside the archive. The examples use Bash.

```bash
PLUGIN="$PWD/plugins/comp-math-writing"
SCRIPTS="$PLUGIN/skills/math-literature-co-study/scripts"
BASE="$PLUGIN/skills/inverse-problems-study/references/inverse-problems-baseline-2024-2026.json"
LIB="${IP_LIBRARY:-$PLUGIN/../../local-library/ip}"
ARCHIVE="$LIB/ip-baseline-2024-2026/corpus"
BENCH="$PWD/.comp-math-benchmark/inverse-problems-regularization"
TOPIC="regularization OR regularisation"
python3 "$SCRIPTS/prepare_corpus.py" --journal ip --offline \
  --years 2024-2026 --topic "$TOPIC" --max-results 36 --json
python3 "$SCRIPTS/prepare_corpus.py" --journal ip --offline \
  --years 1985-2019 --max-results 12 --json
```

Read `$LIB/README.md` and `$LIB/inverse-problems-dossier.md`. The recent
manifest and profile are under `$ARCHIVE`. Historical files are under
`$LIB/ip-classics/corpus`. The default window covers the recent sample.
For an audit of the whole recent sample use `--corpus "$ARCHIVE"` with
`--annotations "$ARCHIVE/fig_annotations_visual_sample.json"`,
`--manuscript "$MAIN"` and `--out-dir "$BENCH/full-audit"`.

Reuse a working manifest when its versions and scope match. For a new
selection preview first, then copy to a fresh working directory. The
`--download` flag below copies cached files without network access.

```bash
python3 "$SCRIPTS/prepare_corpus.py" --journal ip --offline \
  --topic "$TOPIC" --years 2024-2026 --max-results 36 \
  --download --out "$BENCH" --max-fig-pages 4 --dpi 150
python3 "$SCRIPTS/quant_profile_corpus.py" --corpus "$BENCH/corpus" \
  --title "Inverse Problems | $TOPIC" --baseline "$BASE"
```

For exact versions use `--offline --arxiv 2302.01083v2 2310.08126v1`
with `--out "$BENCH"` in place of journal discovery. Verify explicit IDs
and local files independently. Omit `--offline` for authorized online
supplementation and reserve `--force` for deliberate refresh. Report empty
or sparse results. Keep exported materials inside the project.

## Read the argument

Use the [reading rubric](../math-literature-co-study/references/learning-rubric.md).
Locate the first point at which the proof uses the actual observations.

| Contribution | What to extract | What would weaken the comparison |
| --- | --- | --- |
| Uniqueness or support | Data equality, gauge, invisible modes, admissible objects | Replacing finitely many measurements by a continuum |
| Conditional stability | Observation norm, parameter norm, modulus, a priori radius | Changing from full to restricted geometry or hiding parameter dependence |
| Regularization | Noise bound, source condition, bias, propagated noise, discretization, stopping | Tuning against ground truth or taking limits in the wrong order |
| Bayesian inversion | Prior support, likelihood, model discrepancy, posterior diagnostic | Treating sampler error or coverage on one draw as posterior certainty |
| Learned reconstruction | Training operator, split unit, loss, explicit data constraint, test shifts | Shared phantoms or matched training and testing noise only |

Add `--manuscript "$MAIN"` for a draft. Inspect `quant_metrics.json`,
`fig_inventory.json` and `QUANT_PROFILE.md` against actual PDF pages.
Check PDF-only measurements, missing macros and appendices. Annotate only
inspected panels using the [taxonomy](../math-literature-co-study/references/figure-taxonomy.md).
Reprofile with `--annotations "$BENCH/corpus/fig_annotations.json"` and the
same draft. A subset renumbers P IDs. Join to the archive by exact arXiv
version and keep historical C and revision S identifiers separate.

For authorized independent reading use the following command. Reconcile
reports at cited equations or figures. Label a single-reader study accurately.

```bash
python3 "$SCRIPTS/run_codex_study.py" --mode study --corpus "$BENCH/corpus" \
  --venue "Inverse Problems (IOP) | $TOPIC" \
  --focus "Compare observation geometry, uniqueness, stability modulus, noise, parameter choice, forward mismatch and reconstruction error." \
  --max-images 10 --out "$BENCH/codex_study.md"
```

## Deliver `$BENCH/inverse-problems-dossier.md`

Include scope, verified versions, exclusions, limitations and reader mode.
Complete the [claim table](../inverse-problems/SKILL.md) with exact theorem,
equation, page or panel references. Compare section allocation, theorem
density, figures and tables by median, IQR and range for the subset,
baseline and draft. Record the smallest additional observation, proof step
or test needed for each unresolved claim. Give
[inverse-problems-write](../inverse-problems-write/SKILL.md) a location and
reason for each proposed revision.
