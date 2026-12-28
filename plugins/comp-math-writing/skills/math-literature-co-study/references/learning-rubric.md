# Authoritative Literature Co-Study Rubric & Style Dossier Schema

Use this rubric in both AGY's independent study and Codex's study pass so both
agents evaluate the exact same dimensions with concrete, paper-cited evidence
(e.g., `[P1 §2.1]`, `[P2 Thm 3.4]`, `[P3 Fig. 5]`, `[P2 Table 1]`).

---

## 1. Five Core Learning Dimensions

### Dimension 1: Structure & Narrative Style (行文结构与叙事风格)
- **Abstract architecture**: Sentence count, word budget, narrative progression,
  use (or avoidance) of numbers, mathematical symbols, and citations, and how
  main results are summarized concisely.
- **Introduction cadence**: How domain urgency is grounded without hype; how
  prior literature is grouped conceptually (not laundry-listed); how the exact
  gap pivots to contributions; whether contributions are prose or a tight 2--4
  item list; how the roadmap paragraph closes Section 1.
- **Global section blueprint**: Typical section count, ordering (e.g.,
  Introduction → Problem Formulation/Preliminaries → Method/Algorithm →
  Theoretical Analysis → Numerical Experiments → Conclusion/Appendix), and
  relative page allocation.
- **Prose texture & signposting**: Paragraph length, transition sentences
  connecting sections/subsections, active vs. passive voice balance, and how
  limitations/scope are acknowledged with scholarly restraint.

### Dimension 2: Mathematical Theory & Derivation (数学理论的提出与推导)
- **Assumption & definition discipline**: Where standing assumptions live
  (grouped upfront vs. localized before each theorem), naming/numbering style
  (`Assumption 2.1`, `(A1)--(A3)`), and how physical/practical meaning of
  assumptions is interpreted in surrounding prose.
- **Dependency choreography**: How `Lemma` → `Proposition` → `Theorem` →
  `Corollary` → `Remark` are sequenced; which technical estimates stay inline vs.
  move to an Appendix; how main results are previewed before technical lemmas.
- **Proof craft & rigor**: Proof length and modularity (step headers,
  intermediate claims), constant tracking (explicit vs. generic $C$ with
  explicit dependence), how key inequalities/identities are introduced, and
  where intuition is placed (before the theorem/proof or in a post-theorem
  `Remark`, never as verbose textbook hand-holding).
- **Header & notation hygiene**: Confirm unlabelled theorem headers (no
  explanatory `[...]` subtitles unless classical names or citations); extract
  venue-standard notation for operators, function spaces, norms, discrete
  objects, and constants.

### Dimension 3: Numerical Experiment Design & Organization (数值实验的设计和组织)
- **Mathematical algorithm specification**: How forward/inverse discretizations,
  bases, quadratures, time integrators, regularization parameter selection,
  linear/nonlinear solvers, initial guesses, and stopping tolerances are
  reported cleanly in mathematical terms (no software/solver brand names).
- **Experimental progression ladder**: How experiments escalate from simple to
  hard:
  1. *Verification / convergence check* (manufactured solution, analytical
     ground truth, empirical order of convergence)
  2. *Canonical benchmarks* (standard test geometries, phantoms, PDE regimes)
  3. *Stress & regime tests* (noise scaling, ill-conditioning, non-smoothness,
     high dimension/frequency, discretization mismatch / inverse crime avoidance)
  4. *Ablations & baselines* (component necessity, sensitivity to tuning
     parameters, head-to-head comparison against state-of-the-art methods)
- **Theory-to-experiment closure**: How each subsection/figure explicitly tests
  a specific theorem, stability bound, rank condition, or complexity estimate
  from the theory sections.
- **Quantitative metrics**: Exact error norms, relative vs. absolute metrics,
  convergence rate formulas, iteration/matvec counts, DoFs, and computational
  cost reporting.

### Dimension 4: Result Presentation, Tables & Plotting Style (数值结果的展示和绘图风格)
- **Table craftsmanship**: Booktabs layout (`\toprule`/`\midrule`/`\bottomrule`),
  multi-level headers, column alignment, scientific notation vs. fixed decimals,
  significant-digit consistency, bolding/highlighting conventions, and whether
  tables report rates (`EOC`), DoFs, residuals, or timings.
- **Visual figure grammar** (audited directly from rendered PDF pages and
  `.tex` figure markup):
  - *Layout*: single-column vs. full-`\textwidth` width, `(a)`--`(c)` panel
    arrangement, aspect ratios, spacing, subpanel tag typography and position.
  - *Typography & axes*: serif/Computer Modern consistency, font sizes relative
    to body text, spine framing (4-sided box vs. open axes), tick direction
    (inward/outward), log-scale ticks, grid visibility.
  - *Line & convergence plots*: color palette restraint, line-style + marker
    pairing for grayscale legibility, slope triangles / reference curves, legend
    placement (inside corner vs. shared top strip).
  - *Bar / discrete plots*: fill tint vs. border saturation, target/bound lines,
    direct value annotations.
  - *2D/3D PDE, field & manifold plots*: sequential vs. diverging colormaps,
    anchoring neutral colors at physical baselines, colorbar orientation/ticks,
    contour/isoline styling, 3D lighting/shading and camera consistency.
- **Caption vs. body division**: Confirm 1--2 line captions naming only subject
  + subpanel map; observe how quantitative comparisons, regimes, and physical
  interpretations are narrated in the referencing paragraphs.

### Dimension 5: Venue & Subfield Conventions (期刊体例与领域习惯)
- **LaTeX class & macros**: Observed document classes (`siamart`, `iopart`,
  `elsarticle`, `article`), equation numbering style, reference style
  (`\cref` vs. `Theorem~\ref`), citation order/density.
- **Comparative positioning & tone**: How competing papers are credited fairly
  and contrasted quantitatively without dismissive language.
- **Guardrail conflict check**: Explicitly note any habits present in arXiv
  preprints that conflict with `comp-math-writing` hard guardrails (e.g., an
  arXiv preprint mentioning `MATLAB` or adding a Data Availability section) so
  we **do not** imitate those violations.

---

## 2. Standard Output Schema: `style-dossier.md`

Persist the reconciled AGY + Codex study at
`<workspace>/.comp-math-benchmark/<venue-slug>/style-dossier.md` using this
exact structure:

```markdown
# Authoritative Style Dossier: <Target Journal / Subfield>

- **Generated**: YYYY-MM-DD
- **Target Venue**: <Journal / Subfield>
- **Target Manuscript**: <path or "New manuscript">
- **Synthesis Sources**: AGY (independent) + Codex (`codex_study.md`)
- **Corpus Papers**:
  - `[P1]` <Author(s) (Year)>, *<Title>*, <Venue / arXiv ID> (`.tex` + PDF / PDF only)
  - `[P2]` ...

## 1. Corpus Quantitative Profile & Budget Benchmarks (from `QUANT_PROFILE.md`)
- **Macro & Section Word Budgets (Mean / Median / IQR P25–P75)**: Total prose words, Abstract words & sentences, Introduction words & % share, Preliminaries/Method/Theory/Numerics/Conclusion/Appendix shares, Main Theorem in Intro rate.
- **Mathematical Apparatus**: Theorem/Lemma/Proposition/Corollary/Remark/Algorithm counts & density, Theory-to-Numerics word ratio, Pure-theory (0-figure) share.
- **Visual Assets & Figure-Type Mix (7 Classes, Visually Verified)**: Figures/paper, subpanels/figure, caption length (words & print lines), Figure-level % and Subpanel-level % across `convergence`, `field_mesh`, `time_evolution`, `spectral_conditioning`, `cost_efficiency`, `statistical_ablation`, `schematic_diagram`, plus 3-class table mix (`convergence_eoc`, `performance_cost`, `comparison_summary`).
- **Target Manuscript Deviation Audit (if revising a draft)**: `BELOW_IQR` / `IN_IQR` / `ABOVE_IQR` diagnostics with anti-dogmatism guardrail.

| ID | Source | Pages | Body Words | Abstract (w) | Intro (w / %) | Theorems | Figs (Subpanels) | Tabs | Key Figure Types |
| :--- | :--- | ---: | ---: | ---: | :---: | ---: | :---: | ---: | :--- |

## 2. Learned Conventions Across Five Dimensions
### 2.1 Structure & Narrative Style
### 2.2 Mathematical Theory & Derivation
### 2.3 Numerical Experiment Design & Organization
### 2.4 Result Presentation, Tables & Plotting Style
### 2.5 Venue & Subfield Conventions (incl. Guardrail Conflict Flags)

## 3. AGY × Codex Reconciliation
### 3.1 Consensus Benchmarks (High Confidence)
### 3.2 Complementary Insights (AGY-Only vs. Codex-Only)
### 3.3 Divergences & Decisions Needed from User

## 4. Actionable Manuscript & Figure Blueprint
### 4.1 Section-by-Section Manuscript Revision Plan
### 4.2 Figure & Table Upgrade Plan (Handoff to `math-publication-figures`)
### 4.3 Verification Criteria (for Post-Revision Codex Referee Check)
```
