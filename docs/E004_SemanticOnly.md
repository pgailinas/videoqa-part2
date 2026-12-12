---
title: E004 — Semantic Only
parent: Experiments
nav_order: 7
has_toc: true
---

# E004 — Semantic Only

| Field | Value |
|---|---|
| Experiment | `E004_SemanticOnly` |
| Scientific group | Group C — Teacher–Student Representation Learning |
| Reference condition | [E001 — Semantic Selection](E001_SemanticSelection.md) |
| Representation | Frame-wise Conv2D student with a 256-dimensional latent and normalized 512-dimensional semantic output |
| Notebooks Used | 24 — student training and checkpoint selection; 25 — representation generation; 26 — validation diagnostics; 27 — VideoQA evaluation; 28 — analysis |

## Purpose

E001 trains the student to reconstruct frames and imitate frozen CLIP representations. Preserving reconstruction detail may compete with learning the information needed to distinguish answers.

**Research question:** Does removing reconstruction loss improve semantic representations and VideoQA compared with E001's joint training objective?

The hypothesis was that semantic-only training would improve CLIP-space alignment and held-out VideoQA relative to the otherwise matched joint-objective student.

## Design

E004 trains a student using frozen-CLIP cosine distance as the only optimized objective. The reconstruction branch remains in the model for measurement, but its loss has zero weight and supplies no training signal.

**Configuration and controls.**

| Setting | E001 reference | E004 | Purpose |
|---|---|---|---|
| Reconstruction-loss weight | 1.0 | 0.0 | Remove reconstruction supervision |
| Semantic-loss contribution | Active | Same | Retain frozen-CLIP distillation |
| Architecture | Frame-wise Conv2D autoencoder and semantic head | Same | Hold model structure fixed |
| Latent / semantic dimensions | 256 / normalized 512 | Same | Retain representation interfaces |
| Data and frame assignments | Shared source segments and teacher-paired frames | Same | Hold inputs fixed |
| Training duration | 20 epochs | Same | Retain training duration |
| Checkpoint-selection rule | Validation candidate discrimination | Same | Select for the same semantic criterion |
| Selected checkpoint | Epoch 10 | Epoch 5 | Use the checkpoint selected within each run |
| Parameter-free scorer | Cosine similarity | Same | Compare direct semantic scoring |
| Selected supervised scorer | Interaction | Same | Compare learned answer scoring |

The experiment changes the reconstruction-loss weight, rather than deleting the decoder or retraining the CLIP teacher. Student optimization uses frozen teacher targets and excludes test data. Validation candidate discrimination selects the checkpoint from the retained epochs. Selection uses validation answers; those answers do not contribute to student gradient updates.

Notebook 25 freezes the selected model and generates segment and video latent and semantic representations. Video-level semantics average segment outputs and normalize the mean. Notebook 26 restricts semantic diagnostics to validation data. Notebook 27 evaluates both direct cosine scoring and validation-selected supervised scoring on the common 8,564 held-out questions from 1,000 videos.

Training answers supervise downstream answer models only. Validation selects the downstream method, and test predictions are frozen before test answers are joined. This is a comparison of the tested training objectives and their selected checkpoints; it does not establish how the result varies across independent training runs.

**Evaluation integrity.** Checks cover exact student-teacher pairing, split isolation, model restoration, semantic normalization, representation coverage, and video aggregation. Held-out checks require one valid prediction per test question and exclude test-driven selection.

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md) for loss configuration and checkpoint selection, [Notebook 25](25_Validate_Student_Representations.md) for representation generation, [Notebook 26](26_Semantic_Recognition_Evaluation.md) for validation diagnostics, and [Notebook 27](27_Representation_VideoQA.md) for evaluation.

## Code Changes

E004 reuses the configurable weighted-loss implementation. Its experiment-specific change is the reconstruction weight documented in Design; it does not introduce a different student architecture.

**Pseudocode:**

```text
For each training segment:
    Encode the source frames and form the segment latent.
    Project the latent into semantic space and normalize the output.
    Compute cosine distance from the frozen CLIP target.
    Optimize the semantic objective without a reconstruction-loss contribution.
    Measure reconstruction separately as a diagnostic.
Select the checkpoint using validation candidate discrimination.
Freeze that checkpoint for representation generation and VideoQA evaluation.
```

Implementation: `24_Train_Teacher-Student_Autoencoder.ipynb`, `compute_student_losses`, under **Define Training Objectives and Optimization**. `STUDENT_RECONSTRUCTION_LOSS_WEIGHT` controls the reconstruction contribution, while `STUDENT_SEMANTIC_LOSS_WEIGHT` controls distillation. **Select and Evaluate the Best Semantic Checkpoint** implements validation-based checkpoint ranking. See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md).

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 2,140 / 8,564 | 24.99% | 59.2% |
| Validation-selected supervised interaction | 3,044 / 8,564 | 35.54% | 76.0% |

CLIP-relative performance divides accuracy by the matching E000 accuracy: 42.18% for parameter-free cosine and 46.75% for supervised scoring. These ratios supplement absolute accuracy and use separate denominators for the two methods.

| Comparison with E001 | E004 accuracy change | Finding |
|---|---:|---|
| Parameter-free cosine | −0.41 percentage points | The exploratory comparison does not establish an improvement or decline. |
| Supervised interaction | +0.09 percentage points | The exploratory comparison does not establish an improvement or decline. |

**Training and validation.** Validation selection chose epoch 5. Notebook 26 candidate accuracy was 26.68%; the downstream interaction scorer achieved 34.77% validation accuracy. These describe different stages and should not be treated as the same selection measurement. See [Results and Insights](Results_and_Insights.md) for diagnostic measurements, uncertainty, and detailed comparisons.

**Interpretation.** Removing reconstruction loss does not demonstrate better VideoQA performance under either scoring method. The semantic-only student remains substantially below the frozen-CLIP reference. The small observed differences from E001 do not establish equivalence or prove that reconstruction has no effect.

The result provides no evidence that reconstruction loss is the main cause of the student-to-CLIP performance gap in this setup. It also does not establish a downstream benefit from including that loss. A comparison across repeated training runs or different reconstruction weights could help determine whether a smaller or variable effect exists.

E004 isolates the role of the reconstruction contribution within the tested student design. It does not answer whether semantic supervision itself is necessary; a reconstruction-only condition would address that different question.
