# Quantitative Profiling Schema & Visual Figure/Table Taxonomy

This reference defines the shared 4-layer quantitative telemetry schema used by
`scripts/quant_profile_corpus.py`, `math-literature-co-study`, and every
`<journal>-study` skill (e.g., `sinum-study`).

---

## 1. Statistical & Measurement Hygiene Rules

1. **Always report Mean, Median, IQR (P25–P75), and Min–Max** for every numeric
   metric. Computational mathematics journals contain occasional 60–90 page
   monograph-style papers that skew means; Median and IQR represent the typical
   accepted paper far more faithfully.
2. **Deterministic LaTeX prose word-counting rule**:
   - Strip LaTeX comments (`%...`), preamble, `\bibliography`,
     `thebibliography`, inline `tikzpicture` / `axis` plotting code, `\label`,
     and `\cite` / `\ref` keys.
   - Remove display-math blocks (`\[...\]`, `$$...$$`, `equation`, `align`,
     `gather`, `multline`, `eqnarray`) from *prose* word counts while counting
     numbered display equations separately.
   - Replace each inline math span (`$...$`, `\(...\)`) with a single token so
     equations like `$u_h \in V_h$` count naturally without inflating prose
     words from LaTeX command names (`\frac`, `\partial`, `\mathrm`).
   - Always record `source_mode` (`tex` vs. `pdf`) per paper so PDF-only papers
     are transparently flagged.
3. **Anti-Dogmatism Guardrail**:
   - Quantitative ranges (IQR P25–P75) are **empirical target bands and
     diagnostic anomaly alerts**, never mechanical quotas. Never pad prose to
     hit a mean word count, and never force numerical plots into a purely
     theoretical paper when the subfield accepts zero-figure theory papers.

---

## 2. Standardized 7-Class Figure Taxonomy

Classify every figure (and, when multi-panel figures combine distinct visual
types, every subpanel) into one of the **7 canonical classes** below (or
`other` only if none fits). Proportions are reported at both **Figure level**
(each figure assigned its dominant class) and **Subpanel level** (weighted by
subpanel counts across classes):

| Class Key | Display Label | Canonical Visual & Mathematical Signals |
| :--- | :--- | :--- |
| `convergence` | **Convergence / Error-Decay Curves** | Log-log or semilog curves of error vs. mesh size $h$, time step $\tau$, degree $N$, DoFs, or samples; reference slope triangles / order lines ($O(h^p)$, $O(N^{-r})$). |
| `field_mesh` | **2D/3D Field, Solution & Mesh Plots** | Spatial heatmaps, contour/isoline plots, 3D surfaces, wave/velocity/pressure fields, adaptive or unstructured meshes, moving interfaces / front tracking, domain reconstructions. |
| `time_evolution` | **Time-Evolution & Structure/Invariant Traces** | Quantities plotted against time $t$ or iteration index: energy, mass, volume loss, entropy, Hamiltonian drift, residual decay, blow-up vs. stabilized dynamics. |
| `spectral_conditioning` | **Spectral, Conditioning & Linear-Algebra Diagnostics** | Eigenvalue / singular-value distributions in $\mathbb{C}$ or $\mathbb{R}$, condition number $\kappa$ scaling, GMRES/CG iteration counts vs. $h$ or physical parameters. |
| `cost_efficiency` | **Cost, Efficiency & Scalability Plots** | Error vs. wall-clock runtime / work-precision (Pareto fronts), setup+solve cost comparisons, strong/weak parallel scaling, complexity curves. |
| `statistical_ablation` | **Statistical, Parametric & Ablation Plots** | Histograms, empirical densities, box/violin plots, Monte Carlo / QMC variance bands, parameter sensitivity sweeps ($\alpha, \varepsilon, \sigma$), method comparison bar charts. |
| `schematic_diagram` | **Schematic, Geometry & Algebraic Diagrams** | Domain/boundary/crack sketches, finite-element DoF/stencil diagrams, singular-vertex meshes, TikZ commutative/BGG diagrams, algorithm flowcharts. |
| `other` | **Other / Unclassified** | Visually ambiguous or unclassifiable graphic (must be minimized after multimodal PNG inspection). |

---

## 3. Standardized 3-Class Table Taxonomy

| Class Key | Display Label | Canonical Signals |
| :--- | :--- | :--- |
| `convergence_eoc` | **Convergence / EOC Rate Tables** | Columns for $h / \tau / N / \text{DoF}$, error norms ($L^2, H^1, L^\infty$), and empirical order of convergence (`EOC` / `rate` / `order`). |
| `performance_cost` | **Solver Performance / Iteration / Runtime Tables** | Iteration counts, CPU/wall-clock seconds, assembly/factorization times, condition numbers, speedup, memory/DoF scaling. |
| `comparison_summary` | **Problem / Method / Literature Comparison Tables** | Qualitative or symbolic summaries of prior theorems, function spaces, parameters, constants, or algorithmic properties. |

---

## 4. Multimodal Annotation Override Format (`fig_annotations.json`)

After AGY and Codex visually inspect rendered PDF figure/table PNGs, save
reconciled labels in JSON and pass `--annotations fig_annotations.json` to
`quant_profile_corpus.py` to recompute exact verified proportions:

```json
{
  "figures": [
    {
      "paper_id": "P1",
      "fig_index": 1,
      "primary_class": "convergence",
      "subpanel_classes": ["convergence", "convergence"],
      "has_slope_triangle": true,
      "visual_notes": "2x1 log-log error vs h with dashed O(h^2) reference line"
    }
  ],
  "tables": [
    {
      "paper_id": "P1",
      "table_index": 1,
      "primary_class": "convergence_eoc"
    }
  ]
}
```
