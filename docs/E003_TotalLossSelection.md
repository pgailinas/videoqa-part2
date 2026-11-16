---
title: E003 — Total-Loss Selection
parent: Experiments
nav_order: 3
has_toc: true
---

# E003 — Total-Loss Selection

## Research Problem

E001 selected epoch 10 using validation candidate discrimination, while the minimum validation total loss occurred at epoch 2. These criteria may favor different properties and different downstream interfaces.

## Hypothesis

Semantic checkpoint selection will improve direct CLIP-space candidate discrimination relative to minimum-total-loss selection, although the learned supervised interface may respond differently.

## Controlled Change

E003 reuses the exact retained epoch-2 checkpoint from E001's single 20-epoch training run. Training data, architecture, objectives, optimization, source artifacts, and downstream protocol remain fixed. Only the checkpoint-selection rule changes: epoch 2 minimum validation total loss versus E001's epoch 10 semantic selection.

## Method

- Verify the E001 source experiment and retained `epoch_002_model.pt` checksum.
- Generate a separate complete Notebook 25 representation stage under the E003 identity.
- Preserve the 256-dimensional latent and normalized 512-dimensional semantic interfaces.
- Run validation-only semantic diagnostics in Notebook 26.
- Evaluate parameter-free cosine and validation-selected supervised interaction scoring on the common held-out test set.

## Implementation

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md) for retained-checkpoint selection, [Notebook 25](25_Validate_Student_Representations.md) for checkpoint-derived representation lineage, [Notebook 26](26_Semantic_Recognition_Evaluation.md) for validation diagnostics, and [Notebook 27](27_Representation_VideoQA.md) for held-out evaluation.

## Validation

The executed pipeline verified the exact E001 epoch-2 source checkpoint, state-dictionary compatibility, source and target manifests, complete 41,231-segment / 5,440-video representation coverage, normalized semantic outputs, validation-only Notebook 26 scope, split isolation, frozen test predictions, and all artifact and lifecycle gates.

## Results

| Measure | Result |
|---|---:|
| Selected checkpoint | E001 epoch 2 |
| Validation total loss | 0.21530 |
| Validation candidate accuracy | 24.92% |
| Validation video teacher cosine | 0.8287 |
| Supervised validation accuracy | 36.27% |

| Method family | Correct / total | Test accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 2,085 / 8,564 | 24.35% | 23.40–25.31% | 57.7% |
| Validation-selected supervised interaction | 3,205 / 8,564 | 37.42% | 36.29–38.50% | 80.0% |

## Statistical Comparisons

Relative to E001, E003 was 1.05 percentage points lower parameter-free; the oriented E001-minus-E003 test had `p = 0.0052` and Holm-adjusted `p = 0.0728`. E003 was 1.97 points higher supervised; the oriented E001-minus-E003 test had `p = 0.0004` and remained significant after Holm correction.

## Interpretation

The hypothesis is supported only for the parameter-free point estimate, not by the final multiplicity-adjusted threshold. The supervised result favors the minimum-loss checkpoint. Checkpoint quality is therefore interface-dependent: stronger direct semantic separation and stronger learned downstream adaptation do not select the same epoch.

## Contribution to the Research Program

E003 becomes the strongest retained supervised student condition before E009 and the source representation for E009's temporal-attention experiment. It establishes that both evaluation interfaces must be retained in subsequent experiments.
