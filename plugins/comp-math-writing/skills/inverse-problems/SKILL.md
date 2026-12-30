---
name: inverse-problems
description: >-
  Coordinate the IOP Inverse Problems journal suite. Select authoritative
  papers, study observability and regularization, write a manuscript,
  design reconstruction figures and simulate peer review.
  Inverse Problems 期刊套件、反问题文献学习、论文修改与投稿预审。
---

# Inverse Problems workflow

Use this suite for the IOP journal *Inverse Problems*. Confirm the user's
target when another journal has a similar title. A manuscript about an
inverse problem can also target a different venue.

Start at the requested stage. For a full project keep one record per claim.

| Unknown and admissible set | Observations and geometry | Noise and model error | Guarantee or diagnostic | Limitation | Draft location |
| --- | --- | --- | --- | --- | --- |

1. [inverse-problems-study](../inverse-problems-study/SKILL.md) checks
   published records, compares like observation models and produces
   `inverse-problems-dossier.md` and `corpus/QUANT_PROFILE.md`.
2. [inverse-problems-write](../inverse-problems-write/SKILL.md) traces each
   result from data assumptions to reconstruction error. Compare the draft
   before and after. Give [math-publication-figures](../math-publication-figures/SKILL.md)
   units, common scales, uncertainty, reference and measured text width.
3. [inverse-problems-referee](../inverse-problems-referee/SKILL.md) also
   works directly on a draft. Return a simulated review with exact locations,
   scientific consequences and testable remedies.

Follow [project rules](../../rules/AGENTS.md). Use
`<workspace>/.comp-math-benchmark/inverse-problems-<topic>/` for work.
Both shared scripts accept `--journal ip --offline` and the alias
`--journal inverse-problems`. The linked plugin reads `local-library/ip/`.
For a copied install export `IP_LIBRARY` pointing to that directory.
Keep source papers, version pairs, page images and working copies local and
outside Git. A clean checkout includes the source register, quantitative
baseline and revision analysis. Disclose any unavailable evidence.
