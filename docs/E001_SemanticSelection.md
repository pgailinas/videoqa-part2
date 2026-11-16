---
title: E001 — Semantic Selection
parent: Experiments
nav_order: 1
has_toc: true
---

# E001 — Semantic Selection

## Research Problem

A compact teacher-guided video autoencoder may imitate frozen CLIP while losing information needed for semantic recognition and VideoQA. Reconstruction loss and teacher cosine alone also may not identify the most useful retained checkpoint.

## Hypothesis

A student trained jointly for frame reconstruction and frozen-CLIP semantic distillation, with its checkpoint selected by validation candidate discrimination, will expose useful CLIP-compatible information for held-out VideoQA.

## Controlled Change

E001 is the first student-semantic condition. Relative to E000, it replaces frozen CLIP video features with a learned 256-dimensional student latent projected into normalized 512-dimensional CLIP space. This is a matched downstream benchmark, not a single-factor architecture ablation: representation learning, compression, and the video encoder all change.

## Method

- Train on 30,157 six-second segments from 3,870 training videos and validate on 4,196 segments from 570 videos.
- Encode eight ordered frames independently with a shared Conv2D encoder, mean-pool the frame latents, and project the 256-dimensional segment latent into normalized 512-dimensional CLIP space.
- Optimize equally weighted reconstruction MSE and semantic cosine distance for 20 epochs.
- Select the retained checkpoint by validation candidate top-1 accuracy, then reciprocal rank and margin; epoch 10 was selected.
- Generate complete segment and video representations with test diagnostics withheld until Notebook 27.
- Evaluate parameter-free cosine and validation-selected supervised interaction scoring on the common held-out test set.

## Implementation

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md) for training and checkpoint selection, [Notebook 25](25_Validate_Student_Representations.md) for representation generation, [Notebook 26](26_Semantic_Recognition_Evaluation.md) for validation diagnostics, and [Notebook 27](27_Representation_VideoQA.md) for held-out evaluation.

## Validation

The producing notebooks passed their required pairing, split-isolation, numerical, normalization, aggregation, checkpoint, artifact-reload, checksum, persistence, and lifecycle gates. Notebook 27 used 34,132 training, 4,996 validation, and 8,564 test questions, froze predictions before joining test labels, and produced one valid prediction per held-out question.

## Results

| Measure | Result |
|---|---:|
| Selected checkpoint | Epoch 10 |
| Checkpoint-selection validation accuracy | 26.76% |
| Selected-model reconstruction MSE | 0.01561 |
| Selected-model segment teacher cosine | 0.7685 |
| Supervised validation accuracy | 34.89% |

| Method family | Correct / total | Test accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 2,175 / 8,564 | 25.40% | 24.41–26.41% | 60.2% |
| Validation-selected supervised interaction | 3,036 / 8,564 | 35.45% | 34.38–36.57% | 75.8% |

The matching E000 denominators are 42.18% for parameter-free cosine and 46.75% for supervised evaluation.

## Statistical Comparisons

Against E000, E001 was 16.78 percentage points lower under parameter-free cosine and 11.30 points lower under supervised evaluation. Both video-clustered permutation tests had `p = 0.0002` and remained significant after Holm correction in the final prespecified family.

The checkpoint-selection comparison with E003 reversed by interface: E001 was 1.05 points higher parameter-free (`p = 0.0052`, Holm-adjusted `p = 0.0728`) but 1.97 points lower supervised (`p = 0.0004`, significant after Holm correction).

## Interpretation

E001 demonstrates measurable semantic transfer but not teacher parity. The student remains above five-choice chance and supports learned task adaptation, yet loses a substantial fraction of frozen-CLIP performance. Epoch 10's stronger candidate discrimination despite worse total loss and teacher cosine shows that reconstruction and imitation metrics are incomplete checkpoint-selection proxies.

## Contribution to the Research Program

E001 establishes the canonical student pipeline and supplies the source model and representations reused by E002 and E003. Its method-dependent checkpoint behavior motivates the explicit selection-rule comparison in E003.
