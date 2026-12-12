---
title: E006 — Question-Only Top-2 Segments
parent: Experiments
nav_order: 2
has_toc: true
---

# E006 — Question-Only Top-2 Segments

| Field | Value |
|---|---|
| Experiment | `E006_QuestionOnlyTop2Segments` |
| Scientific group | Group B — CLIP Temporal Optimization |
| Reference condition | [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md); [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) provides the whole-video benchmark |
| Representation | Mean of the two question-ranked frozen-CLIP segment embeddings, L2-normalized, 512-dimensional |
| Notebooks Used | 27 — question-conditioned aggregation and VideoQA evaluation; 28 — comparison and analysis |

## Purpose

A single question-selected segment may omit context needed to distinguish plausible answers. Selecting two relevant segments tests whether a small increase in retained evidence helps without averaging the entire video.

**Research question:** Does averaging the two segments most similar to a question improve VideoQA compared with selecting only the highest-ranked segment?

The hypothesis was that top-two selection would improve supervised performance relative to E005 while preserving the benefit expected from question-only selection under direct cosine scoring.

## Design

E006 reuses the frozen six-second CLIP segment embeddings and question-answer text representations used by E005. A frozen CLIP text encoder embeds the question alone. The two segments with the highest question-to-segment cosine similarity are averaged, and the mean is L2-normalized. The resulting vector is shared by all five answer candidates for that question.

**Configuration and controls.**

| Setting | E005 reference | E006 | Purpose |
|---|---|---|---|
| Representation family | `clip` | Same | Hold visual representations fixed |
| Shared text / video artifact sets | `set_001` / `set_001` | Same | Reuse the same source embeddings |
| Segment duration | Six seconds | Same | Hold temporal sampling fixed |
| Aggregation method | `question_max_segment` | `question_top_k_segments` | Retain more question-relevant evidence |
| Selected segment count | One | `LOCALIZATION_TOP_K = 2` | Test the additional segment |
| Question encoder | Frozen CLIP | `openai/clip-vit-base-patch32` | Rank segments in the shared embedding space |
| Question template | Question only | `Question: {question}` | Exclude answer candidates from selection |
| Selected-vector aggregation | Single selected vector | Arithmetic mean, then L2 normalization | Produce one question-specific video vector |
| Selected supervised scorer | Interaction | Interaction | Retain the same scorer family |

The settings are configured in `27_Representation_VideoQA.ipynb`, Step 0, **Configure Representation-Based VideoQA**. Source representations come from [Notebook 21](21_CLIP_Text_Representations.md) and [Notebook 23](23_CLIP_Video_Representations.md). No student encoder is trained, and Notebooks 24–26 do not apply.

**Selection and evaluation.** Segment ranking uses only the question and frozen embeddings, with no answer-label access. Selection is independent of the five answer candidates. Notebook 27's hard-selection implementation orders source segments by segment index and ID, then uses a stable descending similarity ranking. It averages the two selected segment vectors and normalizes the result. If only one segment vector is available, it uses that vector after normalization.

Both direct cosine scoring and learned answer scoring use this question-specific video vector. Downstream candidates are fusion MLP, interaction, gated, and bilinear scorers. Training uses 10 epochs, batch size 128, learning rate 0.001, weight decay 0.00001, hidden dimension 256, dropout 0.20, and random seed 42. Validation accuracy selects the interaction scorer.

Training answers supervise only the learned answer models. Validation selects the method, and test answers are joined only after predictions are frozen. Evaluation covers the common 8,564 test questions from 1,000 videos. E005 is the direct comparison for selection depth; E000 measures performance relative to whole-video averaging.

**Evaluation integrity.** Checks cover selected-segment membership in the source video, deterministic ranking, valid selection counts, mean aggregation, normalized outputs, complete question coverage, and split isolation. The same localized video vector is used across all answer candidates for a question. See [Notebook 27](27_Representation_VideoQA.md) for evaluation and [Notebook 28](28_Analyze_Results.md) for comparative analysis.

## Code Changes

E006 uses Notebook 27's `question_top_k_segments` path with a selection depth of two. The selection mechanism extends E005's highest-ranked-segment rule by averaging two selected embeddings. The CLIP encoders and answer-scoring implementations are reused.

**Pseudocode:**

```text
For each question:
    Encode the question alone using frozen CLIP and normalize its embedding.
    Load and normalize the source video's segment embeddings.
    Rank segments by cosine similarity to the question.
    Resolve equal scores using stable segment-index and segment-ID order.
    Select the two highest-ranked segments.
    If the video has only one segment, select that segment.
    Average the selected normalized embeddings and normalize the mean.
    Use this same video vector for all five question-answer candidates.
Score candidates directly by cosine similarity or with the trained answer model.
```

Implementation: `27_Representation_VideoQA.ipynb`, Step 4, **Align QA Records with Text and Video Representations**, in the `IS_HARD_LOCALIZATION` branch. Relevant variables include `EFFECTIVE_LOCALIZATION_TOP_K`, `selected_count`, `selected_positions`, and `pooled_embedding`. Stable sorting supplies the tie rule, and `selected_count` limits selection to the available segment inventory.

Step 6, **Construct Candidate-Level Representation Datasets**, supplies the aligned candidate inputs. Step 8, **Generate Parameter-Free Predictions**, implements direct scoring through `cosine_scores`. Step 9, **Train Learned Methods and Select on Validation**, and Step 10, **Freeze the Selected Method and Generate Test Predictions**, implement supervised evaluation. See [Notebook 27](27_Representation_VideoQA.md).

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 3,635 / 8,564 | 42.45% | 100.6% |
| Validation-selected supervised interaction | 3,988 / 8,564 | 46.57% | 99.6% |

The interaction scorer achieved 46.06% validation accuracy before held-out testing. CLIP-relative performance divides accuracy by the matching E000 result: 42.18% for parameter-free cosine and 46.75% for supervised scoring. E000 is 100% separately within each family; these indices are not additional accuracy measurements.

| Comparison | E006 accuracy change | Finding |
|---|---:|---|
| Versus E005, parameter-free cosine | −0.18 percentage points | No reliable difference was established. |
| Versus E005, supervised interaction | +0.75 percentage points | The observed increase does not establish an improvement. |
| Versus E000, parameter-free cosine | +0.27 percentage points | No reliable improvement over whole-video averaging was established. |
| Versus E000, supervised interaction | −0.19 percentage points | No reliable decline from whole-video averaging was established. |

These comparisons assess correctness on the same test questions and account for questions sharing a video. The findings reflect the analysis after accounting for the set of comparisons. Differences are calculated before rounding the displayed accuracies. See [Results and Insights](Results_and_Insights.md) for detailed statistical comparisons and uncertainty estimates.

**Interpretation.** Top-two selection provides a compact question-specific representation with observed performance close to the whole-video baseline. However, the evidence does not establish that adding a second segment improves performance, nor does the absence of a reliable difference prove equivalence.

The hypothesis is therefore not established by this evaluation. Ranking by question similarity does not guarantee that the selected segments contain all evidence needed for the answer. Averaging also discards the order and separate identities of the two segments, so this experiment does not test temporal reasoning over their sequence.

A separate comparison that preserves selected-segment order or learns how to combine the segments could test whether the limitation lies in selecting evidence or in averaging it. That would change the combination mechanism rather than merely increasing the selection depth.
