# Quantitative Literature Profile: Inverse Problems (IOP), 2024–2026

- **Cohort size**: 36 papers (`tex=35`, `pdf_only=1`)
- **Total visual assets**: 263 figures (785 subpanels; 56.7% multi-panel) and 58 tables
- **Figure classification provenance**: 8.7% visually verified (`visual_verified`), remainder LaTeX/caption heuristic
- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **5.6%** | Zero-figure papers = **8.3%** | Main Theorem previewed in Intro = **16.7%** | Appendix present = **50.0%**

## Scope and measurement

See the [source register](inverse-problems-sources.md) for the selection,
published DOIs, version links, annual citation ties and historical sources.
The sample includes 12 author manuscripts from each of volumes 40–42.
The separate historical collection and the [revision pairs](../../inverse-problems-referee/references/inverse-problems-evidence-2024-2026.md)
add no observations to the aggregate.

The profiler estimates prose, theorem environments, section roles and
visual material. P3 uses PDF text, which makes headings and captions less
reliable. P2 opens with *Inverse Problems Meets Optimisation* and P36 with
*Parameter identification*. A missing introduction label can produce a
zero even when introductory prose exists. The core introduction distribution
excludes zero counts. TeX figures count float environments. A float can have
several numbered captions. In P35, PDF figures 1 and 2 share the first
float. Some printed table numbers likewise differ from inventory indices.

This single-reader study visually checked 23 figure entries and 5 table entries
across 14 recent papers. Unchecked entries rely on automatic classification.
Use the [aggregate JSON](inverse-problems-baseline-2024-2026.json) with
`--baseline`. Treat its distributions as context when comparing manuscripts
with similar observation models. These are descriptive estimates of author
versions and do not define journal requirements.

### Comparisons to carry into a topic study

- **Regularization.** P1, Fig. 6 and Table 2, p. 22 separate solution
  error and data discrepancy. P19, Figs. 1 and 3, pp. 22 and 25 compare
  a data-driven choice with an oracle and show variability over repeated
  trials. Specify which quantity the algorithm can observe.
- **Model error.** P15, Figs. 4–5, p. 25 isolate a secondary parameter
  and display spatial variation of approximation error. P22, Fig. 5,
  p. 17 measures sampling convergence. Distinguish the size of the
  discrepancy from the error in estimating its statistics.
- **Acquisition.** P24, Figs. 1–3, pp. 25–26 vary aperture and initial
  shape. P25, Fig. 6, p. 12 displays receiver and transmitter layouts.
  Document the acquisition geometry before interpreting improved accuracy.
- **Uncertainty.** P20, Figs. 3–5, pp. 21–22 show conductivity estimates
  and chain diagnostics. P35, Figs. 1–4, pp. 15–16 separate target fields,
  estimates, credible margins and quadrature error. Verify color limits
  before judging contrast. Neither chain traces nor integration error
  directly measure parameter accuracy.

## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)

| Metric | Mean | Median | IQR (P25–P75) | Min–Max |
| :--- | ---: | ---: | :---: | :---: |
| Total Body Words (prose) | 7228.94 | **6570.0** | [5291.0, 8851.0] | [2691.0, 18807.0] |
| PDF Pages | 31.06 | **29.5** | [24.75, 35.0] | [14.0, 72.0] |
| Abstract Words | 158.64 | **162.5** | [110.75, 195.0] | [73.0, 283.0] |
| Abstract Sentences | 7.03 | **7.0** | [5.75, 8.25] | [3.0, 12.0] |
| Introduction Words | 1340.12 | **1251.0** | [953.5, 1721.75] | [398.0, 3217.0] |
| Introduction Share (%) | 20.68 | **17.95** | [14.22, 25.59] | [7.42, 53.46] |
| Introduction Citations | 28.21 | **25.0** | [19.0, 33.5] | [14.0, 62.0] |
| Top-Level Sections | 7.22 | **7.0** | [6.0, 8.0] | [4.0, 11.0] |
| Theorem-Like Statements / Paper | 16.94 | **15.5** | [7.75, 24.0] | [0.0, 39.0] |
| Theorem Density (per 1k words) | 2.5 | **2.71** | [1.31, 3.44] | [0.0, 6.34] |
| Numbered Display Equations | 46.94 | **40.0** | [26.0, 68.0] | [4.0, 106.0] |
| Total Unique Citations | 52.42 | **41.0** | [32.0, 53.25] | [19.0, 292.0] |
| Theory / Numerics Word Ratio | 1.08 | **0.75** | [0.1, 1.69] | [0.0, 3.14] |
| Figures / Paper (all papers) | 7.31 | **7.0** | [3.0, 11.25] | [0.0, 18.0] |
| Figures / Paper (papers w/ figs > 0) | 7.97 | **8.0** | [5.0, 12.0] | [1.0, 18.0] |
| Subpanels / Figure | 2.85 | **2.36** | [1.78, 3.58] | [1.0, 7.21] |
| Tables / Paper | 1.61 | **0.5** | [0.0, 3.0] | [0.0, 11.0] |
| Caption Length (words) | 28.54 | **26.6** | [20.0, 37.2] | [5.7, 57.1] |
| Caption Est. Print Lines (~88 ch/line) | 3.03 | **2.64** | [2.14, 3.88] | [1.0, 5.92] |

## 2. Section-by-Section Word Budget & Share (%)

| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Introduction | 1265.67 | 1210.0 | 19.53% | **17.75%** | [13.55%, 25.38%] |
| Preliminaries / Model / Notation | 433.08 | 46.5 | 6.36% | **0.51%** | [0.0%, 12.08%] |
| Method / Discretization / Algorithm | 733.83 | 0.0 | 8.22% | **0.0%** | [0.0%, 15.69%] |
| Theoretical Analysis & Proofs | 1970.58 | 1507.5 | 28.18% | **29.39%** | [12.51%, 43.12%] |
| Numerical Experiments | 1368.22 | 1144.0 | 19.74% | **18.64%** | [5.64%, 29.02%] |
| Conclusion / Discussion | 410.69 | 254.0 | 5.73% | **4.19%** | [2.27%, 7.71%] |
| Appendix | 324.78 | 17.5 | 4.28% | **0.41%** | [0.0%, 7.57%] |
| Other Body Sections | 722.08 | 49.0 | 7.96% | **0.76%** | [0.0%, 14.66%] |

## 3. Mathematical Apparatus Breakdown (Per Paper)

| Environment | Mean | Median | IQR (P25–P75) | Max |
| :--- | ---: | ---: | :---: | ---: |
| `theorem` | 3.03 | 3.0 | [1.0, 4.0] | 11.0 |
| `lemma` | 3.17 | 2.0 | [0.0, 4.25] | 17.0 |
| `proposition` | 2.89 | 1.0 | [0.0, 4.0] | 20.0 |
| `corollary` | 0.64 | 0.0 | [0.0, 1.0] | 4.0 |
| `assumption` | 1.22 | 0.0 | [0.0, 2.0] | 14.0 |
| `definition` | 1.17 | 0.0 | [0.0, 2.0] | 7.0 |
| `remark` | 3.75 | 3.0 | [1.0, 5.0] | 14.0 |
| `algorithm` | 1.08 | 0.0 | [0.0, 1.25] | 12.0 |

## 4. Figure-Type Taxonomy & Proportions (7 Classes)

| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| Convergence / Error-Decay Curves (`convergence`) | 68 | **25.86%** | 188 | 23.95% |
| 2D/3D Field, Solution & Mesh Plots (`field_mesh`) | 64 | **24.33%** | 303 | 38.6% |
| Time-Evolution & Structure/Invariant Traces (`time_evolution`) | 11 | **4.18%** | 27 | 3.44% |
| Spectral, Conditioning & Linear-Algebra Diagnostics (`spectral_conditioning`) | 13 | **4.94%** | 44 | 5.61% |
| Cost, Efficiency & Scalability Plots (`cost_efficiency`) | 6 | **2.28%** | 16 | 2.04% |
| Statistical, Parametric & Ablation Plots (`statistical_ablation`) | 25 | **9.51%** | 65 | 8.28% |
| Schematic, Geometry & Algebraic Diagrams (`schematic_diagram`) | 28 | **10.65%** | 43 | 5.48% |
| Other / Unclassified (`other`) | 48 | **18.25%** | 99 | 12.61% |

- **LaTeX Figure Markup Split**: `includegraphics` = 213 (89.9%), `pgfplots` = 6 (2.5%), `tikz` = 18 (7.6%).

## 5. Table-Type Proportions (3 Classes)

| Table Type | Tables (Count) | Table Share (%) |
| :--- | ---: | ---: |
| Convergence / EOC Rate Tables (`convergence_eoc`) | 18 | **31.03%** |
| Solver Performance / Iteration / Runtime Tables (`performance_cost`) | 12 | **20.69%** |
| Problem / Method / Literature Comparison Tables (`comparison_summary`) | 13 | **22.41%** |
| Other / Unclassified (`other`) | 15 | **25.86%** |

## 6. Per-Paper Quantitative Breakdown

| ID | Year | Mode | Body Words | Abstract (w) | Intro (w / %) | Thms | Figs (Subpanels) | Tabs | Cap (w) | Title |
| :--- | ---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | :--- |
| `P1` | 2026 | `tex` | 7942 | 131 | 1182 (14.88%) | 37 | 8 (49) | 3 | 46.2 | Regularization for time-dependent inverse problem... |
| `P2` | 2025 | `tex` | 18807 | 213 | 0 (0.0%) | 25 | 11 (26) | 3 | 20.9 | A Guide to Stochastic Optimisation for Large-Scal... |
| `P3` | 2024 | `pdf` | 10202 | 221 | 955 (9.36%) | 0 | 18 (32) | 3 | 23.0 | Adaptive tempered reversible jump algorithm for B... |
| `P4` | 2026 | `tex` | 4077 | 153 | 1115 (27.35%) | 14 | 1 (1) | 0 | 20 | Sparse variational regularization with oversmooth... |
| `P5` | 2025 | `tex` | 5904 | 161 | 1617 (27.39%) | 20 | 3 (7) | 0 | 5.7 | Determining anomalies in a semilinear elliptic eq... |
| `P6` | 2024 | `tex` | 9502 | 180 | 1762 (18.54%) | 21 | 7 (18) | 5 | 32.1 | A structured L-BFGS method and its application to... |
| `P7` | 2026 | `tex` | 8141 | 199 | 1888 (23.19%) | 16 | 8 (8) | 0 | 25.4 | An inverse problem for fractional random walks on... |
| `P8` | 2025 | `tex` | 6313 | 158 | 1238 (19.61%) | 15 | 6 (24) | 1 | 13 | Stochastic gradient descent method with convex pe... |
| `P9` | 2024 | `tex` | 5357 | 178 | 953 (17.79%) | 16 | 13 (30) | 1 | 31.5 | Deep unfolding as iterative regularization for im... |
| `P10` | 2026 | `tex` | 10959 | 212 | 1640 (14.96%) | 22 | 12 (26) | 0 | 56.3 | Probabilistic Approach to Black-Box Binary Optimi... |
| `P11` | 2025 | `tex` | 6607 | 133 | 1096 (16.59%) | 24 | 12 (43) | 2 | 17.6 | Stochastic asymptotical regularization for nonlin... |
| `P12` | 2024 | `tex` | 5790 | 164 | 2085 (36.01%) | 15 | 0 (0) | 0 | 0.0 | Determining a parabolic system by boundary observ... |
| `P13` | 2026 | `tex` | 2691 | 102 | 487 (18.1%) | 8 | 3 (3) | 0 | 9 | A two-point phase recovering from holographic dat... |
| `P14` | 2025 | `tex` | 6018 | 241 | 3217 (53.46%) | 17 | 0 (0) | 0 | 0.0 | Non-radiating elastic sources in inhomogeneous el... |
| `P15` | 2024 | `tex` | 9614 | 234 | 1386 (14.42%) | 5 | 12 (37) | 0 | 26.6 | Optimal design of large-scale nonlinear Bayesian ... |
| `P16` | 2026 | `tex` | 5521 | 73 | 562 (10.18%) | 35 | 6 (6) | 0 | 32 | Recovery of the matrix potential of the one-dimen... |
| `P17` | 2025 | `tex` | 5093 | 106 | 1287 (25.27%) | 24 | 8 (23) | 2 | 21.7 | Accelerating Ill-conditioned Hankel Matrix Recove... |
| `P18` | 2024 | `tex` | 4802 | 194 | 611 (12.72%) | 6 | 9 (17) | 4 | 27.2 | Deep Unrolling Networks with Recurrent Momentum A... |
| `P19` | 2026 | `tex` | 5612 | 86 | 794 (14.15%) | 7 | 5 (17) | 0 | 37.2 | Convergence of generalized cross-validation with ... |
| `P20` | 2025 | `tex` | 8285 | 169 | 1145 (13.82%) | 3 | 14 (101) | 11 | 51.8 | MCMC-Net: Accelerating Markov Chain Monte Carlo w... |
| `P21` | 2024 | `tex` | 8737 | 175 | 2129 (24.37%) | 35 | 1 (1) | 0 | 9 | Stable determination of an impedance obstacle by ... |
| `P22` | 2026 | `tex` | 7008 | 283 | 894 (12.76%) | 3 | 14 (43) | 1 | 57.1 | Taylor Approximation Variance Reduction for Appro... |
| `P23` | 2025 | `tex` | 12214 | 172 | 2420 (19.81%) | 18 | 5 (19) | 1 | 26 | Global optimality conditions for sensor placement... |
| `P24` | 2024 | `tex` | 4210 | 92 | 1082 (25.7%) | 15 | 3 (19) | 0 | 24 | A novel Newton method for inverse elastic scatter... |
| `P25` | 2026 | `tex` | 7607 | 198 | 1264 (16.62%) | 2 | 10 (21) | 7 | 38.4 | Diff-ANO: Towards Fast High-Resolution Ultrasound... |
| `P26` | 2025 | `tex` | 4578 | 118 | 1448 (31.63%) | 13 | 6 (22) | 0 | 36.8 | An Inverse Source Problem for Semilinear Stochast... |
| `P27` | 2024 | `tex` | 9193 | 112 | 682 (7.42%) | 28 | 14 (15) | 2 | 43.2 | On Learning the Optimal Regularization Parameter ... |
| `P28` | 2026 | `tex` | 6533 | 161 | 1899 (29.07%) | 23 | 0 (0) | 0 | 0.0 | Inverse Random Source and Cauchy Problems for Sem... |
| `P29` | 2025 | `tex` | 3861 | 87 | 1465 (37.94%) | 9 | 10 (55) | 0 | 13.5 | An inverse Cauchy problem of a stochastic hyperbo... |
| `P30` | 2024 | `tex` | 11221 | 107 | 1949 (17.37%) | 39 | 11 (20) | 0 | 20.3 | Exact recovery of the support of piecewise consta... |
| `P31` | 2026 | `tex` | 10642 | 165 | 1279 (12.02%) | 34 | 7 (47) | 3 | 46.7 | Inertial Proximal Difference-of-Convex Algorithm ... |
| `P32` | 2025 | `tex` | 3368 | 91 | 398 (11.82%) | 4 | 12 (31) | 2 | 11.1 | On a quantitative partial imaging problem in vect... |
| `P33` | 2024 | `tex` | 6651 | 211 | 1178 (17.71%) | 7 | 5 (5) | 3 | 31.2 | Reconstruction of inhomogeneous media by an itera... |
| `P34` | 2026 | `tex` | 5586 | 174 | 1749 (31.31%) | 10 | 5 (10) | 4 | 27.7 | Why the noise model matters: A performance gap in... |
| `P35` | 2025 | `tex` | 3608 | 160 | 708 (19.62%) | 13 | 3 (8) | 0 | 18.7 | Uncertainty quantification for electrical impedan... |
| `P36` | 2024 | `tex` | 7988 | 97 | 0 (0.0%) | 27 | 1 (1) | 0 | 41 | Bi-level iterative regularization for inverse pro... |
