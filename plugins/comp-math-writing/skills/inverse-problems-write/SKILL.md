---
name: inverse-problems-write
description: >-
  Write or revise IOP Inverse Problems manuscripts from a verified topic study.
  Audit the observation model, uniqueness, stability estimates, parameter
  choice, Bayesian uncertainty and experiments before and after editing.
  Inverse Problems 论文写作、证明修改、正则化分析、反演实验和图表润色。
---

# Write an inverse problem manuscript

## Check the evidence first

Read the [project rules](../../rules/AGENTS.md), working
`inverse-problems-dossier.md`, `corpus/manifest.json` and
`corpus/QUANT_PROFILE.md`. Run [inverse-problems-study](../inverse-problems-study/SKILL.md)
if the study is missing or covers a different unknown or observation operator.
An aggregate can guide length comparisons. Require a verified source for a
theorem, rate or comparison. Preserve scientific content and flag changes to
assumptions, scope or conclusions for the author.

Use `PLUGIN` and `BENCH` from the study and set `MAIN` to the manuscript
entry file. For an existing draft run the following Bash audit.

```bash
audit_inverse_problems_draft() {
  local -a flags=()
  if [ -f "$BENCH/corpus/fig_annotations.json" ]; then
    flags+=(--annotations "$BENCH/corpus/fig_annotations.json")
  fi
  python3 "$PLUGIN/skills/math-literature-co-study/scripts/quant_profile_corpus.py" \
    --corpus "$BENCH/corpus" --manuscript "$MAIN" --out-dir "$BENCH/$1" \
    --baseline "$PLUGIN/skills/inverse-problems-study/references/inverse-problems-baseline-2024-2026.json" \
    "${flags[@]}"
}
audit_inverse_problems_draft before
```

Check `target_manuscript`, included sections and custom macros. For a new
draft run only the completed manuscript audit.

## Write from data to conclusion

1. **Opening.** Name the unknown, data restriction and advance. Compare the
   closest result with matching geometry, norm and admissible class. State
   what changes when the data are noisy, partial or discrete. Avoid
   rhetorical questions and unsupported claims of superiority.
2. **Model.** Define the state equation, sources, boundary and initial data,
   measurement map, units and available observations. Distinguish the exact
   forward map `F` from its computational approximation `F_h`. Follow the
   model immediately with a single 15–22 word recovery statement. For example,
   “Given noisy boundary voltages for prescribed current patterns, the inverse
   problem is to recover the interior conductivity.” Adapt every noun to
   the actual problem.
3. **Guarantee.** Define the equivalence class if gauges or symmetries are
   present. State local or global scope, data space, prior bounds, constants
   and quantifiers. For conditional stability specify the modulus explicitly.
   Trace each observation through the estimate to the claimed unknown.
   Prove both compared objects lie in the admissible set. Preserve the
   distinction between uniqueness, stability and a convergent algorithm.
4. **Method.** State the objective, initialization, derivative or adjoint,
   discretization, parameter rule, stopping test and actual output.
   For a regularized estimator distinguish approximation bias, amplified
   noise, operator error and iteration error. Identify the limiting path
   and any unobservable quantities used by a theoretical rule.
   For Bayesian inversion specify the prior, likelihood, discrepancy model
   and posterior quantity. Report numerical approximation separately.
5. **Experiment.** In each numbered example state acquisition, forward and
   reconstruction grids, noise distribution and normalization, tuning data,
   independent test cases, baseline budget and metric. Check for shared
   discretization, shared phantoms, truth-based stopping and distribution
   shift. Mark an oracle as a reference. Compare residual and parameter
   error separately. On real data use held-out observations or independent
   references where available. Avoid invented ground truth.
6. **Figures.** Give [math-publication-figures](../math-publication-figures/SKILL.md)
   the measured manuscript width. Align coordinates, units and limits across
   truth and reconstructions. Use distinct error scales with a stated sign
   convention. Identify posterior intervals, confidence intervals and
   spread across repeated trials precisely. Keep captions short and explain
   setup, normalization and interpretations in the text.
7. **Conclusion.** State the strongest supported result, its regime and
   a remaining limitation. For a theory paper explain the consequence of
   the theorem without manufacturing computational evidence.

## Verify the revision

Run `audit_inverse_problems_draft after` on the same corpus and annotations.
Check notation, references, compiled figures and the
[style audit](../math-paper-style-benchmark/SKILL.md). Compare section
allocation, theorem density and visual material. Explain departures from
the topic sample. Return a table linking each scientific change to a draft
passage, study paper and page, rationale and verification. Identify
unresolved implications for [simulated review](../inverse-problems-referee/SKILL.md).
