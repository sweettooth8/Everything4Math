---
name: inverse-problems-referee
description: >-
  Simulate an IOP Inverse Problems referee or dual editorial panel using
  18 public revision pairs. Audit the data model, identifiability, stability,
  regularization, noise, likelihood, inverse crime and reconstruction claims.
  Inverse Problems 模拟审稿、反问题可辨识性、稳定性、反演实验与投稿前检查。
---

# Simulated Inverse Problems review

Review a draft directly or after [inverse-problems-write](../inverse-problems-write/SKILL.md).
Read the available manuscript, included files and panels. Identify the
unknown and the information actually supplied to the algorithm. State any
material you could not inspect and any computation you did not reproduce.

Read the [revision evidence](references/inverse-problems-evidence-2024-2026.md).
These 18 pairs belong to the recent study. Their changes suggest questions
for the manuscript. Public authors' versions do not disclose reviewer
demands or editorial thresholds. Preserve S IDs and match working P IDs
by arXiv version. From the checkout root use the following archive preview.

```bash
PLUGIN="$PWD/plugins/comp-math-writing"
REVIEW="$PLUGIN/skills/journal-referee-distiller/scripts"
SKILL="$PLUGIN/skills/inverse-problems-referee"
python3 "$REVIEW/mine_arxiv_revisions.py" --journal ip --offline \
  --years 2024-2026 --max-papers 18 --discover-only
```

Read `ip-2024-2026-cohort/COHORT_INDEX.md` under `IP_LIBRARY` or
`local-library/ip/`. Check important changes in both TeX versions.
Renamed environments and caption markup can distort automatic counts.

## Scientific checks

| Claim | Attempt to falsify | Minimum useful remedy |
| --- | --- | --- |
| Identifiability | Can two admissible unknowns agree on the available data through a null space, gauge or symmetry? | Restrict the target to the identifiable class or establish which extra measurement removes the ambiguity. |
| Stability | Does the proof assume full or noiseless observations, a stronger norm or an unbounded constant? | State the actual modulus and trace the effect of geometry and prior bounds. |
| Regularization | Does a parameter or stopping rule require the unknown truth? Can the data residual shrink while the parameter error grows? | Derive a usable rule, show bias and perturbation terms, or narrow the convergence claim. |
| Discretization | Does the forward simulation share the inversion grid, code or fixed truncation? | Test a finer or independent forward model and report the operator mismatch. |
| Bayesian or statistical inference | Are the likelihood, dependence, nuisance parameters and diagnostic consistent? | Distinguish posterior uncertainty, approximation bias, Monte Carlo variability and repeated-sample coverage. |
| Learned inversion | Are test instances independent of training and tuning? Can the network hallucinate unobserved structures? | Compare with a strong classical method at matched data and budget. Test a changed noise law, geometry or object family. |
| Evidence and presentation | Can a common color scale, error map or failure example reverse the visual conclusion? | Give comparable coordinates, units, metrics and trial counts. Identify unsupported claims on real data. |

Apply only relevant checks. For a uniqueness theorem, inspect hypotheses,
boundary traces and the actual information used in the proof. For a rate,
substitute the chosen parameter into the error estimate. For partial data,
test whether the proof silently extends the measured aperture. Keep
[project conventions](../../rules/AGENTS.md) separate from scientific defects.

## Report

Use the [template](references/referee-report-template.md). Give every
major issue a manuscript location, logical consequence, repair and
criterion for resolution. Distinguish demonstrated errors from missing
evidence. A false central result may justify rejection. A repairable gap
in the main claim warrants major revision. Reserve minor revision for
bounded corrections.

For requested independent review, write the first report separately. When
a second reader is available and authorized set `MAIN` to the manuscript
entry file and `BENCH` to a private working directory. Add `--dry-run` for
a prompt check without launching the reader.

```bash
python3 "$REVIEW/run_codex_distill.py" --mode referee \
  --journal "Inverse Problems (IOP)" --manuscript "$MAIN" \
  --referee-skill "$SKILL/SKILL.md" \
  --evidence "$SKILL/references/inverse-problems-evidence-2024-2026.md" \
  --focus "Check the measurement map, conditional stability, tuning without truth, operator mismatch and uncertainty. Version changes are clues only." \
  --out "$BENCH/inverse-problems-referee-2.md"
```

Reconcile disagreements at the cited result or experiment and retain
unresolved questions. Label the recommendation as simulated and report
the actual number of readers.
