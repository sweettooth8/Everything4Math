# Quantitative Literature Profile: Mathematics of Computation (Math. Comp.), 2024–2026, numerical analysis

- **Cohort size**: 36 papers (`tex=36`, `pdf_only=0`)
- **Total visual assets**: 224 figures (438 subpanels; 51.8% multi-panel) and 37 tables
- **Figure classification provenance**: 8.5% visually verified (`visual_verified`), remainder LaTeX/caption heuristic
- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **8.3%** | Zero-figure papers = **8.3%** | Main Theorem previewed in Intro = **13.9%** | Appendix present = **33.3%**

## Scope and measurement

This numerical analysis sample includes 12 articles per issue year from
volumes 93, 94 and 95. Each arXiv manuscript was matched to a
[Crossref journal record](https://api.crossref.org/journals/0025-5718/works)
by DOI or title. The table below links the exact versions and records.
The year follows the journal volume. Online dates, arXiv dates and the
historical years in the [revision cohort](../../math-comp-referee/references/math-comp-evidence-2024-2026.md)
can differ. Thirteen versions occur in both samples. Use arXiv IDs to join them.

The availability of public TeX sources and the choice of topics affect the
sample. Treat distributions as descriptive. Preprint lengths and caption
layouts depend on document class. The profiler estimates prose and classifies
section headings, theorem environments and visual material heuristically.
Core introduction statistics exclude missing introductions.
Check unexpected zero counts against the source for unrecognized macros.
The pure-theory flag uses detected figures, tables and numerical sections.

One reader checked 19 of 224 figures and 7 of 37 tables against rendered
pages, including mixed panel layouts, diagrams and error tables. Other
classifications are automatic. P18 triggered PDF resource warnings in Poppler.
Its text and the geometry on page 5 were readable. For an exact rerun use
the archived manifest order and `fig_annotations_visual_sample.json` with
[the shared profiler](../../math-literature-co-study/scripts/quant_profile_corpus.py).
The [aggregate JSON](math-comp-baseline-2024-2026.json) supports draft comparisons.

## Reading examples

- P1, p. 28 and P13, p. 19 separate two issues in splitting methods.
  P1 plots spatial and temporal error separately. P13 varies initial
  regularity in a time-step study. Identify which variable a rate quantifies.
- P7, pp. 20–21 pairs field snapshots with energy and mass traces and a
  refinement table. Check conservation with the diagnostic for the invariant.
- P28, p. 8 uses a singular vertex to explain a construction. A diagram can
  be part of the mathematical argument in a paper without numerical tests.
- P31, pp. 3 and 12 compares function spaces and target errors before
  comparing quadrature curves. P35, pp. 26 and 28 separates total and
  component errors. Check whether the same norm and data are used throughout.

## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)

| Metric | Mean | Median | IQR (P25–P75) | Min–Max |
| :--- | ---: | ---: | :---: | :---: |
| Total Body Words (prose) | 7852.92 | **7038.0** | [5190.5, 9679.5] | [3766.0, 22839.0] |
| PDF Pages | 32.97 | **31.0** | [26.75, 38.0] | [17.0, 87.0] |
| Abstract Words | 134.53 | **127.0** | [96.0, 169.5] | [60.0, 261.0] |
| Abstract Sentences | 5.53 | **5.0** | [4.0, 6.0] | [2.0, 12.0] |
| Introduction Words | 1366.5 | **1144.0** | [890.25, 1345.5] | [622.0, 5741.0] |
| Introduction Share (%) | 18.21 | **16.32** | [13.74, 22.91] | [6.16, 39.22] |
| Introduction Citations | 25.28 | **24.5** | [17.5, 30.0] | [5.0, 70.0] |
| Top-Level Sections | 7.42 | **7.0** | [6.0, 9.0] | [4.0, 11.0] |
| Theorem-Like Statements / Paper | 23.17 | **22.0** | [14.0, 26.5] | [6.0, 59.0] |
| Theorem Density (per 1k words) | 3.14 | **3.15** | [2.37, 4.09] | [1.14, 5.65] |
| Numbered Display Equations | 72.03 | **63.5** | [43.5, 87.5] | [7.0, 189.0] |
| Total Unique Citations | 40.03 | **38.0** | [31.75, 47.0] | [17.0, 80.0] |
| Theory / Numerics Word Ratio | 3.57 | **2.05** | [1.3, 4.21] | [0.0, 19.27] |
| Figures / Paper (all papers) | 6.22 | **4.5** | [2.75, 9.25] | [0.0, 17.0] |
| Figures / Paper (papers w/ figs > 0) | 6.79 | **5.0** | [3.0, 10.0] | [1.0, 17.0] |
| Subpanels / Figure | 2.16 | **1.8** | [1.47, 2.6] | [1.0, 5.25] |
| Tables / Paper | 1.03 | **0.0** | [0.0, 1.25] | [0.0, 6.0] |
| Caption Length (words) | 30.08 | **24.5** | [15.6, 36.5] | [5.5, 81.3] |
| Caption Est. Print Lines (~88 ch/line) | 3.16 | **2.75** | [1.8, 4.18] | [1.0, 8.33] |

## 2. Section-by-Section Word Budget & Share (%)

| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Introduction | 1366.5 | 1144.0 | 18.21% | **16.32%** | [13.74%, 22.91%] |
| Preliminaries / Model / Notation | 602.92 | 0.0 | 7.12% | **0.0%** | [0.0%, 12.77%] |
| Method / Discretization / Algorithm | 1381.44 | 787.0 | 17.07% | **15.36%** | [0.0%, 24.51%] |
| Theoretical Analysis & Proofs | 2937.17 | 2325.5 | 36.38% | **35.11%** | [24.97%, 50.67%] |
| Numerical Experiments | 1047.81 | 912.0 | 13.99% | **11.75%** | [2.23%, 20.24%] |
| Conclusion / Discussion | 142.03 | 111.5 | 2.11% | **1.42%** | [0.0%, 3.12%] |
| Appendix | 232.08 | 0.0 | 3.37% | **0.0%** | [0.0%, 3.72%] |
| Other Body Sections | 142.97 | 24.0 | 1.75% | **0.3%** | [0.0%, 0.96%] |

## 3. Mathematical Apparatus Breakdown (Per Paper)

| Environment | Mean | Median | IQR (P25–P75) | Max |
| :--- | ---: | ---: | :---: | ---: |
| `theorem` | 3.78 | 3.0 | [2.0, 5.0] | 14.0 |
| `lemma` | 7.61 | 7.0 | [3.75, 10.0] | 23.0 |
| `proposition` | 2.75 | 2.0 | [0.0, 4.25] | 12.0 |
| `corollary` | 1.03 | 0.0 | [0.0, 2.0] | 7.0 |
| `assumption` | 0.67 | 0.0 | [0.0, 1.0] | 6.0 |
| `definition` | 1.83 | 0.0 | [0.0, 2.0] | 19.0 |
| `remark` | 5.19 | 4.0 | [2.0, 7.25] | 17.0 |
| `algorithm` | 0.31 | 0.0 | [0.0, 0.0] | 5.0 |

## 4. Figure-Type Taxonomy & Proportions (7 Classes)

| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| Convergence / Error-Decay Curves (`convergence`) | 72 | **32.14%** | 154 | 35.16% |
| 2D/3D Field, Solution & Mesh Plots (`field_mesh`) | 27 | **12.05%** | 56 | 12.79% |
| Time-Evolution & Structure/Invariant Traces (`time_evolution`) | 37 | **16.52%** | 91 | 20.78% |
| Spectral, Conditioning & Linear-Algebra Diagnostics (`spectral_conditioning`) | 12 | **5.36%** | 17 | 3.88% |
| Cost, Efficiency & Scalability Plots (`cost_efficiency`) | 3 | **1.34%** | 3 | 0.68% |
| Statistical, Parametric & Ablation Plots (`statistical_ablation`) | 0 | **0.0%** | 0 | 0.0% |
| Schematic, Geometry & Algebraic Diagrams (`schematic_diagram`) | 44 | **19.64%** | 56 | 12.79% |
| Other / Unclassified (`other`) | 29 | **12.95%** | 61 | 13.93% |

- **LaTeX Figure Markup Split**: `includegraphics` = 159 (76.4%), `pgfplots` = 16 (7.7%), `tikz` = 33 (15.9%).

## 5. Table-Type Proportions (3 Classes)

| Table Type | Tables (Count) | Table Share (%) |
| :--- | ---: | ---: |
| Convergence / EOC Rate Tables (`convergence_eoc`) | 26 | **70.27%** |
| Solver Performance / Iteration / Runtime Tables (`performance_cost`) | 1 | **2.7%** |
| Problem / Method / Literature Comparison Tables (`comparison_summary`) | 2 | **5.41%** |
| Other / Unclassified (`other`) | 8 | **21.62%** |

## 6. Per-Paper Quantitative Breakdown

| ID | Year | Mode | Body Words | Abstract (w) | Intro (w / %) | Thms | Figs (Subpanels) | Tabs | Cap (w) | Title |
| :--- | ---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | :--- |
| `P1` | 2024 | `tex` | 5132 | 216 | 1175 (22.9%) | 29 | 4 (8) | 0 | 20.8 | Error estimates of the time-splitting methods for... |
| `P2` | 2024 | `tex` | 8080 | 184 | 1344 (16.63%) | 14 | 9 (21) | 0 | 33.3 | Numerical analysis of a mixed-dimensional poromec... |
| `P3` | 2024 | `tex` | 4274 | 169 | 665 (15.56%) | 6 | 8 (27) | 0 | 24.9 | Gaussian quadrature rules for composite highly os... |
| `P4` | 2024 | `tex` | 7369 | 207 | 1165 (15.81%) | 23 | 12 (20) | 0 | 42.4 | Motion Detection in Diffraction Tomography by Com... |
| `P5` | 2024 | `tex` | 9903 | 169 | 1407 (14.21%) | 45 | 2 (4) | 3 | 24.4 | Regularity and numerical approximation of fractio... |
| `P6` | 2024 | `tex` | 14120 | 130 | 870 (6.16%) | 49 | 12 (13) | 0 | 11.5 | Computing eigenvalues of the Laplacian on rough d... |
| `P7` | 2024 | `tex` | 5362 | 261 | 1332 (24.84%) | 23 | 4 (21) | 1 | 11.6 | Convergence analysis of a positivity-preserving n... |
| `P8` | 2024 | `tex` | 12038 | 112 | 2365 (19.65%) | 25 | 6 (25) | 4 | 33.6 | From geodesic extrapolation to a variational BDF2... |
| `P9` | 2024 | `tex` | 8189 | 133 | 1309 (15.98%) | 37 | 0 (0) | 0 | 0.0 | Density convergence of a fully discrete finite di... |
| `P10` | 2024 | `tex` | 11917 | 80 | 4674 (39.22%) | 23 | 11 (15) | 0 | 36.5 | Tamed stability of finite difference schemes for ... |
| `P11` | 2024 | `tex` | 7169 | 92 | 897 (12.51%) | 30 | 0 (0) | 0 | 0.0 | Polynomial Approximation of Symmetric Functions |
| `P12` | 2024 | `tex` | 4373 | 63 | 700 (16.01%) | 20 | 8 (11) | 1 | 11.9 | Analysis of Weakly Symmetric Mixed Finite Element... |
| `P13` | 2025 | `tex` | 3766 | 77 | 1111 (29.5%) | 12 | 3 (6) | 0 | 15.3 | Filtered Lie-Trotter splitting for the "good" Bou... |
| `P14` | 2025 | `tex` | 11303 | 146 | 1089 (9.63%) | 14 | 8 (13) | 0 | 24 | Multiscale estimates for the condition number of ... |
| `P15` | 2025 | `tex` | 4202 | 77 | 972 (23.13%) | 19 | 4 (5) | 0 | 74.8 | Randomized Runge-Kutta-Nyström Methods for Unadju... |
| `P16` | 2025 | `tex` | 7265 | 181 | 684 (9.42%) | 18 | 17 (44) | 4 | 8.4 | Average energy dissipation rates of explicit expo... |
| `P17` | 2025 | `tex` | 5351 | 158 | 1228 (22.95%) | 17 | 5 (13) | 3 | 52.9 | Fully discretized Sobolev gradient flow for the G... |
| `P18` | 2025 | `tex` | 5662 | 111 | 1225 (21.64%) | 23 | 3 (3) | 0 | 8.7 | Optimal error bounds for the two point flux appro... |
| `P19` | 2025 | `tex` | 4304 | 83 | 1350 (31.37%) | 11 | 3 (14) | 3 | 33.3 | Quadratic constraint consistency in the projectio... |
| `P20` | 2025 | `tex` | 9083 | 60 | 1371 (15.09%) | 42 | 2 (3) | 0 | 24.5 | A New Div-Div-Conforming Symmetric Tensor Finite ... |
| `P21` | 2025 | `tex` | 4599 | 97 | 912 (19.83%) | 14 | 0 (0) | 0 | 0.0 | Analysis of the Taylor-Hood Surface Finite Elemen... |
| `P22` | 2025 | `tex` | 5293 | 124 | 782 (14.77%) | 13 | 4 (11) | 0 | 81.3 | A class of Discontinuous Galerkin methods for non... |
| `P23` | 2025 | `tex` | 10034 | 151 | 848 (8.45%) | 28 | 9 (10) | 2 | 25.3 | Analysis of divergence-preserving unfitted finite... |
| `P24` | 2025 | `tex` | 6061 | 98 | 622 (10.26%) | 22 | 1 (4) | 0 | 77 | Uniform accuracy of implicit-explicit Runge-Kutta... |
| `P25` | 2026 | `tex` | 5210 | 119 | 726 (13.93%) | 22 | 7 (11) | 0 | 17.9 | Convergence analysis of Hermite approximations fo... |
| `P26` | 2026 | `tex` | 10236 | 157 | 1487 (14.53%) | 40 | 10 (26) | 0 | 18.2 | Machine learning of continuous and discrete varia... |
| `P27` | 2026 | `tex` | 9144 | 175 | 1204 (13.17%) | 14 | 4 (4) | 0 | 42.2 | Quantum Realization of the Finite Element Method |
| `P28` | 2026 | `tex` | 5498 | 93 | 2093 (38.07%) | 22 | 4 (6) | 0 | 5.5 | The sharpness condition for constructing a finite... |
| `P29` | 2026 | `tex` | 6907 | 200 | 1257 (18.2%) | 9 | 15 (22) | 0 | 26.6 | A variational front-tracking method for multiphas... |
| `P30` | 2026 | `tex` | 22839 | 163 | 5741 (25.14%) | 26 | 14 (22) | 3 | 30.4 | Theory of shifts, shocks, and the intimate connec... |
| `P31` | 2026 | `tex` | 5080 | 178 | 906 (17.83%) | 15 | 2 (4) | 1 | 52 | Möbius-Transformed Trapezoidal Rule |
| `P32` | 2026 | `tex` | 9605 | 122 | 817 (8.51%) | 15 | 13 (21) | 6 | 17.6 | Towards a fully well-balanced and entropy-stable ... |
| `P33` | 2026 | `tex` | 3902 | 115 | 914 (23.42%) | 11 | 5 (9) | 0 | 15.6 | Quadrature rules for splines of high smoothness o... |
| `P34` | 2026 | `tex` | 5216 | 105 | 1055 (20.23%) | 21 | 1 (2) | 5 | 8 | A construction of canonical nonconforming finite ... |
| `P35` | 2026 | `tex` | 9068 | 171 | 1774 (19.56%) | 23 | 2 (7) | 0 | 66.5 | Near and full quasi-optimality of finite element ... |
| `P36` | 2026 | `tex` | 15151 | 66 | 1123 (7.41%) | 59 | 12 (13) | 1 | 15.7 | Grading of Triangulations Generated by Bisection |

## 7. Source register

| ID | Volume (issue) | arXiv version | DOI | Revision ID |
| --- | --- | --- | --- | --- |
| P1 | 93 (348) | [2301.02992v3](https://arxiv.org/abs/2301.02992v3) | [10.1090/mcom/3900](https://doi.org/10.1090/mcom/3900) | S9 |
| P2 | 93 (349) | [2201.09646v3](https://arxiv.org/abs/2201.09646v3) | [10.1090/mcom/3949](https://doi.org/10.1090/mcom/3949) | S12 |
| P3 | 93 (346) | [2112.14060v2](https://arxiv.org/abs/2112.14060v2) | [10.1090/mcom/3878](https://doi.org/10.1090/mcom/3878) | S18 |
| P4 | 93 (346) | [2209.08086v2](https://arxiv.org/abs/2209.08086v2) | [10.1090/mcom/3869](https://doi.org/10.1090/mcom/3869) | — |
| P5 | 93 (349) | [2302.03995v2](https://arxiv.org/abs/2302.03995v2) | [10.1090/mcom/3929](https://doi.org/10.1090/mcom/3929) | — |
| P6 | 93 (345) | [2104.09444v4](https://arxiv.org/abs/2104.09444v4) | [10.1090/mcom/3827](https://doi.org/10.1090/mcom/3827) | — |
| P7 | 93 (349) | [2303.11609v1](https://arxiv.org/abs/2303.11609v1) | [10.1090/mcom/3916](https://doi.org/10.1090/mcom/3916) | — |
| P8 | 93 (350) | [2209.14622v3](https://arxiv.org/abs/2209.14622v3) | [10.1090/mcom/3951](https://doi.org/10.1090/mcom/3951) | — |
| P9 | 93 (349) | [2203.00571v2](https://arxiv.org/abs/2203.00571v2) | [10.1090/mcom/3928](https://doi.org/10.1090/mcom/3928) | — |
| P10 | 93 (347) | [2304.02612v1](https://arxiv.org/abs/2304.02612v1) | [10.1090/mcom/3901](https://doi.org/10.1090/mcom/3901) | — |
| P11 | 93 (346) | [2109.14771v4](https://arxiv.org/abs/2109.14771v4) | [10.1090/mcom/3868](https://doi.org/10.1090/mcom/3868) | — |
| P12 | 93 (346) | [2206.14610v2](https://arxiv.org/abs/2206.14610v2) | [10.1090/mcom/3865](https://doi.org/10.1090/mcom/3865) | — |
| P13 | 94 (355) | [2402.11266v2](https://arxiv.org/abs/2402.11266v2) | [10.1090/mcom/4023](https://doi.org/10.1090/mcom/4023) | S8 |
| P14 | 94 (356) | [2308.00617v3](https://arxiv.org/abs/2308.00617v3) | [10.1090/mcom/4034](https://doi.org/10.1090/mcom/4034) | S15 |
| P15 | 94 (356) | [2310.07399v2](https://arxiv.org/abs/2310.07399v2) | [10.1090/mcom/4061](https://doi.org/10.1090/mcom/4061) | — |
| P16 | 94 (354) | [2404.14893v1](https://arxiv.org/abs/2404.14893v1) | [10.1090/mcom/4015](https://doi.org/10.1090/mcom/4015) | — |
| P17 | 94 (356) | [2403.06028v2](https://arxiv.org/abs/2403.06028v2) | [10.1090/mcom/4032](https://doi.org/10.1090/mcom/4032) | — |
| P18 | 94 (355) | [2405.16985v1](https://arxiv.org/abs/2405.16985v1) | [10.1090/mcom/4033](https://doi.org/10.1090/mcom/4033) | — |
| P19 | 94 (355) | [2310.00381v2](https://arxiv.org/abs/2310.00381v2) | [10.1090/mcom/4035](https://doi.org/10.1090/mcom/4035) | — |
| P20 | 94 (351) | [2305.11356v4](https://arxiv.org/abs/2305.11356v4) | [10.1090/mcom/3957](https://doi.org/10.1090/mcom/3957) | — |
| P21 | 94 (354) | [2401.03561v1](https://arxiv.org/abs/2401.03561v1) | [10.1090/mcom/4008](https://doi.org/10.1090/mcom/4008) | — |
| P22 | 94 (355) | [2308.12891v3](https://arxiv.org/abs/2308.12891v3) | [10.1090/mcom/4040](https://doi.org/10.1090/mcom/4040) | — |
| P23 | 94 (354) | [2306.12722v3](https://arxiv.org/abs/2306.12722v3) | [10.1090/mcom/4027](https://doi.org/10.1090/mcom/4027) | — |
| P24 | 94 (351) | [2306.08742v1](https://arxiv.org/abs/2306.08742v1) | [10.1090/mcom/3967](https://doi.org/10.1090/mcom/3967) | — |
| P25 | 95 (362) | [2312.07940v3](https://arxiv.org/abs/2312.07940v3) | [10.1090/mcom/4127](https://doi.org/10.1090/mcom/4127) | S1 |
| P26 | 95 (361) | [2404.19626v3](https://arxiv.org/abs/2404.19626v3) | [10.1090/mcom/4120](https://doi.org/10.1090/mcom/4120) | S4 |
| P27 | 95 (362) | [2403.19512v4](https://arxiv.org/abs/2403.19512v4) | [10.1090/mcom/4137](https://doi.org/10.1090/mcom/4137) | S5 |
| P28 | 95 (361) | [2407.03680v2](https://arxiv.org/abs/2407.03680v2) | [10.1090/mcom/4119](https://doi.org/10.1090/mcom/4119) | S7 |
| P29 | 95 (358) | [2407.18529v2](https://arxiv.org/abs/2407.18529v2) | [10.1090/mcom/4078](https://doi.org/10.1090/mcom/4078) | S10 |
| P30 | 95 (357) | [2306.06538v2](https://arxiv.org/abs/2306.06538v2) | [10.1090/mcom/4043](https://doi.org/10.1090/mcom/4043) | S13 |
| P31 | 95 (359) | [2407.13650v2](https://arxiv.org/abs/2407.13650v2) | [10.1090/mcom/4084](https://doi.org/10.1090/mcom/4084) | S16 |
| P32 | 95 (359) | [2406.15051v2](https://arxiv.org/abs/2406.15051v2) | [10.1090/mcom/4088](https://doi.org/10.1090/mcom/4088) | S17 |
| P33 | 95 (357) | [2412.06678v1](https://arxiv.org/abs/2412.06678v1) | [10.1090/mcom/4058](https://doi.org/10.1090/mcom/4058) | — |
| P34 | 95 (361) | [2409.06134v1](https://arxiv.org/abs/2409.06134v1) | [10.1090/mcom/4142](https://doi.org/10.1090/mcom/4142) | — |
| P35 | 95 (358) | [2402.00685v2](https://arxiv.org/abs/2402.00685v2) | [10.1090/mcom/4080](https://doi.org/10.1090/mcom/4080) | — |
| P36 | 95 (360) | [2305.05742v1](https://arxiv.org/abs/2305.05742v1) | [10.1090/mcom/4102](https://doi.org/10.1090/mcom/4102) | — |
