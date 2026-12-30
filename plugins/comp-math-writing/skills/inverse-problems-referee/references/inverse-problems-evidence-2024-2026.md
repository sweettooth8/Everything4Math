# Inverse Problems revision evidence, 2024–2026

This single-reader study compares 18 public arXiv TeX pairs within the
[36-paper recent sample](../../inverse-problems-study/references/inverse-problems-sources.md).
It includes 7 from 2024, 6 from 2025 and 5 from 2026. The first and selected later versions
are 101–750 days apart, with a median of 225.5 days. Neither endpoint is necessarily
the submitted or published manuscript. These changes cannot establish
private reviewer requests, acceptance criteria or acceptance probabilities.

The revision miner labels 16 pairs substantive, S8 minor and S18 cosmetic.
These labels summarize structural signals. A change to one hypothesis can
matter more than several new figures. The median estimated prose change is
+691.5 words. Differences in labels, macros and citation keys can inflate counts.
The revision miner and the study profiler measure text differently.
The final column turns observations into review prompts.

| Pair | Paper | Versions | Days | Δ words | Δ figures / tables | Observation | Review question |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| S1 | P2 | [v1](https://arxiv.org/abs/2406.06342v1) → [2406.06342v3](https://arxiv.org/abs/2406.06342v3) | 190 | +3573 | +4 / +1 | The guide expands the examples into simulated beam data, a walnut scan and PET. | Distinguish measured and simulated observations when validating the optimizer. |
| S2 | P6 | [v1](https://arxiv.org/abs/2310.07296v1) → [2310.07296v7](https://arxiv.org/abs/2310.07296v7) | 149 | +51 | +0 / +0 | Scaling-factor headings change without a net figure change. | Is the scaling actually computable from available iterates and curvature data? |
| S3 | P7 | [v1](https://arxiv.org/abs/2408.05072v1) → [2408.05072v2](https://arxiv.org/abs/2408.05072v2) | 609 | +744 | +2 / +0 | The revision adds diagrams of the gauge and graph distances. | Is the unknown determined only up to a transformation? |
| S4 | P10 | [v1](https://arxiv.org/abs/2406.05830v1) → [2406.05830v2](https://arxiv.org/abs/2406.05830v2) | 750 | -2257 | -8 / +0 | The binary design paper shortens while reorganizing the probabilistic model and design examples. | State the exact budget constraint and check feasibility of every sampled design. |
| S5 | P11 | [v1](https://arxiv.org/abs/2211.07162v1) → [2211.07162v3](https://arxiv.org/abs/2211.07162v3) | 651 | +1683 | +0 / +2 | The numerical section adds tables for randomization and probability comparisons. | How are stopping, number of realizations and noise related to the reported probability? |
| S6 | P14 | [v1](https://arxiv.org/abs/2502.14468v1) → [2502.14468v2](https://arxiv.org/abs/2502.14468v2) | 145 | +650 | +0 / +0 | The local uniqueness theorem for the elastic source problem changes. | Which class of sources, radiation condition and local geometry are required? |
| S7 | P15 | [v1](https://arxiv.org/abs/2211.03952v1) → [2211.03952v3](https://arxiv.org/abs/2211.03952v3) | 602 | +1169 | +1 / +0 | A low-rank proposition changes and a plot examines training sample count. | Separate surrogate error from error in the design criterion. |
| S8 | P16 | [v1](https://arxiv.org/abs/2505.04010v1) → [2505.04010v2](https://arxiv.org/abs/2505.04010v2) | 259 | +364 | +0 / +0 | An absolute-error caption changes without a net increase in figures. | Identify the reference potential and spectral truncation used in each panel. |
| S9 | P18 | [v1](https://arxiv.org/abs/2307.16120v1) → [2307.16120v4](https://arxiv.org/abs/2307.16120v4) | 245 | -86 | +1 / +0 | Algorithm text and the comparison of unrolled architectures change. | Is acceleration isolated from network capacity and training effort? |
| S10 | P20 | [v1](https://arxiv.org/abs/2412.16883v1) → [2412.16883v2](https://arxiv.org/abs/2412.16883v2) | 265 | +3683 | +8 / +8 | Hardware, architecture sensitivity and noise sensitivity become explicit in the outline. | Check how a surrogate changes the posterior and what speedup includes training. |
| S11 | P21 | [v1](https://arxiv.org/abs/2302.01083v1) → [2302.01083v2](https://arxiv.org/abs/2302.01083v2) | 101 | -147 | -1 / +0 | The outline names the complex geometrical optics solution and a stability theorem changes. | Which constants depend on the obstacle class, measurement and frequency? |
| S12 | P23 | [v1](https://arxiv.org/abs/2410.16590v1) → [2410.16590v5](https://arxiv.org/abs/2410.16590v5) | 206 | +6406 | +1 / +1 | The new structure covers low-rank binary designs, continuation and finite element realization. | Does optimality apply to the relaxed solution or the final binary design? |
| S13 | P25 | [v1](https://arxiv.org/abs/2507.16344v1) → [2507.16344v2](https://arxiv.org/abs/2507.16344v2) | 294 | -2242 | +0 / +2 | The ultrasound method reorganizes sampling, the adjoint operator and training. | Can the acquisition geometry and test split be reconstructed independently? |
| S14 | P27 | [v1](https://arxiv.org/abs/2311.15845v1) → [2311.15845v4](https://arxiv.org/abs/2311.15845v4) | 176 | +287 | +5 / +0 | The revision separates variational and spectral methods and adds empirical risk plots. | Which data choose the parameter and which evaluate the final risk? |
| S15 | P28 | [v1](https://arxiv.org/abs/2509.03760v1) → [2509.03760v2](https://arxiv.org/abs/2509.03760v2) | 183 | +1206 | +0 / +0 | A section treats a discrete Carleman estimate with nonhomogeneous boundary data. | Does the stability statement track mesh dependence and boundary contributions? |
| S16 | P30 | [v1](https://arxiv.org/abs/2307.03709v1) → [2307.03709v2](https://arxiv.org/abs/2307.03709v2) | 266 | +733 | +0 / +0 | The support-recovery paper adds reference keys on sparse recovery without changing the figure count. | Distinguish exact support claims from small reconstruction error. |
| S17 | P35 | [v1](https://arxiv.org/abs/2411.11538v1) → [2411.11538v2](https://arxiv.org/abs/2411.11538v2) | 127 | +1173 | +1 / +0 | The finite element estimate changes and credible margins appear in the figure comparisons. | Distinguish integration error, posterior uncertainty and ground-truth error. |
| S18 | P36 | [v1](https://arxiv.org/abs/2308.16617v1) → [2308.16617v2](https://arxiv.org/abs/2308.16617v2) | 158 | +164 | +1 / +0 | The miner reports little change but a caption for the lower-level trajectory appears. | State how the accuracy of the inner solve affects the upper-level parameter update. |

## Using the evidence

- S3, S6, S11 and S15 prompt a check of the first proof step that uses
  the available observations. State the gauge, geometry and data norm.
- S4, S7 and S12 concern design. Check constraints, approximation error
  and whether the final decision meets the stated budget.
- S5, S10, S14 and S17 distinguish uncertainty in data, stochastic
  iteration, tuning and numerical integration. Identify the source of
  randomness behind each interval or average.
- S8 and S18 warrant checking the actual figures even when a structural
  score is small. S16 illustrates why new citation keys alone are weak evidence.

Open `ip-2024-2026-cohort/COHORT_INDEX.md` in the local archive and
follow the S record to `revision_diff.md` and both source trees.
Cite the manuscript under review for each [finding](../SKILL.md).
