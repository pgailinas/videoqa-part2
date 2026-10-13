---
title: Results and Insights
nav_order: 29
has_toc: false
---

# Results and Insights

> **Results status:** The shared Notebooks 21–23 pipeline and the retained `E000_CLIPBaseline`, `E001_SemanticSelection`, and `E002_StudentLatent` VideoQA evaluations are complete. Notebook 28 successfully performed a read-only comparison of all three eligible experiments across five retained method results. The total-loss-selection condition is planned; the reconstruction-only condition is reserved as an optional matched replication.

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
| `E003_TotalLossSelection` | Planned | Does semantic checkpoint selection improve downstream performance over loss-based selection? | Comparison of the retained epoch-2 and epoch-10 checkpoints holds the original training run, architecture, data, and optimization fixed. | Tests whether semantic checkpoint selection has practical downstream value rather than only improving validation diagnostics. |
| `E004_ReconstructionOnly` | Conditional | Does CLIP teacher supervision improve the student over reconstruction alone under the exact Part 2 protocol? | A matched no-semantic-loss student would provide the strongest causal control for comparison with E001. | Needed only if the project intends to make a matched causal claim about the contribution of teacher guidance. |

E000, E001, and E002 are registered and complete. E003 is the next planned canonical condition, while E004 is reserved for conditional execution. E002 records verified lineage to the exact E001 Notebook 25 latent artifact it reuses; E003 must similarly record verified lineage to the exact E001 checkpoint it reuses.

For E000, Notebooks 24–26 are intentionally `not_applicable`; the baseline consumes the immutable shared Notebook 21 and 23 artifacts directly. For E002, those local stages are also `not_applicable` because its manifest points to E001's verified Notebook 25 latent artifact instead of duplicating it. Notebook 28 is not a producing stage for any experiment. It reads all eligible registered results and changes no files, manifests, or registry records.

### Interpretation Enabled by the Controlled Comparisons

| Comparison | Isolated question | Possible interpretation |
|---|---|---|
| E000 versus E001 | Frozen teacher versus compressed student semantic representation | Measures how much matched VideoQA capability is lost during student learning and compression. |
| E001 versus E002 | Semantic head versus internal latent from the same selected student | Identifies which student interface retains more task-relevant information. |
| E001 versus E003 | Semantic checkpoint selection versus total-loss selection | Measures the downstream value of the checkpoint-selection rule. |
| E001 versus E004 | Teacher-guided training versus reconstruction-only training | Estimates the contribution of semantic distillation under the matched control design. |
| E000 versus E004 | Frozen teacher versus reconstruction-only student | Provides context for how much capability arises without teacher guidance. |

These comparisons answer different questions. E001's completed 1.17-point advantage over E002 shows a small downstream benefit for the semantic interface under each experiment's validation-selected supervised method. Because E001 selected `interaction` and E002 selected `fusion_mlp`, this comparison evaluates the best retained pipeline for each representation rather than isolating the representation with one identical classifier. E001 outperforming E004 would support the value of teacher guidance, but it would not show that the student matches CLIP.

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
| `P001` | Semantic-only student | Remove reconstruction loss while retaining semantic supervision. | Determines whether reconstruction regularizes semantic learning or competes with it. |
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

The next controlled experiment is E003, followed by the highest-value optimization proposals. E004 is conditional on the need for a matched causal teacher-guidance claim. The proposal inventory preserves the broader research path even if time or compute prevents those experiments from being executed.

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

The shared artifacts are versioned, fingerprinted, and reused by all three completed experiments. This enables the frozen-CLIP, student-semantic, and student-latent conditions to use the same question-answer representations, split definitions, and held-out evaluation scope.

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

Notebook 25 applied the selected epoch-10 model to the full dataset and persisted the verified E001 representation stage.

| Representation | Records | Dimension | Normalized |
|---|---:|---:|---:|
| Segment latent | 41,231 | 256 | No |
| Segment semantic | 41,231 | 512 | Yes |
| Video latent | 5,440 | 256 | No |
| Video semantic | 5,440 | 512 | Yes |

The required representation files and manifest were independently validated by the downstream notebooks. Test representations were generated without authorizing test diagnostics before the held-out VideoQA stage.

---

## Matched VideoQA Results

Notebook 27 evaluated all three experiments using the same complete NExT-QA protocol: 34,132 training questions, 4,996 validation questions, and 8,564 held-out test questions. Learned candidates were trained on the training split and selected only by validation accuracy. Test predictions were frozen before test labels were joined.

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

All three validation-selected methods generalized consistently from validation to test. E001 and E002 are above the five-choice chance level of 0.20, but E000 is substantially stronger. Parameter-free cosine is not defined for E002 because its 256-dimensional video latent is not in the 512-dimensional CLIP text space.

---

## Read-Only Cross-Experiment Analysis

Notebook 28 discovered three eligible registered experiments, analyzed five method results, formed three experiment pairs, and computed four compatible paired cross-experiment comparisons. It performed no persistent writes and no lifecycle updates.

The tables below preserve the most recent executed Notebook 28 results, which were produced by the earlier question-level implementation. Because one video may contribute multiple questions, those archived intervals and exact McNemar p-values may understate uncertainty caused by within-video dependence. The revised notebook now uses video-clustered bootstrap intervals, cluster-aware omnibus and paired permutation tests, and prespecified comparison tiers; rerun it after E003 before replacing or interpreting these historical inferential values.

### Per-Method Results

| Experiment | Method | Method family | Correct | Incorrect | Accuracy | 95% question-level bootstrap interval | Rank within family |
|---|---|---|---:|---:|---:|---:|---:|
| `E000_CLIPBaseline` | `parameter_free_cosine` | Parameter-free | 3,612 | 4,952 | **0.421766** | [0.411137, 0.432158] | 1 |
| `E001_SemanticSelection` | `parameter_free_cosine` | Parameter-free | 2,175 | 6,389 | **0.253970** | [0.245213, 0.263081] | 2 |
| `E000_CLIPBaseline` | `interaction` | Validation-selected supervised | 4,004 | 4,560 | **0.467539** | [0.457610, 0.477814] | 1 |
| `E001_SemanticSelection` | `interaction` | Validation-selected supervised | 3,036 | 5,528 | **0.354507** | [0.344582, 0.364316] | 2 |
| `E002_StudentLatent` | `fusion_mlp` | Validation-selected supervised | 2,936 | 5,628 | **0.342830** | [0.332438, 0.353223] | 3 |

### Within-Experiment Method Effects

| Experiment | Interaction minus cosine | 95% question-level paired interval | McNemar exact p-value |
|---|---:|---:|---:|
| `E000_CLIPBaseline` | **+0.045773** | [0.032225, 0.058968] | 7.18 × 10⁻¹² |
| `E001_SemanticSelection` | **+0.100537** | [0.087693, 0.113498] | 2.57 × 10⁻⁵² |

The validation-selected `interaction` method improved both E000 and E001 over their parameter-free cosine results. The larger gain for E001 shows that task-specific supervision recovers some information that simple cosine scoring does not expose. It does not close the gap to frozen CLIP.

### Frozen CLIP Versus Student Semantic

| Matched method family | E000 accuracy | E001 accuracy | E000 minus E001 | 95% question-level paired interval | McNemar exact p-value |
|---|---:|---:|---:|---:|---:|
| Parameter-free cosine | 0.421766 | 0.253970 | **+0.167795** | [0.157050, 0.178071] | 1.14 × 10⁻¹⁸⁸ |
| Validation-selected supervised | 0.467539 | 0.354507 | **+0.113031** | [0.101355, 0.124361] | 2.35 × 10⁻⁷⁵ |

The intervals exclude zero by wide margins. Under both matched method families, frozen CLIP decisively outperformed the student semantic representation. Even E001's supervised score of 0.354507 remains below E000's parameter-free score of 0.421766.

Cross-experiment prediction agreement was 0.489141 for cosine and 0.473494 for `interaction`; correctness agreement was 0.702359 and 0.669780, respectively. The representations therefore differ not only in total accuracy but also in which answers they select and which questions they solve.

### Student Semantic Versus Student Latent

| Comparison | E001 accuracy | E002 accuracy | E001 minus E002 | 95% question-level paired interval | McNemar exact p-value |
|---|---:|---:|---:|---:|---:|
| Validation-selected supervised | 0.354507 | 0.342830 | **+0.011677** | [0.001051, 0.022306] | 0.03736 |

E001 and E002 agreed on correctness for 73.59% of questions. Both were correct on 1,855 questions; E001 alone was correct on 1,181, E002 alone on 1,081, and both were incorrect on 4,447. The question-level interval narrowly excludes zero, but the semantic head's 1.17-point advantage is practically modest and should not be treated as confirmatory until video-clustered uncertainty is computed. E002 retains about 96.7% of E001's supervised accuracy.

### Frozen CLIP Versus Student Latent

| Comparison | E000 accuracy | E002 accuracy | E000 minus E002 | 95% question-level paired interval | McNemar exact p-value |
|---|---:|---:|---:|---:|---:|
| Validation-selected supervised | 0.467539 | 0.342830 | **+0.124708** | [0.112915, 0.137085] | 4.64 × 10⁻⁸⁶ |

E002 retains about 73.3% of E000's supervised accuracy. Its internal latent therefore contains substantial task-relevant information, but it does not approach the frozen-CLIP reference.

Part 1's reported CLIP similarity accuracy of 0.441753 used a different 4,996-record scope. The new E000 result is the authoritative matched reference because it uses the identical Part 2 artifacts and 8,564-question held-out protocol.

---

## Interpretation

The evidence supports five main conclusions:

1. The teacher-guided student acquired measurable CLIP-compatible information. Its parameter-free accuracy is above chance, and a supervised head reaches 0.354507.
2. Semantic checkpoint selection is meaningful. Epoch 10 improved candidate discrimination over the loss-monitor checkpoint despite lower direct teacher agreement.
3. Task supervision helps both frozen CLIP and the student, with a larger absolute gain for the student.
4. Compression and student training caused a large downstream performance loss. The present student does not maintain frozen-CLIP VideoQA performance.
5. Most of E001's supervised VideoQA capability is already present in the 256-dimensional latent. The semantic projection adds only 1.17 percentage points under the retained validation-selected pipelines.

Teacher agreement remains an imitation metric, not independent truth. Reconstruction quality measures retained visual detail rather than semantic correctness. Part 1 supplies historical reconstruction-only evidence, but the current results do not isolate the effect of semantic teacher loss under a matched Part 2 control.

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

Yes, but only partially under the current design. The student reconstructs held-out frames, produces normalized CLIP-compatible semantic vectors, and retains useful information in both its internal latent and semantic interface. Its validation-selected supervised methods reach 0.342830 from the latent and 0.354507 from the semantic representation on 8,564 held-out questions.

However, the matched frozen-CLIP baseline reaches 0.467539 with the same supervised method and 0.421766 without learned fusion. The student therefore retains useful information but loses substantial semantic task performance relative to its teacher. The project has demonstrated transfer, not parity or improvement.

---

## Next Experimental Milestones

1. **Extend derived-experiment lineage to E003.** Reference the verified E001 epoch-2 checkpoint without copying or relabeling its source evidence.
2. **Run `E003_TotalLossSelection`.** Determine whether semantic checkpoint selection improves final VideoQA relative to the epoch-2 loss-selected checkpoint.
3. **Begin the highest-value optimization experiments.** Prioritize sampling, loss weighting, temporal aggregation, and sequence-aware architectures using one-factor changes.
4. **Run `E004_ReconstructionOnly` only if required.** Use it when a matched causal estimate of teacher guidance is necessary; otherwise retain the Part 1 reconstruction-only results as historical evidence.
5. **Rerun Notebook 28 after each retained experiment.** Analyze every eligible completed experiment with the method-family omnibus tests, then interpret the prespecified primary and secondary paired comparisons separately from exploratory all-pairs results.

All retained follow-up conditions should receive distinct experiment identities and use the same Notebook 27 protocol so Notebook 28 can compare them without special cases.
