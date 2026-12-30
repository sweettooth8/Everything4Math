---
name: math-comp
description: >-
  Coordinate numerical analysis manuscript preparation for AMS Mathematics of
  Computation (Math. Comp., Math Comp, MCOMP). Route literature study, theorem
  and proof writing, computational evidence and simulated peer review.
  Math Comp 期刊套件、计算数学论文写作与投稿预审。
---

# Mathematics of Computation workflow

Identify the main computational question, the closest theorem in the
literature and the new conclusion. Record what varies, what is fixed and
where the proof or experiment establishes that conclusion. Preserve the
user's chosen journal. The archive samples numerical analysis. For other
areas of the journal collect relevant comparators before generalizing.

Start at the stage the user requests. For a full manuscript carry the same
claim and its assumptions through these stages.

1. [math-comp-study](../math-comp-study/SKILL.md) compares related papers
   with the 36-paper sample and an optional draft. Keep `math-comp-dossier.md`
   and `corpus/QUANT_PROFILE.md` with the working manifest.
2. [math-comp-write](../math-comp-write/SKILL.md) uses those comparisons to
   revise theorem statements, proofs and computational claims, then audits
   the changes. Give [math-publication-figures](../math-publication-figures/SKILL.md)
   the precise quantity each panel tests and the measured manuscript width.
3. [math-comp-referee](../math-comp-referee/SKILL.md) can review a draft
   directly. Locate objections, explain their effect on the claim and
   return a prioritized repair plan. Label simulated reviews as such.

Follow [project manuscript rules](../../rules/AGENTS.md). Use
`<workspace>/.comp-math-benchmark/math-comp-<topic>/` for working files.
Both shared scripts use `--journal mcomp --offline`. Resolve the plugin
symlink for `<Everything4Math>/local-library/mcomp` or use `MCOMP_LIBRARY`.
Read existing material in place. Keep papers, version pairs, rendered pages
and raw outputs local and outside Git. A clean install includes the aggregate
profile and referee evidence. State which sources were actually available.
