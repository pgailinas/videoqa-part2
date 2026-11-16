---
title: E008 — Conv3D Autoencoder
parent: Experiments
nav_order: 8
has_toc: true
---

# E008 — Conv3D Autoencoder

## Research Problem

The earlier teacher-student autoencoder encoded frames independently and mean-pooled their latents. That interface is invariant to frame order and may discard local motion evidence before semantic distillation and downstream VideoQA.

## Hypothesis

Replacing the frame-wise Conv2D encoder with an order-sensitive clip-wise Conv3D autoencoder will preserve more useful temporal information and improve the student representation relative to the matched E003 condition.

The prespecified primary comparison is E008 versus E003 under the parameter-free cosine interface, because that interface most directly tests the frozen semantic representation without adding a learned downstream adapter.

## Controlled Change

E008 retains the teacher-guided reconstruction-plus-semantic objective, 256-dimensional student latent, normalized 512-dimensional semantic output, eight Notebook 23 frames per segment, NExT-QA splits, and frozen CLIP targets. It replaces E003's frame-wise Conv2D encoder and arithmetic temporal mean with a clip-wise Conv3D encoder and decoder.

The downstream supervised E008 scorer is a fusion MLP, whereas E003 uses the interaction scorer. Supervised differences therefore do not isolate the representation architecture as cleanly as the parameter-free comparison.

## Method

- Three Conv3D stages jointly encode each ordered `8 × 3 × 128 × 128` segment into one 256-dimensional clip latent.
- A ConvTranspose3D decoder reconstructs the complete clip.
- A semantic head projects the clip latent into the normalized 512-dimensional frozen-CLIP space.
- Training uses 30,157 segments from 3,870 training videos and 4,196 segments from 570 validation videos; test data are excluded from optimization and checkpoint selection.
- Twenty epochs are retained. Validation candidate top-1 accuracy, then mean reciprocal rank and margin, select the published checkpoint.
- Notebook 25 generates 41,231 segment and 5,440 video representations across all splits. Notebook 26 limits semantic diagnostics to validation data. Notebook 27 performs held-out VideoQA evaluation.

## Implementation

The selected architecture is `clipwise_conv3d`; it exposes a learned clip latent and no independent frame-latent archive. Segment representations are order-sensitive, while Notebook 25's later arithmetic mean across a video's segments remains segment-order invariant.

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md) for training, [Notebook 25](25_Validate_Student_Representations.md) for representation generation, [Notebook 26](26_Semantic_Recognition_Evaluation.md) for validation diagnostics, and [Notebook 27](27_Representation_VideoQA.md) for held-out evaluation.

## Validation

The executed E008 notebooks passed their required completion gates:

- Notebook 24 verified exact teacher-student pairing, split isolation, checkpoint compatibility, selected-model reload, 18 persisted artifacts, and all 15 final gates.
- Notebook 25 verified the exact model source and architecture, complete 41,231-segment / 5,440-video coverage, finite normalized outputs, and exact video-aggregation recomputation; seven artifacts were persisted and checksum-verified.
- Notebook 26 aligned all 570 validation videos, retained 4,996 annotations with five candidates each, prohibited test records, verified all seven artifacts, and passed every completion gate.
- Notebook 27 produced one valid frozen prediction for each of 8,564 held-out questions and supplied the test results analyzed by Notebook 28.

Mixed-precision training skipped some optimizer updates when scaled gradients were nonfinite and reduced the gradient scale as designed. The run still completed with finite selected-model metrics and passed the artifact and completion gates.

## Results

### Training and Representation Evidence

| Measure | Result |
|---|---:|
| Trainable parameters | 18,331,459 |
| Selected checkpoint | Epoch 11 |
| Validation selection accuracy | 26.10% |
| Validation selection MRR | 0.5068 |
| Selected-model reconstruction MSE | 0.02895 |
| Selected-model segment teacher cosine | 0.7610 |
| Validation video teacher cosine | 0.8206 |
| Validation candidate accuracy in Notebook 26 | 26.08% |
| Matching CLIP benchmark candidate accuracy | 44.16% |
| Validation accuracy / CLIP benchmark accuracy | 59.1% |

### Held-Out VideoQA

| Method family | Correct / total | Accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 2,100 / 8,564 | 24.52% | 23.53–25.49% | 58.1% |
| Validation-selected supervised fusion MLP | 2,905 / 8,564 | 33.92% | 32.80–35.09% | 72.6% |

CLIP-relative performance uses the matching E000 method-family result as 100%: 42.18% for parameter-free cosine and 46.75% for supervised evaluation.

The 59.1% validation ratio above compares Notebook 26 candidate accuracy with its matching validation CLIP benchmark. It is distinct from the held-out, E000-based CLIP-relative performance reported for the two VideoQA method families.

## Statistical Comparisons

### Primary Comparison

| Comparison | Absolute difference | Cluster permutation p | Holm-adjusted p | Finding |
|---|---:|---:|---:|---|
| E008 minus E003, parameter-free cosine | +0.18 points | 0.6781 | 1.0000 | No supported difference |

The primary comparison used all 8,564 paired questions clustered within 1,000 videos. Statistical testing used absolute paired correctness, not the CLIP-relative display index.

### Descriptive Supervised Comparison

E008's supervised accuracy was 3.50 points below E003 (33.92% versus 37.42%). Because the retained downstream scoring architectures differ, this is evidence about the complete evaluated systems rather than a single-factor test of Conv3D alone.

## Interpretation

E008 successfully implemented and validated an order-sensitive segment encoder, but it did not improve the representation under the prespecified parameter-free comparison. Its parameter-free result was essentially tied with E003, and its supervised system performed worse than E003 and substantially below the supervised CLIP baseline.

The result does not show that temporal order is irrelevant. It shows that this Conv3D autoencoder, trained with the tested reconstruction and frozen-CLIP distillation objectives, did not convert order sensitivity into better held-out VideoQA. High teacher cosine and acceptable reconstruction quality are diagnostic evidence, not proof of task usefulness.

## Contribution to the Research Program

E008 provides a controlled negative result for learned local spatiotemporal encoding. Together with E007's denser segmentation result, it shifted the remaining temporal investigation toward question-conditioned selection over ordered segment sequences in E009 rather than further increasing encoder complexity alone.
