---
title: E001 — Semantic Selection
parent: Experiments
nav_order: 4
has_toc: true
---

# E001 — Semantic Selection

| Field | Value |
|---|---|
| Experiment | `E001_SemanticSelection` |
| Scientific group | Group C — Teacher–Student Representation Learning |
| Reference condition | [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) |
| Representation | Frame-wise Conv2D student with a 256-dimensional latent and normalized 512-dimensional semantic output |
| Notebooks Used | 24 — student training and checkpoint selection; 25 — representation generation; 26 — validation diagnostics; 27 — VideoQA evaluation; 28 — comparison and analysis |

## Purpose

A compact video autoencoder may learn to imitate frozen CLIP while losing information needed to distinguish plausible answers. Reconstruction quality and agreement with the teacher also may not identify the most useful checkpoint for VideoQA.

**Research question:** Can a student trained for both reconstruction and CLIP alignment produce useful video representations when its checkpoint is selected by validation answer discrimination?

The hypothesis was that the combined objectives and semantic checkpoint selection would preserve useful CLIP-compatible information for held-out VideoQA. E001 evaluates both direct cosine scoring and a trained answer model to distinguish direct semantic alignment from learned task adaptation.

## Design

E001 replaces E000's frozen CLIP video features with student semantic representations. A shared Conv2D encoder independently maps each frame into a 256-dimensional latent. The frame latents are averaged within each segment, then projected into normalized 512-dimensional CLIP space. A decoder reconstructs each frame from its frame latent.

**Configuration and controls.**

| Setting | E000 reference | E001 | Purpose |
|---|---|---|---|
| Video encoder | Frozen CLIP | Trained frame-wise Conv2D student | Evaluate compact teacher-guided representations |
| Evaluated representation family | `clip` | `student_semantic` | Retain a CLIP-compatible scoring interface |
| Student latent | Not applicable | 256 dimensions | Compress visual information |
| Semantic output | 512-dimensional CLIP embedding | Normalized 512-dimensional student projection | Match the text embedding dimension |
| Student input | Source frames used for CLIP representations | Eight ordered RGB frames per six-second segment | Preserve exact student-teacher frame pairing |
| Student objective | Not applicable | Equally weighted reconstruction MSE and semantic cosine distance | Learn visual reconstruction and teacher alignment |
| Student training duration | Not applicable | 20 epochs | Compare checkpoints from one training trajectory |
| Student checkpoint selection | Not applicable | Validation candidate accuracy, then reciprocal rank and margin | Select for answer discrimination |
| Parameter-free scorer | Cosine similarity | Same | Compare direct shared-space scoring |
| Selected supervised scorer | Interaction | Interaction | Compare learned answer scoring |

This is a comparison of complete representation systems. Representation learning, compression, and the encoder change together, so the E000 comparison does not isolate one architectural factor.

**Training and selection.** Training uses 30,157 segments from 3,870 training videos; validation uses 4,196 segments from 570 videos. Notebook 22 supplies segment metadata, and Notebook 23 supplies frozen CLIP segment targets. The student receives the exact ordered source frames associated with each target. Only student parameters are optimized; CLIP remains frozen.

The objective adds frame-reconstruction mean squared error to cosine distance between the student semantic output and teacher target. Training answers do not supervise the student optimization. Validation answer labels select the checkpoint by comparing student video representations with Notebook 21 question-answer candidate embeddings. The ranking prioritizes candidate top-1 accuracy, then mean reciprocal rank, then the correct answer's margin over the strongest incorrect answer. An earlier epoch resolves any remaining tie. Epoch 10 is selected.

These settings and selection logic are defined in `24_Train_Teacher_Student_Autoencoder_E001.ipynb`: Step 3, **Define Teacher-Student Training Configuration**; Step 10, **Define Training Objectives and Optimization**; and Step 13, **Select and Evaluate the Best Semantic Checkpoint**.

**Representation generation and evaluation.** Notebook 25 freezes the selected student and generates segment and video representations. Semantic video vectors average the segment semantic outputs and normalize the mean. Mean pooling discards frame order within a segment and segment order within a video. Notebook 26 restricts semantic diagnostics to validation data.

Notebook 27 evaluates 34,132 training questions, 4,996 validation questions, and 8,564 held-out test questions. Its learned candidates are fusion MLP, interaction, gated, and bilinear scorers. Answer-model training uses 10 epochs, batch size 128, learning rate 0.001, weight decay 0.00001, hidden dimension 256, dropout 0.20, and random seed 42. Both shared CLIP artifact sets use `set_001`. Validation accuracy selects the interaction scorer.

Training labels supervise only the downstream answer models. Test answers do not guide student checkpoint selection or downstream method selection; predictions are frozen before test answers are joined for scoring. The evaluation checks exact question coverage, one valid prediction per held-out question, split isolation, representation normalization, and aggregation consistency.

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md), [Notebook 25](25_Validate_Student_Representations.md), [Notebook 26](26_Semantic_Recognition_Evaluation.md), and [Notebook 27](27_Representation_VideoQA.md) for implementation and processing details.

## Code Changes

E001 introduces the teacher-guided student representation in place of the frozen CLIP video representation used directly by E000.

**Frame encoding, reconstruction, and semantic alignment.**

**Pseudocode:**

```text
For each training segment:
    Load the eight source frames paired with its frozen CLIP target.
    Encode each frame independently using the shared Conv2D encoder.
    Decode each frame latent to reconstruct its input frame.
    Average the frame latents into one segment latent.
    Project the segment latent into semantic space and normalize it.
    Compute mean squared reconstruction error.
    Compute cosine distance from the frozen teacher target.
    Add the equally weighted losses and update student parameters only.
```

Implementation: `24_Train_Teacher_Student_Autoencoder_E001.ipynb`, Step 9, **Define the Teacher-Student Autoencoder**, including `StudentFrameEncoder`, `StudentFrameDecoder`, `StudentSemanticHead`, and `TeacherStudentVideoAutoencoder`. Step 10, **Define Training Objectives and Optimization**, implements the combined objective in `compute_student_losses`. See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md).

**Validation-based checkpoint selection.** The checkpoint is chosen for candidate discrimination rather than minimum reconstruction error or total loss.

**Pseudocode:**

```text
For each retained epoch checkpoint:
    Generate semantic representations using validation videos only.
    Average segment semantics per video and normalize the mean.
    Score the five question-answer candidates by cosine similarity.
    Measure top-1 accuracy, reciprocal rank, and correct-answer margin.
Rank checkpoints by these three measures, highest first.
Resolve remaining ties by choosing the earlier epoch.
Freeze the selected checkpoint for representation generation.
```

Implementation: the same E001 notebook, Step 13, **Select and Evaluate the Best Semantic Checkpoint**, including `evaluate_epoch_semantics` and `semantic_checkpoint_comparison_df`. See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md).

Notebook 25 generates representations from the selected checkpoint, and Notebook 27 applies the cosine and supervised scoring methods described in [Notebook 27](27_Representation_VideoQA.md). The learned answer model does not update the student encoder.

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 2,175 / 8,564 | 25.40% | 60.2% |
| Validation-selected supervised interaction | 3,036 / 8,564 | 35.45% | 75.8% |

CLIP-relative performance divides E001 accuracy by the matching E000 accuracy and expresses the ratio as a percentage. The denominators are 42.18% for parameter-free cosine and 46.75% for supervised evaluation. These indices supplement accuracy; they do not represent additional accuracy measurements.

| Comparison with E000 | E001 accuracy change | Finding |
|---|---:|---|
| Parameter-free cosine | −16.78 percentage points | The analysis supports lower accuracy for the student. |
| Supervised interaction | −11.30 percentage points | Learned answer scoring improves use of the student representation, but the student system remains below CLIP. |

Both declines remain supported after accounting for the set of statistical comparisons. See [Results and Insights](Results_and_Insights.md) for paired analysis, uncertainty estimates, and detailed diagnostics.

**Training and validation.** Epoch 10 achieved 26.76% validation candidate accuracy and was selected from the 20-epoch student run. Separately, the supervised interaction scorer achieved 34.89% validation accuracy. These are different selection measurements: the first chooses the student checkpoint using direct scoring; the second chooses the downstream answer model.

**Interpretation.** The student supports above-chance five-choice answering and benefits from a trained answer model, but does not match the frozen CLIP benchmark. Reconstruction quality and teacher agreement show aspects of learning without establishing equivalent VideoQA performance.

E001 alone does not establish whether validation candidate accuracy is a better checkpoint-selection rule than validation total loss. A separate experiment comparing checkpoints selected by those two rules from the same training run, while holding the evaluation protocol fixed, could test that question. Both direct cosine scoring and learned answer scoring would be needed to determine whether the preferred checkpoint depends on how its representations are used.

The evidence concerns one student training trajectory and does not establish variation across independent training runs. Mean pooling also limits conclusions about temporal understanding. E001 establishes the teacher-guided student pipeline and demonstrates the gap between learning CLIP-compatible representations and preserving CLIP's VideoQA performance.

See [Results and Insights](Results_and_Insights.md) for cross-experiment comparisons and broader analysis.

