---
title: E000 — Frozen CLIP Baseline
parent: Experiments
nav_order: 0
has_toc: true
---

# E000 — Frozen CLIP Baseline

| Field | Value |
|---|---|
| Experiment | `E000_CLIPBaseline` |
| Scientific group | Group A — Reference Baseline |
| Reference condition | Baseline for the Part 2 experiments; no predecessor condition |
| Representation | Shared frozen-CLIP 512-dimensional video and question-answer embeddings |
| Notebooks Used | 21 — shared text representations; 22 — shared segment metadata; 23 — shared video representations; 27 — VideoQA evaluation; 28 — verification and analysis |

## Purpose

The student and frozen-CLIP variant experiments use a common reference evaluated on the same questions. E000 establishes frozen-CLIP performance under the shared Part 2 evaluation protocol.

**Research question:** How well do frozen CLIP representations answer NExT-QA questions using direct cosine scoring and a trained answer model under the Part 2 evaluation protocol?

E000 establishes that benchmark rather than testing an improvement over another Part 2 condition. The expectation was that CLIP's shared video-text space would provide a strong reference for evaluating learned student representations and alternative aggregation methods.

## Design

E000 reuses the immutable question-answer representations from Notebook 21 and the `set_001` video representations from Notebook 23. Notebook 22 supplies the six-second segment metadata used to generate those video representations. Each whole-video embedding is the normalized arithmetic mean of its normalized segment embeddings.

**Baseline settings.**

| Setting | E000 condition | Purpose |
|---|---|---|
| Video representation family | `clip` | Evaluate the frozen teacher representation directly |
| Video source | Notebook 23, `set_001` | Fix the shared six-second segmentation and embeddings |
| Video aggregation | Mean normalized segment embeddings, then normalize the mean | Produce one whole-video vector |
| Representation dimensions | 512-dimensional video and question-answer vectors | Support direct shared-space scoring |
| Parameter-free scorer | Cosine similarity | Evaluate without training an answer model |
| Selected supervised scorer | `interaction` | Evaluate task adaptation using frozen representations |
| Evaluation scope | Common NExT-QA train, validation, and held-out test splits | Support matched comparisons across experiments |

**Two evaluation methods.** Parameter-free scoring compares each video's fixed embedding with its five question-answer candidate embeddings and chooses the highest cosine similarity. It uses no trained answer model.

Supervised evaluation trains candidate answer scorers using NExT-QA training labels and selects a method using validation accuracy. The selected E000 method is the interaction scorer, which combines projected video and candidate-text vectors with their elementwise product and absolute difference. Only the answer model is trained; the CLIP representations remain frozen.

The selected supervised method is frozen before generating final test predictions. Test answers are joined only after predictions are fixed and do not guide training or selection. The held-out evaluation covers 8,564 questions from 1,000 videos. Notebook 28 analyzes the predictions and compares results across experiments.

E000 evaluates shared frozen-CLIP representations directly. Student autoencoder training and student checkpoint selection do not apply.

**Evaluation integrity.** The evaluation contains exactly one prediction per test question, with no duplicate annotation identifiers and all predictions within the five valid answer choices. Training, validation, and test splits remain separate, and test answers do not influence model selection.

See [Notebook 21](21_CLIP_Text_Representations.md), [Notebook 22](22_Prepare_Video_Segments.md), and [Notebook 23](23_CLIP_Video_Representations.md) for shared input generation; [Notebook 27](27_Representation_VideoQA.md) for evaluation; and [Notebook 28](28_Analyze_Results.md) for verification and comparative analysis.

## Code Changes

The baseline implementation combines whole-video CLIP aggregation with direct cosine scoring and supervised interaction scoring. The following **pseudocode** summarizes these methods.

**Whole-video representation and direct scoring.**

**Pseudocode:**

```text
For each video:
    Average its normalized frozen-CLIP segment embeddings.
    Normalize the mean to obtain one whole-video embedding.
For each question:
    Normalize the video vector and five question-answer candidate vectors.
    Compute cosine similarity between the video and each candidate.
    Choose the candidate with the highest score.
```

Video aggregation belongs to [Notebook 23](23_CLIP_Video_Representations.md). Direct scoring is implemented in `27_Representation_VideoQA.ipynb`, Step 8, **Generate Parameter-Free Predictions**, by `cosine_scores`. The implementation uses candidate order to resolve equal maximum scores through `argmax`. See [Notebook 27](27_Representation_VideoQA.md).

**Supervised interaction scoring.** The answer model learns how to use the fixed representations without updating CLIP.

**Pseudocode:**

```text
For each video and question-answer candidate pair:
    Project the video and text embeddings into a learned feature space.
    Concatenate the projected vectors, their elementwise product,
        and their elementwise absolute difference.
    Pass the combined features through the answer-scoring head.
Train answer models using training labels only.
Select the method using validation accuracy and freeze it.
Generate test predictions before joining test answers for evaluation.
```

Implementation: `27_Representation_VideoQA.ipynb`, Step 9, **Train Learned Methods and Select on Validation**, including the `interaction` branch of `FusionModel`; and Step 10, **Freeze the Selected Method and Generate Test Predictions**. See [Notebook 27](27_Representation_VideoQA.md).

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 3,612 / 8,564 | 42.18% | 100.0% |
| Validation-selected supervised interaction | 4,004 / 8,564 | **46.75%** | 100.0% |

Both methods evaluate 8,564 questions from 1,000 videos.

The supervised system scored 4.57 percentage points higher than direct cosine scoring. This descriptive comparison shows the observed difference between direct scoring and a trained answer model; it does not establish statistical significance.

E000 defines 100% CLIP-relative performance separately for each method family. Other experiments divide their accuracy by 42.18% for parameter-free evaluation or 46.75% for supervised evaluation. These ratios supplement absolute accuracy; 100% does not mean every question was answered correctly.

See [Results and Insights](Results_and_Insights.md) for uncertainty estimates and consolidated paired comparisons with student and frozen-CLIP variants.

**Interpretation.** Frozen CLIP provides a matched Part 2 benchmark for both direct scoring and learned scoring. The supervised result includes adaptation to NExT-QA training answers, so it measures the complete representation-plus-answer-model system. The parameter-free result measures direct use of the fixed shared video-text space.

The benchmark is specific to these representations, aggregation, and scoring methods; it does not establish an upper bound on VideoQA performance. Whole-video mean pooling discards segment order and does not select evidence for a particular question.

E000 supplies the baseline accuracies and CLIP-relative denominators used throughout the E000–E009 investigation. Its role is to make student, segment-selection, sampling, architecture, and temporal-attention results comparable under a common evaluation protocol.
