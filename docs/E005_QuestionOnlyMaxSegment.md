---
title: E005 — Question-Only Maximum Segment
parent: Experiments
nav_order: 5
has_toc: true
---

# E005 — Question-Only Maximum Segment

## Research Problem

E000 averages all six-second CLIP segments into one question-independent video vector. Irrelevant segments may dilute the moment needed to answer a particular question.

## Hypothesis

Selecting the single CLIP segment most similar to the question will improve parameter-free and supervised VideoQA relative to E000's whole-video mean.

## Controlled Change

E005 reuses E000's immutable six-second Notebook 23 `set_001` segment embeddings, CLIP text representations, data splits, and downstream evaluation. It replaces question-independent whole-video mean aggregation with hard question-only maximum-segment selection. Notebooks 24–26 are not applicable because no student is trained or generated.

## Method

- Represent the question with the configured question-only CLIP text template.
- Score every segment in the source video against that question representation.
- Select exactly one highest-scoring segment, with deterministic ordering for ties.
- Use the selected segment for parameter-free candidate cosine scoring and as the video input to supervised candidates.
- Train and select supervised methods using training and validation labels only; freeze test predictions before evaluation.

## Implementation

See [Notebook 27](27_Representation_VideoQA.md) for `question_max_segment`, localization validation, supervised selection, and held-out prediction generation, and [Notebook 28](28_Analyze_Results.md) for the paired E000 comparison.

## Validation

Notebook 27 verified the shared CLIP manifests, complete segment coverage for every question, deterministic one-segment selection, selected-segment membership, finite values, exact train/validation/test inventories, split isolation, label withholding, complete frozen predictions, artifact reloads, checksums, persistence, and lifecycle completion.

## Results

| Method family | Correct / total | Test accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 3,650 / 8,564 | 42.62% | 41.45–43.72% | 101.1% |
| Validation-selected supervised interaction | 3,924 / 8,564 | 45.82% | 44.63–46.96% | 98.0% |

The selected supervised method reached 45.70% validation accuracy.

## Statistical Comparisons

| Comparison | Absolute E005 difference | Cluster permutation p | Holm-adjusted result |
|---|---:|---:|---|
| E005 minus E000, parameter-free | +0.44 points | 0.2174 | Not significant |
| E005 minus E000, supervised | −0.93 points | 0.0856 | Not significant |

The tests use paired correctness clustered over 1,000 videos. The CLIP-relative index is not used for inference.

## Interpretation

The hypothesis is not supported. Hard localization slightly improves the parameter-free point estimate but reduces supervised accuracy, and neither change survives multiplicity correction. Selecting one moment changes predictions but can discard context exploited by the learned interaction scorer.

## Contribution to the Research Program

E005 motivates E006's top-two condition: retain question relevance while restoring some temporal context. It also shows that a display value above 100% CLIP-relative does not by itself imply a statistically supported improvement.
