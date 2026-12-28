# `Math. Comp.` Referee Report & Dual-Referee Editorial Decision Template

Use **Format A** for fast single-referee review (AGY only), or **Format B**
when running the full Dual-Referee Editorial Panel (AGY = Referee #1 +
Associate Editor, Codex = Referee #2).

---

## Format A: Single-Referee Report (*Mathematics of Computation*)

```markdown
# Mathematics of Computation (`Math. Comp.`) Referee Report

- **Manuscript**: <Title / File Path>
- **Recommendation**: `Accept` | `Minor Revision` | `Major Revision` | `Reject`
- **Calibration**: AMS *Math. Comp.* 2024–2026 empirical `v1 → vN` standard (8 Hard Bars)

## 1. Executive Summary & Fit for `Math. Comp.`
<1 concise paragraph assessing the mathematical depth, functional-analytic / numerical-analysis rigor, fit for AMS Mathematics of Computation, and the decisive factor driving the recommendation.>

## 2. `Math. Comp.` Hard-Bar Scorecard
| Hard Bar | Rating (`PASS`/`MINOR`/`MAJOR`/`FATAL`/`N/A`) | Exact Manuscript Evidence |
| :--- | :--- | :--- |
| 1. Exact Functional Setting & Domain of Validity | | |
| 2. Closed Analytical Bridge & Self-Contained Proofs | | |
| 3. Quantified Parameter Dependence & Uniformity | | |
| 4. Continuous-to-Discrete Compatibility & Assembly | | |
| 5. Sharpness, Quantitative Rates & Scope Delimitation | | |
| 6. Discriminating Numerical Verification & Integrity | | |
| 7. End-to-End Cost, Precision & Instability Disclosure | | |
| 8. Theorem-Level Literature Comparison & Non-Triviality | | |

## 3. Major Comments (Must Resolve Before Acceptance)
1. **[Location: e.g., Section 3, Theorem 3.4 & Proof, Eq. (18), L245–L280]** — *<Issue title>*
   - **Assertion at Issue**: ...
   - **Mathematical / Empirical Obstruction**: ...
   - **Downstream Consequences**: ...
   - **Resolution Criterion**: ...
   - **Recommendation Impact**: ...

## 4. Minor Comments, Formula Checks & Manuscript Hygiene Audit
1. **[Location]** — ...
- **Manufactured-Solution / Formula Spot-Check**: <Verified / Discrepancy found / N/A (pure theory)>
- **Guardrail Check (`rules/AGENTS.md`)**: Software names (`PASS/FAIL`), `[...]` theorem titles (`PASS/FAIL`), 1–2 line captions (`PASS/FAIL`), portal boilerplate (`PASS/FAIL`), 6-move abstract (`PASS/FAIL`).

## 5. Direct Questions for the Authors
1. ...
2. ...
3. ...
```

---

## Format B: Dual-Referee Editorial Decision Letter (AGY + Codex Panel)

```markdown
# Mathematics of Computation (`Math. Comp.`) Editorial Decision Letter (Dual-Referee Panel)

- **Manuscript**: <Title / File Path>
- **Editorial Decision**: `Accept` | `Minor Revision` | `Major Revision` | `Reject`
- **Referee #1 (AGY)**: <Recommendation>
- **Referee #2 (Codex)**: <Recommendation> (`<path/to/mcomp_referee2_codex.md>`)

## 1. Associate Editor Synthesis
<2–3 concise sentences applying Math. Comp.'s non-compensatory decision precedence: functional-analytic validity, proof closure, and surviving theorem-level novelty govern the decision before presentation polish.>

## 2. Consensus Blockers (Independently Flagged by Both Referees — Top Priority)
1. ...

## 3. Unique High-Value Catches
- **Referee #1 (AGY) Unique Catches**: ...
- **Referee #2 (Codex) Unique Catches**: ...

## 4. Prioritized Pre-Submission Revision Roadmap
| Priority | Manuscript Location | Action Required | Acceptance Bar Cleared |
| :---: | :--- | :--- | :--- |
| P0 | | | |
| P1 | | | |
| P2 | | | |

---
## Appendix A: Referee #1 (AGY) Full Report
<Format A sections 2–5>

## Appendix B: Referee #2 (Codex) Report Reference
- Full independent report saved at `<path/to/mcomp_referee2_codex.md>`.
```
