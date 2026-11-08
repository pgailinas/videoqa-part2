# Experiment Roadmap

This roadmap orders future work by expected scientific or performance value relative to implementation effort and compute cost. It is a planning document, not the canonical experiment inventory. A `P###` proposal receives the next available `E###` identifier only after its hypothesis, single changed factor, controls, validation gate, and artifact lineage are finalized.

## Executive Summary

The completed experiments establish that the student learns useful CLIP-compatible information, but the strongest retained student remains 9.33 percentage points below the matched frozen-CLIP baseline. Checkpoint selection affects direct cosine utility and supervised VideoQA differently, while removing reconstruction loss does not materially change downstream accuracy.

E005 and E006 completed the question-only localization sequence without a significant improvement upon E000 whole-video averaging. E007 then tested the next upstream question by replacing six-second segments with three-second non-overlapping segments. It reached 46.47% supervised accuracy versus 46.75% for E000 and 42.15% parameter-free accuracy versus 42.18% for E000; neither comparison supported an improvement. The localization and sampling branches therefore both stop at their prespecified gates.

The next highest-return live question is whether an order-sensitive student can exploit temporal relationships that the current independent frame encoder and arithmetic mean pooling necessarily discard. A frame-reversal experiment remains uninformative for the existing model because both frame and segment means are permutation-invariant. The next planned controlled condition is `E008_Conv3DAutoencoder`, a clip-wise Conv3D teacher-student autoencoder using the retained six-second sampling scheme. E008 will be validated first in Colab and then scaled to CARC only after its implementation and resource gates pass.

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

    E000 --> GAP["Student-to-teacher gap established"]
    E001 --> GAP
    E001 --> E002
    E001 --> E003
    E001 --> E004
    E000 --> E005
    E005 --> E006
    E000 --> E007
```

## Current Scientific Position

- The strongest retained student is E003 at 37.42%, approximately 80.0% of E000's supervised accuracy.
- The 90%-retention target is 42.1%, the 95%-retention target is 44.4%, and parity is 46.75%.
- Direct semantic alignment and supervised downstream utility must continue to be reported separately because they favor different checkpoints.
- E004 closes the reconstruction-regularization question, but not the causal question of whether semantic teacher supervision improves over a matched reconstruction-only Part 2 student.
- E005 ranks first under parameter-free cosine at 42.62%, but its 0.44-point advantage over E000 is not significant; its supervised result is 0.93 points below E000 and also not significant.
- E006 reached 46.57% supervised accuracy, 0.75 points above E005 and 0.19 points below E000. Both differences are nonsignificant after correction. Its parameter-free result of 42.45% is also statistically tied with E005 and E000.
- E007 reached 46.47% supervised accuracy, 0.28 points below E000, and 42.15% parameter-free accuracy, 0.02 points below E000. Both adjusted paired p-values were 1.0. Three-second segmentation therefore did not justify a matched student or a denser two-second follow-up.
- The current student already uses the same Notebook 22 `set_001` segments and exact Notebook 23 frame assignments as the E000 frozen-CLIP reference. E007 ruled out six-second segment duration alone as the next supported bottleneck under whole-video mean pooling.
- Reversing the current frame or segment order cannot diagnose temporal sensitivity: mean pooling makes the current representation mathematically invariant to those permutations.
- The present evidence does not justify a broad hyperparameter or architecture sweep.

## Best-Return Execution Plan

### Prerequisite — Validate the CARC Workflow

**Status:** Complete for the E007 generation path. Notebook 23 generated all 80,065 three-second segment representations for 5,440 videos on CARC, passed its full validation suite, and promoted checksum-verified artifacts through Colab. Notebook 24 also completed its CARC development reference run. Other notebooks remain platform-validated only to the extent recorded on their individual description pages.

### Priority 1 — Question-Conditioned Localization

The following are separate experiments, not sub-experiments or arms of one experiment. E005 and E006 are complete. The remaining proposals stay gated; the completed results do not justify continuing to answer-aware or learned localization.

#### `E005_QuestionOnlyMaxSegment`: Question-Only Maximum-Segment Localization

**Status:** Complete.

**Question:** Does selecting the single segment most relevant to the question outperform E000's question-independent whole-video mean?

Use existing frozen-CLIP segment embeddings. Select one segment using question-to-segment similarity, use that same segment for all five candidate answers, and keep the E000 records, text construction, scoring rule, and held-out protocol fixed.

**Result:** Parameter-free cosine reached 42.62%, 0.44 points above E000, while supervised `interaction` reached 45.82%, 0.93 points below E000. Neither paired effect was significant after Holm correction. The result identifies a specific limitation: selecting one segment can discard context useful to supervised fusion.

#### `E006_QuestionOnlyTop2Segments`: Question-Only Top-2 Localization

**Status:** Complete.

**Question:** Do several question-relevant segments provide more useful evidence than the single best segment?

Average the two segments ranked highest by question-to-segment similarity and use the same selected segments for all five candidate answers.

**Result:** Supervised `interaction` reached 46.57%, 0.75 points above E005 and 0.19 points below E000. The E005–E006 and E000–E006 paired differences were nonsignificant after Holm correction. Parameter-free cosine reached 42.45% and was likewise statistically tied with both controls.

#### `P015`: Question-and-Answer Localization

**Question:** Does allowing each candidate answer to participate in segment selection improve on the best question-only localization method?

Each question-answer candidate may select its own relevant segment set. Preserve the winning aggregation rule from E005 or E006 so that answer-aware selection is the intended changed factor.

**Gate:** Not satisfied. Neither E005 nor E006 improved significantly on whole-video averaging. Keep this proposal parked because answer-aware selection is less diagnostically clean and may exploit candidate-specific correlations.

#### `P016`: Student Localization Transfer

**Question:** Does the best retained student representation preserve useful segment-level information that its whole-video aggregation conceals?

Apply a winning parameter-free localization rule from E005, E006, or P015 to the best retained student, currently E003, without retraining it. Compare against the matched E003 whole-video aggregation under the same evaluation protocol.

**Gate:** Not satisfied. No frozen-CLIP localization rule defeated E000, so there is no winning rule to transfer to the student.

#### `P017`: Learned Question-Conditioned Attention

**Question:** Does a trained localization mechanism add value beyond the best parameter-free selection rule?

Train one question-conditioned attention mechanism while holding the underlying segment representations and downstream protocol fixed.

**Gate:** Not satisfied. Parameter-free localization did not improve reliably on E000, so learned attention is not the next best use of training effort.

### Priority 2 — `E007_CLIPThreeSecondSegments`

**Status:** Complete; primary gate not satisfied.

**Question:** Does reducing the shared fixed-duration segmentation from six seconds to three seconds improve frozen-CLIP VideoQA by preserving finer temporal evidence?

**Why it was run:** The student and frozen CLIP already consumed the same six-second segments and exact eight-frame assignments. E005 and E006 showed that selecting fewer existing segments was not better than averaging the full set, leaving segment duration as the next unresolved upstream limitation.

**Single intended change:** Reduce segment duration and matching non-overlapping stride from six seconds to three seconds. Duration and stride move together to preserve the existing no-overlap policy; they define one segmentation-scheme change.

**Matched controls:** Keep eight uniformly sampled frames per segment, the frozen CLIP model and revision, frame and segment mean pooling, normalization, Notebook 21 `set_001` text representations, NExT-QA splits, downstream learned methods, optimization settings, random seed, held-out protocol, and statistical procedures fixed relative to E000.

**Artifact lineage:** Notebook 22 created the immutable three-second segment `set_002`, containing 80,065 segments across 5,440 videos. Notebook 23 consumed that exact set on CARC, generated and validated the matching CLIP-video `set_002`, and promoted it through Colab. Notebook 27 reused Notebook 21 text `set_001` and created only `experiments/E007_CLIPThreeSecondSegments/`. The six-second `set_001` artifacts and E000–E006 experiment directories remained unchanged.

**Execution platforms:** Notebook 22 published the segment set in Colab. Notebook 23 completed the GPU-intensive full generation on CARC in approximately 85 minutes, after which the four checksum-verified representation files were promoted through the Colab-only path. Notebook 27 persisted E007 in Colab, and Notebook 28 completed the read-only eight-experiment comparison in Colab.

**Primary comparison:** E000 whole-video frozen CLIP versus E007 three-second whole-video frozen CLIP under the validation-selected supervised interface. The matched parameter-free comparison is retained as secondary supporting evidence; all other compatible pairs remain exploratory.

**Why three seconds before two seconds:** Three-second windows double the approximate segment and frame-processing volume relative to six seconds; two-second windows would roughly triple it. Three seconds is the lower-cost intermediate test and supplies a clear stopping gate before a denser condition is considered.

**Result:** E007 selected `interaction` and reached 0.464736 supervised accuracy versus 0.467539 for E000, a difference of −0.002803 in E007's direction. The paired cluster-permutation p-value was 0.592681 and the prespecified Holm-adjusted value was 1.0. Parameter-free cosine was likewise nearly unchanged and slightly lower: 0.421532 for E007 versus 0.421766 for E000, with `p_adjusted = 1.0`.

**Gate:** Not satisfied. E007 did not exceed E000, and the adjusted paired test was not significant. Stop the sampling branch: do not train a matched three-second student and do not automatically proceed to two-second segments, overlap, or another denser sampling condition.

#### Why `P006` Frame Reversal Was Removed from the Execution Queue

The current encoder independently maps frames to latents and then uses an arithmetic mean across the eight frame latents. Notebook 25 also mean-pools segment representations into one video representation. Reversing or shuffling either order leaves those means unchanged, apart from inconsequential floating-point effects. This is an implementation property, not an empirical uncertainty, so registering an experiment would consume time without testing a live hypothesis.

Temporal order becomes experimentally meaningful only after an order-sensitive component exists. A later sequence-aware model must be introduced as its own controlled experiment and compared with the current mean-pooled student.

### Concurrent Measurement — `P012`: Compute-Efficiency Baseline

Record runtime, peak GPU memory, artifact storage, and inference throughput for E000 and the retained student during later experiments. E007 established a full Notebook 23 CARC generation time of approximately 85 minutes for 80,065 segment representations, but a complete matched efficiency comparison remains open.

P012 is a measurement lane, not an accuracy-optimization gate, and should not delay the next scientific experiment.

### Conditional Scientific Control — Matched Reconstruction-Only Student

Run a matched reconstruction-only Part 2 condition only if the final research claims require a causal estimate of semantic teacher supervision. Hold architecture, data, sampling, optimizer, seed, duration, and downstream evaluation fixed relative to E001 while removing semantic teacher loss.

This is high scientific value but high compute cost. It should not block optimization work when the project goal is performance improvement rather than causal attribution.

### Priority 3 — `E008_Conv3DAutoencoder`

**Status:** Planned; implementation has not started.

**Question:** Does replacing independent Conv2D frame encoding and arithmetic mean pooling with joint Conv3D clip encoding improve teacher-guided segment representations and held-out VideoQA?

**Single intended change:** Replace the current frame-wise Conv2D encoder/decoder and mean-pooled segment latent with a clip-wise Conv3D autoencoder. Preserve a 256-dimensional segment latent, a normalized 512-dimensional semantic output, and reconstruction of all eight input frames.

**Matched controls:** Retain the six-second Notebook 22 `set_001` segments, the exact eight ordered Notebook 23 frame assignments, 128 x 128 RGB preprocessing, frozen CLIP teacher targets, reconstruction and cosine-alignment objectives, loss weights, data splits, checkpoint-selection policy, downstream evaluation, and random seed. Report parameter count, runtime, throughput, and peak GPU memory so any accuracy change is interpreted with its compute cost.

**Implementation scope:** Notebook 24 will select `framewise_conv2d_mean` or `clipwise_conv3d` through one explicit architecture configuration and will include architecture-specific shape, gradient, checkpoint, and resume checks. Notebook 25 will rebuild the architecture recorded by the checkpoint and export the same required segment-latent and semantic interfaces. Notebooks 26–28 require only E008 configuration, lineage, and comparison integration when the existing output contract is preserved. Notebooks 22 and 23 remain unchanged.

**Execution gate:** Run a Colab pilot first to verify forward and backward execution, small-batch overfitting, reconstruction and semantic losses, checkpoint compatibility, resumption, and memory feasibility. Proceed to the full CARC run only after those checks pass. Test annotations remain excluded from training, checkpoint selection, and implementation decisions.

**Primary comparison:** Compare E008 with E003 under the matched evaluation protocol. The architecture is the intended changed factor; E008 must not introduce a simultaneous sampling, objective, latent-width, or localization change.

#### Later alternative — `P008-A`: Simple Alternative Pooling

Test one precisely defined pooling rule, such as mean-plus-max followed by a fixed-width projection, while holding the frame encoder and output dimension fixed. Keep this behind P005-A so two aggregation mechanisms are not changed in the same experiment.

Attention pooling is a separate later condition; frame-level and segment-level attention must not be introduced together.

### Priority 4 — `P003`: Label-Free Contrastive Distillation

Test one contrastive or ranking objective that uses matched student/teacher video pairs and in-batch negatives without introducing NExT-QA answer labels into representation training.

**Why here:** It directly targets the large teacher gap and negative separation while preserving the project's unlabeled-video premise. It is more promising than a generic loss-weight sweep because it changes the learning signal rather than only rescaling the E001 objective.

### Priority 5 — `P007`: Single Capacity Probe

Test one moderate latent-width increase while holding depth, semantic head, objective, data, and temporal aggregation fixed.

This answers whether the 256-dimensional bottleneck is limiting the student. A deeper residual encoder and a stronger semantic head are separate proposals and should proceed only if the width probe supplies supporting evidence.

### Priority 6 — Conditional Sampling Follow-Ups

**Status:** Parked. E007 did not supply evidence that denser temporal sampling is valuable. Do not proceed automatically to two-second segments, overlap, or a different frames-per-segment value. Any future revival requires a new hypothesis and prespecified gate rather than extension of the closed E007 branch.

Sampling changes require new Notebook 22 and 23 shared artifact sets, so they carry substantially higher preparation and storage cost. Promote a condition to a full run only after it passes a prespecified validation gate.

### Priority 7 — Larger Follow-Ups

Consider a GRU, attention pooling, deeper encoder, or larger Conv3D variant only after E008 produces interpretable evidence. Each architecture must be a separate experiment with one intended factor changed.

## Decision Flow

```mermaid
flowchart TD
    E005["E005 complete<br/>Top-1 localization did not improve E000"] --> E006["E006 complete<br/>Top-2 recovered context but did not improve E000"]
    E006 --> STOPLOC["Stop localization branch<br/>P015–P017 gates not satisfied"]
    STOPLOC --> E007["E007 complete<br/>Three-second segmentation did not improve E000"]
    E007 --> STOPSAMP["Stop sampling branch<br/>No three-second student or automatic two-second run"]
    STOPSAMP --> E008["E008 Conv3D autoencoder<br/>Joint clip encoding on six-second inputs"]
    E008 --> GATE1{"Colab implementation and validation gates pass?"}
    GATE1 -- "No" --> P003["P003 label-free contrastive distillation"]
    GATE1 -- "Yes" --> FULL1["Complete retained run and Notebook 28 comparison"]
    FULL1 --> P003
    P003 --> GATE2{"Credible validation improvement?"}
    GATE2 -- "Yes" --> FULL2["Complete retained run and Notebook 28 comparison"]
    GATE2 -- "No" --> P007["P007 one latent-width probe"]
    FULL2 --> P007
    P007 --> LATER["Reassess parked proposals<br/>only with new supporting evidence"]
    P012["P012 efficiency measurements"] -. "record alongside every run" .-> E008
    P012 -.-> P003
```

## Proposals to Park

| Proposal | Current disposition | Reason |
|---|---|---|
| `P002` — Semantic-loss weight sweep | Park unless training diagnostics show a gradient-scale imbalance | E004 found no material downstream change even when reconstruction weight was reduced to zero, so an undirected intermediate sweep has low expected return. |
| `P004` — Hard-negative answer training | Park pending a leakage-free definition | Using incorrect NExT-QA answers during representation training would introduce task supervision and change the scientific premise. |
| `P006` — Frame reversal or shuffling | Do not run for the current mean-pooled student | Reordering cannot change an arithmetic mean, so the proposed manipulation has a predetermined null result and does not test a live uncertainty. |
| GRU, attention, and larger Conv3D variants | Park behind E008 | E008 must first isolate whether joint spatio-temporal autoencoding provides useful evidence. |
| Multiple simultaneous `P007` capacity changes | Do not run | Wider latent, deeper encoder, and stronger semantic head test different hypotheses and cannot be interpreted when combined. |
| Full `P009` sampling grid | Do not run initially | It requires multiple new shared artifact sets and can consume substantial compute before identifying whether sampling is limiting performance. |
| `P010` — Alternative teacher or ensemble | Long-term | Tests teacher dependence and adds major artifact-generation cost; it does not isolate the current student bottleneck. |
| `P011` — Cross-dataset evaluation | Long-term | Valuable for generalization after an improved student exists, but unlikely to improve the present model. |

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

1. Record E007 as a completed null result and keep the three-second student and denser sampling follow-ups closed.
2. Begin P012 efficiency measurement and retain it for all later runs.
3. Implement E008 as one clip-wise Conv3D autoencoder condition on the six-second `set_001` inputs, beginning with a Colab pilot.
4. Scale E008 to CARC only after the Colab implementation, validation, checkpoint, and memory gates pass.
5. Test one label-free P003 contrastive-distillation condition after the E008 gate is resolved.
6. Decide whether a matched reconstruction-only control is required for the final scientific claim.
7. Test one P007 latent-width condition only if the teacher gap remains unexplained.
8. Keep two-second segmentation, overlap, frames-per-segment changes, P002, P004, P006, P008, larger temporal architectures, P010, P011, and P015–P017 parked until new evidence specifically justifies them.

This order reflects the completed evidence: localization and denser three-second sampling did not improve E000, so the next controlled question moves from input granularity to order-sensitive spatio-temporal modeling. E008 retains the six-second inputs to isolate the architecture change and continues to reject frame reversal for the current mean-pooled implementation because that model is mathematically permutation-invariant.
