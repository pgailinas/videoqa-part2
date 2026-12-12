---
title: E009 — Question-Conditioned Temporal Attention
parent: Experiments
nav_order: 9
has_toc: true
---

# E009 — Question-Conditioned Temporal Attention

| Field | Value |
|---|---|
| Experiment | `E009_QuestionConditionedTemporalAttention` |
| Scientific group | Group D — Alternative Student Methods |
| Reference condition | [E003 — Total-Loss Selection](E003_TotalLossSelection.md) |
| Representation | E003's frozen 512-dimensional segment-semantic embeddings, retained as an ordered sequence |
| Notebooks Used | 25 — reused E003 segment representations; 27 — attention-model training and VideoQA evaluation; 28 — comparison and analysis |

## Purpose

**E003 averages its segment embeddings into one video vector; E009 keeps those same embeddings as a sequence and learns how to weight them for each question–answer candidate.** Fixed averaging may conceal relevant evidence even when individual segments contain useful information.

**Research question:** Does learned attention over E003's ordered segment representations improve supervised VideoQA compared with whole-video mean pooling and interaction scoring?

The hypothesis was that candidate-conditioned attention would expose useful temporal evidence lost during fixed aggregation. The primary success criterion required higher test accuracy than E003 and a paired confidence interval for the improvement entirely above zero, accounting for questions that share a video.

## Design

E009 reuses E003's `student_segment_semantic_representations.csv` from Notebook 25. The source student, its weights, and the stored segment values remain frozen. The six-second `set_001` segmentation, shared CLIP question-answer inputs, dataset splits, and held-out protocol are unchanged.

**Configuration and controls.**

| Setting | E003 reference | E009 | Purpose |
|---|---|---|---|
| Source representation learner | E001-trained student, epoch 2 selected by E003 | Same frozen student | Hold segment representations fixed |
| Input to answer model | One mean-pooled video vector | Ordered segment-semantic sequence | Preserve individual segments |
| Segment duration | Six seconds, `set_001` | Same | Hold temporal sampling fixed |
| Text input | CLIP question-answer embeddings | Same | Retain candidate inputs |
| Aggregation | Whole-video arithmetic mean | `question_answer_temporal_attention` | Learn candidate-specific evidence weighting |
| Answer scorer | Interaction | Temporal-attention model | Score the candidate-conditioned representation |
| Position information | Removed by mean pooling | Sinusoidal positional encodings | Make segment position available |
| Parameter-free cosine | Applicable | Not part of this condition | Evaluate the specified learned interface |

Although the canonical experiment name says “question-conditioned,” the attention query includes both the question and an answer candidate. Each of the five candidates can therefore assign different weights to the video segments. This differs from question-only selection, which supplies the same selected video evidence to every candidate.

**Attention architecture.** Segments are ordered by `segment_index`, projected into a 256-dimensional hidden space, and combined with deterministic sinusoidal positional encodings. Each candidate embedding is projected into the same hidden space and queries all valid segments through one cross-attention block with four heads. The block includes residual connections, normalization, and a 512-dimensional feed-forward component. The scoring head combines the initial candidate query, the attention-updated query, their elementwise product, and their absolute difference.

Videos retain their variable sequence lengths. Batches are padded to their longest sequence, and a padding mask excludes the added positions from attention. Segment identifiers and sampled-frame provenance remain associated with the sequence.

**Training and evaluation.** Notebook 27 configures 10 epochs, batch size 128, learning rate 0.001, weight decay 0.00001, dropout 0.20, and random seed 42. Training uses Adam and five-choice cross-entropy loss. Only the downstream attention model is trained with NExT-QA training answers; the E003 representation learner is unchanged. Validation accuracy selects the retained model. E009 specifies one learned method rather than searching across multiple scorer families.

The evaluation uses 34,132 training, 4,996 validation, and 8,564 test questions. Test predictions are frozen before test answers are joined. No replacement cosine or mean-pooling result is introduced as an E009 parameter-free method. Notebooks 24–26 are not separately executed for E009 because it reuses E003's representations.

The comparison with E003 changes both temporal aggregation and the answer scorer. It tests the complete attention-based system, rather than isolating attention or positional encoding as a single factor.

**Evaluation integrity.** Source checks verify the E003 segment artifact and its checksum. Evaluation checks cover five candidates per question, contiguous segment ordering, finite values, split isolation, unique valid test predictions, and attention weights aligned with valid segment identifiers. Padded positions receive no attention, and evaluation attention weights normalize over valid segments. See [Notebook 27](27_Representation_VideoQA.md) for implementation and [Notebook 28](28_Analyze_Results.md) for comparative analysis.

## Code Changes

E009 replaces fixed video averaging with candidate-specific cross-attention over the frozen segment sequence.

**Pseudocode:**

```text
For each video:
    Load E003's frozen segment embeddings in segment-index order.
Within each batch:
    Pad video sequences and mark which positions contain real segments.
    Project segment embeddings and add positional encodings.
For each of the five question-answer candidates:
    Project its CLIP embedding to form an attention query.
    Attend to the video segments, excluding padded positions.
    Update the query using attention and the feed-forward block.
    Combine the initial and updated queries, their product,
        and their absolute difference to compute an answer score.
Train downstream parameters using training answers only.
Select on validation accuracy, freeze the model, and predict test answers.
```

Implementation: `27_Representation_VideoQA_E009.ipynb`, Step 4, **Align QA Records with Text and Video Representations**, aligns the ordered segment inputs. Step 7, **Build Grouped Five-Choice QA Samples**, constructs sequence-based samples. Step 9, **Train Learned Methods and Select on Validation**, implements `sinusoidal_position_encoding`, `TemporalCrossAttentionBlock`, `QuestionAnswerTemporalAttentionModel`, and `collate_grouped_samples` for batch padding and masks.

In `TemporalCrossAttentionBlock`, the candidate query attends to the segment keys and values using `key_padding_mask`. In `QuestionAnswerTemporalAttentionModel`, `segment_projection`, `query_projection`, and `score_head` implement the learned input and scoring transformations. Step 10, **Freeze the Selected Method and Generate Test Predictions**, records predictions and candidate attention diagnostics. See [Notebook 27](27_Representation_VideoQA.md).

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Supervised candidate-conditioned temporal attention | 3,144 / 8,564 | **36.71%** | 78.5% |
| Parameter-free cosine | Not applicable | Not applicable | Not applicable |

The downstream model has 1,053,441 trainable parameters and achieved 34.21% validation accuracy. Supervised CLIP-relative performance divides E009 accuracy by E000's supervised accuracy of 46.75% and expresses the ratio as a percentage. It is a comparative index, not another accuracy measurement.

| Comparison | E009 accuracy change | Finding |
|---|---:|---|
| Versus E003 — primary comparison | −0.71 percentage points | No reliable improvement was established. |
| Versus E000 — CLIP benchmark | −10.04 percentage points | The analysis supports lower accuracy than the CLIP system. |

The primary success criterion was not met. Paired analysis compares correctness on the same test questions and accounts for questions sharing one of the 1,000 test videos. Detailed uncertainty estimates, statistical tests, and additional comparisons belong in [Results and Insights](Results_and_Insights.md).

**Interpretation.** The tested attention model does not demonstrate improved use of E003's frozen segment representations. Its observed accuracy is slightly below the fixed-aggregation reference, although the comparison does not establish a reliable decline. This does not show that the source segments contain no useful temporal information.

Attention weights describe how the model weights its inputs; they do not verify that it found the true moments supporting an answer. Positional encoding makes order available but does not by itself demonstrate temporal reasoning. Because aggregation and scoring change together, the outcome cannot be attributed to attention alone.

A separate comparison that holds the scoring architecture fixed while varying mean pooling, attention, and positional information could help distinguish the contribution of each mechanism. E009 establishes the result for this specific candidate-conditioned attention design, without demonstrating that it closes the student-to-CLIP performance gap.
