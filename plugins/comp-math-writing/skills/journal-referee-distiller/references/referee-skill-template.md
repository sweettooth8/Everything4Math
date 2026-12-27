# Standard Blueprint for Generated `<journal>-referee` Skills

Every referee skill distilled by `journal-referee-distiller` should live at
`~/.gemini/config/plugins/comp-math-writing/skills/<journal-slug>-referee/`
and contain:

1. `SKILL.md` (concise, actionable operational runbook — target ~120--180 lines)
2. `references/<journal-slug>-evidence-<years>.md` (full empirical `v1 → vN`
   cohort table, quantitative revision statistics, and paper-by-paper forensic
   evidence)
3. `references/referee-report-template.md` (authentic editorial decision letter
   + Referee 1 / Referee 2 report template)

## Required Sections in Generated `SKILL.md`

- **YAML Frontmatter**: `name: <journal-slug>-referee`, rich third-person
  `description` mentioning the journal's full name, abbreviation, empirical
  basis (years & arXiv `v1 → vN` cohort), and Chinese/English trigger phrases.
- **Role & Empirical Basis**: Briefly cite the distilled cohort (year window,
  number of substantive `v1 → vN` papers analyzed jointly by AGY + Codex) and
  link to `references/<journal-slug>-evidence-<years>.md`.
- **Hard Acceptance Bars (硬指标)**: 5--7 non-negotiable criteria observed
  repeatedly in accepted revisions, each with concrete audit questions and
  cohort citations (`[S1]`, `[S3]`, ...).
- **High-Frequency Landmines (审稿雷区 / 拒稿与大修高频触发点)**: Concrete
  red flags (overclaiming, hidden parameter dependence, proof skips, toy-only
  experiments, missing literature comparisons, etc.) mapped to severity
  (`Reject`, `Major Revision`, `Minor Revision`).
- **Execution Modes**:
  - **Mode A — Fast Single-Referee Review (AGY)**: Complete structured audit of
    the user's `.tex` manuscript (and optional rendered figures) producing a
    rigorous referee report with exact section/theorem/equation/line citations.
  - **Mode B — Dual-Referee Editorial Panel (AGY + Codex, recommended before
    submission)**: AGY runs an independent Referee #1 audit while launching
    Codex as Referee #2 via `journal-referee-distiller/scripts/run_codex_distill.py --mode referee`,
    then AGY synthesizes an Associate Editor Decision Letter reconciling
    consensus blockers, unique catches from each referee, and a prioritized
    pre-submission revision checklist.
- **Decision Calibration Matrix**: Explicit thresholds distinguishing `Accept`,
  `Minor Revision`, `Major Revision`, and `Reject / Desk-Reject`.
- **Output Discipline**: Cite exact line/equation/theorem/figure locations in
  the user's manuscript, propose concrete mathematical or experimental fixes
  (not vague complaints), and respect `comp-math-writing` hard manuscript
  guardrails (`rules/AGENTS.md`).
