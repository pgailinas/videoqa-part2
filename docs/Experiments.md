---
title: Experiments
nav_order: 10
has_children: true
has_toc: false
---

# Experiments

Find the scientific investigation behind each research question below. Experiments are grouped in the reading order used by the [research narrative](index.md); their original identifiers and canonical names remain unchanged. These groups describe related questions, not a single sequence of dependent experiments.

Each experiment page documents its motivation, hypothesis, approach, controlled comparisons, validation evidence, results, and interpretation, with links to the relevant implementation descriptions.

## Establishing a Semantic Reference

| Experiment | Principal question |
|---|---|
| [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) | What performance does frozen CLIP provide under the matched Part 2 evaluation? |

## Learning Through Teacher–Student Alignment

| Experiment | Principal question |
|---|---|
| [E001 — Semantic Selection](E001_SemanticSelection.md) | Can joint reconstruction and teacher alignment produce useful student semantic representations? |
| [E004 — Semantic Only](E004_SemanticOnly.md) | Does removing reconstruction from E001's training objective improve downstream utility? |

## Distinguishing Semantic Diagnostics from Task Utility

| Experiment | Principal question |
|---|---|
| [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | How does minimum-total-loss checkpoint selection compare with E001's semantic selection across evaluation interfaces? |
| [E002 — Student Latent](E002_StudentLatent.md) | How much supervised VideoQA capability is available in E001's internal latent rather than its semantic output? |

## Investigating Temporal Evidence with Frozen CLIP

These conditions reuse frozen CLIP features; they do not train a student encoder.

| Experiment | Principal question |
|---|---|
| [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md) | Does selecting one question-relevant segment improve upon E000's whole-video averaging? |
| [E006 — Question-Only Top-2 Segments](E006_QuestionOnlyTop2Segments.md) | Does retaining a second question-relevant segment recover context omitted by E005? |
| [E007 — CLIP Three-Second Segments](E007_CLIPThreeSecondSegments.md) | Does finer fixed segmentation improve frozen CLIP under whole-video averaging? |

## Testing Learned Temporal Mechanisms

These conditions investigate complementary changes to student encoding and downstream scoring.

| Experiment | Principal question |
|---|---|
| [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md) | Does order-sensitive clip encoding improve student representations relative to E003? |
| [E009 — Question-Conditioned Temporal Attention](E009_QuestionConditionedTemporalAttention.md) | Does learned candidate-conditioned attention over frozen E003 segments improve supervised VideoQA? |

## Related Documentation

- [Results and Insights](Results_and_Insights.md): consolidated quantitative results, uncertainty, and statistical comparisons.
- [Experiment Roadmap](Experiment_Roadmap.md): branch decisions and future research priorities.
- [Notebooks](Notebooks.md): implementation descriptions and executable notebooks.
