---
name: journal-referee-distiller
description: >-
  Reverse-engineer closed-review top computational/applied mathematics journals
  (SIAP, SINUM, SISC, SIIMS, Inverse Problems, Math. Comp., Numer. Math., JCP, etc.)
  by mining multi-version (v1 -> vN) arXiv revision diffs of accepted/published
  papers and running joint AGY + Codex forensics to distill an evidence-backed
  `<journal>-referee` expert skill (生成指定期刊审稿专家 skill、对照 arXiv 新旧版本反推顶刊审稿雷区与硬指标).
---

# Journal Referee Distiller (arXiv `v1 → vN` Revision Forensics)

Top computational mathematics journals keep peer-review reports confidential.
Public arXiv versions show how an article changed. Treat possible referee
concerns as hypotheses. Neither the source of an edit nor the exact timing
of submission and acceptance follows from the upload history.

Use this 4-stage pipeline whenever the user asks to create or refresh a
journal-specific referee skill (e.g., `sinum-referee`, `math-comp-referee`,
`sisc-referee`, `inverse-problems-referee`), OR to emit a **full Journal Skill
Suite** (Option A namespace group modeled on `sinum` + `sinum-study` +
`sinum-write` + `sinum-referee`):
- **`<journal>-referee`**: Empirical `v1 → vN` revision-forensics referee panel
  (Stages 1--3 below).
- **`<journal>-study`** *(Full Suite Mode)*: Verified accepted-literature
  qualitative + 4-layer quantitative profiler backed by a pre-mined 30–50 paper
  Tier-1 journal baseline (`prepare_corpus.py --journal <slug>` +
  `quant_profile_corpus.py` + multimodal visual verification of the 7-class
  figure taxonomy).
- **`<journal>-write`** *(Full Suite Mode)*: Study-grounded manuscript writer
  enforcing a mandatory Study-Before-Write Gate (`<journal>-dossier.md` +
  `QUANT_PROFILE.md`), preventive anti-landmine drafting against
  `<journal>-referee`'s hard bars, and Before-vs.-After quantitative + LaTeX
  re-audits.
- **`<journal>`** *(Full Suite Mode)*: Umbrella coordinator skill routing users
  across `<journal>-study` → `<journal>-write` (+ `math-publication-figures`) →
  `<journal>-referee`.

## Stage 1: Mine & Diff a Verified Multi-Version Journal Cohort

For the archived Inverse Problems, JCP, Math. Comp., SIAP and SINUM 2024–2026 cohorts, use the existing `COHORT_INDEX.md`,
`cohort_manifest.json` and revision diffs under
`<Everything4Math>/local-library/<journal>/<journal>-2024-2026-cohort/` directly.
Use `--journal ip` for IOP Inverse Problems. Set `IP_LIBRARY` to the archive root for a copied install. Consult `inverse-problems-referee` for the evidence.
Use `--journal jcp` for Journal of Computational Physics. Its 18 pairs are a subset of the 36-paper study. Set `JCP_LIBRARY` for a copied install.
Use `--journal mcomp` for Math. Comp. The 18 archived pairs retain their
original identifiers and acceptance or publication years. Set `MCOMP_LIBRARY`
to the archive root when using a copied install.
Use `--journal siap` for SIAP. Its 30-day minimum includes the short S16 pair.
For subsets, add `--offline` to the commands below first. Without that flag,
each preset reuses stored pairs and looks up missing pairs online.
Use `--force` for a deliberate new search and refresh.

Run [scripts/mine_arxiv_revisions.py](./scripts/mine_arxiv_revisions.py) to
discover confirmed multi-version papers published/accepted in the target journal
within the desired year window (excluding submitted-only preprints and short
pre-review typo updates), download both `v1` and `vN` `.tex` sources (PDF
fallback), and compute LaTeX-aware semantic diffs:

```bash
SCRIPTS="$HOME/.gemini/config/plugins/comp-math-writing/skills/journal-referee-distiller/scripts"
COHORT="<workspace-or-scratch>/referee-mining/<journal-slug>-<years>"

# 1. Optional preview of verified multi-version candidates
python3 "$SCRIPTS/mine_arxiv_revisions.py" \
  --journal sinum --years 2024-2026 --min-span-days 60 --discover-only

# 2. Download v1 & vN and generate semantic revision_diff.md digests
python3 "$SCRIPTS/mine_arxiv_revisions.py" \
  --journal sinum --years 2024-2026 --min-span-days 60 --max-papers 15 \
  --out "$COHORT"
```

Aim for **8--15 papers classified as `SUBSTANTIVE_REVISION`** (discarding
`COSMETIC_ONLY` banner-only updates) spanning diverse subtopics of the journal.
If a cohort yields fewer than 8 substantive pairs, widen `--max-papers` or
pass explicit verified `--arxiv-ids`.

## Stage 2: Parallel Forensic Reverse-Engineering (AGY + Codex)

Read [references/distillation-rubric.md](./references/distillation-rubric.md)
so both agents apply the same 7-category forensic taxonomy and distinguish
**high-confidence referee-driven revisions** from routine author copy-editing.

- **Launch Codex in the background** via
  [scripts/run_codex_distill.py](./scripts/run_codex_distill.py):
  ```bash
  python3 "$SCRIPTS/run_codex_distill.py" \
    --mode distill \
    --cohort "$COHORT" \
    --journal "SIAM Journal on Numerical Analysis (SINUM)" \
    --years "2024-2026" \
    --effort high \
    --out "$COHORT/codex_distill.md"
  ```
- **While Codex runs, execute AGY's independent forensic reading**:
  - Read `$COHORT/COHORT_INDEX.md` and every `SUBSTANTIVE_REVISION` paper's
    `revision_diff.md` (and inspect raw `v1`/`vN` `.tex` excerpts when a
    crucial proof or hypothesis edit needs deeper context).
  - Tally recurring patterns across papers: newly inserted assumptions/lemmas/
    remarks, strengthened/relaxed theorem hypotheses, constant-dependence fixes,
    added numerical stress regimes/tables/baselines, toned-down claims, and
    newly required citations.

## Stage 3: Cross-Synthesize & Emit the `<journal>-referee` Skill

Reconcile AGY's independent findings with `$COHORT/codex_distill.md` and create
(or update) the target referee skill inside `comp-math-writing` following
[references/referee-skill-template.md](./references/referee-skill-template.md):

```text
~/.gemini/config/plugins/comp-math-writing/skills/<journal-slug>-referee/
├── SKILL.md
└── references/
    ├── <journal-slug>-evidence-<years>.md   # Empirical v1->vN evidence dossier
    └── referee-report-template.md           # Journal-authentic decision & report format
```

Every hard bar and landmine in the generated `SKILL.md` MUST trace back to real
empirical `v1 → vN` cohort evidence (`[S1]`, `[S3]`, ...) rather than generic
academic clichés, and MUST support both:
- **Fast Single-Referee Audit (AGY)**, and
- **Dual-Referee Editorial Panel (AGY = Referee 1 + Associate Editor, Codex =
  Referee 2 via `run_codex_distill.py --mode referee`)**.

## Stage 4: Update Plugin Metadata & Verify

1. Update `comp-math-writing`'s `plugin.json` description/version (if adding a
   new referee skill) and `README.md`.
2. Re-verify live discovery via Language Server `GetAllPlugins` (or manifest
   check) so the new `<journal-slug>-referee` skill is immediately active.
3. Run a quick smoke check (`--mode referee --dry-run`) to confirm the new
   referee skill wires cleanly into `run_codex_distill.py`.
