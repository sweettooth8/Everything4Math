---
name: sinum-write
description: >-
  Draft, restructure, and polish SIAM Journal on Numerical Analysis (SINUM)
  manuscripts strictly grounded in the qualitative conventions and 4-layer
  quantitative benchmarks learned by sinum-study (sinum-dossier.md +
  QUANT_PROFILE.md). Enforces a mandatory Study-Before-Write gate, explicit
  Study-to-Write mapping contracts, preventive SINUM hard-bar checks, and
  post-write quantitative re-auditing plus LaTeX guardrail verification
  (SINUM 论文写作、基于学习结果写 SINUM、SINUM 改稿与润色、对标 SINUM 文献写作).
---

# SINUM Study-Grounded Manuscript Writer (`sinum-write`)

Part of the **`sinum` Skill Suite** (`sinum` → `sinum-study` → `sinum-write` [+
`math-publication-figures`] → `sinum-referee`).

> **Core Invariant (No Study, No Generic Writing)**: Every structural,
> stylistic, theoretical-choreography, and numerical-presentation decision in
> `sinum-write` MUST trace explicitly to what **`sinum-study`** learned from
> confirmed accepted SINUM papers in the user's subfield (`sinum-dossier.md` +
> `QUANT_PROFILE.md`). Never write generic "academic math prose" from memory
> while ignoring the learned dossier.

---

## Stage 0: Mandatory Study-Before-Write Gate (硬性前置门控)

Before drafting or editing a single line of `.tex`:

1. **Locate persisted `sinum-study` artifacts** in the workspace:
   - `<workspace>/.comp-math-benchmark/sinum*/sinum-dossier.md` (or
     `style-dossier.md`)
   - `<workspace>/.comp-math-benchmark/sinum*/corpus/QUANT_PROFILE.md` and
     `quant_metrics.json`
2. **If BOTH exist**: Read them in full before touching the manuscript. Extract
   every Consensus Rule (`§3.1`), Dimension 1–5 convention (`§2.1–§2.5`),
   Guardrail Conflict Flag (`§2.5`), quantitative IQR band (`QUANT_PROFILE.md
   §1–§5`), and User Draft Deviation flag (`BELOW_IQR` / `ABOVE_IQR`).
3. **If the matching subfield study is incomplete**:
   - Reuse any matching working corpus. If papers are needed, follow
     `sinum-study` Stage 1 to search the local SINUM library offline first.
     Use `$SINUM_LIBRARY/sinum-dossier.md` or the linked archive's
     `sinum-dossier.md` to identify matching cases. Verify the exact
     versions in the working manifest. The full 72-paper sample alone
     cannot establish a subfield norm.
   - **STOP and activate `sinum-study` first** to build the verified subfield
     corpus (5–15 accepted SINUM papers), compute `QUANT_PROFILE.md`, and
     synthesize `sinum-dossier.md`.
   - *Narrow exception*: Only if the user explicitly declines a subfield study
     (e.g., urgent polish of a single section), disclose upfront that subfield
     calibration was skipped and load the pre-mined 72-paper Tier-1 SINUM
     baseline (`sinum-study/references/sinum-quant-baseline-2024-2026.md` +
     `sinum-baseline-2024-2026.json`) alongside `sinum-referee`'s 7 hard bars
     as the minimum empirical anchor.

---

## Stage 1: Construct the Study-to-Write Contract (动笔前立写作契约)

Before large-scale drafting or rewriting, present a concise **Study-to-Write
Contract** (5–10 bullets) explicitly linking every planned change to learned
`sinum-study` evidence and confirm open trade-offs (`sinum-dossier.md §3.3`)
with the user:

1. **Quantitative Budget Targets (from `QUANT_PROFILE.md`, subject to Anti-Dogmatism)**:
   - **Abstract**: Target the subfield's IQR word/sentence band (Tier-1 SINUM
     fallback: median `130.5` words, IQR `101.5–171.25`, `4–7` sentences) and symbol/
     number restraint observed in `sinum-dossier.md §2.1`.
   - **Introduction**: Target the subfield's IQR word count & % share (Tier-1
     fallback: median `1,103` words / `17.8%`, share IQR `14.53%–22.76%`, median `24`
     Intro citations). Follow the subfield's learned choice on whether the Main
     Theorem is previewed in §1 (`main_theorem_in_intro_pct`).
   - **Section Allocation & Theory/Numerics Balance**: Match the learned section
     sequence and relative depth (Tier-1 SINUM medians: Theory `30.07%`,
     Numerics `15.49%`, Theory/Numerics ratio `1.46` where defined, Appendix rate `18.1%`).
   - **Figure & Table Plan (Handoff to `math-publication-figures`)**: Align
     figure count, multi-panel grouping (`subpanels/figure`), and the 7-class
     figure-type mix (`convergence`, `field_mesh`, `time_evolution`,
     `spectral_conditioning`, `cost_efficiency`, `statistical_ablation`,
     `schematic_diagram`) plus 3-class table mix to `QUANT_PROFILE.md §4–§5`.
   - **Anti-Dogmatism Rule**: Resolve `BELOW_IQR` / `ABOVE_IQR` anomalies only
     when mathematically and expositorily justified—never pad prose to reach a
     mean word count and never force plots into a purely theoretical paper.

2. **Qualitative Craft Binding (from `sinum-dossier.md §2.1–§2.5`)**:
   - **Narrative & Intro Cadence**: Replicate the subfield's exact motivation →
     conceptual literature grouping → sharp gap → contribution framing → paper
     roadmap cadence (citing `[P1 §1]`, `[P2 §1]`, ... from the dossier).
   - **Theory & Proof Choreography**: Follow the learned assumption placement
     (`Assumption 2.1` upfront vs. localized), `Lemma → Proposition → Theorem →
     Corollary → Remark` ordering, inline vs. Appendix proof split, constant-
     tracking style, and standard subfield notation (`sinum-dossier.md §2.2`).
   - **Numerical Experiment Prose**: Follow the subfield's escalation ladder
     (verification/EOC → canonical benchmarks → adverse/stress regimes →
     ablations/baselines) and explicit theorem-to-figure cross-references
     (`sinum-dossier.md §2.3`), describing discretizations and solvers purely
     in mathematical terms.
   - **SIAM (`siamart`) & Caption/Table Conventions**: Follow the learned
     referencing (`\cref`), `booktabs` formatting, significant-digit consistency,
     1–2 line captions (moving parameters, curve styles, and interpretation to
     body prose), and clean back-matter ending (`Conclusion`/`Acknowledgments`
     → `References`). Strictly obey all **Guardrail Conflict Flags** in
     `sinum-dossier.md §2.5`—never imitate a reference preprint's violations of
     `rules/AGENTS.md`.

---

## Stage 2: Execute Study-Grounded Drafting & Preventive Anti-Landmine Writing

Write or revise the manuscript section by section following the confirmed
Study-to-Write Contract AND proactively pre-empting **`sinum-referee`'s 7
empirical hard acceptance bars** while writing:

1. **Abstract & Section 1 (Introduction)**:
   - Calibrate length, tone, and mathematical specificity to `sinum-dossier.md`.
   - Disclose headline CFL, time-step, mesh, or regularity restrictions upfront
     in Section 1 (never hide them in Section 4).
   - Position the exact mathematical delta over the closest competing papers
     fairly and quantitatively without hype headings or vague superlatives.
2. **Preliminaries, Method & Theoretical Analysis**:
   - State every regularity, mesh, boundary-condition, independence, and
     nondegeneracy hypothesis used in any proof explicitly inside the theorem
     statement.
   - Track parameter dependencies explicitly through every change of norm
     whenever robustness (e.g., viscosity-, locking-, contrast-, or
     dimension-independence) is claimed.
   - Keep theorem-like headers unlabelled (`\begin{theorem}\label{...}`—no
     explanatory `[...]` subtitles unless a classical name or citation); put
     conceptual signposting in the preceding prose sentence.
   - Attribute inherited lemmas and prior schemes at exact point of use; prove
     or explicitly delimit discrete solvability of every algorithmic stage;
     keep discretization theory strictly separate from iterative-solver
     heuristics.
3. **Numerical Experiments, Captions & Tables**:
   - Describe every scheme, quadrature, time integrator, linear/nonlinear solver,
     and stopping tolerance mathematically—**zero** commercial software,
     language, library, or built-in solver product names (`rules/AGENTS.md`).
   - Tie each numerical subsection/figure to a specific theorem or bound, and
     ensure at least one diagnostic/adverse stress test (nonsmooth data,
     singular limit, high contrast, or equal-accuracy baseline comparison) is
     narrated cleanly when numerical experiments are present.
   - Keep every `\caption{...}` strictly 1–2 lines (subject + `(a)`–`(c)`
     panel mapping only).
   - Hand off figure generation/re-plotting to **`math-publication-figures`**
     using the figure-type mix and visual grammar from `sinum-dossier.md`.

---

## Stage 3: Mandatory Post-Write Verification & Study-Traceability Report

After editing the `.tex` manuscript, verify EVERY change empirically before
handing back to the user:

1. **Quantitative Before-vs.-After Re-Audit**: Re-run `quant_profile_corpus.py`
   on the revised manuscript against the `sinum-study` corpus (or Tier-1
   baseline) to verify how Abstract words, Intro words/share, section balance,
   and caption length moved relative to the subfield IQR bands. For the
   explicit Tier-1 exception, use the original local `$CORPUS` and its
   annotations from `sinum-study` Stage 1. Keep `--out-dir` outside the library.
   ```bash
   SCRIPTS="$HOME/.gemini/config/plugins/comp-math-writing/skills/math-literature-co-study/scripts"
   python3 "$SCRIPTS/quant_profile_corpus.py" \
     --corpus "<BENCH>/corpus" \
     --manuscript "<path/to/revised_manuscript.tex>" \
     --out-dir "<BENCH>/post_write_audit"
   ```
2. **LaTeX Hard-Guardrail Audit**: Run the automated audit from
   `math-paper-style-benchmark` Step 3 (checking for software/solver names,
   explanatory `[...]` theorem titles, captions `> 180` chars with balanced
   braces, and submission-portal boilerplate sections) and resolve every
   unjustified hit. Recompile LaTeX if available to confirm zero new errors or
   layout regressions.
3. **Emit a Study-to-Write Traceability Table**: Report concisely to the user
   how each major revision maps back to specific learned items in
   `sinum-dossier.md` (`[P1]`, `[P2]`, ...) and `QUANT_PROFILE.md` (`Before`
   → `After` vs. Subfield IQR), plus any intentionally retained deviations.
4. **Recommended Next Gate**: Offer either:
   - Post-revision Codex dossier check (`run_codex_study.py --mode review --dossier <sinum-dossier.md>`), and/or
   - Full **`sinum-referee`** pre-submission review (Mode B: AGY + Codex Dual-
     Referee Editorial Panel).
