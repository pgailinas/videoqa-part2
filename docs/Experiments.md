---
title: Experiments
nav_order: 10
has_children: true
has_toc: false
---

# Experiments

This page brings together the experiment directory, research paths, completed branch decisions, and evidence boundaries of the E000–E009 investigation. All ten experiments, including E009, are complete, and the implementation is final. There are no queued experiments or implementation commitments.

Experiments are grouped in the reading order used by the [research narrative](index.md), rather than by identifier order. Their original identifiers and canonical names remain unchanged. These groups describe related scientific questions, not a single sequence of dependent experiments.

Each linked experiment page documents its motivation, hypothesis, approach, controlled comparisons, validation evidence, results, and interpretation, with links to the relevant implementation descriptions. The [project home](index.md) presents the overall research narrative and unresolved questions; [Results and Insights](Results_and_Insights.md) owns consolidated numerical findings, uncertainty, and statistical comparisons. This page records the questions investigated, why each branch concluded, and the limits of those decisions.

## Establishing a Semantic Reference

| Experiment | Principal question |
|---|---|
| [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) | What performance does frozen CLIP provide under the matched Part 2 evaluation? |

[E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) establishes the matched reference for both parameter-free cosine scoring and validation-selected supervised VideoQA. It anchors two complementary research paths: learning student representations and examining how frozen-CLIP temporal evidence is aggregated.

**Decision:** Retain E000 as the reference within each evaluation family. Frozen-CLIP aggregation variants and teacher-guided students answer different questions and are identified separately below.

## Student Learning and Evaluation

### Learning Through Teacher–Student Alignment

| Experiment | Principal question |
|---|---|
| [E001 — Semantic Selection](E001_SemanticSelection.md) | Can joint reconstruction and teacher alignment produce useful student semantic representations? |
| [E004 — Semantic Only](E004_SemanticOnly.md) | Does removing reconstruction from E001's training objective improve downstream utility? |

### Distinguishing Semantic Diagnostics from Task Utility

| Experiment | Principal question |
|---|---|
| [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | How does minimum-total-loss checkpoint selection compare with E001's semantic selection across evaluation interfaces? |
| [E002 — Student Latent](E002_StudentLatent.md) | How much supervised VideoQA capability is available in E001's internal latent rather than its semantic output? |

### Findings and Branch Decisions

The student investigations examine the objective, checkpoint selection, and representation interface. They share source models or controls where documented, but are not a sequence in which every condition replaces the preceding one.

| Research question | Experiments | Completed branch decision and evidence boundary |
|---|---|---|
| Does reconstruction compete with teacher alignment? | [E001 — Semantic Selection](E001_SemanticSelection.md), [E004 — Semantic Only](E004_SemanticOnly.md) | Removing reconstruction did not establish a held-out improvement. The tested reconstruction objective does not explain the student gap by itself. This comparison does not isolate the causal contribution of teacher supervision. |
| Which checkpoint criterion supports downstream utility? | [E001 — Semantic Selection](E001_SemanticSelection.md), [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | Minimum-total-loss selection produced stronger supervised VideoQA. Semantic selection favored the direct-cosine point estimate, but that difference did not remain significant after correction. The completed evaluation retains both interfaces. |
| What information is available before semantic projection? | [E001 — Semantic Selection](E001_SemanticSelection.md), [E002 — Student Latent](E002_StudentLatent.md) | The internal latent retained most of E001's supervised capability. Different retained answer scorers limit attribution of the difference to the projection alone. |

**Decision:** E003 remains the strongest retained supervised student condition and supplies the frozen segment representations evaluated by E009. These findings distinguish teacher imitation, representation exposure, and supervised task utility without treating them as interchangeable measures.

## Investigating Temporal Evidence with Frozen CLIP

These conditions reuse frozen CLIP features; they do not train a student encoder.

| Experiment | Principal question |
|---|---|
| [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md) | Does selecting one question-relevant segment improve upon E000's whole-video averaging? |
| [E006 — Question-Only Top-2 Segments](E006_QuestionOnlyTop2Segments.md) | Does retaining a second question-relevant segment recover context omitted by E005? |
| [E007 — CLIP Three-Second Segments](E007_CLIPThreeSecondSegments.md) | Does finer fixed segmentation improve frozen CLIP under whole-video averaging? |

This branch tests segment selection and sampling using frozen CLIP representations, independently of student training.

| Research question | Experiments | Completed branch decision and evidence boundary |
|---|---|---|
| Does hard question-only selection improve whole-video averaging? | [E005 — Maximum Segment](E005_QuestionOnlyMaxSegment.md), [E006 — Top-2 Segments](E006_QuestionOnlyTop2Segments.md), compared with [E000](E000_CLIPBaseline.md) | E005's supervised point estimate suggested a loss of useful context. E006 retained a second segment and recovered most of that descriptive deficit. Neither condition established an improvement over whole-video averaging; the tested hard-selection branch concluded. |
| Does finer fixed sampling preserve more useful evidence? | [E007 — Three-Second Segments](E007_CLIPThreeSecondSegments.md), compared with [E000](E000_CLIPBaseline.md) | Three-second segmentation did not establish an improvement over the six-second reference. The continuation gate for matched three-second student training was not satisfied, and the fixed-sampling branch concluded. |

**Decision:** Preserve the near-baseline frozen-CLIP results as evidence about the tested aggregation and sampling choices. They do not resolve the student representation gap or establish that temporal resolution is irrelevant under other mechanisms.

## Testing Learned Temporal Mechanisms

| Experiment | Principal question |
|---|---|
| [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md) | Does order-sensitive clip encoding improve student representations relative to E003? |
| [E009 — Question-Conditioned Temporal Attention](E009_QuestionConditionedTemporalAttention.md) | Does learned candidate-conditioned attention over frozen E003 segments improve supervised VideoQA? |

Two complementary investigations examine where temporal information could enter the student pipeline: within segment encoding and during question-answer scoring.

| Research question | Experiments | Completed branch decision and evidence boundary |
|---|---|---|
| Does order-sensitive clip encoding improve student representations? | [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md), compared with [E003](E003_TotalLossSelection.md) | The clip-wise encoder did not improve the prespecified parameter-free comparison. The supervised systems also used different retained scorers, so their difference does not isolate encoder architecture. The tested Conv3D branch concluded. |
| Does learned temporal attention improve use of frozen student segments? | [E009 — Temporal Attention](E009_QuestionConditionedTemporalAttention.md), compared with [E003](E003_TotalLossSelection.md) | Candidate-conditioned attention did not satisfy its primary improvement criterion. Because aggregation and the answer scorer both changed, this evaluates the complete attention interface. The tested attention branch concluded. |

**Decision:** Retain both as valid negative results for their specific mechanisms. E008 and E009 do not establish that temporal order is unimportant, and attention weights do not constitute verified temporal localization.

## Final Disposition

The completed program establishes a matched frozen-CLIP reference, demonstrates useful but limited teacher-guided transfer, and tests specific explanations for the remaining performance gap. All implemented branches conclude with their retained evidence; there are no queued experiments or implementation commitments.

Original experiment identities, source lineage, configurations, and results remain traceable through the linked experiment pages. Scientific limitations and unresolved questions are summarized on the [project home](index.md); numerical findings and statistical qualifications remain in [Results and Insights](Results_and_Insights.md).

## Related Documentation

- [Project Home](index.md): overall research narrative, scientific limitations, and unresolved questions.
- [Results and Insights](Results_and_Insights.md): consolidated quantitative results, uncertainty, and statistical comparisons.
- [Notebooks](Notebooks.md): implementation descriptions and executable notebooks.
