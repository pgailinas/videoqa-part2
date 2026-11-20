---
title: E003 — Total-Loss Selection
parent: Experiments
nav_order: 3
has_toc: true
---

# E003 — Total-Loss Selection

| Field | Value |
|---|---|
| Experiment | `E003_TotalLossSelection` |
| Reference condition | [E001 — Semantic Selection](E001_SemanticSelection.md) |
| Representation | Frame-wise Conv2D student; 256-dimensional segment latents and normalized 512-dimensional semantic outputs |
| Notebooks Used | 24 — reused E001 training checkpoints; 25 — representation generation; 26 — semantic diagnostics; 27 — VideoQA evaluation; 28 — comparison and analysis |

## Purpose

E001 selected epoch 10 using validation candidate discrimination, while its lowest validation total training objective occurred at epoch 2. These selection rules may favor different representation properties and different downstream uses.

**Research question:** How does selecting the checkpoint with the lowest validation total loss affect VideoQA compared with selecting by validation answer discrimination?

The original hypothesis was that semantic selection would produce better direct CLIP-space candidate discrimination than total-loss selection, while a learned downstream answer model might respond differently. E003 tests the alternative selection rule using the same training run.

## Design

E003 reuses the exact retained `epoch_002_model.pt` checkpoint from E001's single 20-epoch training run. It begins its own processing at Notebook 25. The student is not retrained, and E001's training artifacts remain the source of the model.

**Configuration and controls.**

| Setting | E001 reference | E003 | Reason |
|---|---|---|---|
| Checkpoint-selection rule | Validation candidate discrimination | Minimum validation total loss | Compare two definitions of checkpoint quality |
| Selected checkpoint | Epoch 10 | Epoch 2 (`epoch_002_model.pt`) | Use the checkpoint selected by each rule |
| Source training run | E001 | Same E001 run | Avoid introducing a separate training run |
| Architecture and objectives | Frame-wise Conv2D; reconstruction plus semantic distillation | Same | Isolate checkpoint selection |
| Representation dimensions | 256-dimensional latent; normalized 512-dimensional semantics | Same | Retain downstream interfaces |
| Parameter-free evaluation | Cosine similarity | Same | Assess direct semantic discrimination |
| Retained supervised scorer | Interaction | Interaction | Assess learned downstream adaptation |

The executed `25_Validate_Student_Representations_E003.ipynb`, Step 0, **Configure Student Representation Generation**, sets `SOURCE_TRAINING_EXPERIMENT_NAME = "E001_SemanticSelection"`, `SOURCE_MODEL_EPOCH = 2`, and `SOURCE_MODEL_SELECTION_RULE = "minimum_validation_total_loss"`. Full representation generation is enabled, and Notebook 22 segment metadata and Notebook 23 teacher representations both use `set_001`.

Notebook 25 checks E001's training history against its artifact manifest, verifies that epoch 2 is the minimum-loss checkpoint, and records the source model checksum, training configuration fingerprint, source manifest, and selection-evidence checksum. It restores and freezes that checkpoint, then generates E003's own representations across the train, validation, and test splits. The model preserves the original frame-wise encoding and mean temporal pooling; semantic video representations average segment outputs and normalize the mean.

Training data, student architecture, objectives, optimization, source artifacts, and downstream protocol remain fixed relative to E001. The changed factor is the checkpoint-selection rule and consequently the selected model weights. This comparison concerns two checkpoints from one training trajectory; it does not establish variability across independent training runs.

**Evaluation.** Notebook 26 supplies validation-only semantic diagnostics. Notebook 27 uses `student_semantic` video representations and evaluates parameter-free cosine scoring alongside learned answer scorers. The executed E003 configuration trains fusion MLP, interaction, gated, and bilinear candidates for 10 epochs, with batch size 128, learning rate 0.001, weight decay 0.00001, hidden dimension 256, dropout 0.20, and random seed 42. Validation accuracy selects the interaction scorer. These settings describe downstream answer-model training, not a new student training run.

Training answers supervise the learned answer scorers. Validation answers select the downstream method; test answers are joined only after test predictions are frozen. No test results select the student checkpoint or answer scorer.

**Validation.** The supplied Notebook 25 execution confirms restoration of E001's epoch-2 checkpoint and full representation generation. The existing E003 execution account reports complete coverage of 41,231 segments and 5,440 videos, state-dictionary compatibility, source and target manifest checks, normalized semantic outputs, and passed artifact and lifecycle gates. Notebook 27 records a complete, persisted evaluation with 8,564 held-out predictions. The existing page also reports validation-only Notebook 26 scope and split isolation.

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md) for source training, [Notebook 25](25_Validate_Student_Representations.md) for checkpoint lineage and representation generation, [Notebook 26](26_Semantic_Recognition_Evaluation.md) for semantic diagnostics, and [Notebook 27](27_Representation_VideoQA.md) for held-out evaluation.

## Code Changes

E003 reuses the student architecture, training objective, and downstream evaluation implementations. Its defining behavior is the selection and verification of a retained E001 checkpoint. The following **pseudocode** explains the checkpoint-derived path verified in the supplied executed Notebook 25; it is not a historical code diff.

**Pseudocode:**

```text
Load the E001 source manifest and verify its completed training stage.
Verify the source training history against its artifact manifest.
Sort epochs by validation total loss, then by earlier epoch for ties.
Confirm that the requested epoch is the first epoch in this ordering.
Load its retained model checkpoint and verify source identity and epoch.
Record the model checksum and selection evidence under E003 lineage.
Restore the model, freeze its parameters, and enable evaluation mode.
Generate E003 segment and video representations without retraining.
```

Implementation: `25_Validate_Student_Representations_E003.ipynb`, Step 2, **Load Notebook 22, Notebook 23, and Notebook 24 Inputs**. Relevant variables include `source_training_history_df`, `loss_selected_epoch`, `validated_source_model_epoch`, and `source_lineage`. The implementation orders `validation_total_loss` and `epoch` ascending and rejects a requested checkpoint that does not match the resulting epoch.

Model restoration is in Step 7, **Restore and Freeze the Selected Student Model**. Representation generation and video aggregation are in Step 9, **Generate Frame, Segment, and Semantic Representations**, and Step 10, **Aggregate Segment Representations to Video Level**. See [Notebook 25](25_Validate_Student_Representations.md).

The existing evaluation path is reused in `27_Representation_VideoQA_E003.ipynb`: Step 8, **Generate Parameter-Free Predictions**; Step 9, **Train Learned Methods and Select on Validation**; and Step 10, **Freeze the Selected Method and Generate Test Predictions**. See [Notebook 27](27_Representation_VideoQA.md). Configuration assignments are documented in Design rather than repeated here as code changes.

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 2,085 / 8,564 | 24.35% | 57.7% |
| Validation-selected supervised interaction | 3,205 / 8,564 | 37.42% | 80.0% |

CLIP-relative performance divides accuracy by the matching [E000 baseline](E000_CLIPBaseline.md) accuracy and expresses the ratio as a percentage. The reference is 42.18% accuracy for parameter-free cosine and 46.75% for supervised evaluation. E000 is therefore 100% within each family; these ratios are not additional accuracy measurements.

| Comparison with E001 | E003 accuracy change | Finding |
|---|---:|---|
| Parameter-free cosine | −1.05 percentage points | Semantic selection had the higher observed accuracy, but the final analysis did not establish a reliable difference after accounting for the set of comparisons. |
| Supervised interaction | +1.97 percentage points | The reported paired analysis supports improved supervised performance for the minimum-loss checkpoint. |

The comparison findings above are retained from the existing E003 page. Detailed uncertainty estimates, paired statistical tests, and adjustments across comparisons belong in [Results and Insights](Results_and_Insights.md). The supplied Notebook 27 independently confirms the supervised count, test accuracy, and validation-selected interaction scorer; the parameter-free count and cross-experiment inference are preserved from the supplied experiment page.

**Training and validation.** E003 uses E001's epoch-2 checkpoint from the retained 20-epoch run. The supervised interaction scorer achieved 36.27% validation accuracy before held-out testing. Reconstruction, teacher-agreement, and other validation diagnostics are supporting evidence; they do not substitute for VideoQA performance. See [Results and Insights](Results_and_Insights.md) for consolidated diagnostics.

**Interpretation.** Selecting a checkpoint by validation answer accuracy did not produce the best result for every scoring method. E001’s epoch-10 checkpoint scored slightly higher when answers were chosen directly by cosine similarity, although that advantage was not statistically conclusive. E003’s epoch-2 checkpoint performed better when a trained answer model used its representations. This shows why both direct scoring and learned scoring are useful when evaluating the student.

E003 therefore supports retaining both evaluation interfaces when judging student representations. It became the strongest retained supervised student condition before [E009](E009_QuestionConditionedTemporalAttention.md), and supplied the representations for that completed temporal-attention investigation. The finding applies to these checkpoints and this training run; it does not establish a universally superior selection rule.
