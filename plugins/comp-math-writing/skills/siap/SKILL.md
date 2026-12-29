---
name: siap
description: >-
  Coordinate SIAM Journal on Applied Mathematics (SIAP) manuscript preparation.
  Route a scientific problem through literature study, model and analysis writing,
  figures and simulated peer review. SIAP 期刊套件、应用数学论文全流程、投稿准备。
---

# SIAP manuscript workflow

Use the [journal scope](https://www.siam.org/publications/siam-journals/siam-journal-on-applied-mathematics/)
for fit. Identify the scientific question and the mathematical contribution that
answers it. For example, a scattering paper can ask which object a measurement
determines, while a transport paper may ask how geometry changes an exit time.
Keep the user's chosen journal. If a manuscript only benchmarks a solver, flag
which link to the scientific question is missing.

Choose the requested entry point. For a full project, carry the same problem,
observable, assumptions and uncertainty through all three stages.

1. [siap-study](../siap-study/SKILL.md) builds a related-paper corpus, compares
   it with the 2024–2026 SIAP sample, and writes `siap-dossier.md` plus
   `corpus/QUANT_PROFILE.md`. Record which papers actually support each choice.
2. [siap-write](../siap-write/SKILL.md) checks those artifacts before drafting,
   revises the model-to-conclusion argument and measures the resulting changes.
   Route plots to [math-publication-figures](../math-publication-figures/SKILL.md)
   with the scientific comparison each panel must show.
3. [siap-referee](../siap-referee/SKILL.md) can review a manuscript directly.
   Return located issues, their effect on the main result and a revision plan.
   Use independent reviews for a requested panel when available.

Keep project outputs in `<workspace>/.comp-math-benchmark/siap-<topic>/`.
Resolve the installed plugin symlink to find `<Everything4Math>/local-library/siap`
or use `SIAP_LIBRARY`. Read archived papers and revision pairs in place.
Start offline, reuse matching work, and keep source materials out of commits.
An installation without the private archive still includes the quantitative
baseline and revision notes. Keep journal-wide statistics, subfield findings
and the user's results distinct. Apply [project manuscript rules](../../rules/AGENTS.md).
