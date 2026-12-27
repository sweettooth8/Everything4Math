# Validated SINUM / SISC / Inverse Problems Figure Recipes

Reference implementation specifications validated in prior publication workflows.
Offer these as concrete presets during Step 1 curation or apply directly when
the user requests the established `L2+L3` / `B1+B2` / `S1+S3` aesthetic.

## 1. Core Typography & Axis Baseline (`L2+L3` — SINUM/SISC `pgfplots` Look)

- **Backend**: Matplotlib `pgf` (`mpl.use("pgf")`) with `pgf.texsystem = "pdflatex"`,
  `pgf.rcfonts = False`, `pgf.preamble = r"\usepackage{amsmath,amssymb}\pagestyle{empty}"`,
  `pdf.fonttype = 42`.
- **Font hierarchy** (at 1:1 journal `\textwidth`):
  - Base / axis labels / titles: `9.0--9.2 pt` serif (Computer Modern)
  - Tick labels: `8.3 pt`; legend: `7.8 pt`; bold panel tag `(a)`: `9.5 pt`
- **Frame & ticks**:
  - `axes.linewidth = 0.75`, `axes.edgecolor = "black"`
  - `xtick.direction = ytick.direction = "in"`, `xtick.top = ytick.right = True`
  - Major tick `3.4 pt` (`lw 0.65`), minor tick `2.0 pt` (`lw 0.50`)
  - Major grid only: `linestyle=":"`, `linewidth=0.48`, `color="#D5DCE4"`, `zorder=0`
- **Legend**: `frameon=True`, `edgecolor="black"`, `facecolor="white"`,
  `framealpha=0.96`, `fancybox=False`, compact padding (`borderpad=0.35`,
  `labelspacing=0.28`, `handlelength=1.70`).
- **Academic palette**:
  - Cobalt blue `#1B4F9C`, crimson/vermilion `#C82829`, deep teal `#137A63`,
    ochre gold `#B57600`, muted plum `#6A3D9A`, charcoal slate `#2D3642`,
    neutral gray `#7A8490`.

## 2. Target-Frame Bar Charts (`B1+B2`)

- **Attained bar fills**: Soft pastel interior with crisp saturated stroke:
  - Full/target-attained: fill `#B4C7F7`, edge `#1B4F9C` (`lw 1.05`)
  - Deficient/suboptimal: fill `#F5B7B1`, edge `#C82829` (`lw 1.05`)
- **Target capacity frame**: Outer rectangle spanning `[0, target]` in
  `#2D3642` (`lw 0.85`), solid when attained and dashed (`--`) with faint
  `#F2F4F8` shortfall tint when deficient.
- **Annotations**: Minimal centered LaTeX integer/value right above each bar;
  subtle vertical dotted divider (`#D0D6DF`) between regime groups.

## 3. 3D Manifold & Field Surfaces (`S1+S3` — Ghattas/Stadler + Keenan Crane)

- **Diverging physical colormap (`S1`)**: Anchor neutral luminous pearl-white
  (`#F7F6F2`) at the reference state (e.g., round sphere $K_g = 1$); transition
  through glacier sky-blue (`#5AA2CE`) and sapphire (`#1E5FA8`) to midnight
  cobalt (`#082A5C`) on the low side, and soft apricot (`#FAD4BC`), terracotta
  (`#D95F43`) to venetian crimson (`#841216`) on the high side.
- **Error colormap**: Pure white (`#FFFFFF`) at exact zero through ivory/amber
  (`#FEE0A8`, `#FDAE61`) to vermilion (`#E34A33`) and deep burgundy (`#67000D`).
- **Matte ceramic 3D rendering (`S3`)**:
  - Supersampled painter/Z-buffer rasterization with smooth analytical normals
    and soft three-point studio lighting (ambient ~0.70, key ~0.25, fill ~0.09,
    minimal specular `<= 0.03`, subtle rim darkening and soft ground shadow),
    downsampled with Lanczos antialiasing.
  - **True vector surface isolines**: Extract contours via `contourpy` in
    parameter space, lift to 3D, Z-test against the depth buffer, and plot as
    crisp vector strokes (`#1F2733`, `lw 0.45`, `alpha 0.38`) with critical
    level sets (e.g., zero contour) emphasized via a white halo + dashed dark
    navy vector curve.
  - **Registered markers**: Z-tested front-hemisphere vector markers with thin
    dark edges for clean figure-ground contrast.
