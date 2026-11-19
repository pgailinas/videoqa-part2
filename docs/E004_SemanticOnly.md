---
title: E004 — Semantic Only
parent: Experiments
nav_order: 4
has_toc: true
---

# E004 — Semantic Only

## Research Problem

The E001 joint objective may force the encoder to preserve reconstruction detail that competes with semantic distillation. Removing reconstruction loss tests whether that auxiliary objective helps or harms downstream semantic utility.

## Hypothesis

A semantic-only student will improve CLIP-space alignment and held-out VideoQA relative to the otherwise matched joint reconstruction-plus-semantic E001 student.

## Controlled Change

E004 retains E001's data, frame assignments, Conv2D architecture, semantic loss, optimizer, training duration, checkpoint-selection policy, and evaluation protocol. The reconstruction-loss weight changes from 1.0 to 0.0; the reconstruction branch remains present for measurement but does not contribute to optimization.

## Method

- Train the student for 20 epochs using frozen-CLIP cosine distance as the only optimized objective.
- Retain every epoch and select the published checkpoint with validation candidate discrimination; epoch 5 was selected.
- Generate complete segment and video latent and semantic representations.
- Evaluate validation semantic diagnostics without test exposure.
- Evaluate both parameter-free cosine and validation-selected supervised interaction scoring on 8,564 held-out questions.

## Implementation

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md) for the configurable loss weights and checkpoint policy, [Notebook 25](25_Validate_Student_Representations.md) for representation generation, [Notebook 26](26_Semantic_Recognition_Evaluation.md) for validation diagnostics, and [Notebook 27](27_Representation_VideoQA.md) for held-out evaluation.

## Validation

The E004 run passed exact pairing, split isolation, semantic-normalization, checkpoint, model-reload, representation-coverage, aggregation, validation-only diagnostic, held-out prediction, checksum, persistence, and lifecycle gates. Test diagnostics remained withheld until Notebook 27 froze its predictions.

## Results

| Measure | Result |
|---|---:|
| Selected checkpoint | Epoch 5 |
| Validation candidate accuracy in Notebook 26 | 26.68% |
| Validation video teacher cosine | 0.8270 |
| Supervised validation accuracy | 34.77% |

| Method family | Correct / total | Test accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---:|---:|---:|---:|
| Parameter-free cosine | 2,140 / 8,564 | 24.99% | 24.04–26.02% | 59.2% |
| Validation-selected supervised interaction | 3,044 / 8,564 | 35.54% | 34.40–36.65% | 76.0% |

## Statistical Comparisons

E004 was 0.41 percentage points lower than E001 parameter-free and 0.09 points higher supervised. These exploratory paired comparisons did not show a supported difference. E004 also remained substantially below the matching E000 baseline in both method families.

## Interpretation

Selecting a checkpoint by validation answer accuracy did not produce the best result for every scoring method. E001’s epoch-10 checkpoint scored slightly higher when answers were chosen directly by cosine similarity, although that advantage was not statistically conclusive. E003’s epoch-2 checkpoint performed better when a trained answer model used its representations. This shows why both direct scoring and learned scoring are useful when evaluating the student.

## Contribution to the Research Program

E004 closes the matched reconstruction-regularization ablation: the tested reconstruction objective is neither the main cause of the student gap nor a demonstrated source of downstream benefit. A reconstruction-only condition would answer a different question about semantic supervision and would require a new experiment identity.
