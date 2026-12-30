# Quantitative Literature Profile: Journal of Computational Physics (JCP), 2024–2026

- **Cohort size**: 36 papers (`tex=36`, `pdf_only=0`)
- **Total visual assets**: 618 figures (1606 subpanels; 51.1% multi-panel) and 111 tables
- **Figure classification provenance**: 3.6% visually verified (`visual_verified`), remainder LaTeX/caption heuristic
- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **0.0%** | Zero-figure papers = **0.0%** | Main Theorem previewed in Intro = **2.8%** | Appendix present = **69.4%**

## Scope and use

See the [DOI and version register](jcp-sources.md) for the selection,
citation intervals, exclusions and historical references. The study includes
12 open author manuscripts per publication year, selected for within-year
citations and coverage of numerical methods. Computational learning and
fluid simulations are prominent. The [18 revision pairs](../../jcp-referee/references/jcp-evidence-2024-2026.md)
are a subset. Keep their S identifiers distinct from the P series.

These statistics describe TeX author versions. Class files, macros, appended
material, section naming and multiple captions within one float affect counts.
The profiler estimates prose and panel numbers. A zero from an unmatched
heading or environment requires manual checking. This single-reader study
visually checked 22 figures and 8 tables on rendered PDF pages across 15 papers.
The rest use automatic classification. Count a figure once by its primary
class and use separate panel classes for mixed figures. A rendered page can
contain several figures. Full visual coverage cannot be inferred.

### What to learn from the sample

- P1, Fig. 22, p. 32 separates temperature and gradient error. If the
  conclusion concerns a derived flux, measure the derivative or flux itself.
- P7, Tables 3–4, p. 22 separates cumulative training costs from a
  fixed-data comparison. P15, Fig. 10, p. 26 compares accuracy and
  complexity across four tasks. Define the workload and units before
  reporting speedup.
- P11, Figs. 1 and 3, pp. 8 and 21 connects the coupling diagram to
  velocity and stress profiles with reference markers. Identify precisely
  which quantities the interface transfers.
- P17, Table 1 and Fig. 15, pp. 13 and 27 connects filter compatibility to
  divergence histories. Pair an operator property with a diagnostic that
  would reveal its failure.
- P21, Fig. 3 and Table 2, p. 20 distinguishes long-time constraint
  behavior from observed order. P22, Figs. 3 and 6, pp. 17 and 21 vary
  the time step and marker spacing separately for different error measures.

Use [jcp-study](../SKILL.md) for a closer comparison by regime. The
[aggregate JSON](jcp-baseline-2024-2026.json) works with `--baseline`.
The data cannot establish editorial requirements or prescribed word counts.

## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)

| Metric | Mean | Median | IQR (P25–P75) | Min–Max |
| :--- | ---: | ---: | :---: | :---: |
| Total Body Words (prose) | 8983.58 | **9022.0** | [6379.25, 11288.75] | [2902.0, 20950.0] |
| PDF Pages | 36.94 | **37.0** | [28.0, 44.25] | [18.0, 63.0] |
| Abstract Words | 213.92 | **209.5** | [176.75, 245.0] | [61.0, 357.0] |
| Abstract Sentences | 8.72 | **8.0** | [7.0, 10.25] | [3.0, 16.0] |
| Introduction Words | 1302.44 | **1185.0** | [892.25, 1560.0] | [506.0, 3120.0] |
| Introduction Share (%) | 16.47 | **17.23** | [10.81, 22.03] | [4.47, 29.49] |
| Introduction Citations | 42.67 | **36.0** | [29.75, 50.75] | [12.0, 95.0] |
| Top-Level Sections | 8.69 | **8.0** | [6.0, 10.0] | [5.0, 18.0] |
| Theorem-Like Statements / Paper | 3.94 | **0.0** | [0.0, 5.25] | [0.0, 26.0] |
| Theorem Density (per 1k words) | 0.55 | **0.0** | [0.0, 0.57] | [0.0, 3.42] |
| Numbered Display Equations | 48.28 | **44.0** | [25.25, 70.0] | [4.0, 154.0] |
| Total Unique Citations | 68.42 | **69.5** | [46.75, 85.25] | [22.0, 157.0] |
| Theory / Numerics Word Ratio | 0.5 | **0.0** | [0.0, 0.51] | [0.0, 2.85] |
| Figures / Paper (all papers) | 17.17 | **15.0** | [9.0, 23.5] | [4.0, 39.0] |
| Figures / Paper (papers w/ figs > 0) | 17.17 | **15.0** | [9.0, 23.5] | [4.0, 39.0] |
| Subpanels / Figure | 2.5 | **2.29** | [1.48, 2.91] | [1.0, 6.85] |
| Tables / Paper | 3.08 | **2.5** | [0.0, 5.0] | [0.0, 11.0] |
| Caption Length (words) | 36.3 | **35.65** | [24.0, 46.4] | [10.4, 83.3] |
| Caption Est. Print Lines (~88 ch/line) | 3.54 | **3.5** | [2.46, 4.33] | [1.5, 7.0] |

## 2. Section-by-Section Word Budget & Share (%)

| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Introduction | 1302.44 | 1185.0 | 16.47% | **17.23%** | [10.81%, 22.03%] |
| Preliminaries / Model / Notation | 754.89 | 52.5 | 8.91% | **0.99%** | [0.0%, 14.2%] |
| Method / Discretization / Algorithm | 1114.97 | 1105.0 | 12.33% | **9.04%** | [0.0%, 21.03%] |
| Theoretical Analysis & Proofs | 644.97 | 0.0 | 7.98% | **0.0%** | [0.0%, 9.38%] |
| Numerical Experiments | 1879.17 | 1555.0 | 22.4% | **20.82%** | [0.0%, 33.84%] |
| Conclusion / Discussion | 887.08 | 481.5 | 10.05% | **5.03%** | [3.21%, 8.75%] |
| Appendix | 798.47 | 299.5 | 6.6% | **3.74%** | [0.0%, 9.01%] |
| Other Body Sections | 1601.58 | 185.0 | 15.26% | **1.76%** | [0.75%, 21.29%] |

## 3. Mathematical Apparatus Breakdown (Per Paper)

| Environment | Mean | Median | IQR (P25–P75) | Max |
| :--- | ---: | ---: | :---: | ---: |
| `theorem` | 1.14 | 0.0 | [0.0, 1.0] | 9.0 |
| `lemma` | 0.61 | 0.0 | [0.0, 0.0] | 7.0 |
| `proposition` | 0.61 | 0.0 | [0.0, 0.0] | 6.0 |
| `corollary` | 0.06 | 0.0 | [0.0, 0.0] | 1.0 |
| `assumption` | 0.11 | 0.0 | [0.0, 0.0] | 4.0 |
| `definition` | 0.14 | 0.0 | [0.0, 0.0] | 3.0 |
| `remark` | 1.06 | 0.0 | [0.0, 0.25] | 9.0 |
| `algorithm` | 0.22 | 0.0 | [0.0, 0.0] | 2.0 |

## 4. Figure-Type Taxonomy & Proportions (7 Classes)

| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| Convergence / Error-Decay Curves (`convergence`) | 113 | **18.28%** | 333 | 20.73% |
| 2D/3D Field, Solution & Mesh Plots (`field_mesh`) | 154 | **24.92%** | 382 | 23.79% |
| Time-Evolution & Structure/Invariant Traces (`time_evolution`) | 177 | **28.64%** | 511 | 31.82% |
| Spectral, Conditioning & Linear-Algebra Diagnostics (`spectral_conditioning`) | 31 | **5.02%** | 96 | 5.98% |
| Cost, Efficiency & Scalability Plots (`cost_efficiency`) | 7 | **1.13%** | 13 | 0.81% |
| Statistical, Parametric & Ablation Plots (`statistical_ablation`) | 16 | **2.59%** | 27 | 1.68% |
| Schematic, Geometry & Algebraic Diagrams (`schematic_diagram`) | 70 | **11.33%** | 100 | 6.23% |
| Other / Unclassified (`other`) | 50 | **8.09%** | 144 | 8.97% |

- **LaTeX Figure Markup Split**: `includegraphics` = 587 (98.8%), `pgfplots` = 1 (0.2%), `tikz` = 6 (1.0%).

## 5. Table-Type Proportions (3 Classes)

| Table Type | Tables (Count) | Table Share (%) |
| :--- | ---: | ---: |
| Convergence / EOC Rate Tables (`convergence_eoc`) | 40 | **36.04%** |
| Solver Performance / Iteration / Runtime Tables (`performance_cost`) | 21 | **18.92%** |
| Problem / Method / Literature Comparison Tables (`comparison_summary`) | 11 | **9.91%** |
| Other / Unclassified (`other`) | 39 | **35.14%** |

## 6. Per-Paper Quantitative Breakdown

| ID | Year | Mode | Body Words | Abstract (w) | Intro (w / %) | Thms | Figs (Subpanels) | Tabs | Cap (w) | Title |
| :--- | ---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | :--- |
| `P1` | 2026 | `tex` | 11696 | 336 | 1278 (10.93%) | 0 | 25 (66) | 10 | 42.8 | Fusion-DeepONet: A Data-Efficient Neural Operator... |
| `P2` | 2025 | `tex` | 9374 | 154 | 1122 (11.97%) | 0 | 25 (26) | 5 | 45.4 | Unveiling the optimization process of Physics Inf... |
| `P3` | 2024 | `tex` | 4922 | 224 | 1063 (21.6%) | 1 | 14 (14) | 5 | 13.9 | NAS-PINN: Neural architecture search-guided physi... |
| `P4` | 2026 | `tex` | 4077 | 155 | 762 (18.69%) | 13 | 15 (45) | 0 | 29.7 | A robust and stable phase field method for struct... |
| `P5` | 2025 | `tex` | 9143 | 288 | 937 (10.25%) | 0 | 30 (49) | 11 | 42.8 | Multiple-Input Fourier Neural Operator (MIFNO) fo... |
| `P6` | 2024 | `tex` | 10278 | 220 | 1756 (17.09%) | 0 | 21 (46) | 5 | 16.9 | A graph convolutional autoencoder approach to mod... |
| `P7` | 2026 | `tex` | 12465 | 223 | 884 (7.09%) | 0 | 19 (94) | 8 | 53.5 | Active operator learning with predictive uncertai... |
| `P8` | 2025 | `tex` | 9148 | 181 | 2141 (23.4%) | 16 | 4 (6) | 2 | 32.7 | Error Analysis of Kernel/GP Methods for Nonlinear... |
| `P9` | 2024 | `tex` | 6751 | 226 | 1453 (21.52%) | 0 | 5 (5) | 1 | 83.3 | Koopman neural operator as a mesh-free solver of ... |
| `P10` | 2026 | `tex` | 13467 | 357 | 1133 (8.41%) | 0 | 33 (226) | 5 | 46.3 | Uncertainty quantification and stability of neura... |
| `P11` | 2025 | `tex` | 5703 | 195 | 1438 (25.21%) | 0 | 7 (19) | 1 | 39.8 | A DSMC-CFD coupling method using surrogate modell... |
| `P12` | 2024 | `tex` | 8011 | 206 | 1458 (18.2%) | 1 | 13 (35) | 0 | 62.4 | Neural Galerkin Schemes with Active Learning for ... |
| `P13` | 2026 | `tex` | 8901 | 245 | 1597 (17.94%) | 0 | 15 (21) | 7 | 47.9 | Effects of lower floating-point precision on scal... |
| `P14` | 2025 | `tex` | 8732 | 300 | 2049 (23.47%) | 0 | 15 (30) | 5 | 30.6 | Space-dependent Aggregation of Stochastic Data-dr... |
| `P15` | 2024 | `tex` | 10579 | 184 | 3120 (29.49%) | 18 | 10 (41) | 4 | 22.5 | Kernel Methods are Competitive for Operator Learning |
| `P16` | 2026 | `tex` | 13745 | 203 | 895 (6.51%) | 0 | 26 (40) | 5 | 47.5 | PICT -- A Differentiable, GPU-Accelerated Multi-B... |
| `P17` | 2025 | `tex` | 13720 | 144 | 1307 (9.53%) | 0 | 23 (52) | 5 | 35.4 | Discretize first, filter next: learning divergenc... |
| `P18` | 2024 | `tex` | 9278 | 227 | 2503 (26.98%) | 5 | 9 (22) | 1 | 46.7 | Derivative-Informed Neural Operator: An Efficient... |
| `P19` | 2026 | `tex` | 3492 | 72 | 965 (27.63%) | 10 | 6 (29) | 0 | 11 | On a class of higher-order length preserving and ... |
| `P20` | 2025 | `tex` | 2902 | 173 | 854 (29.43%) | 0 | 15 (36) | 6 | 12.1 | Multicontinuum homogenization in perforated domains |
| `P21` | 2024 | `tex` | 11061 | 309 | 1559 (14.09%) | 0 | 15 (51) | 3 | 46.2 | A well-balanced discontinuous Galerkin method for... |
| `P22` | 2026 | `tex` | 12095 | 319 | 1702 (14.07%) | 2 | 17 (39) | 1 | 35.9 | Composite B-Spline Regularized Delta Functions fo... |
| `P23` | 2025 | `tex` | 6394 | 201 | 1205 (18.85%) | 1 | 23 (91) | 0 | 16.4 | A thermodynamically consistent and conservative d... |
| `P24` | 2024 | `tex` | 3750 | 213 | 874 (23.31%) | 0 | 5 (13) | 2 | 10.4 | Multicontinuum homogenization. General theory and... |
| `P25` | 2026 | `tex` | 6484 | 176 | 872 (13.45%) | 0 | 26 (75) | 4 | 32.2 | Unified gas-kinetic scheme for reactive flow with... |
| `P26` | 2025 | `tex` | 14354 | 245 | 642 (4.47%) | 0 | 39 (79) | 6 | 24.6 | Preventing mass loss in the standard level set me... |
| `P27` | 2024 | `tex` | 7784 | 229 | 963 (12.37%) | 0 | 21 (48) | 0 | 57.4 | Sensitivity analysis of wall-modeled large-eddy s... |
| `P28` | 2026 | `tex` | 6005 | 160 | 881 (14.67%) | 1 | 9 (9) | 0 | 34.7 | Interpolatory dynamical low-rank approximation fo... |
| `P29` | 2025 | `tex` | 6335 | 61 | 1101 (17.38%) | 6 | 13 (44) | 0 | 16.5 | The Onsager principle and structure preserving nu... |
| `P30` | 2024 | `tex` | 9357 | 97 | 506 (5.41%) | 0 | 14 (16) | 3 | 59.1 | A $4^{\rm th}$-order accurate finite volume metho... |
| `P31` | 2026 | `tex` | 7606 | 177 | 1333 (17.53%) | 26 | 19 (99) | 5 | 20.8 | High-order nonuniform time-stepping and MBP-prese... |
| `P32` | 2025 | `tex` | 20950 | 238 | 1256 (6.0%) | 0 | 36 (36) | 0 | 64.0 | REMIX SPH -- improving mixing in smoothed particl... |
| `P33` | 2024 | `tex` | 4796 | 186 | 883 (18.41%) | 7 | 8 (12) | 0 | 24.9 | Second-order, Positive, and Unconditional Energy ... |
| `P34` | 2026 | `tex` | 6692 | 301 | 1563 (23.36%) | 2 | 7 (7) | 1 | 36 | Entropy stable high-order discontinuous Galerkin ... |
| `P35` | 2025 | `tex` | 11153 | 190 | 1165 (10.45%) | 25 | 7 (10) | 0 | 40.1 | Fast Algorithm for Quasi-2D Coulomb Systems |
| `P36` | 2024 | `tex` | 12209 | 286 | 1668 (13.66%) | 8 | 29 (75) | 0 | 24.5 | Fully well-balanced entropy controlled discontinu... |
