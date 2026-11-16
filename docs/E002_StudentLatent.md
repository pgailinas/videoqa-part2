---
title: E002 — Student Latent
parent: Experiments
nav_order: 2
has_toc: true
---

# E002 — Student Latent

## Research Problem

E001's 512-dimensional semantic head may expose only part of the information retained by the autoencoder. The unconstrained 256-dimensional internal video latent could remain useful even though it cannot be compared directly with CLIP text embeddings.

## Hypothesis

The frozen E001 internal latent will support above-chance supervised VideoQA and retain most of the capability of E001's projected semantic representation.

## Controlled Change

E002 reuses the exact verified E001 Notebook 25 video-latent artifact. It changes the evaluated representation from E001's normalized semantic output to its internal latent and uses a compatible learned fusion MLP. It performs no new student training. Because E001 retained an interaction scorer, the comparison evaluates the best validation-selected pipeline for each interface rather than holding the downstream classifier fixed.

## Method

- Resolve E001's completed Notebook 25 manifest and verify the source experiment, stage, file size, and checksum.
- Use the 256-dimensional video latent formed by averaging E001 segment latents.
- Mark Notebooks 24–26 not applicable rather than copying the source artifacts.
- Train downstream candidates only on training questions, select by validation accuracy, freeze test predictions, and then join held-out labels.
- Omit parameter-free cosine because the latent and CLIP text representations do not share a coordinate space or dimension.

## Implementation

See [Notebook 25](25_Validate_Student_Representations.md) for the source latent contract and [Notebook 27](27_Representation_VideoQA.md) for lineage validation, fusion-model selection, and held-out evaluation.

## Validation

Notebook 27 verified E001 source lineage, the immutable Notebook 25 manifest and latent checksum, exact train/validation/test coverage, finite 256-dimensional values, split isolation, label withholding, complete predictions, artifact reloads, persistent checksums, and lifecycle completion.

## Results

| Measure | Result |
|---|---:|
| Representation | E001 internal video latent |
| Dimension | 256 |
| Selected method | Fusion MLP |
| Validation accuracy | 34.23% |
| Correct test predictions | 2,936 / 8,564 |
| Test accuracy | **34.28%** |
| Video-clustered 95% interval | **33.16–35.38%** |
| Supervised CLIP-relative performance | **73.3%** |

## Statistical Comparisons

E001's semantic pipeline was 1.17 percentage points higher than E002 (`p = 0.0406` before multiplicity correction), but the comparison did not remain significant after Holm correction. E000 was 12.47 points higher than E002 (`p = 0.0002`) and remained significant after correction.

These tests use absolute paired correctness. The CLIP-relative index is descriptive only.

## Interpretation

The internal latent retains most of E001's supervised VideoQA capability despite being lower-dimensional and not explicitly constrained to CLIP space. The small, multiplicity-sensitive difference does not establish that the semantic projection is intrinsically superior, particularly because the retained downstream scorers differ.

## Contribution to the Research Program

E002 shows that useful task information is already present before the semantic projection head. It narrows the student bottleneck question from simple latent information loss toward representation exposure, selection, and downstream adaptation.
