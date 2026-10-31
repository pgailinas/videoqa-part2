---
title: Results and Insights
nav_order: 29
has_toc: false
---

# Results and Insights

> **Results status:** The shared Notebooks 21–23 pipeline and the retained `E000_CLIPBaseline` through `E005_QuestionOnlyMaxSegment` VideoQA evaluations are complete. Notebook 28 successfully performed a read-only, video-clustered comparison of all six eligible experiments across eleven retained method results.

This page consolidates retained evidence for the Part 2 teacher-guided student representation pipeline. The central result is now clear: the student transfers useful information to the VideoQA task, but it does not match frozen CLIP under the same 8,564-question test protocol.

---

## Experimental Program and Scientific Value

No individual experiment proves the research hypothesis in isolation. Each condition addresses a specific question, and the strongest conclusions come from matched comparisons in which only one intended factor changes.

### Completed and Planned Experiments

| ID and experiment | Status | Question being tested | Comparison and evidence provided | Why it is useful |
|---|---|---|---|---|
| `E000_CLIPBaseline` | Complete | How well does frozen CLIP perform under the exact Part 2 VideoQA protocol? | Provides the matched reference for every representation evaluated on the same 8,564 held-out questions. | Replaces the differently scoped Part 1 score and quantifies the student-to-teacher gap. |
| `E001_SemanticSelection` | Complete | Can the epoch-10 teacher-guided student semantic representation support recognition and VideoQA? | Establishes the performance of the implemented student semantic interface relative to E000. | Supplies the primary student result and demonstrates measurable transfer, even though it does not reach CLIP. |
| `E002_StudentLatent` | Complete | Does E001's unconstrained 256-dimensional internal latent retain useful VideoQA information? | The verified E001 latent reached 0.342830 held-out accuracy; comparison with E001 separates information retained internally from information exposed by the 512-dimensional semantic head. | Shows that the latent retains most of E001's supervised VideoQA capability and that the semantic head provides a modest additional gain. |
| `E003_TotalLossSelection` | Complete | Does semantic checkpoint selection improve downstream performance over loss-based selection? | The retained epoch-2 checkpoint reached 0.374241 supervised VideoQA accuracy versus 0.354507 for E001's epoch-10 checkpoint, while its parameter-free cosine accuracy was lower. | Shows that checkpoint-selection value depends on the downstream interface: semantic selection helps direct cosine scoring, while total-loss selection helps supervised VideoQA. |
| `E004_SemanticOnly` | Complete | Does removing reconstruction loss improve a student trained only through semantic teacher supervision? | The matched semantic-only student reached 0.355441 supervised held-out accuracy versus 0.354507 for E001. | Shows that reconstruction regularization neither materially helped nor harmed held-out VideoQA under this matched ablation. |
| `E005_QuestionOnlyMaxSegment` | Complete | Does selecting the single CLIP segment most relevant to the question improve upon E000's question-independent whole-video mean? | Parameter-free cosine increased from 0.421766 to 0.426203, while supervised `interaction` decreased from 0.467539 to 0.458197; neither paired effect was significant after correction. | Shows that hard single-segment localization changes predictions but does not reliably improve overall accuracy, motivating a top-k test that retains more context. |

E000 through E005 are registered and complete. E002 records verified lineage to the exact E001 Notebook 25 latent artifact it reuses, and E003 records verified lineage to the exact E001 epoch-2 Notebook 24 checkpoint. E004 owns a complete semantic-only training and evaluation pipeline and selected its epoch-5 model using validation candidate top-1 accuracy. E005 reuses the immutable Notebook 23 segment embeddings and selects one segment per question without retraining CLIP or decoding video.

For E000 and E005, Notebooks 24–26 are intentionally `not_applicable`; both consume immutable shared Notebook 21 and 23 artifacts directly. For E002, those local stages are also `not_applicable` because its manifest points to E001's verified Notebook 25 latent artifact instead of duplicating it. Notebook 28 is not a producing stage for any experiment. It reads all eligible registered results and changes no files, manifests, or registry records.

### Interpretation Enabled by the Controlled Comparisons

| Comparison | Isolated question | Possible interpretation |
|---|---|---|
| E000 versus E001 | Frozen teacher versus compressed student semantic representation | Measures how much matched VideoQA capability is lost during student learning and compression. |
| E001 versus E002 | Semantic head versus internal latent from the same selected student | Identifies which student interface retains more task-relevant information. |
| E001 versus E003 | Semantic checkpoint selection versus total-loss selection | Measures the downstream value of the checkpoint-selection rule. |
| E001 versus E004 | Joint reconstruction-plus-semantic training versus semantic-only training | Measures whether reconstruction regularizes or competes with the semantic objective. |
| E000 versus E004 | Frozen teacher versus semantic-only student | Measures the remaining teacher-to-student gap when reconstruction loss is removed. |
| E000 versus E005 | Question-independent whole-video mean versus question-only maximum-segment selection | Tests whether hard question-conditioned localization improves frozen-CLIP VideoQA while holding shared representations and the downstream protocol fixed. |

These comparisons answer different questions. E001's completed 1.17-point advantage over E002 is modest and did not remain significant after Holm correction. Because E001 selected `interaction` and E002 selected `fusion_mlp`, this comparison evaluates the best retained pipeline for each representation rather than isolating the representation with one identical classifier. E003's result shows that checkpoint selection also interacts with the scoring interface: E001 is better under parameter-free cosine, whereas E003 is better under supervised `interaction`. E004 and E001 are statistically indistinguishable under both retained interfaces. E005 likewise remains statistically tied with E000: hard single-segment selection improved parameter-free cosine by 0.44 points but reduced supervised accuracy by 0.93 points.

### Historical Part 1 Reference Results

Part 2 is self-contained while using completed Part 1 findings as documented prior evidence. This avoids repeating earlier experiments solely to rediscover their broad outcome.

| Part 1 condition | Evaluation scope | Accuracy |
|---|---|---:|
| Autoencoder only, 6-second segments and stride 4, MLP | Development 100 | 23.12% |
| Autoencoder only, 6-second segments and stride 4, MLP | Development 500 | 21.78% |
| Hybrid CLIP plus autoencoder, bilinear | Development 500 | 31.29% |
| Frozen CLIP, bilinear | Full Part 1 evaluation | 46.42% |
| Qwen2-VL baseline | Development 100 | 79.84% |

The reconstruction-only and hybrid results show that the earlier autoencoder conditions were substantially below the strongest Part 1 CLIP result. They support treating another reconstruction-only run as lower priority. They do not replace a matched E004 control: the Part 1 scopes, sampling, representations, and evaluation procedures differ from E001, so they cannot isolate the causal contribution of Part 2 teacher guidance.

### Potential Future Experiments

Potential experiments use `P###` proposal identifiers so they can be discussed without prematurely consuming canonical experiment IDs. A proposal receives the next available `E###` identifier only when its condition and controls are finalized.

| Proposal | Potential experiment | What it would test | Why it could matter |
|---|---|---|---|
| `P001` | Semantic-only student | Completed as `E004_SemanticOnly`. | Reconstruction removal produced no material held-out VideoQA change relative to E001. |
| `P002` | Semantic-loss weight sweep | Vary the reconstruction-to-semantic loss balance. | Tests whether the current weighting caused part of the CLIP performance gap. |
| `P003` | Contrastive or ranking objective | Optimize candidate separation rather than cosine imitation alone. | Directly targets the weak answer margin observed during validation. |
| `P004` | Hard-negative training | Emphasize the most confusable incorrect answers. | May improve fine-grained discrimination without requiring a larger model. |
| `P005` | Sequence-aware temporal encoder | Replace independent frame encoding and mean pooling with an order-sensitive model. | Tests whether temporal reasoning is limited by the current architecture. |
| `P006` | Frame-order diagnostics | Evaluate original, reversed, and shuffled frame sequences. | Measures order sensitivity before claiming temporal understanding. |
| `P007` | Increased student capacity | Increase latent width, encoder depth, or semantic-head capacity. | Separates limitations caused by compression from limitations caused by the learning objective. |
| `P008` | Alternative temporal pooling | Compare mean pooling with attention, recurrent, or learned pooling. | Tests whether aggregation, rather than frame encoding, is the bottleneck. |
| `P009` | Segment and frame-sampling study | Change temporal coverage, segment duration, or sampling density. | Determines whether important evidence is lost before representation learning. |
| `P010` | Alternative teacher or ensemble | Replace or combine the frozen CLIP teacher. | Determines whether the findings are specific to one teacher representation. |
| `P011` | Cross-dataset evaluation | Evaluate retained representations on another video dataset. | Tests whether observed capability generalizes beyond NExT-QA. |
| `P012` | Compute-efficiency comparison | Compare accuracy, runtime, storage, and inference cost with frozen CLIP. | Establishes whether the student offers a practical efficiency benefit despite lower accuracy. |
| `P014` | Question-only top-k localization | Average a fixed number of question-relevant CLIP segments rather than selecting only one. | Directly tests whether E005 lost useful multi-segment context. |
| `P015` | Question-and-answer localization | Allow each candidate answer to participate in segment selection. | Tests whether candidate-specific localization adds value beyond question-only selection. |
| `P016` | Student localization transfer | Apply the winning parameter-free localization rule to the retained E003 student. | Tests whether student segment representations retain local evidence hidden by video-level aggregation. |
| `P017` | Learned question-conditioned attention | Train one localization mechanism over fixed segment representations. | Tests whether learned localization improves upon parameter-free selection. |

The planned checkpoint-selection and semantic-only loss-ablation comparisons are complete. The highest-value remaining optimization proposals are now the next candidates. A future reconstruction-only control would require a new experiment identity if the project needs a matched causal estimate of semantic teacher guidance. The proposal inventory preserves the broader research path even if time or compute prevents those experiments from being executed.

---

## Shared Dataset and Teacher Artifacts

| Measure | Verified value |
|---|---:|
| NExT-QA videos | 5,440 |
| NExT-QA annotations | 47,692 |
| CLIP question-answer representations | 238,460 |
| Video segments | 41,231 |
| CLIP segment teacher representations | 41,231 |
| CLIP video representations | 5,440 |

The shared artifacts are versioned, fingerprinted, and reused by all six completed experiments. This enables the frozen-CLIP, localized frozen-CLIP, student-semantic, student-latent, alternate-checkpoint, and semantic-only conditions to use the same question-answer representations, split definitions, and held-out evaluation scope.

---

## Student Training and Checkpoint Selection

E001 trained on 30,157 segments from 3,870 training videos. Validation used 4,196 segments from 570 videos for scheduling and checkpoint selection. Test data did not influence training or model selection.

Epoch 10 was selected from 20 retained checkpoints using validation candidate top-1 accuracy.

| Measure | Epoch 2 loss-monitor model | Epoch 10 semantic-selected model | Change |
|---|---:|---:|---:|
| Candidate top-1 accuracy | 0.249199 | **0.267614** | +0.018415 |
| Candidate mean reciprocal rank | 0.498179 | **0.511246** | +0.013067 |
| Video teacher cosine | **0.828697** | 0.822440 | -0.006257 |
| Segment reconstruction MSE | 0.017593 | **0.015611** | -0.001982 |
| Segment reconstruction PSNR | 18.084205 dB | **18.654293 dB** | +0.570088 dB |
| Segment teacher cosine | **0.802294** | 0.768492 | -0.033802 |
| Combined validation loss | **0.215299** | 0.247119 | +0.031820 |

Semantic selection improved candidate discrimination while choosing a checkpoint with worse combined loss and lower direct teacher cosine. This demonstrates that reconstruction loss and raw teacher imitation are incomplete proxies for downstream semantic usefulness.

The top-negative answer margin remained negative at every epoch, so the selected checkpoint is the best observed model under this run rather than a solved semantic-recognition system. Training teacher cosine continued improving through epoch 20 while validation behavior plateaued or worsened, indicating overfitting.

### Selected Epoch-10 Validation Metrics

| Metric | Mean | Standard deviation | Minimum | Median | Maximum |
|---|---:|---:|---:|---:|---:|
| Reconstruction MSE | 0.015611 | 0.007843 | 0.000494 | 0.014278 | 0.062940 |
| Reconstruction MAE | 0.086979 | 0.024661 | 0.015891 | 0.085567 | 0.202796 |
| Reconstruction PSNR | 18.654293 dB | 2.405529 | 12.010725 dB | 18.453187 dB | 33.060532 dB |
| Semantic cosine similarity | 0.768492 | 0.095087 | 0.319781 | 0.780742 | 0.965257 |
| Combined total loss | 0.247119 | 0.097406 | 0.043828 | 0.235722 | 0.701814 |

All Notebook 24 coverage, duplication, split, finite-value, semantic-normalization, checkpoint, and promotion gates passed.

---

## Student Representation Generation

Notebook 25 applied the retained models to the full dataset: the epoch-10 semantic-selected model for E001, the epoch-2 minimum-validation-total-loss model for E003, and the epoch-5 semantic-only model for E004. Each experiment owns a separately verified representation stage with lineage to the exact selected model used.

| Representation | Records | Dimension | Normalized |
|---|---:|---:|---:|
| Segment latent | 41,231 | 256 | No |
| Segment semantic | 41,231 | 512 | Yes |
| Video latent | 5,440 | 256 | No |
| Video semantic | 5,440 | 512 | Yes |

Each run generated 41,231 segment records and 5,440 video records. E003's validation representations reached mean teacher cosine values of 0.802294 at segment level and 0.828697 at video level; E004 reached 0.779914 and 0.826968, respectively. The required representation files and manifests were independently validated by the downstream notebooks. Test representations were generated without authorizing test diagnostics before the held-out VideoQA stage.

---

## Semantic Recognition Diagnostics

Notebook 26 evaluated E003 and E004 on the complete 570-video validation split containing 4,996 annotations. Test labels remained withheld for Notebook 27.

| Validation diagnostic | CLIP benchmark | E003 student semantic | E004 semantic-only student |
|---|---:|---:|---:|
| Candidate top-1 accuracy | 0.441553 | 0.249199 | 0.266813 |
| Candidate mean reciprocal rank | 0.642591 | 0.498195 | 0.510975 |
| Mean top-negative margin | 0.001290 | -0.006867 | -0.006253 |
| Video-retrieval mean reciprocal rank | 0.324282 | 0.044979 | 0.055694 |

Both students remained substantially below the frozen-CLIP validation reference on direct semantic diagnostics. E004 improved these validation diagnostics over E003 but remained effectively tied with E001 on held-out VideoQA. E003's later supervised VideoQA advantage therefore reflects information that the learned interaction model can exploit rather than stronger parameter-free CLIP-space alignment.

---

## Matched VideoQA Results

Notebook 27 evaluated all six experiments using the same complete NExT-QA protocol: 34,132 training questions, 4,996 validation questions, and 8,564 held-out test questions. Learned candidates were trained on the training split and selected only by validation accuracy. Test predictions were frozen before test labels were joined.

### E000 Frozen-CLIP Baseline

| Measure | Result |
|---|---:|
| Representation family | `clip` |
| Selected learned method | `interaction` |
| Validation accuracy | 0.464972 |
| Test questions | 8,564 |
| Test accuracy | **0.467539** |
| Notebook 27 95% bootstrap interval | **[0.457727, 0.477697]** |
| Artifact and lifecycle validation | Passed |

### E001 Student Semantic Representation

| Measure | Result |
|---|---:|
| Representation family | `student_semantic` |
| Selected learned method | `interaction` |
| Validation accuracy | 0.348879 |
| Test questions | 8,564 |
| Test accuracy | **0.354507** |
| Artifact and lifecycle validation | Passed |

### E002 Student Latent Representation

| Measure | Result |
|---|---:|
| Representation family | `student_latent` |
| Source lineage | Verified E001 Notebook 25 video latent |
| Selected learned method | `fusion_mlp` |
| Validation accuracy | 0.342274 |
| Test questions | 8,564 |
| Test accuracy | **0.342830** |
| Notebook 27 95% bootstrap interval | **[0.333016, 0.352756]** |
| Artifact and lifecycle validation | Passed |

### E003 Total-Loss-Selected Student Semantic Representation

| Measure | Result |
|---|---:|
| Representation family | `student_semantic` |
| Source lineage | Verified E001 Notebook 24 epoch-2 checkpoint |
| Selected learned method | `interaction` |
| Validation accuracy | 0.362690 |
| Test questions | 8,564 |
| Test accuracy | **0.374241** |
| Notebook 27 95% bootstrap interval | **[0.364546, 0.384283]** |
| Artifact and lifecycle validation | Passed |

### E004 Semantic-Only Student Representation

| Measure | Result |
|---|---:|
| Representation family | `student_semantic` |
| Training condition | Semantic teacher supervision without reconstruction loss |
| Selected model epoch | 5 |
| Selected learned method | `interaction` |
| Validation accuracy | 0.347678 |
| Test questions | 8,564 |
| Test accuracy | **0.355441** |
| Notebook 27 95% bootstrap interval | **[0.345283, 0.365720]** |
| Artifact and lifecycle validation | Passed |

### E005 Question-Only Maximum-Segment CLIP

| Measure | Result |
|---|---:|
| Representation family | `clip` |
| Aggregation method | `question_max_segment` |
| Selected learned method | `interaction` |
| Validation accuracy | 0.456966 |
| Test questions | 8,564 |
| Test accuracy | **0.458197** |
| Notebook 27 95% bootstrap interval | **[0.447805, 0.468709]** |
| Artifact and lifecycle validation | Passed |

All six validation-selected methods generalized consistently from validation to test. Every retained student condition is above the five-choice chance level of 0.20, but E000 remains the strongest supervised result. Parameter-free cosine is not defined for E002 because its 256-dimensional video latent is not in the 512-dimensional CLIP text space.

---

## Read-Only Cross-Experiment Analysis

Notebook 28 discovered and validated six eligible registered experiments, analyzed eleven method results, ran two method-family omnibus tests, and computed 25 valid paired comparisons across 15 possible experiment pairs. Every inferential procedure used `video_id` as the resampling unit across 1,000 held-out video clusters. It performed no persistent writes and no lifecycle updates.

### Per-Method Results

| Experiment | Method | Method family | Correct | Incorrect | Accuracy | 95% video-clustered interval | Rank within family |
|---|---|---|---:|---:|---:|---:|---:|
| `E005_QuestionOnlyMaxSegment` | `parameter_free_cosine` | Parameter-free | 3,650 | 4,914 | **0.426203** | [0.414526, 0.437219] | 1 |
| `E000_CLIPBaseline` | `parameter_free_cosine` | Parameter-free | 3,612 | 4,952 | **0.421766** | [0.410427, 0.433150] | 2 |
| `E001_SemanticSelection` | `parameter_free_cosine` | Parameter-free | 2,175 | 6,389 | **0.253970** | [0.244116, 0.264141] | 3 |
| `E004_SemanticOnly` | `parameter_free_cosine` | Parameter-free | 2,140 | 6,424 | **0.249883** | [0.240401, 0.260197] | 4 |
| `E003_TotalLossSelection` | `parameter_free_cosine` | Parameter-free | 2,085 | 6,479 | **0.243461** | [0.234048, 0.253134] | 5 |
| `E000_CLIPBaseline` | `interaction` | Validation-selected supervised | 4,004 | 4,560 | **0.467539** | [0.456535, 0.478262] | 1 |
| `E005_QuestionOnlyMaxSegment` | `interaction` | Validation-selected supervised | 3,924 | 4,640 | **0.458197** | [0.446254, 0.469626] | 2 |
| `E003_TotalLossSelection` | `interaction` | Validation-selected supervised | 3,205 | 5,359 | **0.374241** | [0.362938, 0.385048] | 3 |
| `E004_SemanticOnly` | `interaction` | Validation-selected supervised | 3,044 | 5,520 | **0.355441** | [0.343956, 0.366464] | 4 |
| `E001_SemanticSelection` | `interaction` | Validation-selected supervised | 3,036 | 5,528 | **0.354507** | [0.343832, 0.365653] | 5 |
| `E002_StudentLatent` | `fusion_mlp` | Validation-selected supervised | 2,936 | 5,628 | **0.342830** | [0.331612, 0.353752] | 6 |

### Method-Family Omnibus Tests

| Method family | Experiments | Omnibus statistic | Cluster permutation p-value |
|---|---:|---:|---:|
| Parameter-free | 5 | 0.036765 | 0.000200 |
| Validation-selected supervised | 6 | 0.015563 | 0.000200 |

Both families show experiment-level differences under the common held-out protocol.

### Within-Experiment Method Effects

| Experiment | Interaction minus cosine | Cluster permutation p-value | Holm-adjusted p-value |
|---|---:|---:|---:|
| `E000_CLIPBaseline` | **+0.045773** | 0.000200 | 0.001000 |
| `E001_SemanticSelection` | **+0.100537** | 0.000200 | 0.001000 |
| `E003_TotalLossSelection` | **+0.130780** | 0.000200 | 0.001000 |
| `E004_SemanticOnly` | **+0.105558** | 0.000200 | 0.001000 |
| `E005_QuestionOnlyMaxSegment` | **+0.031994** | 0.000200 | 0.001000 |

The validation-selected `interaction` method improved every experiment for which parameter-free cosine was defined. E003 had the largest gain. E005 had the smallest gain, indicating that hard localization benefited direct cosine scoring more than the learned interaction interface.

### Prespecified Cross-Experiment Comparisons

| Tier | Method family | Comparison | Accuracy difference, first minus second | Cluster permutation p-value | Holm-adjusted p-value |
|---|---|---|---:|---:|---:|
| Primary | Parameter-free | E000 minus E005 | **−0.004437** | 0.217357 | 0.217357 |
| Primary | Parameter-free | E001 minus E003 | **+0.010509** | 0.005199 | 0.020796 |
| Primary | Validation-selected supervised | E000 minus E005 | **+0.009342** | 0.085583 | 0.171166 |
| Primary | Validation-selected supervised | E001 minus E003 | **−0.019734** | 0.000400 | 0.002000 |
| Secondary | Parameter-free | E000 minus E001 | **+0.167795** | 0.000200 | 0.001600 |
| Secondary | Validation-selected supervised | E000 minus E001 | **+0.113031** | 0.000200 | 0.001600 |
| Secondary | Validation-selected supervised | E000 minus E002 | **+0.124708** | 0.000200 | 0.001600 |
| Secondary | Validation-selected supervised | E001 minus E002 | **+0.011677** | 0.040592 | 0.121776 |

The primary checkpoint-selection result reverses by method family. E001's epoch-10 semantic-selected checkpoint is 1.05 percentage points better under parameter-free cosine, but E003's epoch-2 total-loss-selected checkpoint is 1.97 points better under supervised `interaction`. Both effects survive Holm correction. Semantic checkpoint selection therefore improves direct CLIP-space utility but does not maximize supervised VideoQA performance.

The E000–E005 primary comparison found no significant overall localization benefit. E005 is 0.44 percentage points higher under parameter-free cosine, while E000 is 0.93 points higher under supervised `interaction`; neither effect is significant after correction. Hard single-segment localization changes many predictions but does not reliably improve overall accuracy.

The exploratory E001–E004 comparison remains statistically indistinguishable under both retained interfaces, so removing reconstruction loss did not materially alter the retained VideoQA outcomes. Frozen CLIP also remains decisively stronger than the retained student conditions. E001's 1.17-point supervised advantage over E002 did not remain significant after Holm correction (`p_adjusted = 0.121776`).

Part 1's reported CLIP similarity accuracy of 0.441753 used a different 4,996-record scope. The new E000 result is the authoritative matched reference because it uses the identical Part 2 artifacts and 8,564-question held-out protocol.

---

## Interpretation

The evidence supports eight main conclusions:

1. The teacher-guided student acquired measurable CLIP-compatible information. Its parameter-free accuracy is above chance, and the strongest retained supervised student reaches 0.374241.
2. Checkpoint selection is method-dependent. Epoch 10 improves parameter-free cosine accuracy, while the epoch-2 minimum-loss checkpoint improves validation-selected supervised VideoQA.
3. Task supervision helps both frozen CLIP and the student, with a larger absolute gain for the student.
4. Compression and student training caused a large downstream performance loss. The present student does not maintain frozen-CLIP VideoQA performance.
5. Most of E001's supervised VideoQA capability is already present in the 256-dimensional latent. The semantic projection adds only 1.17 percentage points under the retained validation-selected pipelines.
6. Validation semantic diagnostics are useful but do not by themselves predict the best supervised held-out VideoQA checkpoint.
7. Removing reconstruction loss did not materially change held-out performance: E004 and E001 were statistically indistinguishable under both retained evaluation interfaces.
8. Hard question-only maximum-segment localization did not significantly improve frozen-CLIP VideoQA. Its slight parameter-free gain and supervised decline indicate that selecting one moment can discard context useful to the learned interaction model.

Teacher agreement remains an imitation metric, not independent truth. Reconstruction quality measures retained visual detail rather than semantic correctness. E004 isolates the effect of removing reconstruction while retaining semantic supervision; it does not isolate the effect of semantic teacher loss. Part 1 supplies historical reconstruction-only evidence, but a matched Part 2 reconstruction-only control would still be required for that causal question.

---

## Progress Toward the Research Objectives

| Research objective | Current status | Evidence still required |
|---|---|---|
| Improve semantic recognition over a reconstruction-only student | **Suggested by historical evidence; matched Part 2 test open** | Part 1 autoencoder results provide context; E004 is needed only for a matched causal estimate |
| Preserve useful spatial and temporal information | **Partially supported** | Reconstruction is strong; order-sensitive evaluation remains pending |
| Support text-based interpretation in a CLIP-compatible space | **Supported, with a large teacher gap** | Stronger semantic separation and representation variants |
| Improve or maintain downstream VideoQA performance | **Not achieved relative to frozen CLIP** | Improved objectives or architecture; optional matched reconstruction-only control |
| Remain feasible in a Colab-first workflow | **Supported** | Additional controlled-run costs remain to be measured |

---

## Runtime and Workflow Observations

| Completed operation | Observed time |
|---|---:|
| Full CLIP video representation generation | Approximately 1 hour 34 minutes |
| Full Notebook 24 training through epoch 20 | Approximately 17 hours 37 minutes cumulative epoch time |
| Epoch-10 selected-model validation | Approximately 6 minutes 23 seconds |

Key engineering findings include:

- epoch-boundary checkpoints made multi-session training recoverable;
- model-only epoch checkpoints enabled semantic selection without full optimizer snapshots;
- deterministic development subsets reduced risk before full runs;
- fingerprints and manifests prevented incompatible artifacts from being silently combined;
- Notebook 27 provides the final canonical experimental handoff; and
- Notebook 28 can be rerun safely because it is entirely read-only and discovers all eligible experiments by default.

---

## Answer to the Research Question

**Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for semantic recognition and VideoQA?**

Yes, but only partially under the current design. The student produces normalized CLIP-compatible semantic vectors and retains useful information in both its internal latent and semantic interface. Its validation-selected supervised methods reach 0.342830 from the E001 latent, 0.354507 from the E001 semantic-selected checkpoint, 0.374241 from the E003 total-loss-selected checkpoint, and 0.355441 from the E004 semantic-only student on 8,564 held-out questions.

However, the matched frozen-CLIP baseline reaches 0.467539 with the same supervised method and 0.421766 without learned fusion. The student therefore retains useful information but loses substantial semantic task performance relative to its teacher. The checkpoint comparison shows that direct semantic alignment and supervised downstream utility favor different retained epochs, while the semantic-only ablation shows that reconstruction removal does not materially change the held-out result. The project has demonstrated transfer, not parity or improvement over frozen CLIP.

---

## Next Experimental Milestones

1. **Test question-only top-k localization.** P014 should retain several question-relevant segments while keeping the shared segment representations, question-only selector, and downstream protocol fixed. This directly tests whether E005's hard single-segment rule discarded useful context.
2. **Preserve both evaluation interfaces.** Continue reporting parameter-free cosine and validation-selected supervised VideoQA because E003 shows that they can favor different checkpoints.
3. **Treat the E004 loss ablation as complete.** If a matched causal estimate of teacher guidance becomes necessary, register a new reconstruction-only experiment rather than reusing E004's semantic-only identity.
4. **Rerun Notebook 28 after each retained experiment.** Analyze every eligible completed experiment with the method-family omnibus tests, then interpret prespecified primary and secondary paired comparisons separately from exploratory all-pairs results.

All retained follow-up conditions should receive distinct experiment identities and use the same Notebook 27 protocol so Notebook 28 can compare them without special cases.
