---
name: jcp-write
description: >-
  Draft or revise Journal of Computational Physics (JCP) manuscripts from a
  topic dossier. Connect the model, algorithm and computational claim to
  verification, physical validation and cost. Audit LaTeX before and after.
  JCP 计算物理论文撰写、润色、数值实验与图表修改、写前写后对比。
---

# Write from computational evidence

## Before writing

Read [project rules](../../rules/AGENTS.md), the working `jcp-dossier.md`,
`corpus/manifest.json` and `corpus/QUANT_PROFILE.md`. Check that the study
matches the draft's method, regime and observable. Run [jcp-study](../jcp-study/SKILL.md)
first if records are missing or unsuitable. If only aggregate evidence is
available, disclose that limitation and obtain appropriate sources before
making literature-dependent claims. Preserve the user's scientific content
and mark any change of assumptions, conclusions or scope for confirmation.

Use the working `PLUGIN` and `BENCH` from the study. Set `MAIN` to the
actual manuscript entry file. For an existing draft save an initial audit.

```bash
audit_jcp_draft() {
  local -a flags=()
  if [ -f "$BENCH/corpus/fig_annotations.json" ]; then
    flags+=(--annotations "$BENCH/corpus/fig_annotations.json")
  fi
  python3 "$PLUGIN/skills/math-literature-co-study/scripts/quant_profile_corpus.py" \
    --corpus "$BENCH/corpus" --manuscript "$MAIN" --out-dir "$BENCH/$1" \
    --baseline "$PLUGIN/skills/jcp-study/references/jcp-baseline-2024-2026.json" \
    "${flags[@]}"
}
audit_jcp_draft before
```

Check `target_manuscript`, included files and section counts. Use the same
corpus and annotations after editing. For a new draft measure only the
completed manuscript.

## Build the argument

1. **Abstract and introduction.** Name a physical computation, the limitation
   of the closest method, the numerical change and the quantity that improves.
   Restrict each claim to a tested regime or proved hypothesis. Give a number
   only with a reference and units or normalization. In an inverse problem,
   follow the forward model with one 15–22 word sentence identifying unknowns
   and observations.
2. **Model.** Specify governing equations, initial and boundary data, units
   or nondimensional scales, source terms and regime. State what the model
   omits. Define the diagnostic before presenting plots.
3. **Algorithm.** Show the update from given state to returned state. Include
   geometry, boundary treatment, fluxes, coupling order, time integration,
   tolerances and stopping criteria. For a learned component identify where
   it enters the solver, data generation, leakage controls, test distribution
   and rollout length. Make the reference implementation reproducible.
4. **Analysis.** Attach each guarantee to the exact operator and time level
   analyzed. Trace boundary contributions when summing fluxes. Distinguish a
   semidiscrete inequality from a fully discrete bound. Test compatibility
   with limiters, projections, inexact solves and adaptive steps. Keep
   unsupported stability or optimality assertions out of the conclusion.
5. **Experiments.** Give each numerical example a question, controlled setup,
   reference, metric, concise observation and limitation. Use upright bold
   numbered examples. Verify accuracy against an exact, manufactured or
   converged solution, identifying remaining errors. For physical validation
   give independent observations and their uncertainty when available.
   Explain when only numerical agreement was tested.
6. **Efficiency.** Specify precision, hardware, resolution, stopping rule,
   setup, memory and repeated work. Compare at equal error or report an
   error–work curve. Separate training, data generation and evaluation. For
   repeated solves give the workload at which setup cost is recovered, if
   the timings support it. Do not invent timings, seeds, rates or data.
7. **Figures and conclusion.** Match domains, time, limits and color scales
   across fields. Add quantitative cuts or error histories when visual
   similarity hides drift. Retain convergence curves where slopes matter.
   Use [math-publication-figures](../math-publication-figures/SKILL.md)
   with the measured `\linewidth` of the actual class. Keep captions to one
   or two lines and place setup and interpretation in the body. Summarize
   the demonstrated regime and state the most important unresolved case.

## Return an auditable revision

Run `audit_jcp_draft after`. Compare section shares, equations, figures,
panels, captions and tables with the initial draft and matched sample.
Explain unusual values without chasing medians. Inspect the compiled PDF,
references and labels when available. Use the [style audit](../math-paper-style-benchmark/SKILL.md).
Keep reproducibility details and submission metadata in appropriate project
files. Separate venue requirements from project conventions.

Return a table of draft location, supporting paper and page, change,
verification and residual risk. Send unverified assumptions or missing tests
to [jcp-referee](../jcp-referee/SKILL.md) for a simulated review.
