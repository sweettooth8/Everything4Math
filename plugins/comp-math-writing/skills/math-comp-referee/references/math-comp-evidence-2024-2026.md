# Mathematics of Computation (`Math. Comp.`) 2024–2026 Empirical `v1 → vN` Evidence Dossier

Joint AGY + Codex forensic distillation of **18 verified `cat:math.NA`
multi-version arXiv papers published/accepted in AMS *Mathematics of
Computation* (`Math. Comp.`), 2024–2026 cohort**, comprising **17
substantive revisions** (stratified across 2024 [6], 2025 [5], 2026 [6]) and
**1 minor-revision control (`S8`, 2025)**.

---

The S labels retain the original acceptance, online or publication years.
For comparison, the [36-paper study](../../math-comp-study/references/math-comp-quant-baseline-2024-2026.md)
groups by issue year. Match the 13 overlapping versions by arXiv ID.
For instance, S17 appears as P32 in volume 95 even though the archived
arXiv reference says 2025. An observed revision does not identify the
referee's request or a requirement of the journal.

## 1. Quantitative Revision Profile

| Metric | 17 Substantive Papers | All 18 Analyzed Papers | Forensic Interpretation |
| :--- | :--- | :--- | :--- |
| Recorded year | 2024: 6, 2025: 5, 2026: 6 | 2024: 6, 2025: 6, 2026: 6 | Balanced by recorded year (`cat:math.NA`) |
| Revision span (`v1 → vN`) | Median **359d**, Mean 363.7d (147–870d) | Median **343.5d**, Mean 353.8d | Includes preprint evolution outside journal review |
| Body word change | **17/17 expanded**; Median **+752w**, Mean +1,381.0w (+23,477w) | **18/18 expanded**; Median **+718.5w** (+23,608w, +16.1%) | `[S4]` + `[S6]` drive 42.6% of total word growth |
| Matched math-block edits | **+85 / −20 / ~47** (15/17 papers; 16/17 incl. `[S7]` uppercase env) | **+86 / −20 / ~47** | `[S4]` + `[S6]` drive 69.8% of detected additions |
| Figures / Tables net delta | Figs **+6** (+9 added, −3 removed), Tabs **+2** | Figs **+6**, Tabs **+2** | **4/17** substantive papers (`S2, S3, S7, S14`) have 0 numerical plots/tables |
| Newly added citation keys | **138 total**, Median **+7** (**17/17** added cites) | **139 total**, Median **+6.5** (**18/18** added cites) | Targeted analytical tools, competing bounds, and prior foundations |
| Substantive Abstract edits | **9 / 17** (`S1, S2, S5, S6, S7, S13, S15, S17, S18`) | **9 / 18** | Scope narrowing, sharpness reframing, or newly proved theorems |

> **Evidence & Extractor Discipline**:
> 1. This is an acceptance-conditioned cohort; closed referee reports and
>    rejected submissions are unobserved (`[S1]`, `[S15]`, `[S18]` acknowledge
>    anonymous referees, without publishing reports). Every bar distinguishes
>    directly observed `v1 → vN` diffs from inferred editorial criteria.
> 2. Raw diff metrics require mathematical verification: `[S7]` uses uppercase
>    `\begin{Theorem}` so the automated extractor reported `0` math edits despite
>    major theorem-to-proposition and `iff`→`only if` rewrites; `[S6]` combines
>    reformulated parallelogram results with genuine triangle/postprocessing
>    additions; `[S15]`'s $\psi \to \sin$ rewrite is algebraically equivalent
>    while the real advances are $s \ge 2$, explicit complexity, and threshold
>    sharpness.

---

## 2. Complete 18-Paper Forensic Ledger (`[S1]`–`[S18]`)

| ID | arXiv `v1 → vN` (Span) | `Math. Comp.` Ref | Topic | Key Observed `v1 → vN` Edits | Distilled Referee Signal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`S1`** | `2312.07940v1→v3` (546d) | 95, 2026 | Hermite approx. of analytic functions | Replaced `n \ge \lfloor\sigma\rfloor` with `n \ge \lfloor\sigma\rfloor+1` across all theorems; added finite boundary integral $V,\widehat{V}<\infty$; switched `\approx` to rigorous `\sim` & hypergeometric $U$ bound; added `lem:MaxPhi` & parity-split `lem:MinHerm` (odd vs. even $n$) + Fig. `fig:LocMin`; repurposed $1/(x^2+\tau^2)$ for sharpness; **pruned 2 overstretched extension subsections** (+15 cites) | Zero tolerance for sloppy asymptotics, missing boundary integrability, or parity/index edge cases; prove global contour extrema; prune unpolished extensions |
| **`S2`** | `2412.17318v1→v4` (280d) | Accepted 2025 | Parallel subspace correction (semicoercive) | Narrowed title/abstract to *parallel* & *unconstrained*; **removed unanalyzed `Alg:SSC`**; added `Rem:K_0_epsilon` disclosing implicit $\epsilon$-dependence of sublevel set $K_0$; added `Rem:TV` for extreme case $s=1$ citing nonconvergence counterexample (`LN:2017`); 0 numerical plots (+6 cites) | Match title/abstract 1-to-1 to proved algorithms; audit hidden parameter dependence inside admissible/sublevel sets; address singular boundary cases & counterexamples |
| **`S3`** | `2308.11581v1→v4` (366d) | Accepted 2024 | Dynamical Low-Rank Approx. for SDEs | Added `lem: PuPu^`; rebuilt `prop: lip of the proj` eliminating $\|X-\hat X\|<\sigma_R/R$ restriction & sharpening $R/\sigma_R \to \min\{\sigma_R^{-1},\hat\sigma_R^{-1}\}$ (and $3R/\sigma_R \to 2\min\{\dots\}$); extended continuous dependence from $[0,\tilde T]$ to $[0,T]$ without small-data condition; turned existential $\eta(\rho,\gamma)$ into explicit $-\rho+\sqrt{\rho^2+1/(2\gamma)}$; explained why DO/DLRA is not trivial SDE-on-manifold theory; 0 numerical plots (+7 cites) | Eliminate artificial smallness/rank factors originating in weak intermediate lemmas; give explicit radii/constants when possible; defend non-triviality against classical theory |
| **`S4`** | `2404.19626v1→v3` (367d) | 95(361), 2026 | GP learning of variational ODEs | `v1` had qualitative convergence ($h\to 0$) only; `v3` added full **Convergence Rates** section (fill distance, Sobolev interpolation, RKHS embeddings, $O(h^r)$ rates with $(C_r,\delta_r)$ & acceleration nondegeneracy corollary), Gaussian-field Appendix (`thm:Extremizer`), $O(M^3)$ scaling remark, mixed-derivative kernel regularity, and fill-distance/Halton experiments (+5,426w, +33 math, +20 cites) | Push qualitative convergence to quantitative $O(h^r)$ rates when feasible; prove residual-to-observable transfer (nondegeneracy); supply self-contained functional foundations & scaling costs |
| **`S5`** | `2403.19512v4` (`v1→v4`, 463d) | Accepted 2025 | Quantum Realization of FEM | Added **real NISQ quantum hardware** experiments + noisy simulator & unpreconditioned comparison (`fig:condition`); revised block-encoding subnormalization $\tilde\gamma(U_A)$, effective conditioning, measurement/amplitude wording, and preconditioned state prep (`\tilde r = F^T r`); qualified quantum advantage threshold ($d>3$ vs $d=2$; low regularity $d>s$) (+9 cites) | Audit full end-to-end cost model (preparation, subnormalization, conditioning, readout); validate hardware/feasibility claims against noise & realistic baselines |
| **`S6`** | `2305.08693v1→v4` (380d) | Accepted 2024 | Mixed FEM for Kirchhoff–Love plates | Generalized from parallelograms-only to **triangles (dim 15) + parallelograms (dim 20)**; added Piola–Kirchhoff trace/isomorphism lemmas, explicit dual bases in Appendix, **$O(h^4)$ superconvergent postprocessing** (explicitly conditioned on max corner angle $<126.38^\circ$, data regularity, identity tensor), full reliability/efficiency a posteriori analysis + adaptive NVB tests, and comparison vs. Chen–Huang `div div` elements (+4,637w, +27/−10 math, +21 cites) | Narrow element geometry invites generalization; close the full reference→physical→conformity→commuting-projection→stability chain; isolate extra regularity needed for enhanced/postprocessed rates |
| **`S7`** | `2407.03680v1→v2` (258d) | 95, 2026 | Sharpness of $C^r$ FEM from supersplines | Left `\revise{...}` markers: reframed abstract from *"sufficient and necessary"* to *sharpness*; downgraded `thm:extendable-srk`/`sr` from *"if and only if"* to *"only if"* (separating sufficiency into Corollaries under `(A)`/`(A2)`); demoted `thm:FE-extendablity` to `Proposition`; enforced type-level distinction between mapping $\mathsf{S}$ and space $\bm{S}(\mathcal{T})$; added 2D macro-superspline Macaulay2 analysis (Alfeld vs. Morgan–Scott) & 3D figures; 0 numerical plots (+9 cites) | Separate necessity from sufficiency cleanly; enforce strict type-level notation (mapping vs. value); define the exact quantified construction class for sharpness |
| **`S8`** | `2402.11266v1→v2` (185d) | 94(355), 2025 | Filtered Lie–Trotter ("good" Boussinesq) | **`MINOR_REVISION` control** (+131w, +1 remark, +1 cite): added single `Remark` right after main theorem declaring focus is exclusively time discretization and citing `ji2024Lowregularityfull` for the Bourgain-space fully discrete extension | Clean core proofs need only surgical scope-boundary remarks; serves as empirical calibration model for `Minor Revision` |
| **`S9`** | `2301.02992v1→v3` (227d) | 93, 2024 | Time-splitting for semi-smooth NLSE | Added **`Appendix`** proving discrete Gagliardo–Nirenberg embedding (`discrete_embedding`) with explicit boundary-term separation $K_1, K_2$; added new Fig. 1 (wave density across $\sigma$ + long-time scaled energy error $E/\tau$ up to $t=8$ for $\sigma=0.1$); clarified $V\in L^p$ ($p>d/2$) well-posedness & left rough $V$ open; replaced "coupling constraint" with "CFL-type time step size restriction"; made lemma map definitions self-contained (+1 fig, +1 cite) | Prove nontrivial discrete Sobolev/Gagliardo–Nirenberg inequalities explicitly; add conservation/energy diagnostics in the hardest semi-smooth regime; keep every lemma self-contained |
| **`S10`** | `2407.18529v1→v2` (147d) | 95, 2026 | Variational front-tracking (triple junctions) | Left `\revised{...}` markers: added Fig. 15 comparing **relative volume loss $v_\Delta$** between visually indistinguishable schemes `(eqn:fem)` and `(eqn:vfem)`; disclosed Picard tolerance `10^{-8}` & exact projection-operator page refs; explained triple- vs. quadruple-junction stability & candidly stated no continuous sharp-interface well-posedness theorem is known; revised `rem:stat` to smooth normal-stress jumps linked to discrete well-posedness; added competing tangential-velocity cites (+1 fig, +11 cites) | When schemes look visually identical, add direct invariant-error diagnostics; disclose tolerances & continuous well-posedness status; verify newly added physical derivations independently |
| **`S11`** | `2302.04202v1→v2` (359d) | 94, 2025 | FEM for nondivergence uniformly elliptic PDE | Eliminated $\varepsilon$-residual (`\limsup \le C\varepsilon`) by reformulating constrained optimization over $(u_j, t_j)$ with fixed $\alpha>0$, proving **attainment** and **exact convergence** $\lim \|u-u_j\|_{L^\infty}=0$; removed $k\in\{2,3\}$ restriction for $n=3$ (now all $k\ge 2$); fixed exponent $\|\cdot\|_{W^{2,n}}^n$ & added $g=g_j$ in a priori corollaries; relaxed `lem:approximation` from $L^\infty$ to pointwise a.e. + uniform bounds; added 4th experiment (slit domain, discontinuous $A$) + $\alpha$-sensitivity + `Preliminary remarks` disclosing non-localizable $L^\infty(\partial\Omega)$ adaptive indicator (+2 figs, +7 cites) | Eliminate artificial tolerance residuals and spurious dimension caps; verify attainment, exponents, and boundary hypotheses; independently substitute manufactured solutions into $Lu$ (Codex noted printed $f=1$ vs $-A:D^2u=2(1+|x-(0,-1)|^{1/3})$ on $x_1>x_2$ in Exp. 4) |
| **`S12`** | `2201.09646v1→v3` (870d) | Accepted 2024 | Mixed-dimensional poromechanics w/ contact | Replaced invalid $H^{-1/2}(\Gamma)$ multiplier duality with actual normal-jump trace range $X_n=\{[\![v]\!]_n:v\in U_0\}$ and dual $X_n'$ (since fracture normals jump discontinuously at intersections); added `Remark` showing time-dependent forcing $\mathbf{f}$ requires adding inertia $\rho_0\partial_t^2 \overline{\bm u}$ to preserve a priori bounds; defined domain jargon ("fault reactivation") & updated concurrent preprints (+4 cites) | Audit the true operator-induced trace/jump topology before energy estimates; specify exact PDE terms required for stated extensions |
| **`S13`** | `2306.06538v1→v2` (149d) | 95(357), 2026 | Shifts, shocks & $L^2$ a posteriori analysis (87 pp.) | Rewrote Abstract (sim=0.286) softening *"apply to systems"* to *"reliable scalar estimates ... a step towards systems"*; split monolithic Introduction into 4 structured subsections (`Theory of stability`, `State of the art in numerical analysis`, `Our stratagem`, `Plan for the paper`); anchored program in Dafermos (2023) & Bressan foundational citations (+3 cites) | Calibrate scalar-to-systems ambition accurately; structure long analytical papers so proof strategy and numerical-analysis positioning are immediately transparent |
| **`S14`** | `2302.02434v1→v2` (328d) | 94, 2025 | Discrete tensor-product BGG sequences | Left `\textcolor{purple}{...}` marker: added `rem:change-of-basis` + subsection `On change of basis for interpolation operators` + `lemma` (`eq:appc-1`) proving nonstandard nodal functionals ($u(1)+u(0)$, $\int_0^1 u'dx$) preserve interface conformity & commuting interpolants; added remark contrasting descending $H^q$ vs. graph domain $H(D)$; admitted cubical/rectangular limitation in Conclusion; 0 numerical plots (+4 cites) | Prove interface conformity and interpolation invariance whenever degrees of freedom are nonstandard; distinguish algebraic operator domains from excessive Sobolev regularity |
| **`S15`** | `2308.00617v1→v3` (426d) | Accepted 2024 | Condition number of non-harmonic Fourier matrices | Added missing $s \ge 2$ edge case in `prop:mainclumps` & refined clump/density constants; added entire **`Computational costs and benefits`** section ($O(s^3|\mathcal{T}|)$ vs. SVD $O(m^2 s)$); added `Conclusion and future work` analyzing threshold sharpness ($m \ge 6s$ vs. $3s$ vs. $s$) and polynomial-method proof roadmap (+2,137w, +11 cites) | Even theoretical conditioning papers face complexity/utility scrutiny and threshold-sharpness questions ($m\ge 6s$ vs $3s$ vs $s$); verify edge-case cardinalities ($s\ge 2$) |
| **`S16`** | `2407.13650v1→v2` (231d) | 95, 2026 | Möbius-Transformed Trapezoidal Rule | Added **Appendix `Induction proofs`** proving 4 previously skipped derivative-product identities; added missing hypotheses $\alpha\in\mathbb{N}, f\in W_\rho^{\alpha,2}(\mathbb{R})$ in `thm:main_result`; **fixed formula bug** $\psi_{\rm SE}(x)=\tanh(x)\to\tanh(x/2)$ & removed overstated decay condition attributed to Sugihara (1997); added periodization/lattice comparison highlighting no smoothness input needed (+5 cites) | Close every skipped induction identity; audit theorem quantifiers & reference formulas in Conclusions; compare algorithmic inputs against competing transformation methods |
| **`S17`** | `2406.15051v1→v2` (259d) | Accepted 2025 | Well-balanced entropy-stable Euler w/ gravity | `v1` was **1D only**; `v2` added full **Two-dimensional extension** (`def:2D_grid_aligned_equilibria`, `thm:2D_scheme` via convex directional combinations, +3 figs & +2 tables: stationary shock deliberately outside exact balance, perturbed moving equilibrium, 2D Gresho vortex); fixed missing $1/\Delta x$ in cell average; softened `"exactly restore"`→`"capture"`; left non-grid-aligned 2D equilibria open (+2,302w, +4 cites) | 1D-only PDE schemes face strong pressure for 2D extension and exact characterization of preserved invariant classes; include deliberately unpreserved stress regimes (stationary shock) |
| **`S18`** | `2112.14060v1→v2` (527d) | 93, 2024 | Gaussian quadrature for oscillatory integrals | Promoted graphical observation to **`thm:ZeroLimit`** proving $|x_k - x_k^{\mathrm{GL}}|=O(\omega^{-1})$ as $\omega\to\infty$ (highlighted in Abstract); added `Remark` on direct Clenshaw–Curtis/GL moment trade-off for large $j$; added candid Conclusion on numerical instability of sign-changing weight $q_n^\omega$ (modified Chebyshev / Golub–Welsch fails, high precision needed); fixed phase notation collision $g \to h$ (+1 cite) | Prove central observed asymptotic laws analytically; disclose floating-point instability & high-precision requirements of sign-changing/nonstandard constructions candidly |

---

## 3. AGY × Codex Reconciliation Notes

- **Strong Consensus across Core Pillars**: Both AGY and Codex independently
  converged on *Math. Comp.*'s defining editorial bar—end-to-end mathematical
  closure from functional-analytic hypotheses through intermediate lemmas,
  parameter-dependent constants, and discrete realization to the exact
  computational quantity advertised—alongside strict claim-to-theorem alignment
  and non-compensatory decision calibration.
- **Unique Codex Forensic Catches** (from deep raw `v1`/`vN` TeX inspection):
  - Uncovered the functional-analytic correction hidden behind two small macro
    diffs in **`[S12]`** ($H^{-1/2}(\Gamma) \to X_n'$ due to discontinuous
    normals at intersecting fractures).
  - Performed an independent manufactured-solution check on **`[S11]`** Exp. 4,
    discovering the printed-forcing discrepancy ($f=1$ vs.
    $-A:D^2 u = 2(1+|x-(0,-1)|^{1/3})$ on $x_1>x_2$).
  - Flagged the normal-stress orientation subtlety inside **`[S10]`**'s newly
    added `rem:stat`, and proved **`[S15]`**'s $\psi \to \sin$ edit was an
    algebraic equivalence rather than a constant tightening.
  - Quantified concentration bias (`[S4]` + `[S6]` = 42.6% word growth, 69.8%
    math additions) and formulated the 5-part Major Objection Protocol.
- **Unique AGY Forensic Catches**:
  - Pinpointed exact algebraic/index/formula defects fixed in `v1 → vN`:
    **`[S1]`** $n \ge \lfloor\sigma\rfloor \to \lfloor\sigma\rfloor+1$ across
    all theorems; **`[S16]`** $\tanh(x) \to \tanh(x/2)$ & Sugihara decay fix;
    **`[S17]`** missing $1/\Delta x$; **`[S11]`** fixed exponent
    $\|\cdot\|_{W^{2,n}}^n$ & lifted $k\in\{2,3\}$ dimension cap.
  - Highlighted strategic pruning of unproved material (**`[S1]`** cutting 2
    overstretched subsections; **`[S2]`** deleting unanalyzed `Alg:SSC` + adding
    `Rem:TV` counterexample), **`[S3]`** explicit closed-form $\eta(\rho,\gamma)$
    & non-triviality defense vs. SDEs on manifolds, **`[S9]`** discrete
    Gagliardo–Nirenberg Appendix, and **`[S11]`** non-localizable
    $L^\infty(\partial\Omega)$ adaptive indicator remark.
  - Documented *Math. Comp.*'s pure-theory acceptance profile (**4/17**
    substantive papers with zero numerical plots: `[S2, S3, S7, S14]`), anchoring
    anti-overreach calibration against *SINUM*.
