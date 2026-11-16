---
title: E006 — Question-Only Top-2 Segments
parent: Experiments
nav_order: 6
has_toc: true
---

# E006 — Question-Only Top-2 Segments

## Research Problem

E005's single selected segment may omit context needed by the learned scorer. Retaining two question-relevant segments tests whether a small amount of additional evidence recovers that loss without returning to whole-video averaging.

## Hypothesis

Mean-pooling the two CLIP segments most similar to the question will improve supervised VideoQA relative to E005 while retaining its parameter-free localization benefit.

## Controlled Change

E006 retains E005's frozen six-second CLIP segments, question-only ranking rule, data, text representations, and downstream protocol. It changes only localization depth from top one to top two and averages the two selected segment vectors. No student stages are applicable.

## Method

- Score all source-video segments against the question-only CLIP text representation.
- Select the two highest-ranked segments deterministically.
- Mean the selected vectors and L2-normalize the localized video representation.
- Apply parameter-free candidate cosine scoring and validation-selected supervised interaction scoring.
- Preserve the common train/validation/test and label-withholding protocol.

## Implementation

See [Notebook 27](27_Representation_VideoQA.md) for `question_top_k_segments` with `LOCALIZATION_TOP_K = 2`, and [Notebook 28](28_Analyze_Results.md) for E005, E006, and E000 paired comparisons.

## Validation

Notebook 27 verified two valid selected segments per eligible question, deterministic ranking, source-video membership, localized aggregation and normalization, complete evaluation inventories, split isolation, frozen test predictions, artifact integrity, persistent checksums, and experiment completion.

## Results

| Method family | Correct / total | Test accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 3,635 / 8,564 | 42.45% | 41.34–43.60% | 100.6% |
| Validation-selected supervised interaction | 3,988 / 8,564 | 46.57% | 45.39–47.71% | 99.6% |

## Statistical Comparisons

Relative to E005, E006 was 0.18 percentage points lower parameter-free (`p = 0.5703`, Holm-adjusted `p = 1.0000`) and 0.75 points higher supervised (`p = 0.1484`, not significant after correction). Relative to E000, E006 was 0.27 points higher parameter-free and 0.19 points lower supervised; neither comparison was significant after correction.

## Interpretation

E006 recovers most of E005's supervised deficit but does not provide a reliable improvement over either E005 or E000. The top-two rule remains essentially tied with whole-video averaging under both interfaces.

## Contribution to the Research Program

E006 closes the question-only hard-localization branch. Additional answer-aware or learned localization would constitute a different mechanism and requires separate justification rather than an automatic extension of top-k.
