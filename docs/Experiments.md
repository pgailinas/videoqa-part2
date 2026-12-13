---
title: Experiments
nav_order: 10
has_children: true
has_toc: false
---

# Experiments

This page brings together the completed E000–E009 canonical experiment program and the separate E010 representation-space alignment diagnostic.

Experiments are grouped in the A–E scientific reading order established in Table III of the final paper, rather than by identifier order. Their original identifiers and canonical names remain unchanged. These groups describe related scientific objectives, not a single sequence of dependent experiments.

Each linked experiment page uses Purpose, Design, Code Changes, and Results to explain the scientific condition, its implementation changes, and its interpretation, with links to the relevant notebook descriptions. The [project home](index.md) presents the overall research narrative and unresolved questions; [Results and Insights](Results_and_Insights.md) owns consolidated numerical findings, uncertainty, and statistical comparisons. This page records the questions investigated, why each branch concluded, and the limits of those decisions.

## Evaluation Representation Convention

The representation column in each experiment table follows Table III of the final paper: `number of vectors × dimensionality`. Each video contains `N` segments, with eight sampled RGB frames per segment (six-second segments by default, three seconds in E007). For the selected interface, the encoder produces one vector per segment; whole-video mean pooling reduces `N × D` to `1 × D`, with normalization of the mean for CLIP-compatible semantic vectors. Here `D` is 512 for semantic vectors and 256 for internal student latents.

Whole-video vectors are shared across all associated questions and answer candidates. E005 and E006 instead construct a single question-specific vector shared across the five answer candidates; E009 supplies the ordered segment sequence and aggregates it separately for each candidate within the answer model.

## Experiment Relationships

E000–E009 are complete canonical experiments. E010 is a completed diagnostic that reuses their retained artifacts without joining the canonical lifecycle. The diagrams below show relationships among the canonical E000–E009 experiments. E010’s reuse of E000 and E003 video representations is documented separately on its diagnostic page and in the Notebook 29 workflow. Arrows describe scientific comparisons or source-artifact reuse, rather than notebook execution order or performance improvements. E000 provides the matched frozen-CLIP reference for student comparisons.

<a href="images/overview/experiment_relationships_clip.png">
  <img src="images/overview/experiment_relationships_clip.png"
     style="display: block; width: 70%; max-width: 100%; height: auto; margin: 0 auto;" alt="Frozen-CLIP experiment relationships: E000 baseline compared with E005 question-only maximum-segment selection and E007 three-second segmentation; E006 retains a second segment compared with E005">
</a>

E000, E005, E006, and E007 examine whole-video pooling, question-only segment selection, and segment duration. Dashed arrows identify comparisons.

<a href="images/overview/experiment_relationships_student.png">
  <img src="images/overview/experiment_relationships_student.png" style="max-width: 100%; height: auto;" alt="Student experiment relationships: E001 supplies latent representations to E002 and an earlier checkpoint to E003; E004 removes reconstruction, E008 compares Conv3D encoding with E003, and E009 reuses frozen E003 ordered segment representations for temporal attention">
</a>

E001–E004, E008, and E009 examine student objectives, representation interfaces, checkpoint selection, encoder architecture, and downstream temporal attention. Solid arrows identify reuse; dashed arrows identify comparisons. Select either diagram to view it at full size.

## Group A — Reference Baseline

| Experiment | Principal question | Representation supplied to evaluation |
|---|---|---|
| [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) | What performance does frozen CLIP provide under the matched Part 2 evaluation? | 1 × 512 per video |

[E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) establishes the matched reference for both parameter-free cosine scoring and validation-selected supervised VideoQA. It anchors two complementary research paths: learning student representations and examining how frozen-CLIP temporal evidence is aggregated.

**Decision:** Retain E000 as the reference within each evaluation family. Frozen-CLIP aggregation variants and teacher-guided students answer different questions and are identified separately below.

## Group B — CLIP Temporal Optimization

These conditions reuse frozen CLIP features; they do not train a student encoder.

| Experiment | Principal question | Representation supplied to evaluation |
|---|---|---|
| [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md) | Does selecting one question-relevant segment improve upon E000's whole-video averaging? | 1 × 512 per question |
| [E006 — Question-Only Top-2 Segments](E006_QuestionOnlyTop2Segments.md) | Does retaining a second question-relevant segment recover context omitted by E005? | 1 × 512 per question |
| [E007 — CLIP Three-Second Segments](E007_CLIPThreeSecondSegments.md) | Does finer fixed segmentation improve frozen CLIP under whole-video averaging? | 1 × 512 per video |

This branch tests segment selection and sampling using frozen CLIP representations, independently of student training.

| Research question | Experiments | Completed branch decision and evidence boundary |
|---|---|---|
| Does hard question-only selection improve whole-video averaging? | [E005 — Maximum Segment](E005_QuestionOnlyMaxSegment.md), [E006 — Top-2 Segments](E006_QuestionOnlyTop2Segments.md), compared with [E000](E000_CLIPBaseline.md) | E005 had a lower supervised point estimate than whole-video averaging; E006 retained a second segment and recovered most of that descriptive deficit. These observations do not establish that context loss caused the difference. Neither condition established an improvement over whole-video averaging. |
| Does finer fixed sampling preserve more useful evidence? | [E007 — Three-Second Segments](E007_CLIPThreeSecondSegments.md), compared with [E000](E000_CLIPBaseline.md) | Three-second segmentation did not establish an improvement over the six-second reference under whole-video averaging. Each segment still contributes eight sampled frames, so both segment density and frame-sampling density change. This does not isolate duration independently of sampling density. |

**Decision:** Preserve the near-baseline frozen-CLIP results as evidence about the tested aggregation and sampling choices. They do not establish equivalence with E000, resolve the student representation gap, or show that temporal resolution is irrelevant under other mechanisms.

## Group C — Teacher–Student Representation Learning

### Learning Through Teacher–Student Alignment

| Experiment | Principal question | Representation supplied to evaluation |
|---|---|---|
| [E001 — Semantic Selection](E001_SemanticSelection.md) | Can joint reconstruction and teacher alignment produce useful student semantic representations? | 1 × 512 per video |
| [E004 — Semantic Only](E004_SemanticOnly.md) | Does removing reconstruction from E001's training objective improve downstream utility? | 1 × 512 per video |

### Distinguishing Semantic Diagnostics from Task Utility

| Experiment | Principal question | Representation supplied to evaluation |
|---|---|---|
| [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | How does minimum-total-loss checkpoint selection compare with E001's semantic selection across evaluation interfaces? | 1 × 512 per video |
| [E002 — Student Latent](E002_StudentLatent.md) | How much supervised VideoQA capability is available in E001's internal latent rather than its semantic output? | 1 × 256 per video |

### Findings and Branch Decisions

The student investigations examine the objective, checkpoint selection, and representation interface. They share source models or controls where documented, but are not a sequence in which every condition replaces the preceding one.

| Research question | Experiments | Completed branch decision and evidence boundary |
|---|---|---|
| Does reconstruction compete with teacher alignment? | [E001 — Semantic Selection](E001_SemanticSelection.md), [E004 — Semantic Only](E004_SemanticOnly.md) | Removing reconstruction did not establish a held-out improvement. The tested reconstruction objective does not explain the student gap by itself. This comparison does not isolate the causal contribution of teacher supervision. |
| Which checkpoint criterion supports downstream utility? | [E001 — Semantic Selection](E001_SemanticSelection.md), [E003 — Total-Loss Selection](E003_TotalLossSelection.md) | Minimum-total-loss selection produced stronger supervised VideoQA. Semantic selection favored the direct-cosine point estimate, but that difference did not remain significant after correction. The completed evaluation retains both interfaces. |
| What information is available before semantic projection? | [E001 — Semantic Selection](E001_SemanticSelection.md), [E002 — Student Latent](E002_StudentLatent.md) | The internal latent retained most of E001's supervised capability. Different retained answer scorers limit attribution of the difference to the projection alone. |

**Decision:** E003 remains the strongest retained supervised student condition and supplies the frozen segment representations evaluated by E009. These findings distinguish teacher imitation, representation exposure, and supervised task utility without treating them as interchangeable measures.

## Group D — Alternative Student Methods

| Experiment | Principal question | Representation supplied to evaluation |
|---|---|---|
| [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md) | Does order-sensitive clip encoding improve student representations relative to E003? | 1 × 512 per video |
| [E009 — Question-Conditioned Temporal Attention](E009_QuestionConditionedTemporalAttention.md) | Does learned candidate-conditioned attention over frozen E003 segments improve supervised VideoQA? | N × 512 per video |

Two complementary investigations examine where temporal information could enter the student pipeline: E008 encodes the eight ordered frames jointly within each segment, but mean-pools across segments; E009 retains the ordered E003 segment vectors at the answer-scoring interface.

| Research question | Experiments | Completed branch decision and evidence boundary |
|---|---|---|
| Does order-sensitive clip encoding improve student representations? | [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md), compared with [E003](E003_TotalLossSelection.md) | The tested Conv3D condition did not establish a parameter-free improvement. Architecture and checkpoint selection both differ: E008 selects by validation candidate discrimination, while E003 selects by minimum validation total loss. The supervised systems additionally use different retained answer scorers. Neither comparison isolates encoder architecture alone. |
| Does learned temporal attention improve use of frozen student segments? | [E009 — Temporal Attention](E009_QuestionConditionedTemporalAttention.md), compared with [E003](E003_TotalLossSelection.md) | Candidate-conditioned attention did not satisfy its primary improvement criterion. Because aggregation and the answer scorer both changed, this evaluates the complete attention interface. Attention weights are model diagnostics rather than verified temporal localization. |

**Decision:** Retain both as evidence that the tested conditions did not establish the intended improvements. These findings do not show that temporal order is unimportant or rule out other temporal models. Video-clustered uncertainty describes variation across test videos; it does not establish robustness across repeated training runs.

## Group E — Semantic Representation Analysis

| Diagnostic | Principal question | Representation supplied to evaluation |
|---|---|---|
| [E010 — Dog/Cat Semantic Alignment](E010_DogCatSemanticAlignment.md) | Do E000 CLIP and E003 student semantic representations rank the matching dog or cat text prompt for NExT-QA candidate videos? | 1 × 512 per video per encoder |

E010 reuses E000 and E003 video-level representations and compares them with fixed CLIP text prompts for dog and cat. Candidate videos are selected from NExT-QA question or correct-answer text; this creates annotation-derived candidates rather than an independently sampled benchmark. Notebook 29 verified and scored all 78 validation candidates and displayed them with FiftyOne in Colab. Its completed review path validates exactly one manual label for each candidate and retains the final prompt-margin figure, per-video comparison, grouped summary, and checksum manifests.

**Decision:** Retain E010 as a diagnostic showing that E003 has a dog-prompt bias under this fixed prompt pair. It selects dog for every dog-only and cat-only annotation candidate and every one of the 69 reviewed dog-or-cat videos. E000 favors the visually matching prompt on 67 of 69. The result applies to this annotation-selected sample and does not establish general recognition accuracy. E010’s stage-local run manifest is its intended artifact record; canonical experiment registration is not applicable.
