# Experiment Roadmap

This roadmap orders future work by expected scientific or performance value relative to implementation effort and compute cost. It is a planning document, not the canonical experiment inventory. A `P###` proposal receives the next available `E###` identifier only after its hypothesis, single changed factor, controls, validation gate, and artifact lineage are finalized.

## Executive Summary

The completed experiments establish that the student learns useful CLIP-compatible information, but the strongest retained student remains 9.33 percentage points below the matched frozen-CLIP baseline. Checkpoint selection affects direct cosine utility and supervised VideoQA differently, while removing reconstruction loss does not materially change downstream accuracy.

E005 and E006 completed the question-only localization sequence without a significant improvement upon E000 whole-video averaging. E007 then tested the next upstream question by replacing six-second segments with three-second non-overlapping segments. It reached 46.47% supervised accuracy versus 46.75% for E000 and 42.15% parameter-free accuracy versus 42.18% for E000; neither comparison supported an improvement. The localization and sampling branches therefore both stop at their prespecified gates.

E008 completed the order-sensitive architecture test with a clip-wise Conv3D teacher-student autoencoder. It reached 33.92% supervised VideoQA accuracy, 3.50 percentage points below E003. The E003-minus-E008 supervised difference was statistically significant after prespecified Holm correction (`p_adjusted = 0.003599`), while their parameter-free results were statistically indistinguishable. E008 therefore did not justify another expensive autoencoder architecture run.

The highest-return remaining question is whether E003's useful segment-level representations contain question-relevant temporal evidence that fixed whole-video averaging conceals. The final planned condition is `E009_QuestionConditionedTemporalAttention`. It freezes E003, preserves the ordered segment sequence, and learns candidate-specific soft temporal attention during downstream VideoQA training. This targets temporal evidence selection without repeating Notebook 24 training or introducing VideoQA labels into representation learning.

## What the Completed Experiments Established

The word *established* below means supported under the matched Part 2 protocol. It does not imply universal proof beyond the evaluated data, models, and random seed.

| Evidence order | Experiment | Condition | Held-out supervised accuracy | What it established |
|---:|---|---|---:|---|
| 1 | `E000_CLIPBaseline` | Frozen CLIP reference | **46.75%** | Established the matched teacher-level reference and the accuracy target for every student comparison. |
| 2 | `E001_SemanticSelection` | Epoch-10 teacher-guided semantic student | **35.45%** | Established that teacher-guided training transfers useful CLIP-compatible information, but also revealed an 11.30-point gap to frozen CLIP. |
| 3 | `E002_StudentLatent` | E001 internal 256-dimensional latent | **34.28%** | Showed that most of E001's supervised VideoQA capability is already present in the internal latent. E001's 1.17-point advantage did not remain significant after Holm correction (`p_adjusted = 0.121776`). |
| 4 | `E003_TotalLossSelection` | E001 epoch-2 minimum-total-loss checkpoint | **37.42%** | Established that checkpoint choice is interface-dependent: epoch 2 improves supervised VideoQA by 1.97 points, while epoch 10 remains 1.05 points better for parameter-free cosine. |
| 5 | `E004_SemanticOnly` | Semantic supervision with reconstruction loss removed | **35.54%** | Established that reconstruction loss neither materially helped nor harmed held-out VideoQA under the matched E001/E004 comparison. It did not test a reconstruction-only student. |
| 6 | `E005_QuestionOnlyMaxSegment` | Frozen CLIP with question-only maximum-segment selection | **45.82%** | Showed that hard single-segment localization does not significantly improve overall accuracy: parameter-free cosine rose 0.44 points, while supervised accuracy fell 0.93 points relative to E000. |
| 7 | `E006_QuestionOnlyTop2Segments` | Frozen CLIP with question-only top-2 segment averaging | **46.57%** | Showed that retaining a second relevant segment recovers most of E005's supervised loss, but remains statistically indistinguishable from both E005 and E000. |
| 8 | `E007_CLIPThreeSecondSegments` | Frozen CLIP with three-second non-overlapping segments | **46.47%** | Showed that doubling segment density did not improve E000 under whole-video mean pooling; the sampling branch stops without a matched three-second student. |
| 9 | `E008_Conv3DAutoencoder` | Clip-wise Conv3D teacher-student autoencoder | **33.92%** | Showed that replacing the Conv2D frame-wise student with the tested Conv3D architecture did not improve supervised VideoQA; E003 remained 3.50 points better with a significant prespecified adjusted comparison. |

```mermaid
flowchart TD
    E000["1 — E000 CLIP baseline<br/>46.75%: matched reference"]
    E001["2 — E001 semantic student<br/>35.45%: useful transfer, large teacher gap"]
    E002["3 — E002 internal latent<br/>34.28%: most student utility already internal"]
    E003["4 — E003 total-loss checkpoint<br/>37.42%: selection depends on evaluation interface"]
    E004["5 — E004 semantic-only<br/>35.54%: reconstruction removal had no material effect"]
    E005["6 — E005 question-only max segment<br/>45.82%: hard localization did not improve overall accuracy"]
    E006["7 — E006 question-only top-2<br/>46.57%: more context recovered, no significant gain"]
    E007["8 — E007 three-second CLIP<br/>46.47%: denser sampling, no significant gain"]
    E008["9 — E008 Conv3D student<br/>33.92%: no architecture improvement"]

    E000 --> GAP["Student-to-teacher gap established"]
    E001 --> GAP
    E001 --> E002
    E001 --> E003
    E001 --> E004
    E000 --> E005
    E005 --> E006
    E000 --> E007
    E003 --> E008
```

## Current Scientific Position

- The strongest retained student is E003 at 37.42%, approximately 80.0% of E000's supervised accuracy.
- The 90%-retention target is 42.1%, the 95%-retention target is 44.4%, and parity is 46.75%.
- Direct semantic alignment and supervised downstream utility must continue to be reported separately because they favor different checkpoints.
- E004 closes the reconstruction-regularization question, but not the causal question of whether semantic teacher supervision improves over a matched reconstruction-only Part 2 student.
- E005 ranks first under parameter-free cosine at 42.62%, but its 0.44-point advantage over E000 is not significant; its supervised result is 0.93 points below E000 and also not significant.
- E006 reached 46.57% supervised accuracy, 0.75 points above E005 and 0.19 points below E000. Both differences are nonsignificant after correction. Its parameter-free result of 42.45% is also statistically tied with E005 and E000.
- E007 reached 46.47% supervised accuracy, 0.28 points below E000, and 42.15% parameter-free accuracy, 0.02 points below E000. Both adjusted paired p-values were 1.0. Three-second segmentation therefore did not justify a matched student or a denser two-second follow-up.
- E008 reached 33.92% supervised accuracy. E003 exceeded it by 3.50 points with a 95% video-clustered interval of `[0.023380, 0.046231]` and a prespecified Holm-adjusted permutation p-value of `0.003599`.
- E003 and E008 were statistically tied under parameter-free scoring: E003-minus-E008 was −0.18 points with a 95% interval of `[−0.009555, 0.006019]` and `p_adjusted = 1.0`.
- E008 completed 20 full training epochs and selected epoch 11, but its added clip-wise Conv3D computation did not translate into improved held-out VideoQA. Additional Conv3D scaling is therefore parked.
- The current student already uses the same Notebook 22 `set_001` segments and exact Notebook 23 frame assignments as the E000 frozen-CLIP reference. E007 ruled out six-second segment duration alone as the next supported bottleneck under whole-video mean pooling.
- Reversing the current frame or segment order cannot diagnose temporal sensitivity: mean pooling makes the current representation mathematically invariant to those permutations.
- The present evidence does not justify a broad hyperparameter or architecture sweep.

## Best-Return Execution Plan

### Final Priority — `E009_QuestionConditionedTemporalAttention`

**Status:** Planned; documentation is prespecified before implementation.

**Question:** Can learned question-and-answer-conditioned soft attention recover useful temporal evidence from E003's ordered segment representations that whole-video mean pooling and hard top-k localization conceal?

**Hypothesis:** A candidate-specific query can weight different E003 segments for different answer choices, retain supporting context across multiple segments, and improve held-out supervised VideoQA relative to E003's fixed whole-video aggregation.

**Single intended change:** Replace E003's fixed segment-to-video aggregation and generic downstream fusion with one learned candidate-conditioned temporal evidence module. Each question-and-answer candidate supplies the query; E003's ordered segment semantic vectors, augmented with positional encodings, supply keys and values. Soft attention spans all valid segments and produces one evidence vector per candidate.

**Immutable source lineage:** Reuse the verified E003 Notebook 25 segment-level semantic artifact and its segment order metadata. Keep the E003 encoder, decoder, selected checkpoint, segment sampling, and representation values frozen. E009 owns only its Notebook 27 configuration, trained downstream model, predictions, metrics, manifests, and reports.

**Matched controls:** Preserve the NExT-QA train, validation, and held-out test splits; Notebook 21 text construction and CLIP text representations where compatible; candidate set; random seed; optimization-selection boundary; test-prediction freezing; bootstrap unit; and Notebook 28 comparison procedures. Architecture capacity and optimization settings for the new attention module must be fixed before consulting test results.

**Label boundary:** NExT-QA training labels may train only the E009 downstream attention and answer-scoring module. Validation labels may select its retained configuration or checkpoint. Test labels remain unavailable until predictions are frozen. No VideoQA label may update E003 or create a new representation artifact.

**Implementation scope:** Notebook 27 implements and validates the attention/scoring path and records exact E003 source fingerprints. Notebook 28 adds the prespecified comparison. Notebooks 21–26 remain unchanged unless a read-only compatibility check proves that E003's existing segment order metadata is insufficient; such a finding must be resolved without rewriting E003's immutable artifacts.

**Primary comparison:** E009 versus E003 within the validation-selected supervised method family. The reported effect is E009-minus-E003 test accuracy with a video-clustered confidence interval, cluster-permutation p-value, and the prespecified Holm correction used by Notebook 28.

**Secondary comparisons:** E009 versus E000 measures the remaining frozen-CLIP gap. E009 versus E006 evaluates learned candidate-specific soft attention against question-only hard top-2 localization. These comparisons are secondary and do not replace the E003 primary comparison.

**Success criterion:** E009 must exceed E003 in held-out supervised accuracy and the primary video-clustered confidence interval must exclude zero in E009's favor. Reaching or exceeding the 90%-retention target of 42.1% would constitute a stronger practical milestone, but it is not required to report the experiment faithfully.

**Development gate:** On deterministic development subsets, verify source lineage, masks for variable segment counts, positional ordering, candidate-specific attention, finite gradients, reproducible checkpoint restoration, split isolation, and frozen E003 parameters. Development results may establish correctness and feasibility but must not be used as confirmatory evidence.

**Execution gate:** Because E009 reuses stored representations, do not rerun Notebooks 24–26. Run the complete Notebook 27 train/validation/test protocol only after development gates pass, persist one retained E009 result, and then rerun Notebook 28 read-only.

### Completed Branches and Stopping Decisions

- **Question-only hard localization:** E005 and E006 did not significantly improve upon E000. E009 does not revive the same rule; it tests learned, candidate-specific soft attention over the strongest student representations.
- **Denser segmentation:** E007 did not improve upon E000. E009 therefore retains E003's existing six-second `set_001` lineage.
- **Conv3D architecture:** E008 did not improve upon E003 and required a costly full training run. Deeper, wider, residual, or alternative Conv3D autoencoders are parked.
- **Further Conv2D autoencoder training:** E009 freezes E003 so the final experiment isolates downstream temporal evidence use rather than combining another representation learner with a new answer model.

### Concurrent Measurement — `P012`: Compute Efficiency

Record E009 training time, inference time, peak GPU memory, parameter count, and artifact size alongside accuracy. This is descriptive evidence and must not delay or alter the primary comparison.

### Conditional Scientific Control — Matched Reconstruction-Only Student

A reconstruction-only Part 2 student remains scientifically useful only if the final claims require a causal estimate of semantic teacher supervision. It is not part of the final performance experiment and should not displace E009.

## Decision Flow

```mermaid
flowchart TD
    E003["E003 strongest student<br/>37.42% supervised"] --> E008["E008 Conv3D student<br/>33.92% supervised"]
    E008 --> STOP3D["Stop Conv3D scaling<br/>Preserve E003 as source"]
    E005["E005 hard top-1 localization"] --> E006["E006 hard top-2 localization"]
    E006 --> SOFT["Remaining opportunity<br/>learned candidate-specific soft attention"]
    STOP3D --> E009["E009 question-conditioned temporal attention<br/>Frozen ordered E003 segments"]
    SOFT --> E009
    E009 --> DEV{"Development and isolation gates pass?"}
    DEV -- "No" --> FIX["Correct implementation only<br/>Do not inspect test results"]
    FIX --> DEV
    DEV -- "Yes" --> FULL["Run full Notebook 27 once"]
    FULL --> N28["Notebook 28 read-only<br/>Prespecified E009–E003 comparison"]
    N28 --> END["Stop experimental program<br/>Report result whether positive or null"]
```

## Proposals to Park

| Proposal | Current disposition | Reason |
|---|---|---|
| `P002` — Semantic-loss weight sweep | Park | E004 found no material downstream change after reconstruction removal; an undirected weight sweep has low expected return. |
| `P003` — Contrastive or ranking objective | Park | It requires another full representation-training run and would compete with the single remaining experiment. |
| `P004` — Hard-negative representation training | Park | It risks introducing task supervision into the representation learner and changes the scientific premise. |
| `P006` — Frame reversal or shuffling | Do not run for mean-pooled models | Reordering cannot change an arithmetic mean and therefore does not test a live uncertainty. |
| `P007` — Capacity increase | Park | E008 showed that a substantially different, more expensive architecture did not improve VideoQA; remaining time favors better use of E003 evidence. |
| `P008` — Generic alternative pooling | Superseded for the final run | E009 specifies the higher-value question-and-answer-conditioned temporal pooling test. |
| `P009` — Further sampling grid | Stop | E007 did not justify denser segmentation, overlap, or another frames-per-segment condition. |
| Additional Conv3D variants | Stop | E008 did not improve E003, and another full autoencoder run has poor expected return relative to E009. |
| `P010` — Alternative teacher or ensemble | Long-term | It changes teacher dependence and adds major artifact-generation cost. |
| `P011` — Cross-dataset evaluation | Long-term | Valuable for generalization, but unlikely to improve the present NExT-QA result. |
| `P016` — Parameter-free student localization transfer | Park | E005 and E006 supplied no winning parameter-free rule; E009 instead tests learned soft attention directly. |
| `P017` — Learned question-conditioned attention | Promoted to E009 | Its retained implementation is now `E009_QuestionConditionedTemporalAttention`. |

## Promotion and Stopping Rules

Every proposed condition must pass the following gates:

1. **Definition gate:** State one hypothesis, one intended changed factor, matched controls, source lineage, and primary validation criterion.
2. **Development gate:** Verify correctness, artifact compatibility, resource feasibility, and expected directional behavior without consulting held-out test results.
3. **Validation gate:** Decide in advance what result justifies a full retained run. Do not promote a condition merely because one exploratory metric improved.
4. **Full-run gate:** Assign the next available `E###` identity, execute the complete permitted scope, and preserve immutable artifacts and fingerprints.
5. **Evaluation gate:** Use the same Notebook 27 protocol and report both parameter-free and validation-selected supervised results where applicable.
6. **Comparison gate:** Rerun Notebook 28 read-only and label prespecified comparisons separately from exploratory comparisons.
7. **Stopping rule:** Retire a branch after a well-controlled condition fails its validation gate unless the failure exposes a specific, testable implementation or modeling limitation.

## Recommended Near-Term Sequence

1. Finalize E009's Notebook 27 architecture, hyperparameters, source fingerprints, and primary comparison before implementation.
2. Verify that the immutable E003 Notebook 25 segment artifact contains ordered segment identifiers and every field required by E009.
3. Implement and pass the deterministic E009 development gates without consulting held-out test results.
4. Run the complete Notebook 27 E009 protocol once, persist and verify its artifacts, and freeze its test predictions before label joining.
5. Rerun Notebook 28 read-only with E009-versus-E003 as the prespecified primary comparison and E009-versus-E000 and E009-versus-E006 as secondary comparisons.
6. Record compute-efficiency measurements and update the final results documentation.
7. Stop the experimental program after E009 and report the result whether it is positive or null.

This order reflects the completed evidence. E008 showed that replacing the established Conv2D student with the tested Conv3D architecture did not improve held-out VideoQA. E009 therefore preserves the strongest student, avoids another expensive representation-training run, and tests the remaining high-value possibility: that learned candidate-specific temporal attention can expose useful ordered segment evidence hidden by fixed aggregation.
