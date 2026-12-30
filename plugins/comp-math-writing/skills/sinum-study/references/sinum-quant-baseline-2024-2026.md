# Quantitative Literature Profile: SIAM Journal on Numerical Analysis (SINUM), 2024–2026

- **Cohort size**: 72 papers (`tex=70`, `pdf_only=2`)
- **Total visual assets**: 346 figures (836 subpanels; 69.4% multi-panel) and 85 tables
- **Figure classification provenance**: 20.2% visually verified (`visual_verified`), remainder LaTeX/caption heuristic
- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **5.6%** | Zero-figure papers = **9.7%** | Main Theorem previewed in Intro = **12.5%** | Appendix present = **18.1%**

## Sampling and use

This study covers 24 papers per volume for SINUM volumes 62–64.
P1–P36 retain their original identifiers. P37–P72 add 12 distinct
articles per year with public TeX, selected across numerical analysis
topics. The [Crossref publication records](https://api.crossref.org/journals/0036-1429/works)
were checked by DOI, title or issue and page range. P9 has a title change
from diffusion to Poisson. The source register links the exact arXiv
versions used and the corresponding journal records. Measurements apply
to these versions and depend on topic and source availability.

Use `sinum-baseline-2024-2026.json` with `quant_profile_corpus.py --baseline`.
To reproduce this report, use the local manifest order and the matching
`fig_annotations_visual_sample.json`. The 70 visually checked figures and
31 tables include 8 figures and 2 tables from the earlier calibration.
The remainder use automatic classifications. For TeX inputs the counting
unit is a float. P49 groups printed Figures 2 and 3 in one float and P59
has nine numbered tables in five floats. Two earlier papers use PDF text.
Treat section assignments and word counts as estimates. The profiler now
excludes disabled comment blocks and recognizes restatable declarations.
The theory-to-numerics ratio is conditional on detected numerical prose.

## How to use these examples

- **Time integration.** P37, Theorems 3.1 and 4.1 separate temporal and
  fully discrete errors. Compare P58, Section 5 and P71, Table 1 for the
  effects of stage order and boundary compatibility on observed rates.
- **Finite elements.** P42, Theorem 2.1 states an abstract estimator result.
  P44, Theorems 4.7 and 4.11 distinguish reliability from efficiency.
  P70, Figures 6 and 12 test accuracy and conditioning separately.
- **Inverse problems.** P50, Theorem 3.3 ties stability to information on
  the boundary trace. P68, Theorem 4.6 tracks noise, regularization and
  discretization together. State which parameters vary in each experiment.
- **Sampling.** P49, Theorem 7.1 and Figures 1–3 test three error sources
  individually. P46, Theorem 1.1 and Figure 1 distinguish expected accuracy
  from the distribution of condition numbers.
- **Linear solvers.** Compare P59, Section 5 with P63, Theorem 3.1 for
  the roles of iteration counts and operator bounds. P61, Section 6 also
  tracks ranks. Identify both the accuracy target and the cost measure.

A Chinese dossier with all 36 additional readings and grouped statistics
is available locally at `local-library/sinum/sinum-dossier.md`.
For a specific manuscript, select comparable results and use the
[study workflow](../SKILL.md) to construct a separate subfield dossier.

## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)

| Metric | Mean | Median | IQR (P25–P75) | Min–Max |
| :--- | ---: | ---: | :---: | :---: |
| Total Body Words (prose) | 5990.24 | **5971.5** | [5062.25, 6734.75] | [2834.0, 9597.0] |
| PDF Pages | 26.08 | **26.0** | [23.0, 28.0] | [14.0, 49.0] |
| Abstract Words | 141.28 | **130.5** | [101.5, 171.25] | [60.0, 250.0] |
| Abstract Sentences | 5.9 | **6.0** | [4.0, 7.0] | [1.0, 11.0] |
| Introduction Words | 1152.06 | **1103.0** | [828.75, 1382.0] | [468.0, 2763.0] |
| Introduction Share (%) | 19.6 | **17.8** | [14.53, 22.76] | [7.2, 41.73] |
| Introduction Citations | 25.68 | **24.0** | [17.75, 33.25] | [2.0, 55.0] |
| Top-Level Sections | 6.75 | **6.5** | [6.0, 8.0] | [4.0, 11.0] |
| Theorem-Like Statements / Paper | 18.93 | **18.0** | [12.0, 24.0] | [4.0, 38.0] |
| Theorem Density (per 1k words) | 3.25 | **3.12** | [2.23, 3.85] | [0.75, 8.11] |
| Numbered Display Equations | 59.24 | **51.0** | [34.5, 75.75] | [2.0, 161.0] |
| Total Unique Citations | 38.93 | **38.5** | [28.0, 48.0] | [10.0, 87.0] |
| Theory / Numerics Word Ratio | 2.27 | **1.46** | [0.54, 2.33] | [0.0, 15.23] |
| Figures / Paper (all papers) | 4.81 | **4.0** | [2.0, 6.25] | [0.0, 17.0] |
| Figures / Paper (papers w/ figs > 0) | 5.32 | **5.0** | [3.0, 7.0] | [1.0, 17.0] |
| Subpanels / Figure | 2.41 | **2.0** | [1.4, 3.0] | [1.0, 8.0] |
| Tables / Paper | 1.18 | **0.0** | [0.0, 1.25] | [0.0, 11.0] |
| Caption Length (words) | 28.12 | **24.0** | [15.1, 38.6] | [4.4, 119.2] |
| Caption Est. Print Lines (~88 ch/line) | 2.97 | **2.88** | [1.88, 3.62] | [1.0, 11.0] |

## 2. Section-by-Section Word Budget & Share (%)

| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Introduction | 1152.06 | 1103.0 | 19.6% | **17.8%** | [14.53%, 22.76%] |
| Preliminaries / Model / Notation | 480.9 | 111.0 | 8.16% | **2.19%** | [0.0%, 15.21%] |
| Method / Discretization / Algorithm | 1136.99 | 794.0 | 18.64% | **13.43%** | [0.0%, 33.07%] |
| Theoretical Analysis & Proofs | 1733.79 | 1638.0 | 29.38% | **30.07%** | [13.88%, 42.64%] |
| Numerical Experiments | 1031.32 | 976.5 | 17.05% | **15.49%** | [7.49%, 25.41%] |
| Conclusion / Discussion | 186.74 | 114.0 | 3.04% | **1.88%** | [0.0%, 4.43%] |
| Appendix | 116.64 | 0.0 | 1.73% | **0.0%** | [0.0%, 0.0%] |
| Other Body Sections | 151.81 | 15.5 | 2.41% | **0.28%** | [0.0%, 1.47%] |

## 3. Mathematical Apparatus Breakdown (Per Paper)

| Environment | Mean | Median | IQR (P25–P75) | Max |
| :--- | ---: | ---: | :---: | ---: |
| `theorem` | 3.82 | 3.0 | [2.0, 5.0] | 13.0 |
| `lemma` | 5.44 | 5.0 | [2.0, 8.0] | 20.0 |
| `proposition` | 1.75 | 1.0 | [0.0, 3.0] | 10.0 |
| `corollary` | 1.07 | 0.5 | [0.0, 2.0] | 9.0 |
| `assumption` | 0.78 | 0.0 | [0.0, 1.0] | 9.0 |
| `definition` | 0.93 | 0.0 | [0.0, 1.0] | 11.0 |
| `remark` | 4.68 | 3.0 | [1.75, 7.0] | 18.0 |
| `algorithm` | 0.46 | 0.0 | [0.0, 0.0] | 6.0 |

## 4. Figure-Type Taxonomy & Proportions (7 Classes)

| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| Convergence / Error-Decay Curves (`convergence`) | 182 | **52.6%** | 446 | 53.35% |
| 2D/3D Field, Solution & Mesh Plots (`field_mesh`) | 48 | **13.87%** | 149 | 17.82% |
| Time-Evolution & Structure/Invariant Traces (`time_evolution`) | 26 | **7.51%** | 66 | 7.89% |
| Spectral, Conditioning & Linear-Algebra Diagnostics (`spectral_conditioning`) | 21 | **6.07%** | 41 | 4.9% |
| Cost, Efficiency & Scalability Plots (`cost_efficiency`) | 8 | **2.31%** | 14 | 1.67% |
| Statistical, Parametric & Ablation Plots (`statistical_ablation`) | 12 | **3.47%** | 38 | 4.55% |
| Schematic, Geometry & Algebraic Diagrams (`schematic_diagram`) | 32 | **9.25%** | 58 | 6.94% |
| Other / Unclassified (`other`) | 17 | **4.91%** | 24 | 2.87% |

- **LaTeX Figure Markup Split**: `includegraphics` = 290 (87.6%), `pgfplots` = 29 (8.8%), `tikz` = 12 (3.6%).

## 5. Table-Type Proportions (3 Classes)

| Table Type | Tables (Count) | Table Share (%) |
| :--- | ---: | ---: |
| Convergence / EOC Rate Tables (`convergence_eoc`) | 55 | **64.71%** |
| Solver Performance / Iteration / Runtime Tables (`performance_cost`) | 14 | **16.47%** |
| Problem / Method / Literature Comparison Tables (`comparison_summary`) | 9 | **10.59%** |
| Other / Unclassified (`other`) | 7 | **8.24%** |

## 6. Per-Paper Quantitative Breakdown

| ID | Year | Mode | Body Words | Abstract (w) | Intro (w / %) | Thms | Figs (Subpanels) | Tabs | Cap (w) | Title |
| :--- | ---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | :--- |
| `P1` | 2026 | `tex` | 6423 | 176 | 1106 (17.22%) | 12 | 7 (22) | 1 | 29 | An hp-version time stepping spectral Monte Carlo ... |
| `P2` | 2025 | `tex` | 4993 | 93 | 1371 (27.46%) | 17 | 3 (4) | 0 | 10.7 | Stability and Convergence of HDG Schemes under Mi... |
| `P3` | 2024 | `tex` | 2834 | 112 | 863 (30.45%) | 11 | 2 (6) | 0 | 42 | Low regularity full error estimates for the cubic... |
| `P4` | 2026 | `tex` | 5339 | 84 | 864 (16.18%) | 17 | 4 (8) | 0 | 22 | Error estimates of time-splitting schemes for non... |
| `P5` | 2025 | `tex` | 5418 | 96 | 888 (16.39%) | 23 | 1 (6) | 0 | 24 | A Reynolds-semi-robust method with hybrid velocit... |
| `P6` | 2024 | `tex` | 8133 | 112 | 1969 (24.21%) | 12 | 2 (2) | 0 | 27.5 | On the existence of minimizers in shallow residua... |
| `P7` | 2026 | `tex` | 4583 | 74 | 815 (17.78%) | 20 | 9 (10) | 0 | 18.3 | Approximation of viscous transport and conservati... |
| `P8` | 2025 | `tex` | 6355 | 83 | 1543 (24.28%) | 17 | 1 (2) | 0 | 41 | Boundary-value problems of functional differentia... |
| `P9` | 2024 | `tex` | 7487 | 228 | 1211 (16.17%) | 26 | 10 (23) | 3 | 14.8 | A priori error estimates of a diffusion equation ... |
| `P10` | 2026 | `tex` | 4684 | 64 | 586 (12.51%) | 38 | 7 (29) | 2 | 30.6 | Theory and internal structure of ADER-DG method f... |
| `P11` | 2025 | `tex` | 5390 | 60 | 1676 (31.09%) | 11 | 4 (4) | 1 | 4.8 | Space-time FEM-BEM couplings for parabolic transm... |
| `P12` | 2024 | `tex` | 5780 | 212 | 1760 (30.45%) | 14 | 0 (0) | 1 | 67 | How sharp are error bounds? --lower bounds on qua... |
| `P13` | 2026 | `tex` | 5762 | 73 | 749 (13.0%) | 12 | 3 (7) | 4 | 35 | Robust stability and preconditioning of Darcy-For... |
| `P14` | 2025 | `tex` | 5735 | 148 | 1215 (21.19%) | 20 | 3 (5) | 0 | 35.3 | Sensitivity of ODE Solutions and Quantities of In... |
| `P15` | 2024 | `pdf` | 7950 | 155 | 1258 (15.82%) | 23 | 1 (1) | 1 | 29 | Contraction and Convergence Rates for Discretized... |
| `P16` | 2026 | `tex` | 7583 | 159 | 1171 (15.44%) | 24 | 4 (4) | 0 | 119.2 | Support Graph Preconditioners for Off-Lattice Cel... |
| `P17` | 2025 | `tex` | 4274 | 156 | 474 (11.09%) | 13 | 5 (19) | 0 | 17.4 | Numerical approximation of bi-harmonic wave maps ... |
| `P18` | 2024 | `tex` | 4909 | 130 | 799 (16.28%) | 16 | 8 (24) | 1 | 13.6 | On a new class of BDF and IMEX schemes for parabo... |
| `P19` | 2026 | `tex` | 6482 | 123 | 1493 (23.03%) | 15 | 11 (25) | 3 | 11.4 | Convergence analysis of SPH method on irregular p... |
| `P20` | 2025 | `tex` | 6723 | 80 | 1431 (21.29%) | 15 | 17 (56) | 0 | 37.9 | On polynomial interpolation in the monomial basis |
| `P21` | 2024 | `tex` | 5069 | 90 | 1013 (19.98%) | 11 | 5 (10) | 0 | 16.4 | Discrete weak duality of hybrid high-order method... |
| `P22` | 2026 | `tex` | 5677 | 140 | 828 (14.59%) | 21 | 9 (22) | 0 | 9.8 | Optimal convergence rates of an adaptive finite e... |
| `P23` | 2025 | `tex` | 3718 | 77 | 880 (23.67%) | 10 | 3 (4) | 0 | 8.3 | A new analysis of empirical interpolation methods... |
| `P24` | 2024 | `tex` | 9597 | 185 | 1415 (14.74%) | 24 | 4 (12) | 0 | 44.5 | Analysis and Numerical Approximation of Stationar... |
| `P25` | 2026 | `tex` | 4954 | 230 | 1901 (38.37%) | 15 | 4 (5) | 2 | 12.8 | Scaling Optimized Hermite Approximation Methods |
| `P26` | 2025 | `tex` | 5957 | 167 | 1000 (16.79%) | 28 | 5 (10) | 0 | 15.4 | Locking-free hybrid high-order method for linear ... |
| `P27` | 2024 | `tex` | 5793 | 225 | 1246 (21.51%) | 26 | 6 (12) | 0 | 20.8 | An explicit and symmetric exponential wave integr... |
| `P28` | 2026 | `tex` | 3765 | 87 | 1140 (30.28%) | 6 | 2 (16) | 5 | 22 | Second order in time finite element schemes for c... |
| `P29` | 2025 | `pdf` | 9430 | 121 | 1147 (12.16%) | 27 | 2 (2) | 0 | 40 | Finite element approximation of stationary Fokker... |
| `P30` | 2024 | `tex` | 8150 | 247 | 1788 (21.94%) | 29 | 7 (7) | 6 | 18.1 | High order splitting methods for SDEs satisfying ... |
| `P31` | 2026 | `tex` | 6508 | 127 | 1990 (30.58%) | 25 | 2 (4) | 0 | 43 | A priori error estimates for the $θ$-method for t... |
| `P32` | 2025 | `tex` | 4450 | 148 | 693 (15.57%) | 12 | 6 (6) | 5 | 8 | Reduced Krylov Basis Methods for Parametric Parti... |
| `P33` | 2024 | `tex` | 8627 | 129 | 821 (9.52%) | 33 | 0 (0) | 0 | 0.0 | Algebraic Structure of the Weak Stage Order Condi... |
| `P34` | 2026 | `tex` | 5993 | 242 | 1169 (19.51%) | 32 | 5 (9) | 1 | 24.5 | Convergence analysis of Lie and Strang splitting ... |
| `P35` | 2025 | `tex` | 3947 | 115 | 566 (14.34%) | 18 | 3 (6) | 0 | 51.3 | Criticality measure-based error estimates for inf... |
| `P36` | 2024 | `tex` | 6770 | 189 | 938 (13.86%) | 38 | 3 (5) | 0 | 21.3 | Quasi-Monte Carlo for unbounded integrands with i... |
| `P37` | 2024 | `tex` | 6118 | 214 | 1360 (22.23%) | 15 | 8 (14) | 0 | 24.9 | Optimal error bounds on the exponential wave inte... |
| `P38` | 2024 | `tex` | 7089 | 113 | 1747 (24.64%) | 21 | 8 (25) | 0 | 18.4 | Space-time virtual elements for the heat equation |
| `P39` | 2024 | `tex` | 8574 | 171 | 1527 (17.81%) | 10 | 5 (8) | 2 | 72.6 | An adaptive spectral method for oscillatory secon... |
| `P40` | 2024 | `tex` | 3594 | 103 | 1262 (35.11%) | 16 | 0 (0) | 0 | 0.0 | Discrete maximal regularity for the discontinuous... |
| `P41` | 2024 | `tex` | 6173 | 250 | 2576 (41.73%) | 8 | 4 (31) | 0 | 42.8 | Learning Homogenization for Elliptic Operators |
| `P42` | 2024 | `tex` | 6595 | 90 | 892 (13.53%) | 11 | 4 (12) | 1 | 23.8 | A posteriori error control for fourth-order semil... |
| `P43` | 2024 | `tex` | 3105 | 112 | 468 (15.07%) | 16 | 0 (0) | 0 | 0.0 | Pointwise gradient estimate of the ritz projection |
| `P44` | 2024 | `tex` | 6183 | 130 | 789 (12.76%) | 13 | 15 (65) | 0 | 8.6 | Frequency-explicit a posteriori error estimates f... |
| `P45` | 2024 | `tex` | 5642 | 103 | 773 (13.7%) | 5 | 5 (5) | 2 | 41.6 | Two-Scale Finite Element Approximation of a Homog... |
| `P46` | 2024 | `tex` | 6808 | 91 | 1543 (22.66%) | 23 | 3 (8) | 0 | 19.3 | Randomized least-squares with minimal oversamplin... |
| `P47` | 2024 | `tex` | 5340 | 195 | 658 (12.32%) | 4 | 11 (25) | 2 | 19.6 | An equilibrated flux a posteriori error estimator... |
| `P48` | 2024 | `tex` | 5429 | 130 | 905 (16.67%) | 8 | 10 (14) | 0 | 39 | Singularity swapping method for nearly singular i... |
| `P49` | 2025 | `tex` | 4030 | 157 | 904 (22.43%) | 9 | 2 (6) | 0 | 57 | Quasi-Monte Carlo for partial differential equati... |
| `P50` | 2025 | `tex` | 3682 | 73 | 893 (24.25%) | 21 | 7 (9) | 0 | 32.7 | Computational unique continuation with finite dim... |
| `P51` | 2025 | `tex` | 5851 | 172 | 1129 (19.3%) | 22 | 8 (18) | 0 | 10.4 | Numerical approximation of discontinuous solution... |
| `P52` | 2025 | `tex` | 6074 | 147 | 832 (13.7%) | 10 | 4 (7) | 1 | 27.8 | Dropout Ensemble Kalman inversion for high dimens... |
| `P53` | 2025 | `tex` | 5986 | 154 | 1357 (22.67%) | 31 | 6 (24) | 1 | 12.9 | Multilevel Monte Carlo methods for the Dean-Kawas... |
| `P54` | 2025 | `tex` | 5802 | 111 | 869 (14.98%) | 11 | 8 (12) | 0 | 45.6 | Trefftz Discontinuous Galerkin approximation of a... |
| `P55` | 2025 | `tex` | 6934 | 163 | 1677 (24.19%) | 16 | 5 (7) | 1 | 21.2 | Convolution Quadrature for the quasilinear subdif... |
| `P56` | 2025 | `tex` | 8370 | 115 | 2763 (33.01%) | 30 | 4 (9) | 0 | 36.5 | A convergent adaptive finite element stochastic G... |
| `P57` | 2025 | `tex` | 7338 | 87 | 528 (7.2%) | 37 | 4 (8) | 1 | 6.8 | A $p$-version of convolution quadrature in wave p... |
| `P58` | 2025 | `tex` | 7563 | 97 | 1168 (15.44%) | 20 | 6 (17) | 1 | 37 | Explicit Runge Kutta Methods that Alleviate Order... |
| `P59` | 2025 | `tex` | 6947 | 222 | 1427 (20.54%) | 28 | 0 (0) | 5 | 4.4 | Two-level hybrid Schwarz Preconditioners for The ... |
| `P60` | 2025 | `tex` | 5042 | 60 | 955 (18.94%) | 37 | 4 (5) | 2 | 12.2 | Distributional Finite Element curl div Complexes ... |
| `P61` | 2026 | `tex` | 6021 | 169 | 1318 (21.89%) | 23 | 5 (17) | 11 | 49.6 | Low-rank tensor product Richardson iteration for ... |
| `P62` | 2026 | `tex` | 6520 | 140 | 826 (12.67%) | 20 | 0 (0) | 0 | 0.0 | Optimality of quasi-Monte Carlo methods and subop... |
| `P63` | 2026 | `tex` | 6054 | 158 | 1357 (22.41%) | 20 | 0 (0) | 0 | 0.0 | Convergence theory for two-level hybrid Schwarz p... |
| `P64` | 2026 | `tex` | 6371 | 131 | 876 (13.75%) | 13 | 2 (4) | 1 | 16.7 | Error analysis of BDF schemes for the evolutionar... |
| `P65` | 2026 | `tex` | 5251 | 244 | 1100 (20.95%) | 16 | 3 (13) | 0 | 40 | Convergence rates for Tikhonov regularization on ... |
| `P66` | 2026 | `tex` | 6683 | 185 | 829 (12.4%) | 23 | 6 (11) | 1 | 27.6 | Localized Estimation of Condition Numbers for MIL... |
| `P67` | 2026 | `tex` | 9099 | 197 | 1246 (13.69%) | 28 | 6 (13) | 3 | 38.2 | Hierarchical Super-Localized Orthogonal Decomposi... |
| `P68` | 2026 | `tex` | 4564 | 159 | 787 (17.24%) | 24 | 2 (6) | 2 | 4.8 | Finite element error analysis for elliptic parame... |
| `P69` | 2026 | `tex` | 5721 | 127 | 1463 (25.57%) | 18 | 2 (2) | 3 | 23 | Stability and convergence of multi-product expans... |
| `P70` | 2026 | `tex` | 6455 | 121 | 950 (14.72%) | 7 | 12 (26) | 0 | 32.3 | Unfitted hybrid high-order methods stabilized by ... |
| `P71` | 2026 | `tex` | 3341 | 133 | 599 (17.93%) | 19 | 4 (14) | 1 | 41.4 | On the convergence of split exponential integrato... |
| `P72` | 2026 | `tex` | 5706 | 211 | 818 (14.34%) | 19 | 5 (14) | 8 | 8.9 | Multipoint stress mixed finite element methods fo... |

## 7. Source register

| ID | Volume (issue) | Pages | arXiv | DOI |
| --- | --- | --- | --- | --- |
| P1 | 64 (5) | 2051-2078 | [2608.22190v1](https://arxiv.org/abs/2608.22190v1) | [10.1137/25m1787045](https://doi.org/10.1137/25m1787045) |
| P2 | 63 (5) | 2048-2071 | [2310.18448v2](https://arxiv.org/abs/2310.18448v2) | [10.1137/23m1612846](https://doi.org/10.1137/23m1612846) |
| P3 | 62 (5) | 2071-2086 | [2311.14366v2](https://arxiv.org/abs/2311.14366v2) | [10.1137/23m1619617](https://doi.org/10.1137/23m1619617) |
| P4 | 64 (4) | 1364-1389 | [2502.16876v2](https://arxiv.org/abs/2502.16876v2) | [10.1137/25m1743296](https://doi.org/10.1137/25m1743296) |
| P5 | 63 (6) | 2317-2342 | [2502.15293v2](https://arxiv.org/abs/2502.15293v2) | [10.1137/25m1736104](https://doi.org/10.1137/25m1736104) |
| P6 | 62 (6) | 2640-2666 | [2302.14690v2](https://arxiv.org/abs/2302.14690v2) | [10.1137/23m1556241](https://doi.org/10.1137/23m1556241) |
| P7 | 64 (3) | 1043-1071 | [2505.08970v2](https://arxiv.org/abs/2505.08970v2) | [10.1137/25m1760350](https://doi.org/10.1137/25m1760350) |
| P8 | 63 (6) | 2296-2316 | [2410.07375v3](https://arxiv.org/abs/2410.07375v3) | [10.1137/24m1711182](https://doi.org/10.1137/24m1711182) |
| P9 | 62 (4) | 1929-1955 | [2309.02437v2](https://arxiv.org/abs/2309.02437v2) | [10.1137/23m1582497](https://doi.org/10.1137/23m1582497) |
| P10 | 64 (4) | 1561-1581 | [2508.13824v2](https://arxiv.org/abs/2508.13824v2) | [10.1137/25m1787008](https://doi.org/10.1137/25m1787008) |
| P11 | 63 (5) | 1909-1932 | [2409.14449v2](https://arxiv.org/abs/2409.14449v2) | [10.1137/24m1695646](https://doi.org/10.1137/24m1695646) |
| P12 | 62 (5) | 2370-2392 | [2401.07196v2](https://arxiv.org/abs/2401.07196v2) | [10.1137/24m1634163](https://doi.org/10.1137/24m1634163) |
| P13 | 64 (4) | 1621-1644 | [2510.24527v2](https://arxiv.org/abs/2510.24527v2) | [10.1137/25m1816115](https://doi.org/10.1137/25m1816115) |
| P14 | 63 (5) | 2094-2118 | [2411.09655v3](https://arxiv.org/abs/2411.09655v3) | [10.1137/25m1729563](https://doi.org/10.1137/25m1729563) |
| P15 | 62 (3) | 1226-1258 | [2302.10684v5](https://arxiv.org/abs/2302.10684v5) | [10.1137/23m1556289](https://doi.org/10.1137/23m1556289) |
| P16 | 64 (1) | 170-192 | [2410.04512v2](https://arxiv.org/abs/2410.04512v2) | [10.1137/25m1727904](https://doi.org/10.1137/25m1727904) |
| P17 | 63 (3) | 1160-1182 | [2409.11366v2](https://arxiv.org/abs/2409.11366v2) | [10.1137/24m1694471](https://doi.org/10.1137/24m1694471) |
| P18 | 62 (4) | 1609-1637 | [2405.00300v1](https://arxiv.org/abs/2405.00300v1) | [10.1137/23m1612986](https://doi.org/10.1137/23m1612986) |
| P19 | 64 (4) | 1414-1442 | [2503.15188v2](https://arxiv.org/abs/2503.15188v2) | [10.1137/24m1720792](https://doi.org/10.1137/24m1720792) |
| P20 | 63 (2) | 469-494 | [2212.10519v5](https://arxiv.org/abs/2212.10519v5) | [10.1137/23m1623215](https://doi.org/10.1137/23m1623215) |
| P21 | 62 (4) | 1492-1514 | [2308.03223v3](https://arxiv.org/abs/2308.03223v3) | [10.1137/23m1594534](https://doi.org/10.1137/23m1594534) |
| P22 | 64 (6) | 2480-2504 | [2511.09145v1](https://arxiv.org/abs/2511.09145v1) | [10.1137/25m1820801](https://doi.org/10.1137/25m1820801) |
| P23 | 63 (2) | 931-948 | [2401.13985v2](https://arxiv.org/abs/2401.13985v2) | [10.1137/24m1634230](https://doi.org/10.1137/24m1634230) |
| P24 | 62 (1) | 138-166 | [2209.00303v4](https://arxiv.org/abs/2209.00303v4) | [10.1137/22m1519274](https://doi.org/10.1137/22m1519274) |
| P25 | 64 (1) | 125-147 | [2412.08044v3](https://arxiv.org/abs/2412.08044v3) | [10.1137/25m1737146](https://doi.org/10.1137/25m1737146) |
| P26 | 63 (2) | 827-853 | [2404.02768v2](https://arxiv.org/abs/2404.02768v2) | [10.1137/24m1650363](https://doi.org/10.1137/24m1650363) |
| P27 | 62 (4) | 1901-1928 | [2310.20181v2](https://arxiv.org/abs/2310.20181v2) | [10.1137/23m1615656](https://doi.org/10.1137/23m1615656) |
| P28 | 64 (1) | 103-124 | [2502.19277v2](https://arxiv.org/abs/2502.19277v2) | [10.1137/25m1737523](https://doi.org/10.1137/25m1737523) |
| P29 | 63 (3) | 1315-1343 | [2409.07371v1](https://arxiv.org/abs/2409.07371v1) | [10.1137/24m1692848](https://doi.org/10.1137/24m1692848) |
| P30 | 62 (1) | 500-532 | [2210.17543v6](https://arxiv.org/abs/2210.17543v6) | [10.1137/23m155147x](https://doi.org/10.1137/23m155147x) |
| P31 | 64 (4) | 1162-1189 | [2506.02747v1](https://arxiv.org/abs/2506.02747v1) | [10.1137/25m177432x](https://doi.org/10.1137/25m177432x) |
| P32 | 63 (2) | 976-999 | [2405.07139v1](https://arxiv.org/abs/2405.07139v1) | [10.1137/24m1661236](https://doi.org/10.1137/24m1661236) |
| P33 | 62 (1) | 48-72 | [2204.03603v2](https://arxiv.org/abs/2204.03603v2) | [10.1137/22m1483943](https://doi.org/10.1137/22m1483943) |
| P34 | 64 (3) | 957-988 | [2504.18358v1](https://arxiv.org/abs/2504.18358v1) | [10.1137/25m1754406](https://doi.org/10.1137/25m1754406) |
| P35 | 63 (1) | 193-213 | [2402.15948v1](https://arxiv.org/abs/2402.15948v1) | [10.1137/24m1647023](https://doi.org/10.1137/24m1647023) |
| P36 | 62 (5) | 2393-2414 | [2310.00650v2](https://arxiv.org/abs/2310.00650v2) | [10.1137/23m1622489](https://doi.org/10.1137/23m1622489) |
| P37 | 62 (1) | 93-118 | [2302.09262v2](https://arxiv.org/abs/2302.09262v2) | [10.1137/23m155414x](https://doi.org/10.1137/23m155414x) |
| P38 | 62 (1) | 199-228 | [2212.05343v2](https://arxiv.org/abs/2212.05343v2) | [10.1137/22m154140x](https://doi.org/10.1137/22m154140x) |
| P39 | 62 (1) | 295-321 | [2212.06924v1](https://arxiv.org/abs/2212.06924v1) | [10.1137/23m1546609](https://doi.org/10.1137/23m1546609) |
| P40 | 62 (4) | 1638-1659 | [2306.11365v3](https://arxiv.org/abs/2306.11365v3) | [10.1137/23m1580802](https://doi.org/10.1137/23m1580802) |
| P41 | 62 (4) | 1844-1873 | [2306.12006v3](https://arxiv.org/abs/2306.12006v3) | [10.1137/23m1585015](https://doi.org/10.1137/23m1585015) |
| P42 | 62 (2) | 919-945 | [2309.08427v1](https://arxiv.org/abs/2309.08427v1) | [10.1137/23m1589852](https://doi.org/10.1137/23m1589852) |
| P43 | 62 (3) | 1212-1225 | [2305.03575v1](https://arxiv.org/abs/2305.03575v1) | [10.1137/23m1571800](https://doi.org/10.1137/23m1571800) |
| P44 | 62 (1) | 400-421 | [2208.01475v1](https://arxiv.org/abs/2208.01475v1) | [10.1137/22m1516348](https://doi.org/10.1137/22m1516348) |
| P45 | 62 (5) | 2121-2142 | [2308.14431v2](https://arxiv.org/abs/2308.14431v2) | [10.1137/23m1596272](https://doi.org/10.1137/23m1596272) |
| P46 | 62 (4) | 1515-1538 | [2306.07435v2](https://arxiv.org/abs/2306.07435v2) | [10.1137/23m160178x](https://doi.org/10.1137/23m160178x) |
| P47 | 62 (6) | 2439-2458 | [2312.15968v1](https://arxiv.org/abs/2312.15968v1) | [10.1137/23m1627195](https://doi.org/10.1137/23m1627195) |
| P48 | 62 (2) | 974-997 | [2305.05855v1](https://arxiv.org/abs/2305.05855v1) | [10.1137/23m1571666](https://doi.org/10.1137/23m1571666) |
| P49 | 63 (4) | 1666-1690 | [2411.03793v3](https://arxiv.org/abs/2411.03793v3) | [10.1137/24m1708164](https://doi.org/10.1137/24m1708164) |
| P50 | 63 (5) | 1986-2008 | [2402.13695v2](https://arxiv.org/abs/2402.13695v2) | [10.1137/24m164080x](https://doi.org/10.1137/24m164080x) |
| P51 | 63 (1) | 214-238 | [2312.10392v2](https://arxiv.org/abs/2312.10392v2) | [10.1137/24m1635879](https://doi.org/10.1137/24m1635879) |
| P52 | 63 (2) | 685-715 | [2308.16784v2](https://arxiv.org/abs/2308.16784v2) | [10.1137/23m159860x](https://doi.org/10.1137/23m159860x) |
| P53 | 63 (1) | 262-287 | [2311.08872v2](https://arxiv.org/abs/2311.08872v2) | [10.1137/23m1617345](https://doi.org/10.1137/23m1617345) |
| P54 | 63 (4) | 1561-1585 | [2408.14833v2](https://arxiv.org/abs/2408.14833v2) | [10.1137/24m1686905](https://doi.org/10.1137/24m1686905) |
| P55 | 63 (4) | 1482-1511 | [2311.00081v3](https://arxiv.org/abs/2311.00081v3) | [10.1137/23m161450x](https://doi.org/10.1137/23m161450x) |
| P56 | 63 (4) | 1776-1807 | [2403.13770v2](https://arxiv.org/abs/2403.13770v2) | [10.1137/24m1649253](https://doi.org/10.1137/24m1649253) |
| P57 | 63 (4) | 1729-1756 | [2402.17712v2](https://arxiv.org/abs/2402.17712v2) | [10.1137/24m1642524](https://doi.org/10.1137/24m1642524) |
| P58 | 63 (4) | 1398-1426 | [2310.02817v2](https://arxiv.org/abs/2310.02817v2) | [10.1137/23m1606812](https://doi.org/10.1137/23m1606812) |
| P59 | 63 (6) | 2187-2220 | [2408.07669v2](https://arxiv.org/abs/2408.07669v2) | [10.1137/24m168533x](https://doi.org/10.1137/24m168533x) |
| P60 | 63 (3) | 1078-1104 | [2311.09051v5](https://arxiv.org/abs/2311.09051v5) | [10.1137/23m1617400](https://doi.org/10.1137/23m1617400) |
| P61 | 64 (1) | 277-302 | [2403.14229v2](https://arxiv.org/abs/2403.14229v2) | [10.1137/24m1648065](https://doi.org/10.1137/24m1648065) |
| P62 | 64 (5) | 2123-2150 | [2509.18712v3](https://arxiv.org/abs/2509.18712v3) | [10.1137/25m1794346](https://doi.org/10.1137/25m1794346) |
| P63 | 64 (1) | 29-54 | [2501.11060v3](https://arxiv.org/abs/2501.11060v3) | [10.1137/25m1726972](https://doi.org/10.1137/25m1726972) |
| P64 | 64 (6) | 2305-2340 | [2506.16917v1](https://arxiv.org/abs/2506.16917v1) | [10.1137/25m1770606](https://doi.org/10.1137/25m1770606) |
| P65 | 64 (6) | 2280-2304 | [2505.19936v1](https://arxiv.org/abs/2505.19936v1) | [10.1137/25m1762774](https://doi.org/10.1137/25m1762774) |
| P66 | 64 (4) | 1443-1477 | [2501.00245v1](https://arxiv.org/abs/2501.00245v1) | [10.1137/24m1722134](https://doi.org/10.1137/24m1722134) |
| P67 | 64 (4) | 1275-1319 | [2407.18671v1](https://arxiv.org/abs/2407.18671v1) | [10.1137/24m1694458](https://doi.org/10.1137/24m1694458) |
| P68 | 64 (5) | 2151-2176 | [2603.06908v1](https://arxiv.org/abs/2603.06908v1) | [10.1137/26m1842646](https://doi.org/10.1137/26m1842646) |
| P69 | 64 (3) | 989-1017 | [2505.12481v2](https://arxiv.org/abs/2505.12481v2) | [10.1137/25m1792475](https://doi.org/10.1137/25m1792475) |
| P70 | 64 (3) | 601-630 | [2503.11397v2](https://arxiv.org/abs/2503.11397v2) | [10.1137/25m1741790](https://doi.org/10.1137/25m1741790) |
| P71 | 64 (3) | 737-754 | [2503.16210v1](https://arxiv.org/abs/2503.16210v1) | [10.1137/25m1743454](https://doi.org/10.1137/25m1743454) |
| P72 | 64 (2) | 430-455 | [2502.00163v1](https://arxiv.org/abs/2502.00163v1) | [10.1137/25m1730752](https://doi.org/10.1137/25m1730752) |
