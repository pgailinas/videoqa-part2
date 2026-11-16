---
title: E000 — Frozen CLIP Baseline
parent: Experiments
nav_order: 0
has_toc: true
---

# E000 — Frozen CLIP Baseline

## Research Problem

The student experiments require a matched teacher reference. Earlier Part 1 results used a different evaluation scope and cannot establish the exact Part 2 performance ceiling.

## Hypothesis

Frozen CLIP video and question-answer representations should provide a strong reference under the same train, validation, and held-out test protocol used for every Part 2 representation.

## Controlled Change

E000 is the reference condition rather than a modification of another Part 2 experiment. It fixes the six-second `set_001` segmentation, frozen CLIP representations, NExT-QA splits, and Notebook 27 evaluation protocol used by later comparisons.

## Method

E000 uses the immutable Notebook 21 CLIP question-answer representations and Notebook 23 `set_001` video representations. Each video representation is the normalized mean of its normalized segment embeddings.

Notebook 27 evaluates two interfaces:

- parameter-free cosine similarity in the shared 512-dimensional CLIP space; and
- a validation-selected supervised interaction model trained only on the NExT-QA training split.

The supervised method is selected on validation accuracy, frozen, and evaluated once on the 8,564-question test split. Notebook 28 reconstructs and validates the retained result without changing it.

## Implementation

The supervised interaction scorer combines projected video and candidate-text vectors with their elementwise product and absolute difference:

```python
features = torch.cat([
    projected_video,
    projected_text,
    projected_video * projected_text,
    torch.abs(projected_video - projected_text),
], dim=-1)
scores = self.head(features).squeeze(-1)
```

See [Notebook 27](27_Representation_VideoQA.md) for the evaluation implementation and [Notebook 28](28_Analyze_Results.md) for the read-only comparative analysis.

## Validation

Notebook 28 verified E000's experiment identity, manifest and registry agreement, completed Notebook 27 lifecycle, required files, artifact checksums, configuration identity, validation gates, exact annotation coverage, valid prediction range, and zero duplicate annotation identifiers.

The retained evaluation contains one prediction for each of the same 8,564 questions and 1,000 videos used by the other experiments.

## Results

| Measure | Result |
|---|---:|
| Validation-selected supervised method | `interaction` |
| Correct test predictions | 4,004 / 8,564 |
| Supervised test accuracy | **46.75%** |
| Video-clustered 95% interval | **45.65–47.83%** |
| Supervised CLIP-relative performance | **100.0%** |
| Parameter-free cosine accuracy | **42.18%** |
| Parameter-free CLIP-relative performance | **100.0%** |

The relative indices are defined separately within the supervised and parameter-free method families. They are comparative indices, not replacement accuracy measures.

## Statistical Comparisons

E000 defines the reference value for later paired comparisons. Its comparisons with E005, E006, E007, and E009 are reported on the corresponding experiment pages and consolidated in [Results and Insights](Results_and_Insights.md).

## Interpretation

E000 is the authoritative Part 2 reference condition. Experiments that remain near 100% preserve most of its matched VideoQA performance; lower values quantify the retained fraction of the corresponding CLIP interface.

The supervised score includes NExT-QA task adaptation and must not be described as parameter-free representation quality. Conversely, the cosine result measures the fixed shared-space interface without a trained answer model.

## Contribution to the Research Program

E000 supplies the denominator for CLIP-relative reporting and the matched benchmark for all student, localization, sampling, architecture, and temporal-attention investigations.
