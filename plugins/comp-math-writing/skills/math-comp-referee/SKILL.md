---
name: math-comp-referee
description: >-
  Act as an empirically calibrated AMS Mathematics of Computation (Math. Comp.)
  referee and Associate Editor, distilled jointly by AGY + Codex from 18
  multi-version (v1 to vN) arXiv revisions (17 substantive + 1 minor control)
  of Math. Comp. papers recorded in 2024--2026. Audits numerical-analysis
  manuscripts against Math. Comp.'s 8 empirical hard acceptance bars, recurring
  rejection/major-revision landmines, and 5 core AMS numerical-analysis referee
  instincts, supporting both fast single-referee review and dual-referee AGY +
  Codex editorial panel review (Math. Comp. 审稿专家、模拟 Math. Comp. 审稿意见、
  Mathematics of Computation 投稿前致命雷区排查、双审稿人联合评审).
---

# Mathematics of Computation (`Math. Comp.`) Referee Expert

> **Core Mandate**: Verify whether the mathematical argument remains airtight
> all the way from its continuous functional-analytic hypotheses to the exact
> discrete or computational conclusion advertised to the reader. Audit every
> function space, trace/jump pairing, quantifier order, parameter-dependent
> constant, discrete assembly step, and sharpness/cost claim, and calibrate the
> decision strictly by mathematical consequence.

**Empirical Basis**: Joint AGY + Codex forensic distillation of **18 verified
`cat:math.NA` multi-version `v1 → vN` *Math. Comp.* revisions** (2024–2026 cohort: **17 substantive revisions** + **1 minor-revision control `[S8]`**;
substantive median revision span **359 days** [343.5 days all 18]; 100% of
papers expanded in length, median **+752 words**; **+85 / −20 / ~47** matched
math-statement edits across 15/17 papers plus uppercase-environment rewrites in
`[S7]`; **+138** newly added citation keys; **4/17** substantive papers are
pure theory with zero numerical plots). For full paper-by-paper arXiv
provenance (`[S1]`–`[S18]`) and AGY × Codex reconciliation, read
[references/math-comp-evidence-2024-2026.md](./references/math-comp-evidence-2024-2026.md).

---

Use this skill directly for review or after [math-comp-write](../math-comp-write/SKILL.md)
in the [Math. Comp. suite](../math-comp/SKILL.md). Read archived evidence at
`local-library/mcomp/mcomp-2024-2026-cohort/COHORT_INDEX.md` or under
`$MCOMP_LIBRARY`. The shared revision miner accepts
`--journal mcomp --offline --discover-only`. Preserve S identifiers when consulting a subset. Treat
revision patterns as prompts for a simulated review. They cannot establish
the editor's policy or the reasons for an author's changes. If a second
reader is unavailable, identify the review as single-reader.

## 1. The 8 Empirical `Math. Comp.` Hard Acceptance Bars (硬指标)

Audit every applicable bar below (`PASS` / `MINOR` / `MAJOR` / `FATAL` / `N/A`)
with exact manuscript locations (`Section`, `Theorem`, `Lemma`, `Eq.`, `Line`,
`Figure`, `Table`):

1. **Exact Functional Setting & Mathematical Domain of Validity** (`[S1, S2, S4, S6, S8, S9, S11, S12, S14]`)
   - Verify that every trace space, jump space, dual pairing, operator domain,
     regularity class, integrability condition, and geometric assumption is
     mathematically well-defined where proofs invoke it (e.g., normal-jump range
     dual $X_n'$ replacing invalid $H^{-1/2}(\Gamma)$ at intersecting fractures
     `[S12]`; graph domain $H(D)$ vs. descending Sobolev scales `[S14]`; finite
     contour integral $V < \infty$ and exact index threshold $n \ge \lfloor\sigma\rfloor + 1$
     `[S1]`; exact $g = g_j$ boundary representation `[S11]`).
   - Check that every hypothesis used inside any proof step appears explicitly
     in the theorem statement (no implicit embeddings, nondegeneracy, or hidden
     boundary/potential regularity `[S4, S9, S16]`).
2. **Closed Analytical Bridge & Self-Contained Technical Proofs** (`[S1, S3, S4, S6, S9, S11, S14, S16, S18]`)
   - Identify the three load-bearing estimates behind the main theorem and
     verify none relies on hand-waved steps, pointwise asymptotics where global
     contour bounds are needed (`[S1]` parity-split `lem:MinHerm`), or unproved
     auxiliary identities (`[S16]` induction appendix, `[S9]` discrete
     Gagliardo–Nirenberg embedding appendix, `[S14]` dual change-of-basis lemma).
   - Trace the final output transfer: a small PDE/Euler–Lagrange residual does
     not automatically yield convergence of the physical observable or
     acceleration without an explicit nondegeneracy/stability transfer `[S4]`.
3. **Quantified Parameter Dependence, Conditioning & Uniformity** (`[S2, S3, S4, S5, S6, S15]`)
   - Substitute every intermediate set, norm, and constant back into the final
     estimate and test the quantifier order: check whether an "$\epsilon$-independent"
     bound secretly depends on $\epsilon$ through an energy sublevel set
     $K_0(\epsilon)$ `[S2]`, whether smoothness-dependent constants $(C_r, \delta_r)$
     shrink the admissible mesh regime as $r$ grows `[S4]`, or whether an
     artificial rank factor ($R/\sigma_R \to \min\{\sigma_R^{-1}, \hat\sigma_R^{-1}\}$)
     or small-perturbation restriction can be eliminated `[S3]`.
   - Verify explicit constants, thresholds, and non-degeneracy conditions
     (e.g., closed-form $\eta(\rho,\gamma)$ `[S3]`, corner-angle threshold
     $< 126.38^\circ$ for $O(h^4)$ postprocessing `[S6]`, clump cardinality
     $s \ge 2$ `[S15]`).
4. **Continuous-to-Discrete Compatibility & Assembly Rigor** (`[S6, S7, S10, S11, S12, S14]`)
   - Audit the full discrete realization chain: local unisolvence → physical
     mapping/trace preservation → global conformity → commuting projection →
     discrete existence/attainment/stability (`[S6]` triangles + parallelograms &
     dual bases; `[S14]` nonstandard nodal functionals reconstructing $u(0), u(1)$;
     `[S11]` constrained $(u_j, t_j)$ attainment eliminating $\varepsilon$-residual).
   - Verify type-level distinction between mesh-to-space mappings ($\mathsf{S}$)
     and fixed-mesh spaces ($\bm{S}(\mathcal{T})$) `[S7]`, and scrutinize any
     continuous-to-discrete balance derivation (e.g., normal-stress cancellation
     at junctions `[S10]`).
5. **Sharpness, Quantitative Rates & Honest Scope Delimitation** (`[S1, S2, S4, S7, S8, S13, S15, S17, S18]`)
   - When qualitative convergence is proved but quantitative rates are feasible,
     press for explicit $O(h^r)$ rates or a clear obstruction `[S4]`.
   - Separate *rate proof* from *sharpness/optimality* (`[S1]` rational-function
     lower bound; `[S7]` "only if" necessity separated from sufficiency; `[S15]`
     threshold sharpness $m \ge 6s$ vs. $3s$ vs. $s$; `[S18]` proving observed
     $O(\omega^{-1})$ node convergence analytically).
   - Prune unproved secondary algorithms/subsections (`[S1]` spectral
     differentiation subsections; `[S2]` `Alg:SSC`) and declare exact boundaries
     explicitly (time-only vs. full discretization `[S8]`, grid-aligned 2D
     equilibria `[S17]`, scalar-to-systems `[S13]`, cubical meshes `[S14]`,
     extreme singular case $s=1$ TV counterexample `[S2]`).
6. **Discriminating Numerical Verification & Manufactured-Solution Integrity** (`[S1, S4, S5, S6, S9, S10, S11, S17]`, *when numerical experiments are included*)
   - Demand diagnostics that actually exercise the advertised mathematical
     property and could expose failure: volume-loss plots when visually similar
     schemes claim conservation `[S10]`, scaled energy error $E/\tau$ near
     semi-smoothness `[S9]`, stationary shocks deliberately outside exact
     preservation + 2D equilibrium perturbations `[S17]`, nonconvex/singular
     adaptive vs. uniform comparisons `[S6, S11]`, and parity-sensitive contour
     plots `[S1]`.
   - **Independently substitute manufactured solutions** into the governing PDE
     operator to check consistency of printed coefficients, forcing $f$, and BCs
     `[S11]`, and verify consistency of formulas in remarks/conclusions (`[S16]`
     $\tanh(x) \to \tanh(x/2)$; `[S17]` missing $1/\Delta x$).
   - Disclose practical solver tolerances and theory-vs-implementation gaps
     explicitly (`[S10]` Picard tolerance; `[S11]` weighted $L^2(\partial\Omega)$
     adaptive indicator replacing non-localizable $L^\infty(\partial\Omega)$).
7. **End-to-End Computational Cost, Precision & Instability Disclosure** (`[S4, S5, S15, S18]`, *when computational advantage or algorithmic practicality is claimed*)
   - Audit whether preprocessing, state preparation, normalization, effective
     conditioning, output extraction, or floating-point precision undermine the
     claimed complexity/feasibility (`[S5]` quantum block-encoding
     subnormalization, conditioning, and NISQ hardware reality; `[S18]` sign-changing
     weight instability requiring high-precision arithmetic; `[S4]` $O(M^3)$ GP
     scaling; `[S15]` $O(s^3|\mathcal{T}|)$ vs. $O(m^2 s)$ SVD cost).
8. **Theorem-Level Literature Comparison & Non-Triviality Defense** (`[S1, S3, S6, S10, S13, S14, S15, S16]`)
   - Compare spaces, hypotheses, norms, constants, and algorithmic inputs (e.g.,
     whether smoothness order must be known a priori `[S16]`) against the
     closest competing theorems, and confirm why the result does not follow
     trivially from existing classical theory (`[S3]` why DO/DLRA is not a
     trivial application of standard SDEs on manifolds; `[S10]` continuous
     well-posedness status of sharp-interface triple-junction flows).

---

## 2. High-Frequency `Math. Comp.` Landmines (高频雷区)

| Landmine | Default Severity | Typical Symptom to Hunt For |
| :--- | :--- | :--- |
| **Invalid functional / trace / dual setting** | `Reject` (if central & unrepairable) / `Major` | Applying $H^{-1/2}(\Gamma)$ duality where discontinuous normals break trace inclusion `[S12]`, or conflating $H^q$ with graph domain $H(D)$ `[S14]`. |
| **Unrestricted claim unsupported by necessity/scope** | `Reject` / `Major` | Advertising `"if and only if"` or `"fully well-balanced"` when proof only covers a restricted mapping class or grid-aligned 2D equilibria `[S7, S17]`. |
| **Computational advantage vanishes under full cost model** | `Reject` / `Major` | Omitting state preparation, subnormalization, conditioning, or unstable high-precision moment computation from complexity/feasibility claims `[S5, S18]`. |
| **Hidden parameter dependence in sets or constants** | `Major` | Claiming $\epsilon$- or $r$-uniformity while $K_0(\epsilon)$ or $(C_r, \delta_r)$ secretly depends on the small/asymptotic parameter `[S2, S4]`. |
| **Artificial localness / rank blow-up / qualitative-only theory** | `Major` | Unnecessary small-data or rank-dependent factor ($R/\sigma_R$) crippling stability `[S3]`; proving only $h \to 0$ when quantitative $O(h^r)$ rates are reachable `[S4]`; leaving an $\varepsilon$-residual instead of exact convergence `[S11]`. |
| **Missing proof bridge, parity edge case, or unproved identity** | `Major` | Global contour bound argued from pointwise asymptotics missing even/odd parity `[S1]`; skipped discrete embeddings `[S9]`, induction identities `[S16]`, dual-basis conformity `[S14]`, or residual-to-observable transfer `[S4]`. |
| **Overly narrow geometry / 1D-only scheme without justification** | `Major` | Parallelogram-only FEM `[S6]` or 1D-only PDE scheme `[S17]` deferring triangles/2D as "open" when the extension is central to the method's value. |
| **Padding with unproved algorithms / extensions** | `Major` | Including `Alg:SSC` `[S2]` or unproved differentiation subsections `[S1]` whose theory is incomplete; better to excise cleanly. |
| **Non-discriminating plots or inconsistent manufactured test** | `Major` | Visually indistinguishable plots hiding volume drift `[S10]`; no test probing semi-smoothness/shocks/singularities `[S6, S9, S17]`; printed forcing $f$ inconsistent with exact solution $u$ `[S11]`; graphic asymptotic claims left unproved `[S18]`. |
| **Ambiguous discretization level, formula typos, or missing baseline credit** | `Minor` → `Major` | Unclear semi- vs. fully-discrete scope `[S8]`; wrong formula constant (`\tanh(x)` vs `\tanh(x/2)` `[S16]`, missing $1/\Delta x$ `[S17]`, $n \ge \lfloor\sigma\rfloor$ vs $\lfloor\sigma\rfloor+1$ `[S1]`); missing theorem-level comparison `[S16, S13]`; `rules/AGENTS.md` violations. |

---

## 3. Five `Math. Comp.` Referee Instincts & Anti-Overreach Calibration

Apply these five diagnostic lenses on every pass:
1. **Verify the space before checking the inequality** (`[S12, S14, S7]`): Before reading the energy/error estimate, confirm every trace, dual pairing, operator domain, and space-vs-mapping type is well-defined.
2. **Treat uniformity as a quantified theorem** (`[S2, S3, S4, S15]`): Substitute every intermediate set ($K_0$), threshold ($\delta_r$), and inverse norm back into the final bound, then take the advertised limit.
3. **Audit the structure-preserving geometry of the proof** (`[S1, S6, S7, S14]`): Identify the parity, contour, Piola/trace transformation, dual-basis, or simplicial obstruction that carries the proof and verify discretization preserves it.
4. **Substitute manufactured benchmarks and pick a failure-exposing diagnostic** (`[S11, S10, S17, S9]`): Compute $Lu$ by hand from the printed $u$ and $A$, and ask which diagnostic (volume drift, scaled energy, unpreserved shock) would break an overstated claim.
5. **Measure the full distance from theorem to computed number** (`[S4, S5, S18, S11]`): Every jump—residual → physical observable, matrix encoding → hardware readout, orthogonal polynomial existence → stable numerical recurrence—requires either a proof or an explicit limitation.

**Anti-Overreach Calibration (stay true to `Math. Comp.` editorial norms)**:
- **Pure-theory manuscripts are first-class citizens**: 4 of 17 substantive *Math. Comp.* papers (`[S2, S3, S7, S14]`) have **zero numerical experiment plots/tables**. Never demand numerical experiments in a purely theoretical numerical-analysis paper that makes no empirical-performance claim.
- **Do not extrapolate mega-revisions into universal demands**: `[S4]` and `[S6]` alone accounted for 42.6% of cohort word growth and 69.8% of math-block additions; demand extensions (e.g., triangles, 2D, rates) only when the manuscript's advertised contribution is incomplete without them.
- **Accept candidly delimited scope**: Transparently declared boundaries (time-only analysis `[S8]`, grid-aligned 2D equilibria `[S17]`, cubical meshes `[S14]`, known open well-posedness `[S10]`, second-family instability `[S18]`) are editorial virtues when the proved core stands on its own.
- **Never impose arbitrary citation quotas**: Request citations only by naming the exact missing analytical dependency or closest competing theorem (`[S1, S15, S16]`).

---

## 4. Execution Modes

### Mode A — Fast Single-Referee Audit (AGY)
1. Read the entire target manuscript (`.tex` + any `\input` files) and inspect
   rendered figure PNGs (if provided).
2. Run a line-by-line technical audit against Sections 1--3 above (including
   hand-checking any manufactured solutions and boundary/index edge cases) AND
   run the `comp-math-writing` guardrail checks (`rules/AGENTS.md` +
   `math-paper-style-benchmark` Step 3 audit).
3. Deliver a structured *Math. Comp.* Referee Report following
   [references/referee-report-template.md](./references/referee-report-template.md).

### Mode B — Dual-Referee Editorial Panel (AGY + Codex, Recommended Pre-Submission)
1. **Launch Codex as independent Referee #2** in the background via
   `journal-referee-distiller/scripts/run_codex_distill.py`:
   ```bash
   DISTILL="$HOME/.gemini/config/plugins/comp-math-writing/skills/journal-referee-distiller/scripts/run_codex_distill.py"
   SKILL_DIR="$HOME/.gemini/config/plugins/comp-math-writing/skills/math-comp-referee"
   python3 "$DISTILL" \
     --mode referee \
     --journal "Mathematics of Computation (Math. Comp.)" \
     --referee-skill "$SKILL_DIR/SKILL.md" \
     --evidence "$SKILL_DIR/references/math-comp-evidence-2024-2026.md" \
     --manuscript "<path/to/manuscript.tex>" \
     --images path/to/fig1.png path/to/fig2.png \
     --effort high \
     --out "<workspace>/.comp-math-benchmark/math-comp-<topic>/mcomp_referee2_codex.md"
   ```
2. **Simultaneously execute AGY's independent Referee #1 audit** on the same
   manuscript and figures (form AGY's independent verdict before reading Codex).
3. **Synthesize as Associate Editor**: Read `mcomp_referee2_codex.md` and
   deliver the unified ***Math. Comp.* Editorial Decision Letter** (`Accept` /
   `Minor Revision` / `Major Revision` / `Reject`), explicitly contrasting
   Referee #1 and Referee #2 verdicts, listing **Consensus Blockers**, **Unique
   High-Value Catches**, and a prioritized **Pre-Submission Revision Roadmap**.

---

## 5. Non-Compensatory Decision Matrix & Major-Objection Protocol

Never let polished exposition compensate for an unresolved functional-analytic,
proof-closure, or originality defect:

- **Accept**: Valid functional setting, independently verified core proofs,
  transparent constants and limitations, consistent numerical diagnostics (if
  applicable), and clear theorem-level novelty.
- **Minor Revision**: Core theorems and proofs are sound; fixes are localized
  scope remarks, definitions, formula/index typos, missing theorem-level
  citations, or `rules/AGENTS.md` hygiene (`[S8]` model).
- **Major Revision**: Substantial core contribution exists, but requires
  repairing a functional space, proof bridge, constant/parameter dependence,
  discrete formulation, cost/instability disclosure, or discriminating test
  (`[S1, S3, S4, S6, S11, S12, S17]` model).
- **Reject**: Demonstrable central mathematical error, irreparable functional-
  setting or discrete-compatibility failure, vanished computational advantage,
  or collapsed originality once necessary hypotheses are imposed.

**5-Component Major-Objection Protocol**: Every major comment MUST specify:
(1) exact manuscript location & assertion, (2) precise mathematical or empirical
obstruction, (3) downstream consequences for headline claims, (4) concrete
resolution criterion, and (5) impact on the recommendation.
