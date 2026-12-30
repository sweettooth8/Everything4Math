---
name: jcp
description: >-
  Coordinate Journal of Computational Physics (JCP, J. Comput. Phys.) literature
  selection, verification, manuscript writing, figure design and simulated review.
  计算物理期刊 JCP 套件、计算方法对标、论文写作与投稿前预审。
---

# Journal of Computational Physics workflow

Use this suite for Elsevier's *Journal of Computational Physics*. Disambiguate
*The Journal of Chemical Physics* and *Journal of Computational Physics: X*
when the title, DOI or manuscript suggests a different venue.

Start with the requested stage. For a full workflow identify the physical
system, the numerical failure the method addresses, the closest credible
alternative and the observable that would distinguish them. Maintain one
row per claim across all stages.

| Claim | Model and regime | Discrete change | Reference and controls | Observable and tolerance | Evidence location | Open issue |
| --- | --- | --- | --- | --- | --- | --- |

1. [jcp-study](../jcp-study/SKILL.md) selects comparable published papers,
   checks their provenance, reads the algorithms and experiments and produces
   `jcp-dossier.md` and `corpus/QUANT_PROFILE.md`.
2. [jcp-write](../jcp-write/SKILL.md) revises against that record and compares
   the draft before and after. Send [math-publication-figures](../math-publication-figures/SKILL.md)
   the quantity, scale, reference, resolution and physical time for each panel.
3. [jcp-referee](../jcp-referee/SKILL.md) also works directly on a draft.
   Separate mathematical defects, experimental gaps and editorial suggestions.
   Return a simulated recommendation and fixes in order of consequence.

Follow [project manuscript rules](../../rules/AGENTS.md). Use
`<workspace>/.comp-math-benchmark/jcp-<topic>/` for working copies.
Both shared scripts accept `--journal jcp --offline`. The linked plugin
locates `local-library/jcp/` in the checkout. A copied install can use
`JCP_LIBRARY`. Read the archive in place. Keep PDFs, sources, revisions and
rendered pages local and outside Git. A clean checkout includes the sample
register, aggregate profile and revision evidence. State what was available.
