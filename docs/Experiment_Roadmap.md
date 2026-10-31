# Experiment Roadmap

This roadmap orders future work by expected scientific or performance value relative to implementation effort and compute cost. It is a planning document, not the canonical experiment inventory. A `P###` proposal receives the next available `E###` identifier only after its hypothesis, single changed factor, controls, validation gate, and artifact lineage are finalized.

## Executive Summary

The completed experiments establish that the student learns useful CLIP-compatible information, but the strongest retained student remains 9.33 percentage points below the matched frozen-CLIP baseline. Checkpoint selection affects direct cosine utility and supervised VideoQA differently, while removing reconstruction loss does not materially change downstream accuracy.

E005 and E006 have now completed the question-only localization sequence. E006 recovered most of the supervised performance lost by E005, but neither top-1 nor top-2 localization improved significantly upon E000 whole-video averaging. The localization branch therefore stops at its prespecified gate.

The next highest-return question is whether the current six-second segmentation discards useful temporal detail before either CLIP or the student can represent it. A frame-reversal experiment is not informative for the current student because it mean-pools frame latents within segments and mean-pools segment representations within videos; both operations are permutation-invariant. The next experiment is therefore `E007_CLIPThreeSecondSegments`, a three-second, non-overlapping frozen-CLIP baseline. It tests the value of finer temporal granularity before paying the substantially higher cost of retraining a matched student.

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

```mermaid
flowchart TD
    E000["1 — E000 CLIP baseline<br/>46.75%: matched reference"]
    E001["2 — E001 semantic student<br/>35.45%: useful transfer, large teacher gap"]
    E002["3 — E002 internal latent<br/>34.28%: most student utility already internal"]
    E003["4 — E003 total-loss checkpoint<br/>37.42%: selection depends on evaluation interface"]
    E004["5 — E004 semantic-only<br/>35.54%: reconstruction removal had no material effect"]
    E005["6 — E005 question-only max segment<br/>45.82%: hard localization did not improve overall accuracy"]
    E006["7 — E006 question-only top-2<br/>46.57%: more context recovered, no significant gain"]

    E000 --> GAP["Student-to-teacher gap established"]
    E001 --> GAP
    E001 --> E002
    E001 --> E003
    E001 --> E004
    E000 --> E005
    E005 --> E006
```

## Current Scientific Position

- The strongest retained student is E003 at 37.42%, approximately 80.0% of E000's supervised accuracy.
- The 90%-retention target is 42.1%, the 95%-retention target is 44.4%, and parity is 46.75%.
- Direct semantic alignment and supervised downstream utility must continue to be reported separately because they favor different checkpoints.
- E004 closes the reconstruction-regularization question, but not the causal question of whether semantic teacher supervision improves over a matched reconstruction-only Part 2 student.
- E005 ranks first under parameter-free cosine at 42.62%, but its 0.44-point advantage over E000 is not significant; its supervised result is 0.93 points below E000 and also not significant.
- E006 reached 46.57% supervised accuracy, 0.75 points above E005 and 0.19 points below E000. Both differences are nonsignificant after correction. Its parameter-free result of 42.45% is also statistically tied with E005 and E000.
- The current student already uses the same Notebook 22 segments and exact Notebook 23 frame assignments as frozen CLIP. The unresolved sampling question is therefore whether the shared six-second boundaries are too coarse, not whether teacher and student inputs are mismatched.
- Reversing the current frame or segment order cannot diagnose temporal sensitivity: mean pooling makes the current representation mathematically invariant to those permutations.
- The present evidence does not justify a broad hyperparameter or architecture sweep.

## Best-Return Execution Plan

### Prerequisite — Validate the CARC Workflow

Before registering a new scientific condition, run initialization and development-scope smoke tests on CARC. This is platform validation, not a new experiment. It must not create new persistent experiment artifacts or change scientific settings.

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

**Status:** Defined; notebook implementation and execution pending.

**Question:** Does reducing the shared fixed-duration segmentation from six seconds to three seconds improve frozen-CLIP VideoQA by preserving finer temporal evidence?

**Why this comes next:** The student and frozen CLIP already consume the same six-second segments and exact eight-frame assignments. E005 and E006 show that selecting fewer existing segments is not better than averaging the full set. The next unresolved upstream limitation is therefore whether each six-second segment is itself too coarse.

**Single intended change:** Reduce segment duration and matching non-overlapping stride from six seconds to three seconds. Duration and stride move together to preserve the existing no-overlap policy; they define one segmentation-scheme change.

**Matched controls:** Keep eight uniformly sampled frames per segment, the frozen CLIP model and revision, frame and segment mean pooling, normalization, Notebook 21 `set_001` text representations, NExT-QA splits, downstream learned methods, optimization settings, random seed, held-out protocol, and statistical procedures fixed relative to E000.

**Artifact lineage:** Notebook 22 creates a new three-second segment set, expected to be `set_002`; Notebook 23 consumes that exact set and creates a new CLIP-video set, also expected to be producer-local `set_002`. Both IDs must pass an unused-ID preflight before creation. Notebook 27 reads Notebook 21 text `set_001` and Notebook 23 video `set_002`, then creates only `experiments/E007_CLIPThreeSecondSegments/`. Local Notebook 22 and 23 output and checkpoint directories must also be scoped by artifact-set ID so scratch files from `set_001` cannot be replaced or reused.

**Execution platforms:** Run Notebook 22 in Colab to publish the new segment set. Run the GPU-intensive Notebook 23 generation on CARC with the Google Drive mirror read-only and all generated files and checkpoints in CARC scratch. Transfer the four checksum-verified final representation files to Colab and use an explicit promotion-only path to create the canonical Notebook 23 set, manifest, and registry entry. Run Notebook 27 in Colab so E007 is persisted through the established workflow. Notebook 28 remains read-only and may run on either platform.

**Primary comparison:** E000 whole-video frozen CLIP versus E007 three-second whole-video frozen CLIP under the validation-selected supervised interface. The matched parameter-free comparison is retained as secondary supporting evidence; all other compatible pairs remain exploratory.

**Why three seconds before two seconds:** Three-second windows double the approximate segment and frame-processing volume relative to six seconds; two-second windows would roughly triple it. Three seconds is the lower-cost intermediate test and supplies a clear stopping gate before a denser condition is considered.

**Gate:** Proceed to a separate matched three-second student experiment only if E007 exceeds E000 on the primary supervised comparison, the paired 95% video-clustered interval excludes zero, and the Holm-adjusted cluster-permutation `p` value is below 0.05. Otherwise stop this sampling branch: do not retrain the student and do not automatically proceed to two-second segments.

#### Why `P006` Frame Reversal Was Removed from the Execution Queue

The current encoder independently maps frames to latents and then uses an arithmetic mean across the eight frame latents. Notebook 25 also mean-pools segment representations into one video representation. Reversing or shuffling either order leaves those means unchanged, apart from inconsequential floating-point effects. This is an implementation property, not an empirical uncertainty, so registering an experiment would consume time without testing a live hypothesis.

Temporal order becomes experimentally meaningful only after an order-sensitive component exists. A later sequence-aware model must be introduced as its own controlled experiment and compared with the current mean-pooled student.

### Concurrent Measurement — `P012`: Compute-Efficiency Baseline

Record runtime, peak GPU memory, artifact storage, and inference throughput for E000 and the retained student while executing E007 and later experiments. This adds little incremental effort and provides the evidence needed to discuss whether student compression offers a practical benefit despite lower accuracy.

P012 is a measurement lane, not an accuracy-optimization gate, and should not delay the next scientific experiment.

### Conditional Scientific Control — Matched Reconstruction-Only Student

Run a matched reconstruction-only Part 2 condition only if the final research claims require a causal estimate of semantic teacher supervision. Hold architecture, data, sampling, optimizer, seed, duration, and downstream evaluation fixed relative to E001 while removing semantic teacher loss.

This is high scientific value but high compute cost. It should not block optimization work when the project goal is performance improvement rather than causal attribution.

### Priority 3 — `P005-A`: Lightweight Sequence-Aware Encoder

The implementation review already establishes that the current student is order-blind: independent frame encoding followed by arithmetic mean pooling cannot retain order. A separate reversal run is unnecessary. After the three-second sampling branch is resolved, test one modest temporal Conv1D block while holding the active segmentation, frame encoder, latent width, loss, optimizer, frame assignments, and evaluation protocol fixed.

This follows the sampling test because E007 first asks whether useful evidence is absent from the current inputs; changing the student architecture first would make an improvement ambiguous between better temporal data and better temporal modeling.

#### `P005-A`: Lightweight Sequence-Aware Encoder

Use one modest temporal Conv1D block while holding the frame encoder, latent width, loss, optimizer, frame assignments, and evaluation protocol fixed.

Do not begin with a GRU or Conv3D model. Those are higher-effort follow-ups that require positive evidence from the smaller sequence-aware condition.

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

Consider two-second segments, overlap, or a different frames-per-segment value only after the three-second condition supplies evidence that denser temporal sampling is valuable. Each must be a separate experiment with one intended sampling change.

Sampling changes require new Notebook 22 and 23 shared artifact sets, so they carry substantially higher preparation and storage cost. Promote a condition to a full run only after it passes a prespecified validation gate.

### Priority 7 — Larger Follow-Ups

Consider a GRU, attention pooling, deeper encoder, or Conv3D model only after a lower-cost predecessor produces a credible improvement. Each architecture must be a separate experiment with one intended factor changed.

## Decision Flow

```mermaid
flowchart TD
    E005["E005 complete<br/>Top-1 localization did not improve E000"] --> E006["E006 complete<br/>Top-2 recovered context but did not improve E000"]
    E006 --> STOPLOC["Stop localization branch<br/>P015–P017 gates not satisfied"]
    STOPLOC --> E007["E007 three-second frozen-CLIP baseline<br/>Test finer input granularity first"]
    E007 --> FINE{"Significant primary improvement<br/>over E000?"}
    FINE -- "Yes" --> STUDENT3["Separate matched three-second student experiment"]
    FINE -- "No" --> P005
    STUDENT3 --> P005["P005-A temporal Conv1D<br/>One order-sensitive change"]
    P005 --> GATE1{"Pass validation gate?"}
    GATE1 -- "No" --> P003["P003 label-free contrastive distillation"]
    GATE1 -- "Yes" --> FULL1["Complete retained run and Notebook 28 comparison"]
    FULL1 --> P003
    P003 --> GATE2{"Credible validation improvement?"}
    GATE2 -- "Yes" --> FULL2["Complete retained run and Notebook 28 comparison"]
    GATE2 -- "No" --> P007["P007 one latent-width probe"]
    FULL2 --> P007
    P007 --> LATER["Conditional two-second, overlap,<br/>or frames-per-segment experiment"]
    P012["P012 efficiency measurements"] -. "record alongside every run" .-> E007
    P012 -.-> P005
    P012 -.-> P003
```

## Proposals to Park

| Proposal | Current disposition | Reason |
|---|---|---|
| `P002` — Semantic-loss weight sweep | Park unless training diagnostics show a gradient-scale imbalance | E004 found no material downstream change even when reconstruction weight was reduced to zero, so an undirected intermediate sweep has low expected return. |
| `P004` — Hard-negative answer training | Park pending a leakage-free definition | Using incorrect NExT-QA answers during representation training would introduce task supervision and change the scientific premise. |
| `P006` — Frame reversal or shuffling | Do not run for the current mean-pooled student | Reordering cannot change an arithmetic mean, so the proposed manipulation has a predetermined null result and does not test a live uncertainty. |
| GRU and Conv3D variants of `P005` | Park behind P005-A | High implementation and compute cost without evidence that a smaller order-sensitive model helps. |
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

1. Implement E007 as one three-second, non-overlapping frozen-CLIP condition and generate new Notebook 22–23 artifact sets without modifying `set_001`.
2. Compare E007 with E000 before retraining any student.
3. Train one matched three-second student as a separate experiment only if the frozen-CLIP gate passes.
4. Begin P012 efficiency measurement and retain it for all later runs.
5. Test P005-A as one lightweight order-sensitive Conv1D condition after the active sampling scheme is selected.
6. Test one label-free P003 contrastive-distillation condition.
7. Decide whether a matched reconstruction-only control is required for the final scientific claim.
8. Test one P007 latent-width condition only if the teacher gap remains unexplained.
9. Consider one two-second, overlap, or frames-per-segment condition only if E007 passes its primary gate; never combine them.
10. Keep P002, P004, P006, P008, larger temporal architectures, P010, P011, and P015–P017 parked until evidence specifically justifies them.

This order first closes the completed localization branch, then tests whether finer temporal evidence exists in the frozen teacher before incurring student-training cost. It evaluates the upstream sampling bottleneck before changing the architecture, uses a three-second midpoint before the more expensive two-second alternative, and rejects frame reversal because the current mean-pooled implementation is already known to be permutation-invariant.
