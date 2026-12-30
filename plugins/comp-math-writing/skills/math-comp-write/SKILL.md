---
name: math-comp-write
description: >-
  Draft and revise Mathematics of Computation (Math Comp, MCOMP) manuscripts
  using a matching literature study. Check theorem statements, proof dependencies,
  discrete estimates, sharpness and computational evidence, then audit the draft.
  Math Comp 论文写作、改稿、证明重构、数值实验与写前写后对照。
---

# Mathematics of Computation writing

## Establish the evidence

Find `.comp-math-benchmark/math-comp-<topic>/math-comp-dossier.md` and its
`corpus/manifest.json`, `QUANT_PROFILE.md` and `quant_metrics.json`. Match
the versions, approximation class, norm and target result. Complete missing
or stale work with [math-comp-study](../math-comp-study/SKILL.md) before
drafting. If the author explicitly waives that step, identify the resulting
evidence gap and use the [sample report](../math-comp-study/references/math-comp-quant-baseline-2024-2026.md)
only for context.

For an existing draft first preserve a measurement. Set `PLUGIN` to the
plugin directory, `BENCH` to the matching study and `MAIN` to the manuscript
entry point. Keep earlier audit runs under distinct names.

```bash
PROFILE="$PLUGIN/skills/math-literature-co-study/scripts/quant_profile_corpus.py"
BASE="$PLUGIN/skills/math-comp-study/references/math-comp-baseline-2024-2026.json"
audit_math_comp_draft() {
  local flags=()
  if [ -f "$BENCH/corpus/fig_annotations.json" ]; then
    flags+=(--annotations "$BENCH/corpus/fig_annotations.json")
  fi
  python3 "$PROFILE" --corpus "$BENCH/corpus" --manuscript "$MAIN" \
    --baseline "$BASE" --out-dir "$BENCH/$1" "${flags[@]}"
}
audit_math_comp_draft before
```

Verify `target_manuscript` in the metrics and check included files, macros
and section counts. For a new draft start with the evidence and measure
only the completed manuscript.

## Write around the result

Follow [project rules](../../rules/AGENTS.md). For each substantive edit
record the draft location, comparable P ID and theorem or page, mathematical
reason and verification step. Distinguish editorial changes from stronger
hypotheses, weaker conclusions or a proof still needed.

1. **Abstract and introduction.** Give the problem, approximation, main
   estimate and regime. Compare the closest prior theorem under the same
   norm and assumptions. State precisely which restriction, exponent or
   cost changed. Keep the introduction objective and free of rhetorical
   questions. For an inverse problem, follow the forward model with a
   single 15–22 word sentence identifying the unknown and observations.
2. **Setting.** Define the domain, boundary conditions, data, spaces,
   pairings and mesh family before use. Separate standing assumptions from
   local theorem hypotheses. Keep one meaning per symbol. Preserve the
   author's notation when consistent.
3. **Main theorem.** State quantifiers in order, including the threshold
   and dependencies of each constant. For a bound `C(h^p + k^q)` identify
   the measured error, admissible `(h,k)`, time interval and regularity.
   Check if the proof requires coupling. Avoid claiming uniformity when
   a stability or projection constant depends on the small parameter.
4. **Proof.** Organize supporting results as lemmas, main results as
   theorems and direct consequences as corollaries. Prove multipart claims
   item by item. Trace each estimate through the discrete realization to
   the final norm. Check boundary terms, existence of a discrete solution
   and stability of any reconstruction. Explain how a residual bound
   transfers to the reported quantity. Flag missing implications explicitly.
5. **Scope.** Separate upper bounds from optimality, necessity from
   sufficiency and semidiscrete results from fully discrete ones. Identify
   a matching lower bound or limiting example for a sharpness claim.
   Reserve `\sim` for ratio tending to one. Spell out constant inequalities
   where parameter dependence matters. Avoid italic paragraph headings.
6. **Verification.** For a theoretical result explain the scope without
   adding experiments to meet a quota. When testing a rate, give the
   reference solution, norm, mesh sequence, fixed errors and stopping
   criteria. Vary one error source at a time or justify a coupled path.
   For a cost claim compare work at equal accuracy including setup,
   precision and conditioning. Never invent data or infer a proof from a plot.

Organize numerical tests in upright bold numbered `example` environments.
Give reproducible setups there, keep tables compact (typically at most
three) and follow each test with brief factual observations. Send
[math-publication-figures](../math-publication-figures/SKILL.md) the dossier,
panel purpose and measured `\linewidth` from the actual manuscript class.
Retain a log-log curve when its slope is the evidence. Use comparable
scales, consistent panel headers, native caption typography and one or two
caption lines. Put parameters and interpretation in the body.

## Verify and return

Run `audit_math_comp_draft after` with the same corpus and annotations.
Compare both reports, including section allocation, theorem density and
caption counts. Explain meaningful deviations from the IQR. Inspect the
[LaTeX audit](../math-paper-style-benchmark/SKILL.md), compiled PDF, labels,
references, notation and figure legibility where available. Return a short
change log with evidence, checks performed and unresolved mathematical
questions. For pre-submission review use [math-comp-referee](../math-comp-referee/SKILL.md)
on the revised draft and distinguish verified defects from suggestions.
