# Codex Co-Study & Referee Prompt Templates

These templates are assembled automatically by `scripts/run_codex_study.py` and
documented here so AGY or the user can inspect or refine Codex's analytical
lens.

## Mode 1: `study` (Independent Authoritative Literature Learning)

Codex is instructed to act as a senior computational/applied mathematics editor
and referee analyzing the prepared corpus in its working directory (`-C`), plus
any attached rendered figure/table PNGs (`-i`) and optional user draft
manuscript:

- Inspect `CORPUS_INDEX.md`, `manifest.json`, every paper's `tex_excerpt.md`
  (when available) and `text.txt`, and every attached figure/table image.
- Cite concrete paper evidence for every takeaway (`[P1 §3.2]`, `[P2 Thm 4.1]`,
  `[P3 Fig. 4]`, `[P2 Table 2]`). Do not emit generic writing clichés without
  corpus evidence.
- Cover all five rubric dimensions in depth:
  1. Structure & narrative style (abstract, introduction arc, section blueprint,
     transitions, scholarly tone)
  2. Mathematical theory & derivation (assumptions, lemma-theorem choreography,
     proof modularity & constant tracking, notation discipline)
  3. Numerical experiment design & organization (mathematical discretization
     specs, verification → benchmark → stress → ablation ladder, theory-to-
     experiment closure, quantitative metrics)
  4. Result presentation, tables & plotting style (table formatting, caption vs.
     body division, exact visual grammar extracted from the attached figure
     PNGs: panel layouts, typography, frames/ticks, palettes/colormaps,
     contours/3D shading, legends)
  5. Venue conventions & guardrail conflict flags (flagging any habits in
     preprints such as software names or verbose captions that violate strict
     manuscript guardrails)
- If a target user manuscript is provided, append a sharp **Gap Analysis &
  Section-by-Section Revision Recommendations** section comparing the user's
  draft directly against the corpus.
- End with a **Top 5 Subtle Insights** list capturing non-obvious craft details
  an author usually overlooks.

## Mode 2: `review` (Post-Revision Independent Referee Verification)

Codex acts as a rigorous anonymous referee for the target journal, checking the
revised manuscript (and optional rendered figure PNGs) against the persisted
`style-dossier.md` and `rules/AGENTS.md`:

- Verify alignment across all five dimensions: narrative arc & venue-calibrated abstract,
  theorem/proof rigor and unlabelled headers, numerical experiment completeness
  and theory linkage, table/caption conciseness, and visual figure quality.
- Report concrete findings grouped into:
  - **Must-Fix Issues** (with exact section/line/figure references and specific
    fixes)
  - **High-Leverage Polish Suggestions** (concrete upgrades backed by the
    dossier)
  - **Hard Guardrail Audit** (software names, `[...]` theorem subtitles, long
    captions, portal boilerplate)
  - **Verdict Summary** (ready for submission vs. targeted revisions needed)
