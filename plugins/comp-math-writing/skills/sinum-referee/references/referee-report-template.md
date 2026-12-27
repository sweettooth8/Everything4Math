# SINUM Referee Report & Dual-Referee Editorial Decision Template

Use **Format A** for single-referee review (AGY only), or **Format B** when
running the full Dual-Referee Editorial Panel (AGY = Referee #1 + Associate
Editor, Codex = Referee #2).

---

## Format A: Single-Referee Report (SINUM)

```markdown
# SINUM Referee Report

- **Manuscript**: <Title / File Path>
- **Recommendation**: `Accept` | `Minor Revision` | `Major Revision` | `Reject`
- **Calibration**: SINUM 2024–2026 empirical `v1 → vN` standard (7 Hard Bars)

## 1. Executive Summary & Fit for SINUM
<1 concise paragraph summarizing the mathematical contribution, its fit/significance for SINUM, and the primary driver of the recommendation.>

## 2. SINUM Hard-Bar Scorecard
| Hard Bar | Rating (`PASS`/`MINOR`/`MAJOR`/`FATAL`/`N/A`) | Exact Manuscript Evidence |
| :--- | :--- | :--- |
| 1. Analytical Bridge & Proof Closure | | |
| 2. Exact Admissible Regime & Hidden Hypotheses | | |
| 3. Auditable Constants & Norm Accounting | | |
| 4. Theorem / Solver / Observation Separation | | |
| 5. Survivable Originality & Attribution | | |
| 6. Diagnostic Numerical Interrogation | | |
| 7. Equal-Accuracy Efficiency Comparisons | | |

## 3. Major Comments (Must Resolve Before Acceptance)
1. **[Location: e.g., Theorem 3.2 & Proof, Eq. (14), L210–L245]** — *<Issue title>*
   - **Mathematical / Empirical Defect**: ...
   - **Impact on Headline Claim**: ...
   - **Concrete Remedy**: ...

## 4. Minor Comments & Manuscript Hygiene Audit
1. **[Location]** — ...
- **Guardrail Check (`rules/AGENTS.md`)**: Software names (`PASS/FAIL`), `[...]` theorem titles (`PASS/FAIL`), 1–2 line captions (`PASS/FAIL`), portal boilerplate (`PASS/FAIL`), 6-move abstract (`PASS/FAIL`).

## 5. Direct Questions for the Authors
1. ...
2. ...
3. ...
```

---

## Format B: Dual-Referee Editorial Decision Letter (AGY + Codex Panel)

```markdown
# SINUM Editorial Decision Letter (Dual-Referee Panel)

- **Manuscript**: <Title / File Path>
- **Editorial Decision**: `Accept` | `Minor Revision` | `Major Revision` | `Reject`
- **Referee #1 (AGY)**: <Recommendation>
- **Referee #2 (Codex)**: <Recommendation> (`<path/to/sinum_referee2_codex.md>`)

## 1. Associate Editor Synthesis
<2–3 concise sentences applying SINUM's non-compensatory decision precedence: validity and surviving originality govern the decision before presentation polish.>

## 2. Consensus Blockers (Independently Flagged by Both Referees — Top Priority)
1. ...

## 3. Unique High-Value Catches
- **Referee #1 (AGY) Unique Catches**: ...
- **Referee #2 (Codex) Unique Catches**: ...

## 4. Prioritized Pre-Submission Revision Roadmap
| Priority | Manuscript Location | Action Required | Acceptance Gate Cleared |
| :---: | :--- | :--- | :--- |
| P0 | | | |
| P1 | | | |
| P2 | | | |

---
## Appendix A: Referee #1 (AGY) Full Report
<Format A sections 2–5>

## Appendix B: Referee #2 (Codex) Report Reference
- Full independent report saved at `<path/to/sinum_referee2_codex.md>`.
```
