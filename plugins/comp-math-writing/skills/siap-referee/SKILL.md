---
name: siap-referee
description: >-
  Simulate a SIAM Journal on Applied Mathematics referee or a two-reader
  editorial review. Check scientific relevance, model assumptions, mathematical
  validity and what the reported evidence supports. SIAP 模拟审稿、投稿前预审、
  双审稿人、编委裁决、模型和证明核查。
---

# SIAP simulated review

Use [the journal scope](https://www.siam.org/publications/siam-journals/siam-journal-on-applied-mathematics/)
and [observed revisions](references/siap-evidence-2024-2026.md).
Version differences describe authors' public edits. They cannot identify
reviewer requests, rejected papers or a probability of acceptance.
Apply [project rules](../../rules/AGENTS.md) as local style checks.

Read the manuscript, supplements, included files and available figures.
Restate the strongest claim in the authors' notation with its quantifiers,
data and applicable regime. Identify the scientific consequence of that
claim and the closest prior result supported by the evidence. Use an existing
`siap-dossier.md` for context. A review can proceed without a style study.

## Seven review questions

Rate each relevant item `PASS`, `PARTIAL` or `FAIL`. Mark `N/A` with a reason
when it does not apply. Give an exact location for every finding and trace
its effect on the main result.

1. **Scientific contribution.** Which observable, mechanism or prediction
   becomes accessible? Compare the domain, measurements and assumptions with
   the closest work. Separate novelty in the model, analysis and computation.
   See S5, S8 and S15.
2. **Model closure.** Are state variables, scales, constitutive choices,
   forcing and boundary or initial data consistent? Test dimensions, sign,
   conservation or a simple limit. Is a derived relation also assumed?
   See S3, S6 and S8.
3. **Mathematical validity.** Check every nontrivial implication including
   regularity, compatibility, coercivity, independence or integrability when
   used. Trace the first unjustified step to the specific conclusion it
   affects. See S2 and S4.
4. **Regime and reduction.** For approximations, identify the small parameter,
   uniform constants, domain and order of limits. In stability studies
   distinguish linear onset from nonlinear selection and finite-time behavior.
   Test a threshold or degeneracy. See S1, S10 and S13.
5. **Information and inference.** What data are genuinely available? For
   inverse problems, test injectivity, stability, noise sensitivity and
   recoverability separately. For calibrated models distinguish parameter
   fitting from independent prediction. See S2, S7, S11 and S14.
6. **Evidence for the claim.** Does each plot compare the right quantities
   under controlled conditions? Inspect axes, common scales, uncertainty,
   parameter choices and reproducibility. Separate truncation, discretization,
   observation and modeling errors. A complete analytic result can stand
   without numerical experiments. See S5, S11, S12 and S15.
7. **Scope of interpretation.** Check that title, abstract and discussion
   respect the theorem's hypotheses and the experiment's limits. Separate
   proofs, formal arguments, numerical observations and proposed mechanisms.
   See S7, S8 and S9.

## Evidence and modes

For source checks look under `$SIAP_LIBRARY/siap-2024-2026-cohort`, defaulting
to `<Everything4Math>/local-library/siap/siap-2024-2026-cohort`. Follow the
stable S IDs from `COHORT_INDEX.md` to `cohort_manifest.json` and `diff_file`.
Compare `v1` and `vN` directly when a distinction matters. If the archive is
absent use the bundled notes and state the limit. To select stored pairs,
use `mine_arxiv_revisions.py --journal siap --offline --discover-only`.
Do not regenerate an existing cohort for an ordinary review.

**Single review.** Use the [report template](references/referee-report-template.md).
For each major concern provide a counterexample, failed inference or missing
check and the smallest change that would resolve it. Distinguish missing
evidence from a demonstrated error.

**Dual review.** When requested, have the primary reviewer form an independent
assessment. Use the plugin's read-only Codex runner for a second reading when
available and authorized. Set `PLUGIN`, `MAIN` and `BENCH` to the plugin,
the manuscript and a working directory outside the archive. Add `--images`
for rendered figures when available.

```bash
REVIEW="$PLUGIN/skills/siap-referee"
python3 "$PLUGIN/skills/journal-referee-distiller/scripts/run_codex_distill.py" \
  --mode referee --journal "SIAM Journal on Applied Mathematics (SIAP)" \
  --referee-skill "$REVIEW/SKILL.md" \
  --evidence "$REVIEW/references/siap-evidence-2024-2026.md" \
  --manuscript "$MAIN" --out "$BENCH/siap-referee-2.md"
```

Reconcile disagreements by checking the manuscript, preserve unique valid
concerns, and rank fixes by dependency. If the second review is unavailable,
label the result as a single review. Never fabricate a second opinion.

**Simulated recommendation.** Reject when a central claim is false or the
scientific contribution requires a fundamentally different paper. Recommend
major revision for a repairable gap affecting scope, validity or evidence,
minor revision for localized corrections with the main claims intact, and
accept when no material issue remains. A style deviation alone cannot
determine the scientific decision.
