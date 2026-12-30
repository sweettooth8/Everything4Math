---
name: jcp-referee
description: >-
  Simulate a Journal of Computational Physics (JCP) referee or editorial panel.
  Use 18 public revision pairs to audit numerical novelty, conservation,
  stability, reference solutions, physical validation, cost and reproducibility.
  JCP 计算物理论文模拟审稿、投稿前风险排查与双审稿人预审。
---

# Simulated Journal of Computational Physics review

Review the manuscript directly or after [jcp-write](../jcp-write/SKILL.md).
Read the full available draft, included files, figure panels and supplements.
Identify the claimed advance and the physical quantity that could refute it.
State what you could inspect and what computations you actually ran.

Read the [revision evidence](references/jcp-evidence-2024-2026.md).
The 18 pairs overlap the study sample. Use them to formulate questions.
Changes between author versions cannot establish referee demands, reasons
for acceptance or journal policy. Keep S IDs distinct from working P IDs.
To inspect the archive, run from the checkout root or adapt `PLUGIN`.

```bash
PLUGIN="$PWD/plugins/comp-math-writing"
REVIEW="$PLUGIN/skills/journal-referee-distiller/scripts"
SKILL="$PLUGIN/skills/jcp-referee"
python3 "$REVIEW/mine_arxiv_revisions.py" --journal jcp --offline \
  --years 2024-2026 --max-papers 18 --discover-only
```

Read `jcp-2024-2026-cohort/COHORT_INDEX.md` and individual
`revision_diff.md` files under `JCP_LIBRARY` or `local-library/jcp/`.
Verify pivotal edits against both source trees. Citation keys and renamed
macros can inflate counts. Explicit arXiv IDs require separate venue checks.

## Assess each applicable claim

| Check | Test | Possible remedy |
| --- | --- | --- |
| Contribution | What fails for the closest established method on the same problem? | Isolate the changed operator or term and test it against that baseline. |
| Model and scales | Are initial data, boundary fluxes, physical units and nondimensional parameters compatible? | Close the balance on the stated domain or restrict the regime. |
| Algorithm and analysis | Can a reader reproduce one step, including nonlinear solves? Do the guarantees survive time stepping, projection and boundary treatment? | Derive the actual discrete identity, quantify residuals or narrow the claim. |
| Verification | Are reference error and spatial, temporal, iteration and sampling errors separated? | Demonstrate convergence on a controlled path and report norms, reference accuracy and observed rates. |
| Physical validity | Does the experiment test the claimed mechanism and observable? | Compare with independent measurements and uncertainty when claiming physical validation. Label comparisons to another solver accurately. |
| Robustness | Do shocks, interfaces, long rollouts or scale separation expose a failure? | Measure overshoot, mass drift, spectral error or out-of-sample error in the relevant stress case. |
| Cost and repeatability | Are errors, precision, hardware and timing boundaries matched? | Separate setup, data, training, solve, memory and repeated-query costs. Record inputs, tolerances and variability. |

For a learned surrogate check the split by trajectory, parameter or geometry,
the fidelity of training labels and error accumulation after coupling.
For a conservative claim, sum the update including sources and boundary
terms. For a speedup claim, compare work at a common observable error.
For a purely methodological paper avoid demanding unrelated physical data.
Check [project rules](../../rules/AGENTS.md) separately from scientific merit.

## Single or independent review

For a single pass use the [report template](references/referee-report-template.md).
For a requested independent panel, complete the first report before reading
the second. When the external reader is available and authorized, set `MAIN`
to the manuscript entry file and `BENCH` to a private working directory.
Use `--dry-run` to inspect the prompt without launching a reader.

```bash
python3 "$REVIEW/run_codex_distill.py" --mode referee \
  --journal "Journal of Computational Physics" --manuscript "$MAIN" \
  --referee-skill "$SKILL/SKILL.md" \
  --evidence "$SKILL/references/jcp-evidence-2024-2026.md" \
  --focus "Check discrete balances, the reference, boundary conditions and fair cost. Treat version changes as clues only." \
  --out "$BENCH/jcp-referee-2.md"
```

Reconcile disagreements using the cited equation, computation or panel.
State when only one reader ran. Label the decision as simulated. A central
contradiction that invalidates the method may justify rejection. A repairable
gap affecting a main conclusion warrants major revision. Reserve minor
revision for bounded corrections. Give every major issue a location,
consequence, minimum remedy and observable criterion for resolution.
Separate missing evidence from demonstrated errors.
