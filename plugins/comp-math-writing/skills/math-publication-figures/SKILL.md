---
name: math-publication-figures
description: >-
  Design and generate publication-grade vector figures for computational
  mathematics papers (JCP, Math. Comp., SIAP, SINUM, SISC, Inverse Problems). Enforces a mandatory
  top-journal visual style curation step before plotting, native LaTeX/PGF
  typography at 1:1 print width, and automated post-render inspection. Use when
  creating, redesigning, or upgrading paper plots, convergence curves, bar
  charts, or 2D/3D PDE/manifold visualizations (论文画图、顶刊矢量图、美化插图).
---

# Publication-Grade Figures for Computational Mathematics

Never deliver default Matplotlib, Seaborn, or MATLAB plots for a mathematical
paper. Follow this four-stage workflow.

## Step 1: Visual Style Curation Gate (Mandatory for New Projects)

Unless the user has already locked a visual style in the current project (or
explicitly asked to reuse a known recipe):

1. For SIAP, identify the observable and the claim tested by each panel.
   Consider geometry and measurement schematics, parameter or stability
   diagrams, time traces and matched model/data comparisons.
   For Inverse Problems, align truth and reconstructions on the same scale. Give signed error maps a separate centered scale. Distinguish parameter error from data residual.
   For JCP, match field ranges, units and time slices. Show balance defects, convergence or cost at a common tolerance when those quantities support the claim.
   For Math. Comp., identify the norm, refinement variable and fixed
   parameters behind each rate. Measure the actual class's \linewidth.
   Categorize every figure needed by type:
   - **Line / convergence / spectrum plots** (log-log slopes, error vs. budget,
     singular value decay)
   - **Bar / discrete comparison plots** (ranks, subspace dimensions, ablations)
   - **2D/3D field, PDE, or manifold/surface plots** (curvature, error maps,
     deformed meshes, sensor layouts)
   - **Line-plot and bar-chart restraint (especially *SIAP* / PDE / geometric
     inverse problems)**: Do not default to line plots or bar charts when
     spatial or parametric structure can be shown directly. Prioritize 2D/3D
     spatial fields, error maps, contour/heatmaps, and geometric schematics;
     retain line curves only where genuinely irreplaceable (e.g.,
     singularity/pole profiles, spectral decay, or pure convergence-rate
     studies required by the subfield dossier).
2. Check whether a joint AGY + Codex dossier (`style-dossier.md` or
   `inverse-problems-dossier.md`, `jcp-dossier.md`, `math-comp-dossier.md`, `siap-dossier.md` or `sinum-dossier.md` + `QUANT_PROFILE.md` from `inverse-problems-study` / `jcp-study` / `math-comp-study` / `siap-study` / `sinum-study` /
   `math-literature-co-study`) and its rendered authoritative paper figure PNGs
   (`corpus/papers/*/figures/page_*.png`) exist for this project; if so,
   calibrate figure count, multi-panel grouping (`subpanels/figure`), and the
   7-class figure-type mix (`convergence`, `field_mesh`, `time_evolution`,
   `spectral_conditioning`, `cost_efficiency`, `statistical_ablation`,
   `schematic_diagram`) to the subfield's empirical benchmark (respecting pure-
   theory exceptions). If no dossier exists and the user wants figures
   calibrated to a specific target journal or subfield, run the journal's
   `<journal>-study` skill (or `math-literature-co-study`) first so both AGY
   and Codex visually extract authentic venue plotting conventions. Combine
   those extracted exemplars with **2--3 distinct top-journal visual options
   per category** drawn from high-citation *SIAP*, *SINUM*, *SISC*, *Inverse Problems*,
   or computational geometry venues (e.g., *pgfplots* native LaTeX style,
   dashed target-frame bar charts, *Ghattas/Stadler* diverging colormaps,
   *Keenan Crane* matte ceramic surfaces with crisp vector isolines).
3. Present the curated options concisely and let the user choose or combine
   styles (e.g., `L2+L3`, `B1+B2`, `S1+S3`) **before** writing the full figure
   generation suite.

For proven, user-validated recipes ready to reuse or offer as presets, read
[references/sinum-sisc-style-recipes.md](./references/sinum-sisc-style-recipes.md).

## Step 2: Physical Print Scale & Native LaTeX Typography

Configure every figure to match the target LaTeX class at **exact 1:1 physical
width** (no `\scalebox` or shrinking in TeX that distorts font sizes):

- Measure the journal `\textwidth` (e.g., `6.14 in` for IOP `iopart` 12pt
  `37pc`, `5.1 in` for standard SIAM) and set `figsize=(TEXTWIDTH_IN, height)`.
- Use native `pgfplots` or Matplotlib's `pgf` backend (`pgf.texsystem: pdflatex`,
  `pgf.rcfonts: False`) so all ticks, labels, and math render in exact document
  Computer Modern fonts (`8--9.5 pt`).
- Apply clean academic framing: `0.75 pt` black spines on all four sides, inward
  major/minor ticks on top/bottom/left/right, ultra-subtle dotted major grid
  only where helpful, sharp unrounded legend frames (`fancybox: False`), and
  **uniform centered subpanel headers** across every multi-panel figure in the
  manuscript (centered above or below each panel as
  `\textbf{(a)} Short descriptive title`). Never leave bare, untitled
  `(a)`/`(b)` tags orphaned in top-left corners or mix corner tags with
  centered panel titles within the same paper.
- Centralize all style tokens, palettes, and helper primitives in a shared
  module (e.g., `scripts/plot_style.py`).

## Step 3: Figure-Type Execution Standards

- **Line & convergence plots**: Restrained high-contrast academic palette
  (cobalt blue, vermilion red, deep teal, ochre gold, plum, slate); paired line
  style + marker differentiation for grayscale/colorblind readability; clean
  slope triangles or reference dashed lines without clutter.
- **Bar & rank charts**: Soft tinted fills with matching saturated borders; when
  comparing against a theoretical full-rank/target bound, draw a crisp outer
  reference box (dashed when deficient, solid when full) and concise LaTeX value
  annotations.
- **2D/3D PDE & manifold surfaces**: Anchor diverging colormaps at physically
  meaningful baselines (e.g., neutral pearl-white at reference curvature); use
  pure white at zero for nonnegative error maps; render 3D surfaces with soft
  matte studio shading (no harsh plastic specular glare) and overlay **true
  vector** Z-tested/occlusion-aware isolines rather than jagged raster contours.

## Step 4: Mandatory Post-Render Audit

Export every figure as a **vector PDF** (for `\includegraphics` in LaTeX) plus a
high-DPI PNG (`300--320 dpi` via `pdftoppm -png -singlefile`) from the compiled
PDF so TeX typography and clipping are audited on the actual final artifact:

1. **Automated ink-margin check**: Verify that non-white ink stays at least
   `>= 8 px` inside all four edges (catches clipped axis labels, superscripts,
   and legend boxes).
2. **Mandatory visual inspection**: Open the rendered PNG with `read_file` and
   check typography alignment, consistent centered subpanel titles across all
   figures, legend overlap, colorbar legibility, contour
   clarity, and visual balance before presenting to the user. When a project
   `style-dossier.md` exists, you may also pass the rendered PNGs to Codex
   (`run_codex_study.py --mode review --images ...`) for an independent visual
   referee check against the target journal's plotting grammar.
