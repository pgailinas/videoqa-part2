---
title: Results and Insights
nav_order: 29
has_toc: false
---

# Results and Insights

> **Results status:** Interim. Shared artifact sets from Notebooks 21–23 are complete. Experiment `E001_SemanticSelection` completed Notebooks 24–28, including full student representation generation, semantic evaluation, held-out VideoQA evaluation, and per-experiment results analysis. A matched CLIP baseline and other controlled experiments remain pending.

This page consolidates retained execution evidence for the Part 2 teacher-guided student representation pipeline. The project investigates whether a compact video autoencoder can acquire CLIP-compatible semantic information from unlabeled NExT-QA video while retaining useful visual information.

The current evidence establishes that the data, teacher-representation, student-training, checkpoint-retention, semantic-selection, student-representation, semantic-evaluation, held-out VideoQA, and per-experiment analysis workflows operate successfully. It also shows that loss-based selection and downstream semantic selection favor different student checkpoints. Notebook 28 independently confirmed 0.354507 accuracy for the validation-selected `interaction` method and 0.253970 accuracy for parameter-free cosine scoring on the same 8,564 held-out questions. Matched controls remain necessary before attributing those results to teacher guidance or claiming an improvement over frozen CLIP or alternative representations.

---

## Current Experimental Status

| Notebook | Workflow | Current status | Next dependency |
|---|---|---|---|
| 21 | CLIP text representations | Full dataset complete | Retained input |
| 22 | Video segment preparation | Full dataset complete | Retained input |
| 23 | CLIP video teacher representations | Full dataset complete | Retained input |
| 24 | Teacher-student autoencoder training | E001 full 20-epoch semantic-selection stage complete | Selected epoch-10 model |
| 25 | Student representation generation and validation | E001 full-dataset stage complete | Retained experiment input |
| 26 | Semantic recognition evaluation | E001 full evaluation complete and persisted | Retained Notebook 27 handoff |
| 27 | Representation-based VideoQA | E001 full evaluation complete and persisted | Consumed by completed Notebook 28 analysis |
| 28 | Per-experiment results analysis | E001 full analysis complete and persisted | Retained experiment result; matched controls remain pending |

The E001 Notebook 24 epoch-10 model remains the authoritative checkpoint for this experiment. Its Notebook 25 representation corpus, Notebook 26 semantic evaluation, Notebook 27 VideoQA stage, and Notebook 28 analysis stage are now the authoritative downstream artifacts for E001. Any earlier epoch-2 corpus remains historical evidence for its originating run and must remain separately identified.

---

## Dataset and Representation Pipeline

### NExT-QA Inventory

The shared NExT-QA inventory contains 5,440 videos and 47,692 question records.

| Split | Videos | Question records |
|---|---:|---:|
| Train | 3,870 | 34,132 |
| Validation | 570 | 4,996 |
| Test | 1,000 | 8,564 |
| **Total** | **5,440** | **47,692** |

Notebook 21 generated five normalized, 512-dimensional CLIP text representations for every question, one for each question-answer candidate pair.

| Measure | Verified result |
|---|---:|
| Question-answer representations | 238,460 |
| Candidate answers per question | 5 |
| Embedding dimension | 512 |
| Missing or duplicate records | 0 |

Notebook 22 divided the complete video inventory into deterministic six-second, non-overlapping segments.

| Split | Videos | Segments |
|---|---:|---:|
| Train | 3,870 | 30,157 |
| Validation | 570 | 4,196 |
| Test | 1,000 | 6,878 |
| **Total** | **5,440** | **41,231** |

### Frozen CLIP Teacher Representations

Notebook 23 generated one normalized 512-dimensional CLIP representation for every segment and one aggregated representation for every video. Each segment uses eight persisted frame assignments that are reused exactly by the student.

| Measure | Verified result |
|---|---:|
| Segment representations | 41,231 |
| Video representations | 5,440 |
| Persisted frame assignments | 329,848 |
| Embedding dimension | 512 |
| Validation checks passed | 45 of 45 |
| Representation-generation time | Approximately 1 hour 34 minutes |

Boundary verification identified videos whose decodable endpoints were earlier than their declared metadata boundaries. Notebook 23 resolved those cases deterministically and persisted the exact frames used to produce the teacher targets. Notebook 24 therefore trains on the same source-frame identities rather than independently resampling frames.

---

## Teacher-Guided Student Training

Notebook 24 trains a convolutional student with the combined objective:

$$
\mathcal{L}_{\text{total}}
=
\mathcal{L}_{\text{reconstruction}}
+
\mathcal{L}_{\text{semantic}},
$$

where frame reconstruction mean squared error encourages the 256-dimensional internal latent to retain visual information, and cosine distance encourages the normalized 512-dimensional semantic head to approximate the frozen CLIP segment target.

The latest run used all 30,157 training segments and all 4,196 validation segments. Test records did not participate in parameter updates, learning-rate scheduling, checkpoint selection, or semantic diagnostics.

### Twenty-Epoch Training Run

| Measure | Retained result |
|---|---:|
| Training videos | 3,870 |
| Training segments | 30,157 |
| Validation videos | 570 |
| Validation segments | 4,196 |
| Configured and completed epochs | 20 |
| Every-epoch checkpoints retained | 20 of 20 |
| Early stopping | Disabled |
| Training resumed | Yes, from epoch 10 |
| Loss-monitor best epoch | 2 |
| Semantic-selected epoch | **10** |
| Semantic-selection primary metric | Validation candidate top-1 accuracy |
| Semantic-selection tie-breaker | Validation candidate mean reciprocal rank |
| Cumulative epoch time | 63,412.2 seconds (approximately 17 hours 37 minutes) |

The run retained a model-only checkpoint for every epoch and then evaluated every checkpoint using the same 570 validation videos and 4,996 validation questions. This separates training control from final scientific model selection:

- validation total loss controls the learning-rate scheduler and identifies the operational loss-monitor checkpoint;
- validation candidate-answer accuracy selects the published semantic model; and
- test annotations remain excluded from both decisions.

### Semantic Checkpoint Comparison

| Epoch | Candidate top-1 accuracy | Candidate MRR | Mean top-negative margin | Video teacher cosine |
|---:|---:|---:|---:|---:|
| 1 | 0.236789 | 0.488901 | -0.006980 | 0.822771 |
| 2 | 0.249199 | 0.498179 | -0.006867 | 0.828697 |
| 3 | 0.260008 | 0.505898 | -0.006198 | 0.828142 |
| 4 | 0.255805 | 0.504343 | -0.006082 | 0.829347 |
| 5 | 0.260408 | 0.506719 | -0.006186 | 0.828514 |
| 6 | 0.260208 | 0.505865 | -0.006499 | 0.826620 |
| 7 | 0.265212 | 0.508624 | -0.006223 | 0.826101 |
| 8 | 0.262610 | 0.507906 | -0.006418 | 0.824507 |
| 9 | 0.266613 | 0.510338 | -0.006289 | 0.823625 |
| **10** | **0.267614** | **0.511246** | **-0.006130** | **0.822440** |
| 11 | 0.263811 | 0.509398 | -0.006287 | 0.821640 |
| 12 | 0.263411 | 0.509514 | -0.006215 | 0.821292 |
| 13 | 0.265212 | 0.509778 | -0.006251 | 0.820264 |
| 14 | 0.266213 | 0.509788 | -0.006297 | 0.819923 |
| 15 | 0.266213 | 0.510572 | -0.006237 | 0.819424 |
| 16 | 0.267214 | 0.511116 | -0.006281 | 0.818554 |
| 17 | 0.266613 | 0.510435 | -0.006311 | 0.818540 |
| 18 | 0.266013 | 0.510181 | -0.006293 | 0.818465 |
| 19 | 0.266413 | 0.510318 | -0.006285 | 0.818246 |
| 20 | 0.266013 | 0.509951 | -0.006285 | 0.818146 |

![Validation behavior across 20 retained checkpoints](images/graphs/24_checkpoint_selection_20_epochs.png)

*Figure: Candidate-answer performance improves through approximately epoch 10 while direct video-level teacher agreement generally declines after its early peak. Epoch 2 is the loss-monitor selection; epoch 10 is the semantic selection. Test annotations were excluded.*

Epoch 10 achieved the highest candidate top-1 accuracy and MRR. Epoch 16 was close, but did not exceed epoch 10 on either selection metric. Evaluating epochs 11–20 was therefore useful even though it did not change the selected checkpoint: it demonstrated that semantic discrimination had plateaued under the current architecture and objective.

### Effect of Changing the Selection Criterion

The loss-monitor checkpoint and semantic-selected checkpoint optimize different properties.

| Measure | Epoch 2 loss-monitor model | Epoch 10 semantic-selected model | Change |
|---|---:|---:|---:|
| Candidate top-1 accuracy | 0.249199 | **0.267614** | +0.018415 |
| Candidate mean reciprocal rank | 0.498179 | **0.511246** | +0.013067 |
| Video teacher cosine | **0.828697** | 0.822440 | -0.006257 |
| Segment reconstruction MSE | 0.017593 | **0.015611** | -0.001982 |
| Segment reconstruction PSNR | 18.084205 dB | **18.654293 dB** | +0.570088 dB |
| Segment teacher cosine | **0.802294** | 0.768492 | -0.033802 |
| Combined validation loss | **0.215299** | 0.247119 | +0.031820 |

Selecting epoch 10 increased candidate accuracy by approximately 1.84 percentage points relative to epoch 2 while decreasing direct teacher cosine agreement and worsening the combined validation loss. This is the clearest current evidence that reconstruction loss and raw teacher imitation are incomplete proxies for downstream semantic usefulness.

The top-negative margin remained negative for every epoch. The student therefore improved at ranking the correct answer but, on average, still assigned a slightly higher score to the strongest incorrect candidate. The selected model represents the best checkpoint observed under this training run, not a solved semantic-recognition problem.

### Selected Epoch-10 Validation Metrics

The restored epoch-10 model was evaluated over the complete validation segment inventory.

| Metric | Mean | Standard deviation | Minimum | Median | Maximum |
|---|---:|---:|---:|---:|---:|
| Reconstruction MSE | 0.015611 | 0.007843 | 0.000494 | 0.014278 | 0.062940 |
| Reconstruction MAE | 0.086979 | 0.024661 | 0.015891 | 0.085567 | 0.202796 |
| Reconstruction PSNR | 18.654293 dB | 2.405529 | 12.010725 dB | 18.453187 dB | 33.060532 dB |
| Semantic cosine similarity | 0.768492 | 0.095087 | 0.319781 | 0.780742 | 0.965257 |
| Semantic cosine loss | 0.231508 | 0.095087 | 0.034743 | 0.219258 | 0.680219 |
| Combined total loss | 0.247119 | 0.097406 | 0.043828 | 0.235722 | 0.701814 |
| Student semantic norm | 1.000000 | approximately `4.6e-8` | 1.000000 | 1.000000 | 1.000000 |

Coverage, duplication, split, finite-value, and semantic-normalization checks all passed. The selected-model evaluation required approximately 6 minutes 23 seconds.

### Training Dynamics

At epoch 20, the training objective continued to improve while validation performance had stopped improving:

| Epoch-20 measure | Result |
|---|---:|
| Training total loss | 0.068797 |
| Training reconstruction loss | 0.013578 |
| Training semantic loss | 0.055219 |
| Training teacher cosine | 0.944781 |
| Validation total loss | 0.258922 |
| Validation reconstruction loss | 0.015624 |
| Validation semantic loss | 0.243298 |
| Validation teacher cosine | 0.756702 |

The widening train-validation semantic gap is evidence of overfitting. Additional epochs improved training-set teacher imitation but did not improve validation candidate discrimination. Under the present setup, further training alone is unlikely to provide a material gain.

### Artifact Completion

All Notebook 24 completion gates passed. The run saved and promoted 18 verified artifacts, including:

- the semantic-selected student model;
- complete 20-epoch training history;
- `semantic_checkpoint_selection.csv`;
- `epoch_checkpoint_inventory.csv`;
- selected-model reconstruction and teacher-agreement metrics;
- representative reconstruction metrics and figures;
- configuration and input fingerprints; and
- a checksum-verified artifact manifest.

---

## Representative Validation Cases

Notebook 24 retained the best, median, and worst validation segments according to the selected model’s combined objective. Their figures and metrics were saved and checksum-verified as part of the promoted artifact set.

These visualizations are qualitative checks. They show reconstruction behavior and teacher agreement for selected examples, but they do not independently establish correct recognition of objects, actions, temporal relations, or causal structure.

---

## Student Representation Generation Status

Notebook 25 completed the full-dataset `E001_SemanticSelection` representation stage using the semantic-selected epoch-10 model. The promoted representation corpus and its manifest supplied the authoritative experiment inputs used by Notebooks 26 and 27. Notebook 27 independently verified the required student latent and student semantic artifacts against the Notebook 25 manifest before evaluation.

The completed stage provides the following representation interfaces:

| Representation | Dataset coverage | Dimension | Normalized |
|---|---:|---:|---:|
| Segment latent | Full segment inventory | 256 | No |
| Segment semantic | Full segment inventory | 512 | Yes |
| Video latent | Full video inventory | 256 | No |
| Video semantic | Full video inventory | 512 | Yes |

The retained Notebook 25 completion artifacts remain the source of truth for exact representation counts, validation measures, fingerprints, and checksums. The successful full Notebook 27 input gates establish that the required E001 video-level representation and manifest handoff was present and compatible; they do not replace Notebook 25's detailed validation report.

---

## Representation-Based VideoQA Evaluation

Notebook 27 evaluated the full NExT-QA train, validation, and test splits using the E001 student semantic video representation. It trained the enabled fusion candidates on 34,132 training questions, selected the learned method using 4,996 validation questions, froze that method, and then generated one prediction for each of 8,564 test questions.

| Measure | Retained result |
|---|---:|
| Experiment | `E001_SemanticSelection` |
| Representation family | `student_semantic` |
| Selected method | `interaction` |
| Training questions | 34,132 |
| Validation questions | 4,996 |
| Test questions | 8,564 |
| Validation accuracy | 0.348879 |
| Test accuracy | **0.354507** |
| Test accuracy 95% bootstrap interval | **[0.344813, 0.364552]** |
| Local artifact verification | Passed |
| Persistent promotion | Passed |
| Experiment stage | Created and verified |
| Notebook 28 handoff | Consumed by completed analysis |

All six Notebook 27 completion gates passed: required validation, local artifact verification, frozen test predictions, test-split isolation, persistence policy, and persistent full-stage creation. The selected method's validation and test accuracies differ by 0.005628, with the held-out result falling within the reported uncertainty interval around the test estimate.

The result is evidence that the E001 student semantic representation supports above-chance five-choice VideoQA under this fixed protocol. It does not establish improvement over frozen CLIP, the student latent, or a matched reconstruction-only student because those controlled Notebook 27 results are not reported here.

---

## Per-Experiment Results Analysis

Notebook 28 completed the full E001 analysis on all 8,564 held-out test questions. It independently reconstructed the test records, evaluated both retained Notebook 27 prediction methods, generated experiment-specific figures and reports, verified 14 local artifacts, and checksum-verified the already-completed persistent stage without overwriting it.

| Method | Method family | Correct | Incorrect | Accuracy | 95% bootstrap interval |
|---|---|---:|---:|---:|---:|
| `interaction` | Validation-selected supervised | 3,036 | 5,528 | **0.354507** | **[0.344582, 0.364316]** |
| `parameter_free_cosine` | Parameter-free | 2,175 | 6,389 | **0.253970** | **[0.245213, 0.263081]** |

The supervised method answered 861 more questions correctly, an observed improvement of 0.100537, or 10.05 percentage points, over parameter-free cosine scoring. Both results exceed the 0.20 chance level for a five-choice task. The supervised result remains modest in absolute terms, with 64.55% of held-out questions answered incorrectly.

These numbers compare two methods using the E001 student semantic video representation; they are not a comparison between the student and frozen CLIP. Part 1's `clip_similarity_full` accuracy of 0.441753 used 4,996 records and therefore is not directly comparable with the 8,564-question Part 2 held-out test result. A planned canonical CLIP baseline will be evaluated on the identical Part 2 protocol before drawing representation-level conclusions.

---

## What Has Been Demonstrated

The retained evidence supports the following findings:

- The complete NExT-QA inventory can be converted into deterministic, provenance-preserving segment records.
- Frozen CLIP teacher targets can be generated once and reused without executing or fine-tuning CLIP during student training.
- Exact frame assignments remained consistent across teacher generation and student training, and Notebook 25 completed the selected-model representation handoff used by downstream evaluation.
- The full student can be trained reproducibly with persistent, compatible checkpointing.
- A model-only checkpoint can be retained and validated for every epoch.
- Validation semantic criteria can select a different and more semantically discriminative checkpoint than validation total loss.
- Candidate top-1 accuracy improved through approximately epoch 10 and then plateaued.
- Direct teacher cosine similarity and candidate-answer discrimination are related but not interchangeable objectives.
- The epoch-10 student reconstructs validation frames well while producing finite, normalized semantic outputs.
- The complete selected-model artifact set was verified and promoted successfully.
- The epoch-10 model is the verified source of the completed E001 Notebook 25 representation stage.
- The E001 student semantic representation supports 0.354507 held-out VideoQA accuracy under Notebook 27's fixed full-dataset protocol.
- Notebook 27 maintained validation-only method selection, froze test predictions before joining test labels, verified its local artifacts, and persisted the completed experiment stage.
- Notebook 28 independently evaluated E001's retained supervised and parameter-free methods on the complete held-out test inventory without requiring another experiment.
- The validation-selected `interaction` method exceeded parameter-free cosine scoring by an observed 10.05 percentage points on the same 8,564 questions.
- Notebook 28 generated and verified a complete per-experiment analysis stage and safely reused its immutable persistent artifacts on rerun.

Together, these results demonstrate successful optimization and measurable transfer of CLIP-compatible information into the student. They also demonstrate that the model-selection criterion materially affects which student is retained.

---

## What Has Not Yet Been Demonstrated

The current evidence does not establish:

- that the new epoch-10 student approaches the frozen CLIP reference on an independent downstream task;
- that teacher guidance improves semantic recognition relative to a matched reconstruction-only student;
- that the 256-dimensional internal latent contains useful semantic information;
- that the student semantic representation improves or maintains VideoQA accuracy relative to frozen CLIP, the student latent, or a matched reconstruction-only control;
- that Part 1's 0.441753 CLIP similarity result transfers unchanged to the distinct 8,564-question Part 2 held-out test protocol;
- that mean temporal pooling captures frame or segment order;
- that additional loss weighting or architectural changes would not improve semantic separation; or
- that the current result generalizes beyond NExT-QA.

Teacher agreement remains an imitation metric. A student can imitate a teacher while inheriting its errors, biases, or blind spots. Reconstruction quality measures retained visual detail rather than correct semantic recognition.

---

## Progress Toward the Research Objectives

| Research objective | Current status | Evidence still required |
|---|---|---|
| Improve semantic recognition over a reconstruction-only student | **Open** | Matched reconstruction-only training and controlled Notebook 26 evaluation |
| Preserve useful spatial and temporal information | **Partially supported** | Reconstruction supports retained visual detail; order-sensitive evaluation remains pending |
| Support text-based interpretation in a CLIP-compatible space | **Supported at checkpoint-selection level** | Independent matched evaluation and stronger candidate separation remain required |
| Improve or maintain downstream VideoQA performance | **Partially supported** | E001 supervised accuracy is 0.354507 versus 0.253970 for parameter-free student-semantic scoring; matched CLIP, student-latent, and reconstruction-only comparisons remain required |
| Remain feasible in a Colab-first workflow | **Supported through full per-experiment analysis** | Controlled baseline and ablation runtimes remain required |

The main comparative research question remains open. The student reconstructs video frames, imitates CLIP targets, displays measurable validation candidate discrimination, and supports 0.354507 held-out supervised VideoQA accuracy through the completed epoch-10 representation corpus. Notebook 28 confirms a 10.05-point observed advantage over parameter-free scoring of that same student representation, but matched CLIP, student-latent, and reconstruction-only controls are still required to determine whether teacher guidance improves downstream performance.

---

## Runtime and Workflow Observations

Experiments have been executed in Google Colab with an NVIDIA L4 GPU.

| Completed operation | Observed time |
|---|---:|
| Full CLIP video representation generation | Approximately 1 hour 34 minutes |
| Full Notebook 24 training through epoch 20 | Approximately 17 hours 37 minutes cumulative epoch time |
| Epoch-10 selected-model validation | Approximately 6 minutes 23 seconds |

Important engineering observations include:

- epoch-boundary resumable checkpoints made the multi-session training run recoverable;
- retaining model-only checkpoints enabled post-training semantic selection without storing full optimizer state for every epoch;
- mixed-precision gradient overflow must be handled as a skipped scaler update rather than an unconditional failure;
- restoring a fresh gradient scaler avoids stale in-memory scaler state after an interrupted cell;
- deterministic development subsets remain valuable before expensive full runs;
- artifact fingerprints prevent incompatible data, frame assignments, configurations, and checkpoints from being silently combined;
- selection evidence must be stored with the selected model; and
- representation artifacts must carry the identity and fingerprint of the model that generated them.
- representation-based VideoQA can execute substantially faster than raw-video representation generation because Notebook 27 consumes precomputed embeddings rather than decoding videos or executing the CLIP and student encoders.

---

## Interim Answer to the Research Question

**Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for semantic recognition and VideoQA?**

The current evidence supports a qualified interim answer. The student retained enough visual information to reconstruct held-out frames and learned a normalized semantic output with substantial agreement to the frozen CLIP teacher. Validation candidate-answer accuracy improved from early epochs through epoch 10, demonstrating that checkpoint choice based on semantic behavior can outperform loss-only selection for the intended downstream interface.

The improvement at checkpoint selection remains modest and the average validation answer margin remains negative. However, the epoch-10 model has now completed representation generation and full downstream evaluation. Notebook 28 confirmed 0.354507 held-out accuracy for the supervised `interaction` method with a 95% bootstrap interval of [0.344582, 0.364316], compared with 0.253970 [0.245213, 0.263081] for parameter-free cosine scoring of the same student semantic representation. The evidence therefore supports acquisition of some CLIP-compatible information and successful transfer through the implemented VideoQA protocol, but it does not yet establish an advantage over frozen CLIP, matched controls, or alternative representation families.

---

## Next Experimental Milestones

1. **Establish the canonical CLIP baseline.** Implement the planned `E000_CLIPBaseline` lifecycle and evaluate frozen CLIP under the same 8,564-question Notebook 27/28 protocol.
2. **Establish the matched reconstruction-only control.** Train and evaluate the corresponding no-semantic-loss condition to isolate the contribution of teacher guidance.
3. **Complete matched representation conditions.** Evaluate the student latent representation under the same Notebook 27/28 protocol before making representation-level performance claims.
4. **Investigate the semantic gap.** If controlled performance remains substantially below the CLIP reference, evaluate alternative loss weighting, contrastive or ranking objectives, negative sampling, and sequence-aware architectures.

---

## Principal Interim Insights

- Loss-based and semantic model selection choose different checkpoints.
- Epoch 10 provided the strongest retained validation candidate accuracy and MRR.
- Epochs 11–20 did not materially improve semantic discrimination, establishing a plateau under the present setup.
- Training teacher cosine continued to increase while validation teacher cosine and validation loss worsened, indicating overfitting.
- Higher direct teacher cosine did not guarantee better candidate-answer discrimination.
- Reconstruction quality continued to improve modestly even as semantic generalization plateaued.
- Every representation artifact must remain tied to the exact selected-model fingerprint; historical epoch-2 outputs and the completed epoch-10 corpus must remain distinct experiment evidence.
- The full E001 student semantic VideoQA run selected the `interaction` method using validation accuracy.
- Validation accuracy was 0.348879 and held-out test accuracy was 0.354507, with a 95% bootstrap interval of [0.344813, 0.364552].
- Every Notebook 27 completion, isolation, verification, persistence, and lifecycle gate passed.
- Notebook 28 confirmed 0.354507 supervised accuracy and 0.253970 parameter-free cosine accuracy on the same 8,564 held-out questions.
- The supervised method produced 861 more correct answers, an observed advantage of 10.05 percentage points over parameter-free scoring of the same student representation.
- Notebook 28 completed and verified 14 per-experiment artifacts without performing cross-experiment ranking.
- The most important next evidence is the canonical matched CLIP baseline, followed by student-latent and reconstruction-only controls.

---

## Future Work

Promising follow-up work includes:

- contrastive, ranking, or hard-negative semantic objectives;
- loss-weight sweeps that explicitly balance reconstruction and semantic separation;
- sequence-aware or three-dimensional convolutional encoders that model temporal structure;
- reconstruction-loss ablation to measure whether the decoder regularizes or constrains semantic learning;
- matched reconstruction-only and other controlled baselines;
- teacher ensembles or alternative vision-language teachers;
- evaluation on a dataset where the teacher provides a stronger semantic reference; and
- compact student architectures with improved compute efficiency.

These extensions should be introduced as separately identified experiments with complete manifests and should not replace the matched controls and downstream evaluations already required by the project plan.
