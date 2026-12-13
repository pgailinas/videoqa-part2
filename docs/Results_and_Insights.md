---
title: Results and Insights
nav_order: 29
has_toc: true
---

# Results and Insights

This page is the project-wide synthesis. Individual experiment pages preserve each problem, hypothesis, controlled change, validation evidence, and result. Notebook pages remain the implementation reference.

## Experimental Program

The [Experiments index](Experiments.md) and individual experiment pages define the completed E000–E009 canonical experiment program. Those conditions are evaluated on the shared held-out inventory of 8,564 questions from 1,000 videos. Some train students; others reuse frozen-CLIP representations or retained student artifacts. E010 is a separate validation-only representation-space diagnostic; its results are reported separately below and are not VideoQA benchmark scores or a canonical experiment stage.

Results follow the scientific groups established in Table III of the final paper:

| Group | Scientific objective | Conditions | Evaluation role |
|---|---|---|---|
| A | Reference Baseline | E000 | Matched parameter-free and supervised VideoQA reference |
| B | CLIP Temporal Optimization | E005–E007 | Held-out VideoQA comparisons using frozen CLIP |
| C | Teacher–Student Representation Learning | E001–E004 | Held-out VideoQA and student-representation evidence |
| D | Alternative Student Methods | E008–E009 | Held-out VideoQA comparisons of alternative student interfaces |
| E | Semantic Representation Analysis | E010 | Validation-only representation diagnostic; excluded from VideoQA ranking |

## Metric Conventions

**Absolute accuracy** is the percentage of questions answered correctly. **Parameter-free cosine scoring** compares compatible 512-dimensional visual and candidate-text embeddings without training an answer model. **Supervised scoring** trains an answer model on training labels and selects it using validation performance. The two families assess different ways of using the representations.

Differences between accuracies are expressed in **percentage points**. For example, 42.62% minus 42.18% is approximately +0.44 percentage points; it is not a 0.44% relative increase. Reported differences use unrounded values, so subtracting displayed accuracies can differ slightly from the displayed difference.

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

Training, validation, and test splits remain separate. Validation data guide checkpoint and answer-model selection. Test predictions were frozen before labels were joined for scoring. Artifact validation and provenance procedures are described on the [notebook pages](Notebooks.md).

## Groups C–D — Student Training and Representation Evidence

E001 trained on 30,157 segments from 3,870 videos and validated on 4,196 segments from 570 videos. All 20 epoch checkpoints were retained. Epoch 10 maximized validation candidate discrimination; epoch 2 minimized validation total loss and became E003.

| Measure | E003 epoch 2 | E001 epoch 10 |
|---|---:|---:|
| Validation candidate accuracy | 24.92% | **26.76%** |
| Candidate mean reciprocal rank | 0.4982 | **0.5112** |
| Video teacher cosine | **0.8287** | 0.8224 |
| Reconstruction MSE | 0.01759 | **0.01561** |
| Segment teacher cosine | **0.8023** | 0.7685 |
| Combined validation loss | **0.21530** | 0.24712 |

<a href="images/graphs/24_checkpoint_selection_20_epochs.png" target="_blank">
  <img src="images/graphs/24_checkpoint_selection_20_epochs.png" width="1000" alt="Validation candidate performance and video-level teacher agreement across all 20 retained E001 training checkpoints">
</a>

*Validation behavior across all 20 retained E001 training checkpoints. The dotted marker identifies epoch 2, selected by the loss-monitor criterion and reused by E003; the dashed marker identifies epoch 10, selected by validation candidate discrimination and retained by E001. Candidate accuracy, mean reciprocal rank, and teacher agreement are validation diagnostics; test annotations were excluded from checkpoint selection.*

E004 removed reconstruction from the optimized objective; epoch 5 was selected. E008 replaced the frame-wise Conv2D encoder and temporal mean with an order-sensitive clip-wise Conv3D autoencoder; epoch 11 was selected. Both used validation candidate discrimination for checkpoint selection. E008's reference, E003, instead uses minimum validation total loss, so the E008–E003 comparison changes both architecture and checkpoint selection.

| Measure | E004 semantic-only | E008 Conv3D |
|---|---:|---:|
| Selected checkpoint | Epoch 5 | Epoch 11 |
| E008 trainable parameters | — | 18,331,459 |
| Validation candidate accuracy | 26.68% | 26.10% |
| Validation video teacher cosine | 0.8270 | 0.8206 |
| Selected-model reconstruction MSE | Diagnostic only | 0.02895 |

**Reading the training measurements.** Candidate accuracy measures how often the correct answer ranks first. Mean reciprocal rank (MRR) gives more credit when the correct item appears nearer the top of a ranked list; higher is better. Reconstruction mean squared error (MSE) measures differences between reconstructed and input pixels; lower is better. Teacher cosine measures embedding alignment with CLIP; higher indicates closer imitation, not independently verified semantic correctness. Combined validation loss is the weighted training objective and is comparable only under matching loss definitions.

Notebook 25 generated complete 41,231-segment and 5,440-video representation inventories for each applicable condition. E008 exposes no independent frame-latent artifact. Fixed-vector student conditions use an order-insensitive mean across segments to form one video vector (256-dimensional for E002; normalized 512-dimensional semantic vectors for E001, E003, E004, and E008). E009 instead consumes the ordered sequence of frozen E003 segment vectors.

## Groups C–D — Validation Semantic Diagnostics

Notebook 26 evaluates student semantic representations on 570 validation videos and 4,996 annotations. These are diagnostic measurements, not held-out VideoQA results.

| Condition | Candidate accuracy | Candidate MRR | Mean top-negative margin | Retrieval MRR | Video teacher cosine |
|---|---:|---:|---:|---:|---:|
| CLIP benchmark | 44.16% | 0.6426 | +0.00129 | 0.3243 | 1.0000 |
| E003 student semantic | 24.92% | 0.4982 | −0.00687 | 0.0450 | 0.8287 |
| E004 semantic-only | 26.68% | 0.5110 | −0.00625 | 0.0557 | 0.8270 |
| E008 Conv3D semantic | 26.08% | 0.5067 | −0.00644 | 0.0463 | 0.8206 |

The **top-negative margin** is the correct candidate's score minus the highest-scoring incorrect candidate's score; a negative average indicates that an incorrect candidate scores higher on average. **Retrieval MRR** measures the rank of the matching item in the retrieval task. These diagnostics examine properties of the embedding space rather than the performance of a trained answer model.

E004 has higher validation candidate accuracy than E003, while E003 has higher supervised test accuracy. The differing rankings illustrate why validation semantic diagnostics cannot substitute for downstream evaluation. The 44.16% CLIP diagnostic uses validation data and is separate from E000's 42.18% held-out parameter-free reference.

## Groups A–D — Held-Out VideoQA Results

### Absolute and CLIP-Relative Results

Every row evaluates the same 8,564 test questions. E002 and E009 do not define a parameter-free condition. Supervised rows report each condition's validation-selected answer model; these are complete-system comparisons when scorer families differ.

The visual input column uses the final paper's convention: number of vectors × dimensions per vector. `N` is the number of segments in the video, not the eight sampled frames per segment. A per-question vector is shared by all five candidate answers; E009 retains the ordered sequence for candidate-conditioned aggregation. See [Experiments](Experiments.md) for the representation construction and scientific comparisons.

**Why include a 95% interval?** Accuracy is measured on a finite collection of videos. The interval describes uncertainty in that estimate by repeatedly resampling whole videos with all their questions. Questions about one video can share difficulty, so treating them as independent would overlook that dependence. A 95% confidence procedure is intended to cover the underlying accuracy in about 95% of repeated applications under its assumptions. It does not measure variation from retraining the model with different seeds.

Individual intervals describe uncertainty in each accuracy. Whether two methods differ is assessed using their paired predictions on the same questions, not by checking whether their separate intervals overlap.

| Group | Experiment | Method | Visual input | Correct | Accuracy | Video-clustered 95% interval | CLIP-relative performance |
|---|---|---|---|---:|---:|---:|---:|
| A | E000 | Parameter-free cosine | 1 × 512 per video | 3,612 | **42.18%** | 41.04–43.32% | **100.0%** |
| A | E000 | Supervised interaction | 1 × 512 per video | 4,004 | **46.75%** | 45.65–47.83% | **100.0%** |
| B | E005 | Parameter-free cosine | 1 × 512 per question | 3,650 | **42.62%** | 41.45–43.72% | **101.1%** |
| B | E005 | Supervised interaction | 1 × 512 per question | 3,924 | **45.82%** | 44.63–46.96% | **98.0%** |
| B | E006 | Parameter-free cosine | 1 × 512 per question | 3,635 | **42.45%** | 41.34–43.60% | **100.6%** |
| B | E006 | Supervised interaction | 1 × 512 per question | 3,988 | **46.57%** | 45.39–47.71% | **99.6%** |
| B | E007 | Parameter-free cosine | 1 × 512 per video | 3,610 | **42.15%** | 40.97–43.29% | **99.9%** |
| B | E007 | Supervised interaction | 1 × 512 per video | 3,980 | **46.47%** | 45.27–47.67% | **99.4%** |
| C | E001 | Parameter-free cosine | 1 × 512 per video | 2,175 | **25.40%** | 24.41–26.41% | **60.2%** |
| C | E001 | Supervised interaction | 1 × 512 per video | 3,036 | **35.45%** | 34.38–36.57% | **75.8%** |
| C | E002 | Supervised fusion MLP | 1 × 256 per video | 2,936 | **34.28%** | 33.16–35.38% | **73.3%** |
| C | E003 | Parameter-free cosine | 1 × 512 per video | 2,085 | **24.35%** | 23.40–25.31% | **57.7%** |
| C | E003 | Supervised interaction | 1 × 512 per video | 3,205 | **37.42%** | 36.29–38.50% | **80.0%** |
| C | E004 | Parameter-free cosine | 1 × 512 per video | 2,140 | **24.99%** | 24.04–26.02% | **59.2%** |
| C | E004 | Supervised interaction | 1 × 512 per video | 3,044 | **35.54%** | 34.40–36.65% | **76.0%** |
| D | E008 | Parameter-free cosine | 1 × 512 per video | 2,100 | **24.52%** | 23.53–25.49% | **58.1%** |
| D | E008 | Supervised fusion MLP | 1 × 512 per video | 2,905 | **33.92%** | 32.80–35.09% | **72.6%** |
| D | E009 | Supervised temporal attention | N × 512 per video | 3,144 | **36.71%** | 35.62–37.84% | **78.5%** |

### Question-Type Diagnostics

Notebook 28 also separates held-out accuracy by NExT-QA question type. The codes identify causal how (`CH`) and why (`CW`), descriptive count (`DC`), location (`DL`) and other (`DO`), and temporal when (`TC`), next (`TN`) and previous (`TP`) questions. The [dataset's evaluation code](https://github.com/doc-doc/NExT-QA/blob/main/eval_mc.py) combines previous and next questions for its before/after category; this project's diagnostics keep them separate.

These plots and counts are descriptive: no question-type confidence intervals or hypothesis tests are reported. The E003 and E009 table uses their retained Notebook 27 counts and accuracies.

The displayed results show four descriptive patterns:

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

E009's changes relative to E003 vary by question type, but these observations do not establish category-specific advantages. Such claims would require paired uncertainty estimates that account for video grouping and the number of category comparisons. The all-question paired comparisons below remain the basis for the overall conclusions.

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

Notebook 28 used 2,000 video-clustered bootstrap replicates to estimate uncertainty and 5,000 video-clustered permutation replicates for paired tests. The tests use absolute correctness, not CLIP-relative indices.

**Paired comparisons** compare two methods on the same questions. **Video clustering** keeps all questions from a video together. For uncertainty intervals, bootstrap resampling draws videos with replacement. For the paired permutation test, the direction of the methods' correctness differences is randomly reversed for whole videos to construct a reference distribution under no systematic advantage.

**The p-value** measures how often a difference at least as extreme as the observed one arises under the test's no-difference model. It is not the probability that the hypothesis is true or the probability that a result occurred by chance.

**Holm correction** accounts for testing multiple comparisons: examining many pairs increases the risk of declaring an advantage that is not real. It adjusts the comparison p-values to control that risk across the declared test family. The conclusions below use the adjusted results at the 0.05 threshold; the permutation-p column contains the unadjusted values. “Not significant” means the evidence is insufficient to establish a difference under this procedure, not that the methods are equivalent.

The omnibus tests ask whether all eligible methods in a family perform alike. Both had `p = 0.0002`, indicating differences somewhere within each family. They do not identify which pair differs; that requires the pairwise analysis.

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

For example, E001's parameter-free advantage over E003 has an unadjusted `p = 0.0052`, but its Holm-adjusted `p = 0.0728` does not meet the 0.05 threshold. E003's supervised advantage over E001 does remain significant after correction. The two interfaces therefore support different conclusions about the checkpoint comparison.

E008's supervised deficit relative to E003 is statistically supported for the evaluated systems. It cannot be attributed solely to Conv3D: the conditions also differ in checkpoint selection and retained answer scorer. Statistical evidence of a system difference does not remove those design differences.

E009's success criterion required a positive E009-minus-E003 difference and a video-clustered paired interval entirely above zero. Its observed difference was negative, so it did not satisfy the criterion. The nonsignificant adjusted result does not establish equivalence with E003.

Question-level McNemar tests count questions on which only one method is correct, but do not account for questions sharing a video. They are supplementary diagnostics; the video-clustered analysis governs the reported conclusions.

## Group E — Semantic Representation Analysis (E010)

E010 tested whether E003 student semantic vectors preserve a dog/cat distinction. For each video, one 512-dimensional whole-video vector from E000 and one from E003 are independently compared with fixed 512-dimensional CLIP text prompts, without a supervised answer model. It verified and scored 78 validation videos selected from NExT-QA dog/cat mentions: 60 dog-only, 16 cat-only, and 2 overlaps. Mean paired E000/E003 cosine was `0.85318`, which measures representation agreement rather than semantic correctness.

### Annotation-Derived Prompt Separation

| Condition | Dog-only correct | Cat-only correct | Single-label correct | Macro accuracy |
|---|---:|---:|---:|---:|
| E000 CLIP | 59/60 (98.3%) | 14/16 (87.5%) | 73/76 (96.1%) | 92.9% |
| E003 student | 60/60 (100%) | 0/16 (0%) | 60/76 (78.9%) | 50.0% |

E003 selected the dog prompt for every dog-only and cat-only annotation candidate. E000 selected the annotation-matching prompt for most candidates in both classes. This class asymmetry is evidence of an E003 dog-prompt bias under the fixed prompt pair, but the targets come from question and correct-answer text rather than visual confirmation.

<a href="images/graphs/e010_fiftyone_e000_e003_shared_pca_dot_map.png" target="_blank">
  <img src="images/graphs/e010_fiftyone_e000_e003_shared_pca_dot_map.png" width="1000" alt="Shared PCA map of E000 and E003 representations for the 78 annotation-derived E010 dog and cat candidates">
</a>

*Shared PCA projection of the 78 E010 candidates, with one E000 circle and one E003 triangle per video. Colors represent annotation-derived targets. The projection is exploratory representation-space context, not evidence of visible-animal recognition.*

### Completed Manual Review

The completed review contains 78 unique labels whose video IDs exactly match the 78 scored validation candidates. The label inventory is 55 dog, 14 cat, 2 both, 4 neither, and 3 unclear.

| Visual-review label | n | E000 matching prompt higher | E003 matching prompt higher | E000 mean signed margin | E003 mean signed margin |
|---|---:|---:|---:|---:|---:|
| Dog | 55 | 54/55 (98.2%) | 55/55 (100%) | +0.036637 | +0.015166 |
| Cat | 14 | 13/14 (92.9%) | 0/14 (0%) | −0.027577 | +0.010461 |
| Dog or cat combined | 69 | 67/69 (97.1%) | 55/69 (79.7%) | Not aggregated | Not aggregated |

<a href="images/graphs/e010_fiftyone_signed_prompt_margin_comparison.png" target="_blank">
  <img src="images/graphs/e010_fiftyone_signed_prompt_margin_comparison.png" width="900" alt="E000 and E003 signed dog-versus-cat CLIP prompt margins for all 78 manually reviewed E010 videos">
</a>

*Signed dog-versus-cat prompt margins for all 78 manually reviewed videos. Positive values favor the dog prompt, negative values favor the cat prompt, and the dotted diagonal marks equal E000 and E003 margins. Colors identify the manual visual-review labels.*

E003 favors dog on all 69 reviewed dog-or-cat videos, including every reviewed cat. E000 favors the matching prompt on 67 of 69. This confirms a dog-prompt bias for E003 within the selected sample, but it is not a general recognition estimate: candidate selection is annotation-driven and only 14 reviewed videos are cats. E000’s source artifact also records its CLIP revision as unavailable, so exact revision equality with the pinned prompt encoder cannot be verified.

## Interpretation

1. **Group A — Reference Baseline:** E000 remains the strongest supervised condition and defines the matched reference separately for both evaluation families.
2. **Group B — CLIP Temporal Optimization:** The E005–E007 question-only selection and denser-segmentation conditions do not establish improvements over their references. E007 changes both segment duration and frame-sampling density under fixed whole-video averaging.
3. **Group C — Teacher–Student Representation Learning:** The tested students support above-chance VideoQA but remain below E000. Checkpoint choice is interface-dependent: E001 has the higher cosine point estimate without an adjusted significant advantage, while E003 is significantly stronger under supervised interaction scoring. E002 retains 73.3% of supervised E000 accuracy using one 256-dimensional vector per video (half the reference dimensionality), and E004 does not establish an improvement from removing reconstruction; scorer differences and the missing reconstruction-only control limit causal attribution.
4. **Group D — Alternative Student Methods:** E008 does not establish a parameter-free improvement over E003 and has lower supervised accuracy. E009 retains the ordered sequence of `N` 512-dimensional vectors rather than E003's single vector but does not establish an improvement over E003. Architecture, checkpoint selection, aggregation, and scorer differences prevent attributing either complete-system result to one temporal mechanism; attention weights are not verified temporal localization.
5. **Group E — Semantic Representation Analysis:** E010 shows an E003 dog-prompt bias under its fixed prompt pair and annotation-selected sample. It is not a held-out VideoQA result or a general recognition estimate.
6. Across groups, teacher cosine, reconstruction quality, validation separation, and supervised test utility measure different properties. CLIP-relative percentages improve readability but do not change paired statistical conclusions.

These temporal findings apply to the tested conditions and evaluation protocol. They do not establish that temporal order is irrelevant or exclude other objectives, sampling policies, architectures, or answer interfaces. The reported uncertainty also does not establish robustness across repeated training runs.

## Research Objectives

| Objective | Finding | Evidence |
|---|---|---|
| Acquire CLIP-compatible semantic information | Partially achieved | Student semantic vectors are normalized and useful, but remain below E000. |
| Retain useful video information | Achieved at a limited level | Latent and semantic interfaces support above-chance supervised VideoQA. |
| Improve VideoQA over frozen CLIP | Not achieved | E000 remains the strongest supervised result. |
| Identify effective temporal improvements | No improvement established | E007, E008, and E009 do not establish gains under their primary comparisons. |
| Preserve traceable experimental evidence | Supported by artifact controls | Manifests, checksums, source lineage, and split checks connect evaluated outputs to their inputs and configurations. These controls are not independent replication. |

## Answer to the Research Question

The teacher-guided autoencoders produce CLIP-compatible semantic representations and retain information useful for VideoQA. The strongest supervised student condition, E003, reuses a frame-wise Conv2D autoencoder with temporal averaging; it is not the order-sensitive Conv3D condition. Its single 512-dimensional whole-video vector reaches 37.42% accuracy (80.0% of E000's supervised accuracy). E002 retains 73.3% at half the representation dimensionality. Reduced output dimensionality alone does not establish reduced encoder complexity or inference cost. A matched reconstruction-only control would be needed to isolate how much of that capability is caused by teacher guidance.

The project does not demonstrate parity with frozen CLIP or an improvement from the tested temporal mechanisms. E000 reaches 46.75%. Removing reconstruction, changing fixed aggregation or segment duration, introducing Conv3D, and learning candidate-conditioned attention do not establish the intended gains under their respective comparisons. The design differences described above limit claims about individual causes.

The [Experiments page](Experiments.md) connects these findings to the completed research paths, individual scientific conditions, and their evidence boundaries.
