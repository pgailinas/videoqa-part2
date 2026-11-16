---
title: Experiment Roadmap
nav_order: 2
has_toc: true
---

# Experiment Roadmap

This roadmap records completed branch decisions and orders possible future work by scientific value, implementation effort, and compute cost. It is a planning document, not the canonical experiment registry. A future proposal receives the next available `E###` identity only after its hypothesis, controlled change, success criterion, and artifact lineage are finalized.

## Current Position

E000 through E009 are complete. Frozen CLIP remains the strongest supervised condition at 46.75%. E003 is the strongest student at 37.42%, equal to 80.0% of E000's raw supervised accuracy.

The final temporal sequence produced three valid negative results:

- E007 found no benefit from replacing six-second CLIP segments with three-second segments under whole-video mean pooling.
- E008's order-sensitive Conv3D autoencoder did not improve upon E003 and was 3.50 percentage points lower supervised.
- E009's candidate-conditioned temporal attention reached 36.71%, 0.71 points below E003, and failed its prespecified improvement criterion.

These results close the tested localization, sampling-density, Conv3D, and temporal-attention branches. They do not establish that all temporal modeling is ineffective.

## Completed Evidence Sequence

| Experiment | Held-out supervised accuracy | Branch conclusion |
|---|---:|---|
| `E000_CLIPBaseline` | **46.75%** | Matched frozen-CLIP reference. |
| `E001_SemanticSelection` | **35.45%** | Teacher-guided student transfers useful information but retains a large CLIP gap. |
| `E002_StudentLatent` | **34.28%** | Most E001 supervised capability is already present internally. |
| `E003_TotalLossSelection` | **37.42%** | Checkpoint preference depends on the evaluation interface; strongest student. |
| `E004_SemanticOnly` | **35.54%** | Removing reconstruction causes no material held-out change. |
| `E005_QuestionOnlyMaxSegment` | **45.82%** | Hard top-one localization does not improve E000. |
| `E006_QuestionOnlyTop2Segments` | **46.57%** | A second segment restores context but does not improve E000. |
| `E007_CLIPThreeSecondSegments` | **46.47%** | Denser fixed segmentation does not improve E000. |
| `E008_Conv3DAutoencoder` | **33.92%** | The tested order-sensitive student does not improve E003. |
| `E009_QuestionConditionedTemporalAttention` | **36.71%** | The tested learned attention interface does not improve E003. |

See [Results and Insights](Results_and_Insights.md) for parameter-free results, CLIP-relative indices, confidence intervals, and multiplicity-adjusted comparisons. See the individual [experiment pages](Experiment_Documentation_Standard.md) for controlled changes and validation evidence.

## Branch Dispositions

| Branch | Experiments | Disposition | Reason |
|---|---|---|---|
| Student checkpoint selection | E001, E003 | Complete | Direct cosine and supervised utility favor different checkpoints. |
| Reconstruction regularization | E001, E004 | Complete | Removing reconstruction did not materially change held-out performance. |
| Internal versus semantic interface | E001, E002 | Complete | The internal latent retains most supervised capability. |
| Hard question-only localization | E005, E006 | Stop | Neither top-one nor top-two selection improved E000 significantly. |
| Fixed sampling density | E007 | Stop | Three-second segments did not improve six-second E000. |
| Conv3D student architecture | E008 | Stop | More expensive clip-wise encoding did not improve E003. |
| Candidate-conditioned temporal attention | E009 | Stop current design | The primary E009-over-E003 criterion failed. |

## Highest-Value Future Priorities

### 1. Candidate-Ranking Representation Objective

The student is trained to imitate CLIP cosine geometry, yet every evaluated student has a negative validation top-answer margin on average. A contrastive, ranking, or hard-negative objective would target the observed failure more directly than another architecture-only change.

Before promotion, specify whether VideoQA labels remain downstream-only or whether the representation learner may use NExT-QA candidate supervision. Those are scientifically different conditions.

### 2. Compute-Efficiency Comparison

Measure training time, inference throughput, peak memory, storage, and parameter count for E000, E003, E008, and E009. The student is less accurate than frozen CLIP, so practical value depends on whether it provides a meaningful efficiency advantage.

This is descriptive measurement and may not require a new experiment identity if it reads immutable retained artifacts without changing a condition.

### 3. Matched Reconstruction-Only Control

A Part 2 reconstruction-only student remains useful if the final paper requires a causal estimate of semantic teacher supervision. E004 removes reconstruction and therefore answers the opposite ablation. A reconstruction-only run must receive a new identity and use the matched current pipeline.

### 4. Alternative Teacher or Cross-Dataset Evaluation

An alternative teacher tests whether the observed gap is CLIP-specific. Cross-dataset evaluation tests generalization beyond NExT-QA. Both are scientifically valuable but require substantial new artifacts or evaluation design and should follow the lower-cost efficiency analysis.

## Proposals to Keep Parked

| Proposal | Disposition | Reason |
|---|---|---|
| Semantic-loss weight sweep | Park | An undirected sweep has lower value than an objective tied to the observed negative answer margin. |
| Additional Conv3D scaling | Stop | E008 did not justify deeper, wider, or residual variants. |
| Denser or overlapping segments | Stop | E007 failed the continuation gate. |
| More question-only top-k rules | Stop | E005 and E006 did not establish a winning hard-localization rule. |
| Same E009 attention with minor tuning | Stop | The retained result is a valid negative experiment; post-test tuning would require a new prespecified condition. |
| Frame reversal for mean-pooled models | Do not run | Arithmetic mean is invariant to ordering, so the result is predetermined. |

## Promotion and Stopping Rules

Every future condition must pass these gates:

1. **Definition:** State one hypothesis, intended changed factor, matched controls, source lineage, and success criterion.
2. **Development:** Verify correctness, compatibility, determinism, resource feasibility, and split isolation without consulting held-out results.
3. **Validation:** Fix the retained configuration or checkpoint using permitted validation evidence.
4. **Full run:** Assign the next available experiment identity, execute the complete scope, and preserve immutable artifacts and fingerprints.
5. **Evaluation:** Use the common Notebook 27 protocol and retain both parameter-free and supervised interfaces when scientifically applicable.
6. **Comparison:** Rerun Notebook 28 read-only and distinguish prespecified from exploratory comparisons.
7. **Stopping:** Retire a branch after a controlled condition fails its gate unless the failure exposes a specific new uncertainty.

## Recommended Sequence

1. Complete the documentation and final paper synthesis from E000–E009.
2. Measure compute efficiency from the retained artifacts and runs.
3. Decide whether the paper requires the matched reconstruction-only causal control.
4. If another performance experiment is justified, prespecify a candidate-ranking or hard-negative objective before assigning the next `E###` identity.
5. Treat alternative teachers and cross-dataset evaluation as longer-term extensions.

This ordering preserves the completed negative evidence rather than reopening closed branches through incremental tuning.
