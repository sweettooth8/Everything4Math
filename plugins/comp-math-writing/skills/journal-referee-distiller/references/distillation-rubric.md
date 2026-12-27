# Forensic Distillation Rubric: Reverse-Engineering Hidden Referee Reports from `v1 → vN` Diffs

When analyzing arXiv `v1 → vN` diffs of papers accepted in a closed-review
computational mathematics journal, separate **author-initiated polish** (typo
fixes, notation tidying, adding funding/DOI) from **high-confidence
referee-driven revisions** (structural additions, exposed hypotheses, new
lemmas/remarks answering objections, toned-down claims, added stress tests,
requested citations).

---

## 1. Seven Forensic Signal Categories

### Category A — Theoretical Rigor, Hypotheses & Hidden Assumptions (硬指标：理论严谨性与假设透明)
Look for `v1 → vN` edits where authors:
- Exposed previously implicit assumptions (regularity, mesh quasi-uniformity,
  shape regularity, compatibility/boundary conditions, discrete inf-sup,
  coercivity, well-posedness of the discrete problem).
- Relaxed an overly restrictive assumption OR explicitly narrowed theorem scope
  when a referee found a counterexample or edge case.
- Clarified **constant dependence** (proving constants are independent of mesh
  size $h$, viscosity $\nu$, penalty/stabilization parameter, contrast ratio,
  Lamé parameter $\lambda$, dimension $d$, or polynomial degree $p$).

### Category B — Proof Completeness, Gaps & Technical Lemmas (硬指标：证明无跳步与技术引理闭环)
Look for `v1 → vN` edits where authors:
- Inserted new auxiliary lemmas/propositions/corollaries or moved dense
  derivations into an Appendix.
- Rewrote or expanded previously hand-waved proof steps ("it is easy to see",
  "similarly", "straightforward") into explicit inequalities.
- Added remarks addressing sharpness, optimality (lower bounds), extensions to
  3D / non-convex domains / non-homogeneous BCs / general nonlinearities, or
  why a stronger estimate fails.

### Category C — Method, Algorithm & Discretization Precision (方法定义与可复现性)
Look for `v1 → vN` edits where authors:
- Made the numerical scheme, stabilization term, quadrature, time-stepping
  initialization, preconditioning operator, or stopping criterion fully
  explicit (e.g., adding an Algorithm block or clarifying parameter scaling).
- Proved well-posedness / unique solvability / energy stability / conservation
  of the discrete scheme itself (not only error bounds assuming a discrete
  solution exists).

### Category D — Numerical Experiments, Verification & Stress Regimes (硬指标：数值实验说服力)
Look for `v1 → vN` edits where authors:
- Added new numerical examples, figures, or tables between `v1` and `vN`.
- Upgraded toy 1D/smooth tests to **stress tests**: nonsmooth/singular
  solutions, high-contrast/small-viscosity/locking regimes, 3D or curved
  geometries, irregular meshes/particles, noisy data, high-frequency/stiff
  regimes, or large-scale conditioning/iteration scaling.
- Added head-to-head comparisons against existing baselines, ablation studies,
  or cost/runtime/iteration-count metrics (not just accuracy vs. $h$).

### Category E — Claims, Scope & Novelty Calibration (高频雷区：过度宣称与贡献界定)
Look for `v1 → vN` edits in the **Abstract, Introduction, and Conclusion**
where authors:
- Softened universal or hype phrasing ("first", "optimal in all cases",
  "general", "superior", "solves completely") into precise qualified claims.
- Explicitly added a **Limitations / Future Work** remark acknowledging
  unproven regimes or restrictive conditions.
- Clarified the exact mathematical delta over closely related prior papers.

### Category F — Literature Positioning & Attribution (高频雷区：文献遗漏与定位偏差)
Look for `v1 → vN` edits with newly added `\cite{...}` keys and revised
Introduction paragraphs showing referees demanded fairer credit to classical
foundations, competing discretization families, or concurrent preprints.

### Category G — Presentation, Notation & Structural Organization (表达清晰度与结构规范)
Look for `v1 → vN` edits that reorganized sections, pulled main theorems
earlier (before heavy technical lemmas), introduced notation tables/summaries,
split overloaded proofs, or tightened verbose captions/figures.

---

## 2. Confidence Tagging Rule

Every distilled criterion in the output evidence dossier MUST record:
- **Cohort support**: exact paper IDs (`[S1]`, `[S4]`, `[S7]`) and concrete
  `v1 → vN` observation (e.g., "+4 lemmas, +1 assumption; relaxed $H^2$ to
  $H^{1+s}$ in Thm 3.2; added 3D L-shaped domain test in §5.3").
- **Frequency / strength**: `Core Pattern (≥3 papers)` vs. `Recurring Signal
  (2 papers)` vs. `Notable Single-Paper Case (1 paper, high severity)`.
- **Inference discipline**: State clearly what was directly observed in the
  diff vs. what is inferred about referee expectations; never fabricate
  invisible referee quotes.
