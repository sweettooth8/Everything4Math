# SINUM 2024–2026 Empirical `v1 → vN` Revision Evidence Dossier

Joint AGY + Codex forensic distillation of **16 multi-version arXiv papers
published/accepted in *SIAM Journal on Numerical Analysis* (SINUM), Volumes
62–64 (2024–2026)**, comprising **15 substantive revisions** (5 each from 2024,
2025, and 2026) and **1 cosmetic-only control (`S13`)**.

---

## 1. Quantitative Revision Profile (15 Substantive Pairs)

| Metric | Value (15 Substantive SINUM Papers) |
| :--- | :--- |
| Publication window | 2024 (Vol. 62: 5), 2025 (Vol. 63: 5), 2026 (Vol. 64: 5) |
| Revision span (`v1 → vN`) | Median **364 days**, Mean 384.9 days (range 177–797 days) |
| Body word change | Median **+567 words** (13 gained words; 2 cut heavily: `-5,815`, `-970`) |
| Theorem-like statement edits | **49 added**, **29 removed**, **86 modified** (14/15 papers modified statements) |
| Figures / Tables net delta | **+15 figures**, **+1 table** (plus in-place benchmark overhauls with 0 net count change) |
| Newly added citation keys | **116 total**, Median **+8** per paper (14/15 papers added citations) |
| Substantive Abstract edits | **9 / 15 papers** |

> **Evidence discipline**: arXiv revision spans reflect author upload history
> rather than exact journal turnaround times. Closed referee reports and
> rejected submissions are unobserved; every entry below distinguishes directly
> observed `v1 → vN` diffs from inferred editorial criteria.

---

## 2. Complete Cohort Forensic Ledger

| ID | arXiv `v1 → vN` (Span) | SINUM Ref | Topic | Key Observed `v1 → vN` Edits | Distilled Referee Signal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`S1`** | `2412.08044v1→v3` (322d) | 64(1), 2026 | Scaled Hermite approx. | Fixed missing $\sqrt{N}$ in 2nd-deriv bound (`thm:1117-0304`); added Gauss–Hermite optimality section engaging Trefethen/Kazashi (+14 cites); added preliminary `Algorithm 1` | Audit algebraic factors; anchor optimality against major open benchmark controversies; label heuristic algorithms clearly |
| **`S2`** | `2212.10519v1→v5` (797d) | Accepted 2025 | Monomial interpolation | Generalized arc $\Gamma \to$ compact simply connected $\Omega$; replaced $\kappa(V)$ by sharper $\|(V^{(N)})^{-1}\|_2$; fixed missing $+1$ in `thm:coeffnorm`; cut casual title *"A backward stable linear system solver is all you need"*; added non-smooth tests (+6 figs, +15 cites) | Generalize unnecessary geometric restrictions; sharpen amplification bounds; drop hype headings; test non-smooth stress cases |
| **`S3`** | `2302.10684v1→v5` (456d) | 62(3), 2024 | Kinetic Langevin dynamics | Added whole section *Asymptotic Bias of BAOAB* (+1 Hessian-Lipschitz assumption, +3 props, +1 theorem); fixed wrong sign `b^2 > a` $\to$ `b^2 < a/4` in `prop:Wasserstein`; added $C^1/C^2$ hypotheses; explained prefactor `7` & metric choice (+2,941 words, +11 cites) | Close the gap from contraction to target-distribution accuracy; verify every inequality sign & differentiability hypothesis; justify non-standard norms/constants |
| **`S4`** | `2502.16876v1→v2` (492d) | 64(4), 2026 | Time-splitting rough NKG | Dropped separate sampling lemma and proved discrete Bourgain bound directly via cited lemma (`discboundu`); changed rough Strang test $s=2/3 \to s=1$; softened superconvergence claim to tentative mechanisms (+8 low-regularity cites) | Justify continuous-to-discrete transfer cleanly; align test regimes with proved thresholds; never over-explain empirical superconvergence |
| **`S5`** | `2410.07375v1→v3` (387d) | 63(6), 2025 | State-dependent delay BVPs | **Excised -5,815 words & 9 math blocks**: removed entire regularized Newton convergence section & abstract claims, moving discontinuous-derivative Newton analysis to Conclusion as open problem; put mesh bound directly in `res:thm:conv` | Cutting an artificial/fragile secondary theory yields a stronger SINUM paper; state mesh restrictions inside the theorem |
| **`S6`** | `2209.00303v1→v4` (579d) | 62(1), 2024 | Mean Field Game PDIs | Replaced flawed iterative-subsequence existence proof ($m_j$ vs $m_{j+1}$) with explicit Kakutani fixed-point + closed-graph proof (+2,210 words); added $G\in L^2, F:H_0^1\to L^2$ hypotheses; added **Third Experiment** in singular limit $\nu \ll h_k$ | Coupled limit passages require rigorous fixed-point/topology closure; probe singular-perturbation failure regimes numerically |
| **`S7`** | `2508.13824v1→v2` (238d) | 64(4), 2026 | ADER-DG for ODEs | Marked `\corrtext{...}`: attributed prior lemmas/orders to `[ader_improving_2024]` (`Lemma 3.5/3.6`, `Prop. 2.4`); added Newton tolerance & iteration counts; admitted non-symplecticity + added $t\in[0,1000]$ energy test & 4 dedicated $A/AN/B/BN$-stability tests (+5 figs); pruned 14 $\to$ 10 error norms | Attribute inherited results at point of use; isolate every proved stability property with a matching test; report solver tolerances & non-properties honestly |
| **`S8`** | `2502.15293v1→v2` (304d) | 63(6), 2025 | Reynolds-semi-robust NS | Promoted `div=0` remark into `Proposition` characterizing discrete kernel $\ZhZ$; removed unproved remark allowing $\beta_T=0$; added continuous-solution error column $E(\underline{u}_h,u)$ alongside discrete norm; noted Newton tolerance preserves exact divergence-free constraint; credited `[Rhebergen.Wells:18]` | Prove structural properties on the full discrete kernel; remove unproved implementation shortcuts; report continuous-solution error alongside discrete norm |
| **`S9`** | `2210.17543v1→v6` (472d) | 62(1), 2024 | High-order SDE splittings | Added independence assumption (`y_0^\gamma` and `\gamma`) in `assump:scaling`; restated commutativity inside `thm:comm_main_result`; added Table of wall-clock cost at target accuracy $S_N=10^{-4}$ (+1 tab); added weak-error & $\sigma(t)$ remarks; disclosed thesis overlap | Expose stochastic independence & restate core assumptions in main theorem; normalize speed comparisons at equal accuracy; disclose thesis overlap |
| **`S10`** | `2502.19277v1→v2` (188d) | 64, 2026 | 2nd-order FEM curve flow | Strengthened `thm:stab` from $\max_I |x^m_{h,\rho}|>0$ to pointwise $|x^m_{h,\rho}|>0$ and added explicit contradiction proof of corrector uniqueness; moved $\Delta t = O(h^{1/4})$ restriction into Introduction; compared concurrent 2025 preprint | Prove solvability of *every* predictor-corrector stage without hand-waving; disclose CFL/step restrictions upfront in Section 1 |
| **`S11`** | `2409.11366v1→v2` (177d) | 63(3), 2025 | Bi-harmonic wave maps | Marked `\rev{...}`: declared practical fixed-point convergence under $\tau \le Ch$ theoretically open; added scaled-stabilization remark + **3 new figures** comparing stabilized energy, stabilization term, and unstabilized blow-up; fixed copy-paste norm typo in `lem_compact` | Separate empirical solver behavior from proved existence; demonstrate stabilization mechanism & unstabilized failure visually; audit compactness lemmas line-by-line |
| **`S12`** | `2209.13186v1→v4` (364d) | 62(1), 2024 | Universal median QMC | Promoted 4 weight-dependence remarks into formal `Corollaries` with explicit blow-up; invoked Kolmogorov extension theorem for $w=\infty$; derived analytical budget rule $r=-2\log(4\theta)$ justifying $r=15$; added Example 1 + histogram figure; explained why nonlinear median beats deterministic linear optimum (+14 cites) | Justify magic hyperparameters analytically; close measure-theoretic details; show distributional evidence for randomized algorithms |
| **`S13`** | `2505.08970v1→v2` (411d) | 64(3), 2026 | Viscous transport | **Control (`COSMETIC_ONLY`, 0 diff)**: journal banner/metadata update only | Excluded from empirical counts |
| **`S14`** | `2404.02768v1→v2` (253d) | 63, 2025 | Locking-free HHO elasticity | Exposed shear-modulus scaling $(\mu_0/\mu_1)^{1/2}, \mu_0^{1/2}$ on LHS and removed $\mu_0,\mu_1$ from hidden constants; added missing `Suppose \eqref{assumption}` in `thm:best-approximation`; added 9 remarks + 2 subsections comparing conforming/mixed/VEM/DG/HDG & 2D inhomogeneous Dirichlet BCs (+15 cites) | Track ALL physical parameters explicitly (not only the headline one); position cleanly against competing FEM families; address inhomogeneous BCs |
| **`S15`** | `2308.03223v1→v3` (243d) | 62, 2024 | HHO weak convex duality | Sharpened global flux regularity from $W^{1,p'}$ to $W^{1,1}$ consistently across lemma, theorem, and rate corollary; added missing strong-duality hypothesis; decoupled stabilization exponent $r$ from $p$; upgraded dual-stress error plots | Minimize unnecessary regularity hypotheses consistently across the proof chain; align numerical error norms with primal-dual bounds |
| **`S16`** | `2410.04512v1→v2` (502d) | 64, 2026 | Support graph preconditioners | **Full benchmark rebuild** (+1,537 words, 0 math-block delta): replaced weak Jacobi-only baselines with block GS, shifted block IC(0), and sparse direct $LDL^T$; scaled to $n=5\times10^4$–$10^5$ with bridged spheroids; reported full setup+factor+solve wall-clock times; implemented augmented MST and honestly reported negative result; added true-error + Gauss-Radau CG monitoring | Strawman preconditioner benchmarks trigger Major Revision even when theorems are untouched; report end-to-end wall-clock cost and negative ablations honestly |

---

## 3. AGY × Codex Reconciliation Notes

- **100% Consensus across all 7 Hard Bars**: Both AGY and Codex independently
  identified the exact same structural pillars—proof-chain closure, explicit
  hypotheses, auditable constants, honest theorem/solver separation, point-of-use
  attribution, diagnostic stress testing, and equal-accuracy baselines.
- **Unique Codex Forensic Catches** (from inspecting raw `v1`/`vN` `.tex`
  proofs): Pinpointed the exact subsequential-limit bug fixed via Kakutani in
  `[S6]`, the explicit predictor-noncollapse contradiction proof in `[S10]`,
  the 5 diagnostic referee instincts, and the anti-overreach / non-compensatory
  decision precedence rules.
- **Unique AGY Forensic Catches**: Pinpointed concrete algebraic/sign bugs
  fixed in `v1 → vN` (`[S3]` $b^2>a \to b^2<a/4$, `[S1]` missing $\sqrt{N}$,
  `[S2]` missing $+1$, `[S11]` compactness norm typo), plus editorial craft
  triggers (`[S2]` hype heading removal, `[S12]` analytical rule for $r=15$,
  `[S8]` continuous-solution error column & Newton mass-conservation note,
  `[S14]` inhomogeneous BC extension, `[S9]` thesis overlap disclosure).
