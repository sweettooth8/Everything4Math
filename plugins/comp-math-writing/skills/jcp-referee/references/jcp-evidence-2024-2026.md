# JCP revision evidence, 2024–2026

This single-reader comparison uses the first and selected later arXiv
TeX versions of 18 papers from the [source register](../../jcp-study/references/jcp-sources.md),
six per publication year. Each pair spans at least 60 days. These public
versions can differ from the submitted and published files. The observations
below concern changes in text, captions and section structure. The review
questions are interpretations. The record cannot identify who requested a
change or whether it affected acceptance.

Elapsed time ranges from 61 to 729 days with a median of 206.5. The median estimated prose change is +1328 words. 16 drafts grew and 2 shrank. The revision miner and the study profiler tokenize prose and floats differently. Compare versions within a pair only. Renamed labels, caption markup and file layout can affect the counts.

| Pair | Paper | Versions | Days | Δ words | Δ figures / tables | Observed change | Review question |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| S1 | P1 | [v1](https://arxiv.org/abs/2501.01934v1) → [2501.01934v2](https://arxiv.org/abs/2501.01934v2) | 140 | +5678 | +9 / +5 | A derivative loss has its own subsection and the results expand across flow geometries. | Does the reported field error control the surface flux actually needed? |
| S2 | P2 | [v1](https://arxiv.org/abs/2405.04230v1) → [2405.04230v3](https://arxiv.org/abs/2405.04230v3) | 220 | +2772 | +12 / -5 | The optimization outline distinguishes algorithm changes and loss changes. A higher multipole case appears. | Can one isolate the effect of the optimizer at equal stopping tolerance? |
| S3 | P3 | [v1](https://arxiv.org/abs/2305.10127v1) → [2305.10127v2](https://arxiv.org/abs/2305.10127v2) | 162 | +663 | +0 / +0 | The Poisson comparison caption drops the claim of the best three architectures. | Identify how candidates were selected and what was held fixed. |
| S4 | P7 | [v1](https://arxiv.org/abs/2503.03178v1) → [2503.03178v4](https://arxiv.org/abs/2503.03178v4) | 357 | +7209 | +8 / +11 | The revision separates active learning and optimization and describes irregular-domain wave tests. | Include sampling and cumulative training costs with predictive error. |
| S5 | P12 | [v1](https://arxiv.org/abs/2203.01360v1) → [2203.01360v4](https://arxiv.org/abs/2203.01360v4) | 729 | +820 | -1 / +0 | The formulation and time-dependent parameter evolution are separated in the outline. | Can the reader obtain the parameter ODE from the variational statement? |
| S6 | P13 | [v1](https://arxiv.org/abs/2506.05150v1) → [2506.05150v2](https://arxiv.org/abs/2506.05150v2) | 193 | +2113 | +0 / +0 | Channel-flow captions and the precision legend for mode growth change. | Distinguish roundoff sensitivity of transients from that of averaged profiles. |
| S7 | P14 | [v1](https://arxiv.org/abs/2306.16996v1) → [2306.16996v2](https://arxiv.org/abs/2306.16996v2) | 309 | -155 | +3 / +1 | The outline distinguishes training of experts and weights from cases with unseen flows. | Did the weighting rule see the test regime? |
| S8 | P15 | [v1](https://arxiv.org/abs/2304.13202v1) → [2304.13202v2](https://arxiv.org/abs/2304.13202v2) | 165 | +286 | +0 / +0 | The theorem labeled `thm:main2` adds observation dimensions and coverage of the domains. | Check the sampling assumptions and order of observation and training limits. |
| S9 | P16 | [v1](https://arxiv.org/abs/2505.16992v1) → [2505.16992v2](https://arxiv.org/abs/2505.16992v2) | 151 | +1439 | +3 / +0 | Grid and resolution captions distinguish velocity comparisons in the lid-driven cavity. | Which refinement, grid and reference support the accuracy claim? |
| S10 | P17 | [v1](https://arxiv.org/abs/2403.18088v1) → [2403.18088v2](https://arxiv.org/abs/2403.18088v2) | 227 | +4025 | +7 / +0 | The revision expands the discrete filter, spectra, data generation and training description. | Does the discrete divergence test use the same filter as the solver? |
| S11 | P21 | [v1](https://arxiv.org/abs/2307.06629v1) → [2307.06629v2](https://arxiv.org/abs/2307.06629v2) | 223 | +1037 | +0 / +1 | A per-cell memory table accompanies the well-balanced discretization. | Include auxiliary storage when comparing cost per degree of freedom. |
| S12 | P22 | [v1](https://arxiv.org/abs/2408.08280v1) → [2408.08280v4](https://arxiv.org/abs/2408.08280v4) | 424 | +2030 | +3 / +0 | The outline adds MAC grid identities and forced and cavity membrane cases. | Where do discrete identities enter the transfer and the area test? |
| S13 | P26 | [v1](https://arxiv.org/abs/2404.03132v1) → [2404.03132v2](https://arxiv.org/abs/2404.03132v2) | 189 | +197 | +0 / +0 | The center of mass caption gains revision markup. The comparison already appears in v1. | Does a mass correction also preserve the motion of the body? |
| S14 | P27 | [v1](https://arxiv.org/abs/2309.13555v1) → [2309.13555v2](https://arxiv.org/abs/2309.13555v2) | 181 | +1464 | +1 / -2 | A section treats mesh resolution alongside subgrid modeling. | Separate sensitivity to the wall model from grid effects. |
| S15 | P29 | [v1](https://arxiv.org/abs/2406.12652v1) → [2406.12652v2](https://arxiv.org/abs/2406.12652v2) | 119 | +677 | +0 / +0 | Energy and component mass captions gain punctuation. Both diagnostics were present in v1. | Check the evolution law of each quantity separately. |
| S16 | P30 | [v1](https://arxiv.org/abs/2310.11831v1) → [2310.11831v4](https://arxiv.org/abs/2310.11831v4) | 61 | -27 | +0 / +0 | The revision clarifies fourth-order constrained transport and the cloud–shock panel mapping. | Which order is proved or observed, and which test measures robustness? |
| S17 | P31 | [v1](https://arxiv.org/abs/2508.19965v1) → [2508.19965v3](https://arxiv.org/abs/2508.19965v3) | 236 | +2431 | +2 / +0 | A lemma proof and dynamical behavior appear in the outline. Captions compare modified and original energies. | Which energy is controlled for the stated time steps? |
| S18 | P32 | [v1](https://arxiv.org/abs/2407.18587v1) → [2407.18587v2](https://arxiv.org/abs/2407.18587v2) | 256 | +1217 | +3 / +0 | A comparison section covers two additional mesh-free methods. Captions track instability amplitude and energy deviation. | Does the competing method use comparable resolution and initialization? |

## How to use the comparisons

- **Equations and claims.** S8 changes a theorem despite no net figure
  change. S10 links a discrete operator to a time-dependent diagnostic.
  Check both the mathematical assumptions and the exact implemented step.
- **Error and observables.** S1, S12, S13 and S17 suggest testing a
  derived quantity separately. A well-resolved field can still leave a
  gradient, geometric measure or physical energy under-resolved.
- **Fair comparison.** S4, S6, S9, S11, S14 and S18 motivate matching
  resolution, precision, storage and total work. Choose controls according
  to the claim. S3 and S16 illustrate why a small caption change can affect
  how a comparison is read.

For a local audit open `jcp-2024-2026-cohort/COHORT_INDEX.md` and follow
the pair to `revision_diff.md` and the two source trees. Retain S IDs when
extracting subsets. Cite the draft itself for every [simulated review](../SKILL.md)
finding. The sample contains published work only and cannot estimate
acceptance probability.
