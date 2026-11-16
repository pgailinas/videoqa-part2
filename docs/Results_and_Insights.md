---
title: Results and Insights
nav_order: 29
has_toc: true
---

# Results and Insights

> **Results status:** E000 through E009 are complete. The latest executed Notebook 28 validated ten eligible experiments, analyzed eighteen retained method results, and computed 73 compatible paired comparisons without changing experiment artifacts.

This page is the project-wide synthesis. Individual experiment pages preserve each problem, hypothesis, controlled change, validation evidence, and result. Notebook pages remain the implementation reference.

## Experimental Program

| Experiment | Controlled question | Outcome |
|---|---|---|
| [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) | What is the matched frozen-CLIP reference? | 46.75% supervised accuracy and the reference for relative reporting. |
| [E001 — Semantic Selection](E001_SemanticSelection.md) | Can a teacher-guided student expose useful CLIP-compatible information? | Useful transfer, but substantially below E000. |
| [E002 — Student Latent](E002_StudentLatent.md) | Does E001's internal latent retain VideoQA information? | Retained most E001 supervised capability. |
| [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | Does semantic checkpoint selection beat minimum-loss selection? | The preferred checkpoint reversed by evaluation interface. |
| [E004 — Semantic Only](E004_SemanticOnly.md) | Does removing reconstruction improve the student? | No material held-out change relative to E001. |
| [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md) | Does one question-relevant segment beat whole-video averaging? | Neither the small cosine gain nor supervised decline was significant. |
| [E006 — Question-Only Top-2 Segments](E006_QuestionOnlyTop2Segments.md) | Does a second localized segment restore context? | Recovered supervised performance but remained tied with E000 and E005. |
| [E007 — CLIP Three-Second Segments](E007_CLIPThreeSecondSegments.md) | Does denser fixed segmentation improve frozen CLIP? | No; the continuation gate failed. |
| [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md) | Does order-sensitive clip encoding improve the student? | No supported cosine gain over E003; supervised performance was lower. |
| [E009 — Question-Conditioned Temporal Attention](E009_QuestionConditionedTemporalAttention.md) | Does learned temporal attention improve E003? | The primary E009-over-E003 criterion failed. |

All experiments use the same 8,564-question held-out test inventory. E002 and E009 reuse verified source representations. E000 and E005–E007 consume frozen shared CLIP artifacts directly. Inapplicable Notebook 24–26 stages are explicitly recorded rather than treated as missing work.

## Metric Conventions

Absolute accuracy is the primary descriptive result. Confidence intervals and paired tests use absolute question correctness while resampling or sign-flipping complete videos.

```text
CLIP-relative performance = experiment accuracy / matching E000 accuracy × 100
```

E000 parameter-free cosine accuracy, 42.18%, is 100% for the parameter-free family. E000 supervised accuracy, 46.75%, is 100% for the supervised family. Values from different method families do not share a denominator.

The secondary chance-adjusted index is retained only on this synthesis page:

```text
chance-adjusted CLIP-relative = (experiment accuracy − 20%) / (matching E000 accuracy − 20%) × 100
```

It shows retained improvement above five-choice chance. It is not used for confidence intervals, hypothesis tests, or success decisions.

## Shared Data and Evaluation Scope

| Measure | Verified value |
|---|---:|
| NExT-QA videos | 5,440 |
| NExT-QA annotations | 47,692 |
| CLIP question-answer candidate representations | 238,460 |
| Six-second segments (`set_001`) | 41,231 |
| Three-second segments (`set_002`) | 80,065 |
| Notebook 27 training / validation / test questions | 34,132 / 4,996 / 8,564 |
| Held-out video clusters | 1,000 |

Every retained Notebook 27 result passed exact-scope, duplicate, split-isolation, representation, finite-value, label-withholding, prediction-completeness, artifact-reload, checksum, persistence, and lifecycle gates. Test predictions were frozen before labels were joined.

## Student Training and Representation Evidence

E001 trained on 30,157 segments from 3,870 videos and validated on 4,196 segments from 570 videos. All 20 epoch checkpoints were retained. Epoch 10 maximized validation candidate discrimination; epoch 2 minimized validation total loss and became E003.

| Measure | E003 epoch 2 | E001 epoch 10 |
|---|---:|---:|
| Validation candidate accuracy | 24.92% | **26.76%** |
| Candidate mean reciprocal rank | 0.4982 | **0.5112** |
| Video teacher cosine | **0.8287** | 0.8224 |
| Reconstruction MSE | 0.01759 | **0.01561** |
| Segment teacher cosine | **0.8023** | 0.7685 |
| Combined validation loss | **0.21530** | 0.24712 |

E004 removed reconstruction from the optimized objective; epoch 5 was selected. E008 replaced the frame-wise Conv2D encoder and temporal mean with an order-sensitive clip-wise Conv3D autoencoder; epoch 11 was selected.

| Measure | E004 semantic-only | E008 Conv3D |
|---|---:|---:|
| Selected checkpoint | Epoch 5 | Epoch 11 |
| E008 trainable parameters | — | 18,331,459 |
| Validation candidate accuracy | 26.68% | 26.10% |
| Validation video teacher cosine | 0.8270 | 0.8206 |
| Selected-model reconstruction MSE | Diagnostic only | 0.02895 |

Notebook 25 generated complete 41,231-segment and 5,440-video representation inventories for each applicable condition. E008 exposes no independent frame-latent artifact. All applicable student conditions later use an order-insensitive mean across segments to form video representations.

## Validation Semantic Diagnostics

Notebook 26 evaluates student semantic representations on 570 validation videos and 4,996 annotations. These are diagnostic measurements, not held-out VideoQA results.

| Condition | Candidate accuracy | Candidate MRR | Mean top-negative margin | Retrieval MRR | Video teacher cosine |
|---|---:|---:|---:|---:|---:|
| CLIP benchmark | 44.16% | 0.6426 | +0.00129 | 0.3243 | 1.0000 |
| E003 student semantic | 24.92% | 0.4982 | −0.00687 | 0.0450 | 0.8287 |
| E004 semantic-only | 26.68% | 0.5110 | −0.00625 | 0.0557 | 0.8270 |
| E008 Conv3D semantic | 26.08% | 0.5067 | −0.00644 | 0.0463 | 0.8206 |

E004's stronger validation diagnostics did not yield E003's stronger supervised test result, confirming that teacher imitation and validation separation cannot substitute for downstream evaluation.

## Held-Out VideoQA Results

### Absolute and CLIP-Relative Results

| Experiment | Method | Correct | Accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---|---:|---:|---:|---:|
| E005 | Parameter-free cosine | 3,650 | **42.62%** | 41.45–43.72% | **101.1%** |
| E006 | Parameter-free cosine | 3,635 | **42.45%** | 41.34–43.60% | **100.6%** |
| E000 | Parameter-free cosine | 3,612 | **42.18%** | 41.04–43.32% | **100.0%** |
| E007 | Parameter-free cosine | 3,610 | **42.15%** | 40.97–43.29% | **99.9%** |
| E001 | Parameter-free cosine | 2,175 | **25.40%** | 24.41–26.41% | **60.2%** |
| E004 | Parameter-free cosine | 2,140 | **24.99%** | 24.04–26.02% | **59.2%** |
| E008 | Parameter-free cosine | 2,100 | **24.52%** | 23.53–25.49% | **58.1%** |
| E003 | Parameter-free cosine | 2,085 | **24.35%** | 23.40–25.31% | **57.7%** |
| E000 | Supervised interaction | 4,004 | **46.75%** | 45.65–47.83% | **100.0%** |
| E006 | Supervised interaction | 3,988 | **46.57%** | 45.39–47.71% | **99.6%** |
| E007 | Supervised interaction | 3,980 | **46.47%** | 45.27–47.67% | **99.4%** |
| E005 | Supervised interaction | 3,924 | **45.82%** | 44.63–46.96% | **98.0%** |
| E003 | Supervised interaction | 3,205 | **37.42%** | 36.29–38.50% | **80.0%** |
| E009 | Supervised temporal attention | 3,144 | **36.71%** | 35.62–37.84% | **78.5%** |
| E004 | Supervised interaction | 3,044 | **35.54%** | 34.40–36.65% | **76.0%** |
| E001 | Supervised interaction | 3,036 | **35.45%** | 34.38–36.57% | **75.8%** |
| E002 | Supervised fusion MLP | 2,936 | **34.28%** | 33.16–35.38% | **73.3%** |
| E008 | Supervised fusion MLP | 2,905 | **33.92%** | 32.80–35.09% | **72.6%** |

### Question-Type Diagnostics

Notebook 28 also separates held-out accuracy by the NExT-QA question-type codes `CH`, `CW`, `DC`, `DL`, `DO`, `TC`, `TN`, and `TP`. These plots are descriptive diagnostics: the notebook does not compute question-type confidence intervals or hypothesis tests, and its saved output does not print the complete cross-experiment per-type table. Exact E003 and E009 values below come instead from their retained Notebook 27 outputs, which report the underlying counts and accuracies.

The displayed results support four conclusions:

1. `DL` is the strongest question type across both method families, while the other types are substantially more difficult.
2. E000 and the E005–E007 frozen-CLIP variants preserve broadly similar type-by-type profiles. Their small changes do not reveal a consistent question-type advantage for hard localization or denser segmentation.
3. The student-derived parameter-free methods remain well below the frozen-CLIP group on the largest visual gaps, especially `CH`, `CW`, `DL`, `DO`, `TC`, `TN`, and `TP`; `DC` is comparatively compressed.
4. E009 exceeds E003 descriptively on `DO` and `TP`, but trails it on the other six types. The largest positive difference occurs for `TP`, which contains only 93 held-out questions.

| Question type | Questions | E003 correct | E003 accuracy | E009 correct | E009 accuracy | E009 minus E003 |
|---|---:|---:|---:|---:|---:|---:|
| `CH` | 1,173 | 400 | 34.10% | 382 | 32.57% | −1.53 points |
| `CW` | 3,329 | 1,168 | 35.09% | 1,139 | 34.21% | −0.87 points |
| `DC` | 322 | 150 | 46.58% | 147 | 45.65% | −0.93 points |
| `DL` | 483 | 290 | 60.04% | 286 | 59.21% | −0.83 points |
| `DO` | 600 | 262 | 43.67% | 278 | 46.33% | +2.67 points |
| `TC` | 1,165 | 445 | 38.20% | 422 | 36.22% | −1.97 points |
| `TN` | 1,399 | 461 | 32.95% | 455 | 32.52% | −0.43 points |
| `TP` | 93 | 29 | 31.18% | 35 | 37.63% | +6.45 points |

<a href="images/graphs/28_question_type_accuracy_parameter_free.png" target="_blank">
  <img src="images/graphs/28_question_type_accuracy_parameter_free.png" width="1000" alt="Parameter-free held-out VideoQA accuracy by NExT-QA question type for eligible E000 through E008 experiments">
</a>

*Parameter-free question-type accuracy. E002 and E009 are absent because those experiments do not define a parameter-free method.*

<a href="images/graphs/28_question_type_accuracy_supervised.png" target="_blank">
  <img src="images/graphs/28_question_type_accuracy_supervised.png" width="1000" alt="Validation-selected supervised held-out VideoQA accuracy by NExT-QA question type for E000 through E009">
</a>

*Validation-selected supervised question-type accuracy, including E009 question-conditioned temporal attention.*

These diagnostics show limited category-specific redistribution rather than uniform degradation, but they do not replace the all-question paired comparisons below. Per-type inferential claims would require video-clustered uncertainty and multiplicity-aware testing within question type.

### Secondary Chance-Adjusted Index

| Experiment | Parameter-free chance-adjusted CLIP-relative | Supervised chance-adjusted CLIP-relative |
|---|---:|---:|
| E000 | 100.0% | 100.0% |
| E001 | 24.3% | 57.8% |
| E002 | Not applicable | 53.4% |
| E003 | 19.6% | 65.1% |
| E004 | 22.5% | 58.1% |
| E005 | 102.0% | 96.5% |
| E006 | 101.2% | 99.3% |
| E007 | 99.9% | 99.0% |
| E008 | 20.4% | 52.0% |
| E009 | Not defined | 62.5% |

This secondary view makes the student gap more visible: E003 retains 80.0% of E000's raw supervised accuracy but 65.1% of E000's improvement above chance.

## Statistical Comparisons

Notebook 28 used 2,000 video-clustered bootstrap replicates and 5,000 video-clustered permutation replicates. Both method-family omnibus tests had `p = 0.0002`. Pairwise conclusions depend on prespecified comparisons and Holm correction.

| Comparison | Method family | Difference in stated orientation | Cluster permutation p | Holm conclusion |
|---|---|---:|---:|---|
| E005 minus E000 | Parameter-free | +0.44 points | 0.2174 | Not significant |
| E005 minus E000 | Supervised | −0.93 points | 0.0856 | Not significant |
| E001 minus E003 | Parameter-free | +1.05 points | 0.0052 | Adjusted `p = 0.0728`; not significant |
| E001 minus E003 | Supervised | −1.97 points | 0.0004 | Significant after correction |
| E006 minus E005 | Parameter-free | −0.18 points | 0.5703 | Not significant |
| E006 minus E005 | Supervised | +0.75 points | 0.1484 | Not significant |
| E007 minus E000 | Parameter-free | −0.02 points | 0.9322 | Adjusted `p = 1.0000` |
| E007 minus E000 | Supervised | −0.28 points | 0.5927 | Adjusted `p = 1.0000` |
| E008 minus E003 | Parameter-free | +0.18 points | 0.6781 | Adjusted `p = 1.0000` |
| E008 minus E003 | Supervised | −3.50 points | 0.0002 | Significant after correction |
| E009 minus E003 | Supervised | −0.71 points | 0.2136 | Adjusted `p = 1.0000` |

E009's success criterion required a positive E009-minus-E003 difference and a video-clustered paired interval entirely above zero. The observed difference was negative, so the criterion failed. Question-level McNemar values remain descriptive; video-clustered inference governs conclusions.

## Interpretation

1. The students acquire useful semantic information, but none approaches matched frozen-CLIP performance.
2. Checkpoint choice is interface-dependent: E001 improves the cosine point estimate, while E003 is significantly stronger under supervised interaction scoring.
3. Most E001 supervised capability is already present in its internal latent; its semantic-interface advantage does not survive correction.
4. Removing reconstruction loss does not materially change held-out VideoQA.
5. Hard question-only localization and denser segmentation do not reliably improve frozen CLIP.
6. E008 validates an order-sensitive Conv3D student but does not improve the matched representation result.
7. E009 learns valid candidate-specific temporal weights but does not improve upon E003.
8. Teacher cosine, reconstruction quality, validation separation, and supervised test utility measure different properties.
9. CLIP-relative percentages improve readability but do not change paired statistical conclusions.

The negative temporal results do not establish that temporal order is irrelevant. E007 changes sampling under order-insensitive aggregation, E008 changes the complete student architecture, and E009 changes the downstream temporal-attention interface. Each rules out a specific tested mechanism rather than every possible temporal model.

## Research Objectives

| Objective | Status | Evidence |
|---|---|---|
| Acquire CLIP-compatible semantic information | Partially achieved | Student semantic vectors are normalized and useful, but remain below E000. |
| Retain useful video information | Achieved at a limited level | Latent and semantic interfaces support above-chance supervised VideoQA. |
| Improve VideoQA over frozen CLIP | Not achieved | E000 remains the strongest supervised result. |
| Identify effective temporal improvements | Tested mechanisms unsuccessful | E007, E008, and E009 fail their improvement criteria. |
| Maintain a reproducible workflow | Achieved | Resumable runs, manifests, checksums, and cross-platform paths were validated. |

## Answer to the Research Question

The project demonstrates that a spatio-temporal autoencoder can acquire CLIP-compatible semantic information through teacher-guided learning while retaining information useful for VideoQA. The strongest supervised student, E003, reaches 37.42% accuracy: 80.0% of E000's raw supervised accuracy and 65.1% of its improvement above chance.

The project does not demonstrate parity with frozen CLIP or improvement from the tested temporal mechanisms. E000 reaches 46.75%. Semantic-only training, denser segmentation, a Conv3D autoencoder, and question-conditioned attention do not close the gap under their controlled comparisons.

## Next Research Priorities

1. Treat E005–E009 as completed branches rather than automatically extending the same mechanisms.
2. Preserve parameter-free and supervised interfaces because they can favor different checkpoints.
3. If optimization continues, prioritize objectives that directly target candidate ranking or hard negatives rather than teacher cosine alone.
4. Measure runtime, memory, storage, and throughput for E000 and retained students to assess the practical efficiency tradeoff.
5. Use a new experiment identity for any reconstruction-only control, alternative teacher, or substantially different temporal model.
6. Rerun read-only Notebook 28 after every retained experiment so multiplicity-adjusted conclusions remain current.
