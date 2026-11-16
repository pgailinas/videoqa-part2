---
title: Experiment Roadmap
nav_order: 2
has_toc: true
---

# Experiment Roadmap

This roadmap records completed branch decisions and orders possible future work by scientific value, implementation effort, and compute cost. It is a planning document, not the canonical experiment registry. A future proposal receives the next available `E###` identity only after its hypothesis, controlled change, success criterion, and artifact lineage are finalized.

## Current Position

E000 through E009 are complete. Frozen CLIP remains the strongest supervised condition at 46.75%. E003 is the strongest student at 37.42%, equal to 80.0% of E000's raw supervised accuracy.

E005 and E006 close the tested hard-localization branch. E007 found no benefit from denser fixed segmentation, E008's order-sensitive Conv3D student did not improve E003, and E009's candidate-conditioned temporal attention reached 36.71%, 0.71 percentage points below E003, and failed its prespecified improvement criterion. These controlled negative results rule out the tested mechanisms, not temporal modeling in general.

See [Experiments](Experiments.md) for the experiment-centered evidence pages and [Results and Insights](Results_and_Insights.md) for absolute and CLIP-relative results, confidence intervals, question-type diagnostics, and multiplicity-adjusted comparisons.

## Branch Dispositions

| Branch | Experiments | Disposition | Evidence and follow-up boundary |
|---|---|---|---|
| Student checkpoint selection | E001, E003 | Complete | Direct cosine and supervised utility favor different checkpoints; preserve both evaluation interfaces. |
| Reconstruction regularization | E001, E004 | Complete | Removing reconstruction did not materially change held-out performance. A reconstruction-only student would be a distinct causal control, not an extension of E004. |
| Internal versus semantic interface | E001, E002 | Complete | The internal latent retains most supervised capability. |
| Hard question-only localization | E005, E006 | Stop | Neither top-one nor top-two selection improved E000 significantly; do not extend the same rule with additional top-k values. |
| Fixed sampling density | E007 | Stop | Three-second segments did not improve six-second E000; do not continue with denser or overlapping segments without a new mechanism and hypothesis. |
| Conv3D student architecture | E008 | Stop | The tested clip-wise encoding did not improve E003; do not pursue incremental depth, width, or residual scaling. |
| Candidate-conditioned temporal attention | E009 | Stop current design | The primary E009-over-E003 criterion failed; minor post-test tuning would require a new prespecified condition. |
| Undirected semantic-loss sweep | — | Park | A sweep has lower value than an objective tied to the observed candidate-ranking failure. |
| Frame reversal under mean pooling | — | Do not run | Arithmetic mean is invariant to frame order, so the result is predetermined. |

## Next Decision Sequence

1. Draft the final paper from the verified E000–E009 documentation and synthesis.
2. Measure training time, inference throughput, peak memory, storage, and parameter count for E000, E003, E008, and E009. This read-only efficiency analysis may not require a new experiment identity if it uses immutable retained evidence without changing a condition.
3. Decide whether the paper requires a matched reconstruction-only student to estimate the causal contribution of semantic teacher supervision. E004 removes reconstruction and therefore answers the opposite ablation; a reconstruction-only run would require a new identity and the matched current pipeline.
4. If another performance experiment is justified, prespecify a candidate-ranking, contrastive, or hard-negative representation objective before assigning the next `E###` identity.
5. Preserve the completed negative evidence rather than reopening stopped branches through incremental tuning.

## Longer-Term Research Opportunities

### Candidate-Ranking Representation Objective

The reported student-semantic conditions E003, E004, and E008 have negative mean validation top-answer margins. A ranking or hard-negative objective would target that observed failure more directly than another architecture-only change. Before promotion, specify whether NExT-QA candidate labels remain downstream-only or become representation-learning supervision; those are scientifically different conditions.

### Alternative Teacher

An alternative teacher would test whether the retained student gap is specific to CLIP. This requires a new teacher-artifact lineage and a matched evaluation design.

### Cross-Dataset Evaluation

Evaluation beyond NExT-QA would test transfer and generalization. It requires a separately defined dataset mapping, label policy, evaluation protocol, and success criterion.

## Future-Experiment Gates

The complete requirements remain in the [Experiment Documentation Standard](Experiment_Documentation_Standard.md). At minimum, every future condition must:

1. define one hypothesis, changed factor, matched control, source lineage, and success criterion before receiving an experiment identity;
2. pass deterministic development, compatibility, resource, and split-isolation checks without consulting held-out results;
3. freeze configuration and checkpoint choices using permitted validation evidence;
4. execute the complete scope and preserve immutable artifacts and fingerprints;
5. use the common Notebook 27 protocol, retaining parameter-free and supervised interfaces when scientifically applicable;
6. rerun Notebook 28 read-only and distinguish prespecified from exploratory comparisons; and
7. stop the branch after a failed controlled gate unless the failure identifies a specific new uncertainty.
