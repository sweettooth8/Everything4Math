# SINUM 2024–2026 Tier-1 Quantitative Baseline (Vol. 62–64, 36 Verified Papers)

Empirically mined and profiled across **36 confirmed published/accepted *SIAM
Journal on Numerical Analysis* (SINUM) papers** stratified evenly across
**2024 (Vol. 62: 12), 2025 (Vol. 63: 12), and 2026 (Vol. 64: 12)** (`34` full
LaTeX `.tex` sources + `2` PDF-only fallbacks; **169 figures, 393 subpanels,
37 tables**). Includes a visually verified multimodal calibration subsample
(8 figures + 2 tables directly audited from rendered PDF PNGs across `P1, P4,
P5, P9, P10, P11`, confirming `pgfplots`/MATLAB log-log convergence curves,
slope triangles, inline segment EOC tags, and booktabs EOC tables).

> **How `sinum-study` uses this baseline**: Pass
> `references/sinum-baseline-2024-2026.json` to
> `quant_profile_corpus.py --baseline` whenever profiling a Tier-2 subfield
> cohort so every subfield report automatically highlights **Subfield vs.
> SINUM-Wide Deltas** alongside IQR (`P25–P75`) diagnostic bands.

---

- **Cohort size**: 36 papers (`tex=34`, `pdf_only=2`)
- **Total visual assets**: 169 figures (393 subpanels; 69.2% multi-panel) and 37 tables
- **Figure classification provenance**: 4.7% visually verified (`visual_verified`), remainder LaTeX/caption heuristic
- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **0.0%** | Zero-figure papers = **5.6%** | Main Theorem previewed in Intro = **8.3%** | Appendix present = **19.4%**

## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)

| Metric | Mean | Median | IQR (P25–P75) | Min–Max |
| :--- | ---: | ---: | :---: | :---: |
| Total Body Words (prose) | 5978.94 | **5771.0** | [4942.75, 6734.75] | [2834.0, 9597.0] |
| PDF Pages | 25.92 | **25.0** | [23.0, 28.0] | [15.0, 49.0] |
| Abstract Words | 137.14 | **128.0** | [89.25, 169.25] | [60.0, 247.0] |
| Abstract Sentences | 5.69 | **5.5** | [4.0, 7.25] | [1.0, 11.0] |
| Introduction Words | 1160.47 | **1143.5** | [854.25, 1419.0] | [474.0, 1990.0] |
| Introduction Share (%) | 19.96 | **17.5** | [15.27, 23.8] | [9.52, 38.37] |
| Introduction Citations | 25.33 | **24.0** | [15.75, 35.5] | [2.0, 55.0] |
| Top-Level Sections | 6.69 | **6.5** | [6.0, 7.25] | [4.0, 11.0] |
| Theorem-Like Statements / Paper | 19.83 | **18.0** | [13.5, 25.25] | [6.0, 38.0] |
| Theorem Density (per 1k words) | 3.37 | **3.23** | [2.48, 3.85] | [1.48, 8.11] |
| Numbered Display Equations | 56.59 | **50.5** | [37.0, 62.5] | [2.0, 153.0] |
| Total Unique Citations | 39.92 | **40.5** | [27.75, 46.5] | [10.0, 87.0] |
| Theory / Numerics Word Ratio | 3.02 | **1.81** | [1.03, 3.71] | [0.0, 15.23] |
| Figures / Paper (all papers) | 4.69 | **4.0** | [2.0, 6.25] | [0.0, 17.0] |
| Figures / Paper (papers w/ figs > 0) | 4.97 | **4.0** | [3.0, 6.75] | [1.0, 17.0] |
| Subpanels / Figure | 2.3 | **2.0** | [1.27, 2.86] | [1.0, 8.0] |
| Tables / Paper | 1.03 | **0.0** | [0.0, 1.25] | [0.0, 6.0] |
| Caption Length (words) | 28.2 | **22.0** | [15.1, 36.6] | [4.8, 119.2] |
| Caption Est. Print Lines (~88 ch/line) | 3.01 | **2.6** | [1.83, 3.53] | [1.0, 11.0] |

## 2. Section-by-Section Word Budget & Share (%)

| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Introduction | 1160.47 | 1143.5 | 19.96% | **17.5%** | [15.27%, 23.8%] |
| Preliminaries / Model / Notation | 469.44 | 198.0 | 7.58% | **2.43%** | [0.0%, 14.98%] |
| Method / Discretization / Algorithm | 760.39 | 490.5 | 13.31% | **8.36%** | [0.0%, 22.49%] |
| Theoretical Analysis & Proofs | 2072.72 | 1892.0 | 34.17% | **33.28%** | [23.4%, 48.55%] |
| Numerical Experiments | 1036.42 | 849.0 | 17.49% | **16.11%** | [8.42%, 24.91%] |
| Conclusion / Discussion | 204.44 | 99.5 | 3.38% | **1.33%** | [0.0%, 4.59%] |
| Appendix | 132.94 | 0.0 | 1.9% | **0.0%** | [0.0%, 0.0%] |
| Other Body Sections | 142.11 | 8.5 | 2.21% | **0.14%** | [0.0%, 0.99%] |

## 3. Mathematical Apparatus Breakdown (Per Paper)

| Environment | Mean | Median | IQR (P25–P75) | Max |
| :--- | ---: | ---: | :---: | ---: |
| `theorem` | 4.44 | 4.0 | [2.0, 6.0] | 13.0 |
| `lemma` | 5.06 | 5.0 | [2.0, 7.0] | 17.0 |
| `proposition` | 1.44 | 0.0 | [0.0, 2.25] | 8.0 |
| `corollary` | 1.14 | 1.0 | [0.0, 1.25] | 9.0 |
| `assumption` | 0.61 | 0.0 | [0.0, 0.0] | 7.0 |
| `definition` | 1.33 | 0.0 | [0.0, 2.0] | 11.0 |
| `remark` | 5.25 | 4.0 | [1.75, 8.25] | 14.0 |
| `algorithm` | 0.56 | 0.0 | [0.0, 0.0] | 6.0 |

## 4. Figure-Type Taxonomy & Proportions (7 Classes)

| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| Convergence / Error-Decay Curves (`convergence`) | 105 | **62.13%** | 250 | 63.61% |
| 2D/3D Field, Solution & Mesh Plots (`field_mesh`) | 15 | **8.88%** | 37 | 9.41% |
| Time-Evolution & Structure/Invariant Traces (`time_evolution`) | 15 | **8.88%** | 39 | 9.92% |
| Spectral, Conditioning & Linear-Algebra Diagnostics (`spectral_conditioning`) | 13 | **7.69%** | 30 | 7.63% |
| Cost, Efficiency & Scalability Plots (`cost_efficiency`) | 4 | **2.37%** | 7 | 1.78% |
| Statistical, Parametric & Ablation Plots (`statistical_ablation`) | 3 | **1.78%** | 6 | 1.53% |
| Schematic, Geometry & Algebraic Diagrams (`schematic_diagram`) | 8 | **4.73%** | 16 | 4.07% |
| Other / Unclassified (`other`) | 6 | **3.55%** | 8 | 2.04% |

- **LaTeX Figure Markup Split**: `includegraphics` = 144 (87.8%), `pgfplots` = 15 (9.1%), `tikz` = 5 (3.0%).

## 5. Table-Type Proportions (3 Classes)

| Table Type | Tables (Count) | Table Share (%) |
| :--- | ---: | ---: |
| Convergence / EOC Rate Tables (`convergence_eoc`) | 25 | **67.57%** |
| Solver Performance / Iteration / Runtime Tables (`performance_cost`) | 5 | **13.51%** |
| Problem / Method / Literature Comparison Tables (`comparison_summary`) | 3 | **8.11%** |
| Other / Unclassified (`other`) | 4 | **10.81%** |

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
| `P8` | 2025 | `tex` | 6355 | 83 | 1543 (24.28%) | 18 | 1 (2) | 0 | 41 | Boundary-value problems of functional differentia... |
| `P9` | 2024 | `tex` | 7487 | 228 | 1211 (16.17%) | 26 | 10 (23) | 3 | 14.8 | A priori error estimates of a diffusion equation ... |
| `P10` | 2026 | `tex` | 4684 | 64 | 586 (12.51%) | 38 | 7 (29) | 2 | 30.6 | Theory and internal structure of ADER-DG method f... |
| `P11` | 2025 | `tex` | 5390 | 60 | 1676 (31.09%) | 11 | 4 (4) | 1 | 4.8 | Space-time FEM-BEM couplings for parabolic transm... |
| `P12` | 2024 | `tex` | 5780 | 212 | 1760 (30.45%) | 14 | 0 (0) | 1 | 67 | How sharp are error bounds? --lower bounds on qua... |
| `P13` | 2026 | `tex` | 5762 | 73 | 749 (13.0%) | 12 | 3 (7) | 4 | 35 | Robust stability and preconditioning of Darcy-For... |
| `P14` | 2025 | `tex` | 5735 | 148 | 1215 (21.19%) | 20 | 3 (5) | 0 | 35.3 | Sensitivity of ODE Solutions and Quantities of In... |
| `P15` | 2024 | `pdf` | 7950 | 155 | 1258 (15.82%) | 23 | 1 (1) | 1 | 29 | Contraction and Convergence Rates for Discretized... |
| `P16` | 2026 | `tex` | 7583 | 159 | 1171 (15.44%) | 24 | 4 (4) | 0 | 119.2 | Support Graph Preconditioners for Off-Lattice Cel... |
| `P17` | 2025 | `tex` | 4274 | 156 | 474 (11.09%) | 14 | 5 (19) | 0 | 17.4 | Numerical approximation of bi-harmonic wave maps ... |
| `P18` | 2024 | `tex` | 4909 | 130 | 799 (16.28%) | 17 | 9 (30) | 2 | 14 | On a new class of BDF and IMEX schemes for parabo... |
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
