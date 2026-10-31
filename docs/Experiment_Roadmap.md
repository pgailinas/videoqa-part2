# Experiment Roadmap

This roadmap orders future work by expected scientific or performance value relative to implementation effort and compute cost. It is a planning document, not the canonical experiment inventory. A `P###` proposal receives the next available `E###` identifier only after its hypothesis, single changed factor, controls, validation gate, and artifact lineage are finalized.

## Executive Summary

The completed experiments establish that the student learns useful CLIP-compatible information, but the strongest retained student remains 9.33 percentage points below the matched frozen-CLIP baseline. Checkpoint selection affects direct cosine utility and supervised VideoQA differently, while removing reconstruction loss does not materially change downstream accuracy.

E005 has now completed the first parameter-free localization test using existing segment embeddings. Hard selection of one question-relevant segment produced a small, nonsignificant parameter-free gain and a small, nonsignificant supervised decline relative to E000. The highest-return next step is therefore P014 top-k localization, which directly tests whether retaining several relevant segments recovers context discarded by E005. A cheap frame-order diagnostic and one evidence-selected temporal or objective change follow that test.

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

```mermaid
flowchart TD
    E000["1 — E000 CLIP baseline<br/>46.75%: matched reference"]
    E001["2 — E001 semantic student<br/>35.45%: useful transfer, large teacher gap"]
    E002["3 — E002 internal latent<br/>34.28%: most student utility already internal"]
    E003["4 — E003 total-loss checkpoint<br/>37.42%: selection depends on evaluation interface"]
    E004["5 — E004 semantic-only<br/>35.54%: reconstruction removal had no material effect"]
    E005["6 — E005 question-only max segment<br/>45.82%: hard localization did not improve overall accuracy"]

    E000 --> GAP["Student-to-teacher gap established"]
    E001 --> GAP
    E001 --> E002
    E001 --> E003
    E001 --> E004
    E000 --> E005
```

## Current Scientific Position

- The strongest retained student is E003 at 37.42%, approximately 80.0% of E000's supervised accuracy.
- The 90%-retention target is 42.1%, the 95%-retention target is 44.4%, and parity is 46.75%.
- Direct semantic alignment and supervised downstream utility must continue to be reported separately because they favor different checkpoints.
- E004 closes the reconstruction-regularization question, but not the causal question of whether semantic teacher supervision improves over a matched reconstruction-only Part 2 student.
- E005 ranks first under parameter-free cosine at 42.62%, but its 0.44-point advantage over E000 is not significant; its supervised result is 0.93 points below E000 and also not significant.
- The present evidence does not justify a broad hyperparameter or architecture sweep.

## Best-Return Execution Plan

### Prerequisite — Validate the CARC Workflow

Before registering a new scientific condition, run initialization and development-scope smoke tests on CARC. This is platform validation, not a new experiment. It must not create new persistent experiment artifacts or change scientific settings.

### Priority 1 — Question-Conditioned Localization

The following are five separate experiments, not sub-experiments or arms of one experiment. E005 is complete; the remaining four retain proposal identifiers until they pass the normal definition and validation gates. Stop the sequence when a result does not justify the next experiment.

#### `E005_QuestionOnlyMaxSegment`: Question-Only Maximum-Segment Localization

**Status:** Complete.

**Question:** Does selecting the single segment most relevant to the question outperform E000's question-independent whole-video mean?

Use existing frozen-CLIP segment embeddings. Select one segment using question-to-segment similarity, use that same segment for all five candidate answers, and keep the E000 records, text construction, scoring rule, and held-out protocol fixed.

**Result:** Parameter-free cosine reached 42.62%, 0.44 points above E000, while supervised `interaction` reached 45.82%, 0.93 points below E000. Neither paired effect was significant after Holm correction. The result identifies a specific limitation: selecting one segment can discard context useful to supervised fusion.

#### `P014`: Question-Only Top-k Localization

**Question:** Do several question-relevant segments provide more useful evidence than the single best segment?

Average the top-k segments ranked only by question-to-segment similarity. Fix `k` using validation data before held-out evaluation; use the same selected segments for all five candidate answers.

**Gate:** Satisfied. E005 changed predictions and slightly improved parameter-free cosine, but its supervised decline indicates that the single-segment rule may discard useful context. P014 is the next recommended experiment.

#### `P015`: Question-and-Answer Localization

**Question:** Does allowing each candidate answer to participate in segment selection improve on the best question-only localization method?

Each question-answer candidate may select its own relevant segment set. Preserve the winning aggregation rule from E005 or P014 so that answer-aware selection is the intended changed factor.

**Gate:** Run only if a question-only method improves on whole-video averaging. Report this separately because answer-aware selection is less diagnostically clean and may exploit candidate-specific correlations.

#### `P016`: Student Localization Transfer

**Question:** Does the best retained student representation preserve useful segment-level information that its whole-video aggregation conceals?

Apply the winning parameter-free localization rule from E005, P014, or P015 to the best retained student, currently E003, without retraining it. Compare against the matched E003 whole-video aggregation under the same evaluation protocol.

**Gate:** Run only after a frozen-CLIP localization rule has been selected. This experiment tests transfer to the student; it must not introduce a new localization rule at the same time.

#### `P017`: Learned Question-Conditioned Attention

**Question:** Does a trained localization mechanism add value beyond the best parameter-free selection rule?

Train one question-conditioned attention mechanism while holding the underlying segment representations and downstream protocol fixed.

**Gate:** Run only if parameter-free localization establishes that local segment evidence is useful but leaves a meaningful performance gap. Skip it when the parameter-free result is sufficient or when localization fails to improve the baseline.

### Priority 2 — `P006`: Frame-Order Diagnostic

**Question:** Does the retained student respond to temporal order, or is its representation effectively invariant to frame reversal and shuffling?

**Why first:** This uses existing checkpoints and data, requires no retraining, and directly tests the unresolved temporal component of the research question.

**Minimum condition:** Compare original, reversed, and deterministically shuffled frame order while keeping frames, preprocessing, checkpoint, and evaluation records identical.

**Decision:**

- If reversal and shuffling produce effectively identical representations or validation behavior, prioritize one lightweight sequence-aware encoder under P005.
- If the existing model is already order-sensitive, avoid an unnecessary encoder rewrite and test a simpler pooling or objective change.

### Concurrent Measurement — `P012`: Compute-Efficiency Baseline

Record runtime, peak GPU memory, artifact storage, and inference throughput for E000 and the retained student while executing P006 and later experiments. This adds little incremental effort and provides the evidence needed to discuss whether student compression offers a practical benefit despite lower accuracy.

P012 is a measurement lane, not an accuracy-optimization gate, and should not delay the next scientific experiment.

### Conditional Scientific Control — Matched Reconstruction-Only Student

Run a matched reconstruction-only Part 2 condition only if the final research claims require a causal estimate of semantic teacher supervision. Hold architecture, data, sampling, optimizer, seed, duration, and downstream evaluation fixed relative to E001 while removing semantic teacher loss.

This is high scientific value but high compute cost. It should not block optimization work when the project goal is performance improvement rather than causal attribution.

### Priority 3 — One Evidence-Selected Temporal Change

Choose exactly one condition from P005 or P008 based on P006. Do not run both automatically.

#### `P005-A`: Lightweight Sequence-Aware Encoder

Use one modest temporal Conv1D block while holding the frame encoder, latent width, loss, optimizer, frame assignments, and evaluation protocol fixed. This is preferred when P006 shows order blindness.

Do not begin with a GRU or Conv3D model. Those are higher-effort follow-ups that require positive evidence from the smaller sequence-aware condition.

#### `P008-A`: Simple Alternative Pooling

Test one precisely defined pooling rule, such as mean-plus-max followed by a fixed-width projection, while holding the frame encoder and output dimension fixed. This is preferred when P006 shows useful order sensitivity but aggregation appears weak.

Attention pooling is a separate later condition; frame-level and segment-level attention must not be introduced together.

### Priority 4 — `P003`: Label-Free Contrastive Distillation

Test one contrastive or ranking objective that uses matched student/teacher video pairs and in-batch negatives without introducing NExT-QA answer labels into representation training.

**Why here:** It directly targets the large teacher gap and negative separation while preserving the project's unlabeled-video premise. It is more promising than a generic loss-weight sweep because it changes the learning signal rather than only rescaling the E001 objective.

### Priority 5 — `P007`: Single Capacity Probe

Test one moderate latent-width increase while holding depth, semantic head, objective, data, and temporal aggregation fixed.

This answers whether the 256-dimensional bottleneck is limiting the student. A deeper residual encoder and a stronger semantic head are separate proposals and should proceed only if the width probe supplies supporting evidence.

### Priority 6 — `P009`: Targeted Sampling Pilot

Run a development-scale test of exactly one sampling change: either more frames, shorter segments, or overlap. Do not combine them.

Sampling changes require new Notebook 22 and 23 shared artifact sets, so they carry substantially higher preparation and storage cost. Promote a condition to a full run only after it passes a prespecified validation gate.

### Priority 7 — Larger Follow-Ups

Consider a GRU, attention pooling, deeper encoder, or Conv3D model only after a lower-cost predecessor produces a credible improvement. Each architecture must be a separate experiment with one intended factor changed.

## Decision Flow

```mermaid
flowchart TD
    E005["E005 complete<br/>Hard single-segment localization did not improve overall accuracy"] --> P014["P014 question-only top-k<br/>Retain several relevant segments"]
    P014 --> LOC2{"Question-only localization<br/>beats whole-video mean?"}
    LOC2 -- "Yes" --> P015["P015 question-and-answer localization<br/>Candidate-specific selection"]
    LOC2 -- "No" --> P006
    P015 --> P016["P016 transfer winning rule<br/>to retained E003 student"]
    P016 --> LOC3{"Local evidence useful and<br/>meaningful gap remains?"}
    LOC3 -- "Yes" --> P017["P017 learned question-conditioned attention"]
    LOC3 -- "No" --> P006
    P017 --> P006
    P006["P006 frame-order diagnostic<br/>No retraining"] --> ORDER{"Meaningful order sensitivity?"}
    ORDER -- "No" --> P005["P005-A temporal Conv1D<br/>One lightweight sequence change"]
    ORDER -- "Yes" --> P008["P008-A simple pooling<br/>Fixed output width"]
    P005 --> GATE1{"Pass validation gate?"}
    P008 --> GATE1
    GATE1 -- "No" --> P003["P003 label-free contrastive distillation"]
    GATE1 -- "Yes" --> FULL1["Complete retained run and Notebook 28 comparison"]
    FULL1 --> P003
    P003 --> GATE2{"Credible validation improvement?"}
    GATE2 -- "Yes" --> FULL2["Complete retained run and Notebook 28 comparison"]
    GATE2 -- "No" --> P007["P007 one latent-width probe"]
    FULL2 --> P007
    P007 --> P009["P009 one development-scale sampling change"]
    P012["P012 efficiency measurements"] -. "record alongside every run" .-> P014
    P012 -.-> P006
    P012 -.-> P005
    P012 -.-> P008
    P012 -.-> P003
```

## Proposals to Park

| Proposal | Current disposition | Reason |
|---|---|---|
| `P002` — Semantic-loss weight sweep | Park unless training diagnostics show a gradient-scale imbalance | E004 found no material downstream change even when reconstruction weight was reduced to zero, so an undirected intermediate sweep has low expected return. |
| `P004` — Hard-negative answer training | Park pending a leakage-free definition | Using incorrect NExT-QA answers during representation training would introduce task supervision and change the scientific premise. |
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

1. Define P014 as one question-only top-k condition with `k` fixed using validation data before held-out evaluation.
2. Execute P015 question-and-answer localization only if P014 improves on E000's whole-video mean.
3. Execute P016 once to apply the winning parameter-free localization rule to the retained E003 student.
4. Execute P017 learned attention only if local segment evidence is useful and a meaningful gap remains after parameter-free localization.
5. Execute P006 frame-order diagnostics using existing retained checkpoints.
6. Begin P012 efficiency measurement and retain it for all later runs.
7. Decide whether a matched reconstruction-only control is required for the final scientific claim.
8. Select either P005-A or P008-A from the P006 result.
9. Test one label-free P003 contrastive-distillation condition.
10. Test one P007 latent-width condition only if the teacher gap remains unexplained.
11. Test one P009 sampling condition at development scale only after the lower-cost conditions.
12. Keep P002, P004, larger temporal architectures, P010, and P011 parked until evidence specifically justifies them.

This order first tests whether existing segment-level evidence is being lost through question-independent averaging, then examines temporal sensitivity and focused representation improvements. It postpones changes that require new shared artifact sets, retraining, or major architecture work.
