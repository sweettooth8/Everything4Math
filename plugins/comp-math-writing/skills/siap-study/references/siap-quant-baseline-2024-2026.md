# SIAP 2024–2026 reference sample

The sample uses 12 papers per year in volumes 84–86. Each version listed
below was matched by DOI or title against the [Crossref journal records](https://api.crossref.org/journals/0036-1399/works).
Publication years come from the journal. Counts refer to the archived
arXiv manuscripts. These open manuscripts form a purposive sample, with
inverse problems and several other areas represented. They do not estimate
the distribution of all SIAP articles or define submission requirements.

The profiler estimates prose, section roles, theorem environments and
figure panels from TeX. Custom macros, supplemental material and composite
images can affect these estimates. Visual checks covered 23 figures and
6 tables on rendered PDF pages. All other labels are heuristic. The mean
and median of subpanels per figure are calculated over paper-level averages
among articles with figures. Use the [JSON aggregate](siap-baseline-2024-2026.json)
with the same profiler for subfield comparisons.

## Reading examples

- For a formulation paper see P4, Fig. 1 (p. 7). The block diagram shows
  which equations are coupled before the analysis of the weak formulation.
- For an observational comparison see P2, Figs. 4–5 (p. 18). Separate the
  agreement in time traces from agreement in distributions.
- For a modeling paper see P8, Fig. 4 and Table 1 (p. 21). A landscape,
  its simplified geometry and an exit-time field communicate different
  steps of the argument.
- For inverse problems compare P20, Fig. 1.1 and Figs. 5.2–5.3 (pp. 2, 15).
  Check what is measured and what is reconstructed. P16 and P27 illustrate
  that a theoretical result may need no figure.

- **Cohort size**: 36 papers (`tex=36`, `pdf_only=0`)
- **Total visual assets**: 231 figures (591 subpanels; 50.2% multi-panel) and 27 tables
- **Figure classification provenance**: 10.0% visually verified (`visual_verified`), remainder LaTeX/caption heuristic
- **Structural prevalence**: Pure-theory (0 figs/tabs/numerics) = **5.6%** | Zero-figure papers = **5.6%** | Main Theorem previewed in Intro = **13.9%** | Appendix present = **44.4%**

## 1. Core Quantitative Benchmarks (Mean / Median / IQR P25–P75 / Range)

| Metric | Mean | Median | IQR (P25–P75) | Min–Max |
| :--- | ---: | ---: | :---: | :---: |
| Total Body Words (prose) | 6275.72 | **6173.5** | [4939.25, 7775.0] | [2727.0, 9202.0] |
| PDF Pages | 26.89 | **26.5** | [21.0, 31.25] | [10.0, 61.0] |
| Abstract Words | 147.33 | **139.0** | [113.0, 185.25] | [64.0, 260.0] |
| Abstract Sentences | 6.53 | **6.0** | [5.0, 8.0] | [3.0, 14.0] |
| Introduction Words | 1207.71 | **1109.0** | [817.0, 1217.5] | [414.0, 3174.0] |
| Introduction Share (%) | 19.43 | **15.23** | [12.89, 26.45] | [8.83, 38.71] |
| Introduction Citations | 31.06 | **31.0** | [21.0, 39.5] | [8.0, 71.0] |
| Top-Level Sections | 6.97 | **7.0** | [5.75, 8.0] | [4.0, 12.0] |
| Theorem-Like Statements / Paper | 10.31 | **7.0** | [2.0, 17.25] | [0.0, 35.0] |
| Theorem Density (per 1k words) | 1.6 | **1.49** | [0.35, 2.76] | [0.0, 4.41] |
| Numbered Display Equations | 45.42 | **41.0** | [23.25, 59.5] | [0.0, 125.0] |
| Total Unique Citations | 45.94 | **43.5** | [29.75, 59.25] | [16.0, 105.0] |
| Theory / Numerics Word Ratio | 1.74 | **0.5** | [0.0, 2.1] | [0.0, 9.91] |
| Figures / Paper (all papers) | 6.42 | **5.0** | [3.0, 10.0] | [0.0, 15.0] |
| Figures / Paper (papers w/ figs > 0) | 6.79 | **5.0** | [3.25, 10.0] | [1.0, 15.0] |
| Subpanels / Figure | 2.32 | **1.74** | [1.0, 2.95] | [1.0, 6.43] |
| Tables / Paper | 0.75 | **0.0** | [0.0, 0.0] | [0.0, 8.0] |
| Caption Length (words) | 43.36 | **33.2** | [17.75, 56.95] | [7.4, 159.5] |
| Caption Est. Print Lines (~88 ch/line) | 4.27 | **3.58** | [2.35, 4.95] | [1.08, 14.0] |

## 2. Section-by-Section Word Budget & Share (%)

| Section Functional Bucket | Mean Words | Median Words | Mean Share (%) | Median Share (%) | IQR Share (%) |
| :--- | ---: | ---: | ---: | ---: | :---: |
| Introduction | 1174.17 | 1107.5 | 18.89% | **15.22%** | [12.81%, 26.39%] |
| Preliminaries / Model / Notation | 493.19 | 0.0 | 8.16% | **0.0%** | [0.0%, 11.33%] |
| Method / Discretization / Algorithm | 298.14 | 0.0 | 5.07% | **0.0%** | [0.0%, 8.24%] |
| Theoretical Analysis & Proofs | 1947.14 | 1977.0 | 31.09% | **33.98%** | [10.56%, 51.06%] |
| Numerical Experiments | 884.03 | 460.5 | 13.79% | **8.77%** | [0.0%, 26.3%] |
| Conclusion / Discussion | 368.31 | 303.5 | 6.22% | **5.27%** | [2.77%, 9.11%] |
| Appendix | 342.39 | 0.0 | 4.9% | **0.0%** | [0.0%, 6.95%] |
| Other Body Sections | 768.36 | 219.5 | 11.88% | **3.71%** | [0.0%, 20.9%] |

## 3. Mathematical Apparatus Breakdown (Per Paper)

| Environment | Mean | Median | IQR (P25–P75) | Max |
| :--- | ---: | ---: | :---: | ---: |
| `theorem` | 1.81 | 2.0 | [0.0, 3.0] | 8.0 |
| `lemma` | 2.97 | 1.0 | [0.0, 4.5] | 13.0 |
| `proposition` | 1.61 | 0.0 | [0.0, 2.0] | 10.0 |
| `corollary` | 0.5 | 0.0 | [0.0, 1.0] | 4.0 |
| `assumption` | 0.22 | 0.0 | [0.0, 0.0] | 2.0 |
| `definition` | 0.75 | 0.0 | [0.0, 0.0] | 12.0 |
| `remark` | 2.17 | 1.0 | [0.0, 3.25] | 10.0 |
| `algorithm` | 0.28 | 0.0 | [0.0, 0.0] | 4.0 |

## 4. Figure-Type Taxonomy & Proportions (7 Classes)

| Figure Type | Figures (Count) | Figure Share (%) | Subpanels (Count) | Subpanel Share (%) |
| :--- | ---: | ---: | ---: | ---: |
| Convergence / Error-Decay Curves (`convergence`) | 27 | **11.69%** | 74 | 12.52% |
| 2D/3D Field, Solution & Mesh Plots (`field_mesh`) | 73 | **31.6%** | 279 | 47.21% |
| Time-Evolution & Structure/Invariant Traces (`time_evolution`) | 29 | **12.55%** | 46 | 7.78% |
| Spectral, Conditioning & Linear-Algebra Diagnostics (`spectral_conditioning`) | 10 | **4.33%** | 20 | 3.38% |
| Cost, Efficiency & Scalability Plots (`cost_efficiency`) | 3 | **1.3%** | 6 | 1.02% |
| Statistical, Parametric & Ablation Plots (`statistical_ablation`) | 15 | **6.49%** | 30 | 5.08% |
| Schematic, Geometry & Algebraic Diagrams (`schematic_diagram`) | 28 | **12.12%** | 41 | 6.94% |
| Other / Unclassified (`other`) | 46 | **19.91%** | 95 | 16.07% |

- **LaTeX Figure Markup Split**: `includegraphics` = 221 (95.7%), `pgfplots` = 5 (2.2%), `tikz` = 5 (2.2%).

## 5. Table-Type Proportions (3 Classes)

| Table Type | Tables (Count) | Table Share (%) |
| :--- | ---: | ---: |
| Convergence / EOC Rate Tables (`convergence_eoc`) | 3 | **11.11%** |
| Solver Performance / Iteration / Runtime Tables (`performance_cost`) | 4 | **14.81%** |
| Problem / Method / Literature Comparison Tables (`comparison_summary`) | 11 | **40.74%** |
| Other / Unclassified (`other`) | 9 | **33.33%** |

## 6. Per-Paper Quantitative Breakdown

| ID | Year | Mode | Body Words | Abstract (w) | Intro (w / %) | Thms | Figs (Subpanels) | Tabs | Cap (w) | Title |
| :--- | ---: | :---: | ---: | ---: | :---: | ---: | :---: | ---: | ---: | :--- |
| `P1` | 2026 | `tex` | 4096 | 64 | 414 (10.11%) | 0 | 10 (10) | 0 | 10.2 | Stability of oscillations in the spatially extend... |
| `P2` | 2025 | `tex` | 5880 | 115 | 813 (13.83%) | 14 | 5 (19) | 0 | 24.6 | Probabilistic modeling of car traffic accidents |
| `P3` | 2024 | `tex` | 9202 | 185 | 1192 (12.95%) | 0 | 6 (11) | 0 | 103.3 | Exact and approximate solutions for elastic inter... |
| `P4` | 2026 | `tex` | 5213 | 159 | 1672 (32.07%) | 23 | 1 (1) | 0 | 49 | Well-Posedness of the Linear Regularized 13-Momen... |
| `P5` | 2025 | `tex` | 8705 | 123 | 957 (10.99%) | 4 | 15 (20) | 2 | 42.4 | Geometry-based approximation of waves in complex ... |
| `P6` | 2024 | `tex` | 5332 | 186 | 811 (15.21%) | 2 | 5 (5) | 0 | 32.8 | Modelling of initially stressed solids: structure... |
| `P7` | 2026 | `tex` | 7368 | 97 | 1122 (15.23%) | 23 | 3 (5) | 0 | 16.7 | The extended adjoint state and nonlinearity in co... |
| `P8` | 2025 | `tex` | 8452 | 213 | 1085 (12.84%) | 2 | 4 (7) | 1 | 125.4 | Mean First Passage Times for Transport Equations |
| `P9` | 2024 | `tex` | 4175 | 146 | 1109 (26.56%) | 6 | 2 (2) | 0 | 17 | Bounding the approach to oligarchy in a variant o... |
| `P10` | 2026 | `tex` | 7493 | 149 | 946 (12.63%) | 4 | 7 (12) | 2 | 43.6 | Pattern formation of bulk-surface reaction-diffus... |
| `P11` | 2025 | `tex` | 7883 | 124 | 1679 (21.3%) | 12 | 4 (15) | 1 | 59.6 | Reconstruction Formulae for 3D Field-Free Line Ma... |
| `P12` | 2024 | `tex` | 8228 | 141 | 941 (11.44%) | 12 | 8 (8) | 0 | 43.9 | Fixation dynamics on multilayer networks |
| `P13` | 2026 | `tex` | 4710 | 186 | 642 (13.63%) | 14 | 7 (12) | 0 | 36.4 | Existence of Friedrich-Wintgen Bound States in th... |
| `P14` | 2025 | `tex` | 7641 | 132 | 1192 (15.6%) | 27 | 5 (12) | 0 | 27 | Reconstructing the kinetic chemotaxis kernel usin... |
| `P15` | 2024 | `tex` | 6264 | 125 | 1927 (30.76%) | 11 | 7 (45) | 0 | 73.1 | Modeling of electronic dynamics in twisted bilaye... |
| `P16` | 2026 | `tex` | 8199 | 104 | 3174 (38.71%) | 21 | 0 (0) | 0 | 0.0 | A Hyperbolic Inverse Problem for lower order term... |
| `P17` | 2025 | `tex` | 5604 | 145 | 1100 (19.63%) | 1 | 12 (72) | 0 | 25.8 | The learned range test method for the inverse inc... |
| `P18` | 2024 | `tex` | 3571 | 139 | 0 (0.0%) | 0 | 4 (23) | 0 | 32.8 | A simple but effective bushfire model: analysis a... |
| `P19` | 2026 | `tex` | 4946 | 242 | 733 (14.82%) | 5 | 4 (5) | 8 | 7.4 | Piecewise-linear Ricci curvature flows on weighte... |
| `P20` | 2025 | `tex` | 5937 | 89 | 818 (13.78%) | 18 | 5 (9) | 0 | 12.6 | Passive inverse obstacle scattering problems for ... |
| `P21` | 2024 | `tex` | 6524 | 232 | 2042 (31.3%) | 17 | 3 (6) | 0 | 159.5 | Mathematical analysis of a model-constrained inve... |
| `P22` | 2026 | `tex` | 7492 | 260 | 816 (10.89%) | 1 | 15 (50) | 3 | 37.3 | Ensemble score filter with image inpainting for d... |
| `P23` | 2025 | `tex` | 3364 | 99 | 428 (12.72%) | 3 | 15 (26) | 5 | 15.2 | An Integro-differential Model of Cadmium Yellow P... |
| `P24` | 2024 | `tex` | 7739 | 200 | 1175 (15.18%) | 4 | 10 (28) | 0 | 47.6 | Bayesian experimental design for head imaging by ... |
| `P25` | 2026 | `tex` | 5174 | 139 | 1148 (22.19%) | 8 | 15 (71) | 0 | 14.7 | Exploring low-rank structure for an inverse scatt... |
| `P26` | 2025 | `tex` | 2727 | 116 | 849 (31.13%) | 5 | 3 (3) | 0 | 21 | Linearised Calderón problem: Reconstruction of un... |
| `P27` | 2024 | `tex` | 4463 | 132 | 1174 (26.31%) | 13 | 0 (0) | 0 | 0.0 | Stability for inverse source problems of the stoc... |
| `P28` | 2026 | `tex` | 8113 | 105 | 1192 (14.69%) | 22 | 10 (22) | 0 | 80.9 | Correcting Auto-Differentiation in Neural-ODE Tra... |
| `P29` | 2025 | `tex` | 6814 | 105 | 602 (8.83%) | 0 | 11 (17) | 0 | 68.5 | A two-dimensional swarmalator model with higher-o... |
| `P30` | 2024 | `tex` | 4014 | 168 | 1109 (27.63%) | 0 | 4 (4) | 0 | 68.2 | Asymptotic analysis and simulation of mean first ... |
| `P31` | 2026 | `tex` | 6082 | 70 | 681 (11.2%) | 14 | 2 (2) | 0 | 7.5 | Generalized Snell's law and Maxwell equations |
| `P32` | 2025 | `tex` | 4919 | 107 | 1243 (25.27%) | 4 | 2 (2) | 0 | 10.5 | Radiative transport in a periodic structure with ... |
| `P33` | 2024 | `tex` | 6787 | 200 | 1106 (16.3%) | 21 | 11 (40) | 0 | 27.1 | On the convergence analysis of one-shot inversion... |
| `P34` | 2026 | `tex` | 8027 | 202 | 2114 (26.34%) | 25 | 3 (8) | 5 | 33.6 | Pointwise Distance Distributions for detecting ne... |
| `P35` | 2025 | `tex` | 6083 | 176 | 1788 (29.39%) | 0 | 10 (10) | 0 | 20 | Stochastic Gene Expression Model of Nuclear-to-Ce... |
| `P36` | 2024 | `tex` | 8705 | 129 | 2476 (28.44%) | 35 | 3 (9) | 0 | 79 | The impact of high frequency-based stability on t... |

## Version and publication index

| Sample | Open manuscript | Journal article |
| --- | --- | --- |
| P1 | [2502.18048v2](https://arxiv.org/abs/2502.18048v2) | [10.1137/25m1737201](https://doi.org/10.1137/25m1737201) |
| P2 | [2410.00446v3](https://arxiv.org/abs/2410.00446v3) | [10.1137/24m1698262](https://doi.org/10.1137/24m1698262) |
| P3 | [2311.17708v2](https://arxiv.org/abs/2311.17708v2) | [10.1137/23m1622908](https://doi.org/10.1137/23m1622908) |
| P4 | [2501.14108v3](https://arxiv.org/abs/2501.14108v3) | [10.1137/25m1728764](https://doi.org/10.1137/25m1728764) |
| P5 | [2301.13613v3](https://arxiv.org/abs/2301.13613v3) | [10.1137/23m1611300](https://doi.org/10.1137/23m1611300) |
| P6 | [2403.08432v3](https://arxiv.org/abs/2403.08432v3) | [10.1137/24m1670226](https://doi.org/10.1137/24m1670226) |
| P7 | [2504.16797v3](https://arxiv.org/abs/2504.16797v3) | [10.1137/25m1754303](https://doi.org/10.1137/25m1754303) |
| P8 | [2404.00400v3](https://arxiv.org/abs/2404.00400v3) | [10.1137/24m1647667](https://doi.org/10.1137/24m1647667) |
| P9 | [2310.16098v2](https://arxiv.org/abs/2310.16098v2) | [10.1137/23m161375x](https://doi.org/10.1137/23m161375x) |
| P10 | [2409.06826v2](https://arxiv.org/abs/2409.06826v2) | [10.1137/24m1671037](https://doi.org/10.1137/24m1671037) |
| P11 | [2309.06254v3](https://arxiv.org/abs/2309.06254v3) | [10.1137/23m1600529](https://doi.org/10.1137/23m1600529) |
| P12 | [2311.16457v2](https://arxiv.org/abs/2311.16457v2) | [10.1137/23m1620144](https://doi.org/10.1137/23m1620144) |
| P13 | [2505.12297v2](https://arxiv.org/abs/2505.12297v2) | [10.1137/25m1760817](https://doi.org/10.1137/25m1760817) |
| P14 | [2309.05004v5](https://arxiv.org/abs/2309.05004v5) | [10.1137/24m165507x](https://doi.org/10.1137/24m165507x) |
| P15 | [2308.10430v2](https://arxiv.org/abs/2308.10430v2) | [10.1137/23m1595941](https://doi.org/10.1137/23m1595941) |
| P16 | [2509.19008v2](https://arxiv.org/abs/2509.19008v2) | [10.1137/25m1816589](https://doi.org/10.1137/25m1816589) |
| P17 | [2411.00463v2](https://arxiv.org/abs/2411.00463v2) | [10.1137/24m170716x](https://doi.org/10.1137/24m170716x) |
| P18 | [2402.15753v2](https://arxiv.org/abs/2402.15753v2) | [10.1137/24m1644596](https://doi.org/10.1137/24m1644596) |
| P19 | [2505.15395v1](https://arxiv.org/abs/2505.15395v1) | [10.1137/25m1826408](https://doi.org/10.1137/25m1826408) |
| P20 | [2410.06105v1](https://arxiv.org/abs/2410.06105v1) | [10.1137/24m1701812](https://doi.org/10.1137/24m1701812) |
| P21 | [2404.12198v1](https://arxiv.org/abs/2404.12198v1) | [10.1137/24m1655469](https://doi.org/10.1137/24m1655469) |
| P22 | [2501.12419v1](https://arxiv.org/abs/2501.12419v1) | [10.1137/25m1730053](https://doi.org/10.1137/25m1730053) |
| P23 | [2411.06997v1](https://arxiv.org/abs/2411.06997v1) | [10.1137/24m1709704](https://doi.org/10.1137/24m1709704) |
| P24 | [2312.10383v1](https://arxiv.org/abs/2312.10383v1) | [10.1137/23m1624634](https://doi.org/10.1137/23m1624634) |
| P25 | [2412.19724v2](https://arxiv.org/abs/2412.19724v2) | [10.1137/24m1663922](https://doi.org/10.1137/24m1663922) |
| P26 | [2403.16588v1](https://arxiv.org/abs/2403.16588v1) | [10.1137/24m1649162](https://doi.org/10.1137/24m1649162) |
| P27 | [2307.06544v1](https://arxiv.org/abs/2307.06544v1) | [10.1137/23m1586331](https://doi.org/10.1137/23m1586331) |
| P28 | [2306.02192v3](https://arxiv.org/abs/2306.02192v3) | [10.1137/25m172673x](https://doi.org/10.1137/25m172673x) |
| P29 | [2504.16599v1](https://arxiv.org/abs/2504.16599v1) | [10.1137/24m1707912](https://doi.org/10.1137/24m1707912) |
| P30 | [2310.04446v1](https://arxiv.org/abs/2310.04446v1) | [10.1137/23m1593917](https://doi.org/10.1137/23m1593917) |
| P31 | [2305.01081v3](https://arxiv.org/abs/2305.01081v3) | [10.1137/25m1787689](https://doi.org/10.1137/25m1787689) |
| P32 | [2402.06828v2](https://arxiv.org/abs/2402.06828v2) | [10.1137/24m1638082](https://doi.org/10.1137/24m1638082) |
| P33 | [2404.07526v1](https://arxiv.org/abs/2404.07526v1) | [10.1137/23m1585866](https://doi.org/10.1137/23m1585866) |
| P34 | [2108.04798v4](https://arxiv.org/abs/2108.04798v4) | [10.1137/25m1736657](https://doi.org/10.1137/25m1736657) |
| P35 | [2407.19066v2](https://arxiv.org/abs/2407.19066v2) | [10.1137/24m1680520](https://doi.org/10.1137/24m1680520) |
| P36 | [2402.05886v1](https://arxiv.org/abs/2402.05886v1) | [10.1137/24m1645632](https://doi.org/10.1137/24m1645632) |
