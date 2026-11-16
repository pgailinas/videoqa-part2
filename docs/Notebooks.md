---
title: Notebooks
nav_order: 20
has_children: true
has_toc: true
---

# Notebooks

Notebooks 21–28 implement the complete Part 2 workflow. Their description pages document stable behavior, inputs, outputs, validation gates, artifact contracts, and downstream consumers. Experiment-specific findings remain on the experiment pages and in [Results and Insights](Results_and_Insights.md).

| Notebook | Role |
|---|---|
| [21 — CLIP Text Representations](21_CLIP_Text_Representations.md) | Generate reusable question-answer candidate embeddings. |
| [22 — Prepare Video Segments](22_Prepare_Video_Segments.md) | Define deterministic segments, frame assignments, and provenance. |
| [23 — CLIP Video Representations](23_CLIP_Video_Representations.md) | Generate aligned frozen-CLIP segment and video representations. |
| [24 — Train Teacher-Student Autoencoder](24_Train_Teacher-Student_Autoencoder.md) | Train, checkpoint, select, and validate student models. |
| [25 — Validate Student Representations](25_Validate_Student_Representations.md) | Generate and verify segment- and video-level student representations. |
| [26 — Semantic Recognition Evaluation](26_Semantic_Recognition_Evaluation.md) | Evaluate validation-only semantic agreement, separation, geometry, and retrieval. |
| [27 — Representation VideoQA](27_Representation_VideoQA.md) | Train downstream methods and produce frozen held-out predictions. |
| [28 — Analyze Results](28_Analyze_Results.md) | Perform read-only, video-clustered cross-experiment analysis. |

The principal workflow paths are:

```text
Frozen CLIP:       21 + (22 → 23) → 27 → 28
Derived latent:    21 + (22 → 23 → 24 → 25) → 27 → 28
Student semantic:  21 + (22 → 23 → 24 → 25 → 26) → 27 → 28
Derived attention: 21 + verified source representations → 27 → 28
```
