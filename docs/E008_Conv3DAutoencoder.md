---
title: E008 — Conv3D Autoencoder
parent: Experiments
nav_order: 8
has_toc: true
---

# E008 — Conv3D Autoencoder

| Field | Value |
|---|---|
| Experiment | `E008_Conv3DAutoencoder` |
| Reference condition | [E003 — Total-Loss Selection](E003_TotalLossSelection.md) |
| Representation | Conv3D student segment latents and normalized semantic representations |
| Notebooks Used | 24 — training; 25 — representation generation; 26 — semantic diagnostics; 27 — VideoQA evaluation; 28 — comparison and analysis |

## Purpose

The earlier teacher-student autoencoder encoded frames independently and averaged their latents. That segment representation is unchanged by rearranging the frames and may lose useful motion information before semantic distillation or VideoQA evaluation.

**Research question:** Does jointly encoding an ordered clip with a Conv3D autoencoder produce more useful student representations than the frame-wise Conv2D approach?

The original hypothesis was that an order-sensitive clip encoder would preserve useful local temporal information and improve VideoQA relative to E003. The prespecified primary comparison was parameter-free cosine scoring, which evaluates the frozen semantic representation without a learned downstream answer model.

## Design

E008 replaces E003's frame-wise encoder and decoder with a clip-wise Conv3D autoencoder. Three Conv3D stages process the eight ordered frames together and produce one 256-dimensional segment latent. A ConvTranspose3D decoder reconstructs the complete clip, and a semantic head projects the latent into normalized 512-dimensional CLIP space.

**Configuration and controls.**

| Setting | E003 reference | E008 | Reason |
|---|---|---|---|
| `AUTOENCODER_ARCHITECTURE` | `framewise_conv2d_mean` | `clipwise_conv3d` | Jointly encode spatial and temporal information |
| Segment encoding | Independently encode frames, then average latents | Encode the complete ordered clip | Preserve sensitivity to frame order |
| Reconstruction | Reconstruct frames from individual frame latents | Reconstruct the clip from one segment latent | Match the changed encoder |
| Student input | Eight ordered RGB frames, each 128 × 128 | Same | Retain the Notebook 23 frame pairing |
| Segment latent / semantic output | 256 / normalized 512 dimensions | Same | Retain the downstream representation dimensions |
| Training objective | Reconstruction plus frozen-CLIP semantic distillation | Same | Retain the teacher-guided objective |
| Video aggregation | Arithmetic mean of segments; normalize semantic mean | Same | Retain the video-level interface |
| Held-out parameter-free scorer | Cosine similarity | Same | Primary representation comparison |
| Retained supervised scorer | Interaction scorer | Fusion MLP | Compare complete evaluated systems; scorer differences limit attribution |

Architecture selection is in Notebook 24, Step 0, **Configure Training Execution**; architecture-dependent settings are resolved in Step 3, **Define Teacher-Student Training Configuration**. The current uploaded notebook uses development defaults of 100 training and 100 validation videos, with persistent writes disabled. Those defaults are not the scope of the completed full E008 run described below.

**Data, training, and selection.** The completed run used 30,157 segments from 3,870 training videos and 4,196 segments from 570 validation videos. It reused Notebook 22 segment metadata and Notebook 23 frozen-CLIP targets, loading the exact ordered frame indices recorded for each teacher target. Notebook 21 supplies the shared question-answer text representations used in validation checkpoint selection.

Only student parameters are optimized, using reconstruction mean squared error and cosine-distance alignment with the frozen teacher targets. Training labels do not supervise the student optimization. Validation answer labels select the checkpoint: highest candidate top-1 accuracy, then mean reciprocal rank, then correct-answer margin, with the earlier epoch resolving any remaining tie. Twenty epoch checkpoints were retained. Test records are excluded from optimization and checkpoint selection.

Notebook 25 restores the selected E008 checkpoint, freezes the model, and generates segment and video representations across all splits. The Conv3D path has no independent frame-latent archive. Although each segment encoder is sensitive to frame order, the subsequent arithmetic mean over segments remains insensitive to segment order.

Notebook 26 restricts semantic diagnostics to validation data. Notebook 27 evaluates held-out VideoQA, with test predictions fixed before scoring against test answers; Notebook 28 provides cross-experiment analysis. The parameter-free comparison isolates the representation architecture more directly than the supervised comparison, where the answer scorers differ.

See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md), [Notebook 25](25_Validate_Student_Representations.md), [Notebook 26](26_Semantic_Recognition_Evaluation.md), [Notebook 27](27_Representation_VideoQA.md), and [Notebook 28](28_Analyze_Results.md) for processing and reproducibility details. Model-source, architecture, fingerprint, and checksum checks preserve the connection between the selected training artifact and its generated representations.

**Validation.** The existing E008 execution account reports that:

- Notebook 24 passed all 15 final gates, including teacher-student pairing, split isolation, checkpoint compatibility, selected-model reload, and verification of 18 persisted artifacts.
- Notebook 25 verified the model source and architecture, complete coverage of 41,231 segments and 5,440 videos, finite normalized semantic outputs, and recomputed video aggregation. Seven artifacts were persisted and checksum-verified.
- Notebook 26 aligned 570 validation videos and 4,996 questions with five candidates each, excluded test records, verified seven artifacts, and passed its completion gates.
- Notebook 27 produced one valid frozen prediction for each of 8,564 held-out questions.

Mixed-precision training skipped some updates when scaled gradients were nonfinite and reduced the gradient scale. The reported run completed with finite selected-model metrics and passed its completion gates; this behavior remains relevant when interpreting training stability.

## Code Changes

The following **pseudocode** summarizes the experiment-defining implementation. References identify the current uploaded Notebook 24 and Notebook 25 code, rather than a verified historical diff. These uploads have no executed outputs; the measurements below are retained from the existing E008 page.

**Joint clip encoding and reconstruction.** The Conv2D reference averages independently encoded frame latents. E008 instead learns one latent directly from the ordered clip.

**Pseudocode:**

```text
For each segment:
    Load the eight ordered frames paired with its frozen CLIP target.
    Rearrange frames from [batch, time, channels, height, width]
        to [batch, channels, time, height, width].
    Apply three Conv3D stages and project to one segment latent.
    Decode that latent through ConvTranspose3D stages.
    Restore reconstructed frames to the public input layout.
    Project the segment latent through the semantic head and normalize.
    Return reconstructions, segment latent, and semantic output.
```

Implementation: `24_Train_Teacher-Student_Autoencoder.ipynb`, Step 10, **Define the Clip-Wise Conv3D Autoencoder and Select the Architecture**. Relevant classes are `StudentClipEncoder3D`, `StudentClipDecoder3D`, and `Conv3DTeacherStudentVideoAutoencoder`; `build_student_model` selects the architecture. The reference implementation is in Step 9, **Define the Frame-Wise Conv2D Autoencoder**. See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md).

The existing training objective combines reconstruction error with weighted cosine distance from the frozen CLIP target. See [Notebook 24](24_Train_Teacher-Student_Autoencoder.md), Step 11, **Define Training Objectives and Optimization** (`compute_student_losses`). Validation-based checkpoint selection is in Step 14, **Select and Evaluate the Best Semantic Checkpoint**.

**Architecture-aware representation generation.** Notebook 25 restores the matching architecture and accepts segment outputs without requiring frame latents. Its video aggregation retains the existing mean-and-normalize behavior.

**Pseudocode:**

```text
Restore the selected checkpoint using its recorded architecture.
Verify architecture compatibility, freeze parameters, and enable evaluation mode.
For each segment in each split:
    Run the ordered frames through the frozen student.
    Save the segment latent and semantic output with segment identity.
    Do not create a frame-latent archive for the Conv3D architecture.
For each video:
    Average its segment latents to obtain the video latent.
    Average its segment semantic outputs, then normalize the mean.
    Verify coverage, finite values, and aggregation recomputation.
```

Implementation: `25_Validate_Student_Representations.ipynb`, Step 7, **Restore and Freeze the Selected Student Model**, including `build_student_model`; Step 9, **Generate Frame, Segment, and Semantic Representations**; and Step 10, **Aggregate Segment Representations to Video Level**. Relevant outputs are `segment_latent` and `semantic_output`; optional frame-latent handling uses `STUDENT_FRAME_LATENTS_AVAILABLE` and `SAVE_FRAME_LATENT_ARCHIVE`. See [Notebook 25](25_Validate_Student_Representations.md).

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 2,100 / 8,564 | 24.52% | 58.1% |
| Validation-selected supervised fusion MLP | 2,905 / 8,564 | 33.92% | 72.6% |

CLIP-relative performance is accuracy divided by the matching [E000 baseline](E000_CLIPBaseline.md) accuracy, expressed as a percentage. E000 is 100% within each family: 42.18% accuracy for parameter-free cosine and 46.75% for supervised evaluation. The index is not an additional accuracy measurement.

| Comparison with E003 | Accuracy change | Finding |
|---|---:|---|
| Parameter-free cosine — primary comparison | +0.18 percentage points | The evidence does not support an improvement from the Conv3D representation. |
| Supervised system — descriptive comparison | −3.50 percentage points | E008 scored 33.92% versus E003's 37.42%; different answer scorers prevent attributing the decline to Conv3D alone. |

The primary analysis compares correctness on the same 8,564 questions and accounts for questions sharing one of the 1,000 videos. The small observed difference does not establish that the representations are equivalent. Detailed uncertainty estimates, statistical tests, and cross-experiment comparisons belong in [Results and Insights](Results_and_Insights.md).

**Training and validation evidence.** These measurements describe model selection, reconstruction, and teacher agreement; they are separate from held-out test accuracy.

| Measure | Reported result |
|---|---:|
| Trainable parameters | 18,331,459 |
| Selected checkpoint | Epoch 11 |
| Validation selection accuracy | 26.10% |
| Validation selection mean reciprocal rank | 0.5068 |
| Selected-model reconstruction mean squared error | 0.02895 |
| Selected-model segment teacher cosine similarity | 0.7610 |
| Validation video teacher cosine similarity | 0.8206 |
| Notebook 26 validation candidate accuracy | 26.08% |
| Matching CLIP validation candidate accuracy | 44.16% |
| Validation candidate accuracy relative to matching CLIP | 59.1% |

Mean reciprocal rank summarizes how highly the correct answer is ranked; higher is better. Reconstruction error measures how closely the decoded frames match the inputs; lower is better. Teacher cosine similarity measures embedding agreement with CLIP; higher indicates closer alignment. Neither reconstruction nor teacher agreement establishes that the representation answers questions correctly.

The 59.1% validation ratio uses Notebook 26's matching CLIP benchmark. It has a different dataset and denominator from the held-out E000-based indices above.

**Interpretation.** E008 implemented and validated an order-sensitive segment encoder, but did not meet its objective of improving the student representation under the primary parameter-free comparison. Its supervised system also remained below E003 and the supervised CLIP baseline, subject to the scorer limitation.

This result does not establish that temporal order is irrelevant. It shows that the tested Conv3D autoencoder and reconstruction-plus-distillation objective did not turn local order sensitivity into better held-out VideoQA. Video-level mean pooling still removes segment order, and the evidence does not establish how the outcome would vary across repeated training runs.

E008 therefore contributes a negative result for this tested local spatiotemporal encoder. Together with [E007's segmentation investigation](E007_CLIPThreeSecondSegments.md), it motivated the question-conditioned selection over ordered segment sequences investigated in [E009](E009_QuestionConditionedTemporalAttention.md). E009 and the E000–E009 program are complete; this relationship describes the completed research path.
