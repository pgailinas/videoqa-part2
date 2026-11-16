---
title: Experiments
nav_order: 10
has_children: true
has_toc: true
---

# Experiments

Each experiment page states its research problem, hypothesis, controlled change, method, validation evidence, results, statistical comparisons, interpretation, and contribution to the research program.

| Experiment | Principal question |
|---|---|
| [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) | What is the matched frozen-CLIP reference? |
| [E001 — Semantic Selection](E001_SemanticSelection.md) | Can a teacher-guided student transfer useful semantic information? |
| [E002 — Student Latent](E002_StudentLatent.md) | How much task information remains in E001's internal latent? |
| [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | Which checkpoint-selection rule best supports downstream evaluation? |
| [E004 — Semantic Only](E004_SemanticOnly.md) | Does removing reconstruction improve the student? |
| [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md) | Does hard top-one localization improve frozen CLIP? |
| [E006 — Question-Only Top-2 Segments](E006_QuestionOnlyTop2Segments.md) | Does retaining a second localized segment restore context? |
| [E007 — CLIP Three-Second Segments](E007_CLIPThreeSecondSegments.md) | Does denser fixed segmentation improve frozen CLIP? |
| [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md) | Does order-sensitive clip encoding improve the student? |
| [E009 — Question-Conditioned Temporal Attention](E009_QuestionConditionedTemporalAttention.md) | Does learned temporal attention improve E003? |

See [Results and Insights](Results_and_Insights.md) for the consolidated comparison and [Experiment Roadmap](Experiment_Roadmap.md) for completed branch decisions and future priorities.
