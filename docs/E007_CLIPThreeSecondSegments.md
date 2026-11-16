---
title: E007 — CLIP Three-Second Segments
parent: Experiments
nav_order: 7
has_toc: true
---

# E007 — CLIP Three-Second Segments

## Research Problem

Six-second non-overlapping segments may smooth over short events before video aggregation. Denser fixed segmentation tests whether temporal sampling resolution limits frozen-CLIP VideoQA.

## Hypothesis

Reducing segment duration from six seconds to three seconds will preserve more localized evidence and improve E000 under the same whole-video mean and downstream evaluation.

The prespecified stopping gate requires improvement over E000 before training a matched three-second student or proceeding automatically to still denser segmentation.

## Controlled Change

E007 retains E000's frozen CLIP encoder, question-answer text set, NExT-QA splits, whole-video mean aggregation, candidate methods, and held-out protocol. It replaces the six-second Notebook 22–23 `set_001` artifacts with separately versioned three-second non-overlapping `set_002` artifacts. No student stages are applicable.

## Method

- Segment all 5,440 videos into 80,065 fixed non-overlapping three-second segments.
- Generate and validate one frozen-CLIP representation for every segment.
- Preserve `set_001` unchanged and verify complete `set_002` manifest and checksum lineage.
- Mean-pool the three-second segment representations into a normalized video vector.
- Evaluate parameter-free cosine and validation-selected supervised interaction scoring under the common protocol.

## Implementation

See [Notebook 27](27_Representation_VideoQA.md) for E007's enforced `set_002` lineage and whole-video evaluation, and [Notebook 28](28_Analyze_Results.md) for the prespecified E000 comparison.

## Validation

The shared pipeline verified 80,065 segment records, complete video coverage, deterministic frame assignments, finite normalized CLIP outputs, separately versioned manifests, checksums, and promotion. Notebook 27 additionally verified exact evaluation scope, split isolation, frozen test predictions, artifact reloads, persistent copies, and lifecycle completion.

## Results

| Measure | Result |
|---|---:|
| Three-second segments | 80,065 |
| Supervised validation accuracy | 46.96% |

| Method family | Correct / total | Test accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 3,610 / 8,564 | 42.15% | 40.97–43.29% | 99.9% |
| Validation-selected supervised interaction | 3,980 / 8,564 | 46.47% | 45.27–47.67% | 99.4% |

## Statistical Comparisons

Relative to E000, E007 was 0.02 percentage points lower parameter-free; the oriented E000-minus-E007 test had `p = 0.9322` and Holm-adjusted `p = 1.0000`. E007 was 0.28 points lower supervised; the oriented test had `p = 0.5927` and Holm-adjusted `p = 1.0000`.

## Interpretation

The hypothesis and continuation gate are not satisfied. Doubling segment density produces almost identical parameter-free performance and slightly lower supervised performance. The result isolates segment duration under order-insensitive whole-video averaging; it does not show that temporal resolution is irrelevant to order-sensitive models.

## Contribution to the Research Program

E007 closes the fixed-sampling branch before an expensive matched student retraining. Together with E005 and E006, it redirects temporal work from denser or harder fixed selection toward learned order-sensitive mechanisms tested in E008 and E009.
