---
title: E002 — Student Latent
parent: Experiments
nav_order: 5
has_toc: true
---

# E002 — Student Latent

| Field | Value |
|---|---|
| Experiment | `E002_StudentLatent` |
| Scientific group | Group C — Teacher–Student Representation Learning |
| Reference condition | [E001 — Semantic Selection](E001_SemanticSelection.md) |
| Representation | E001's frozen 256-dimensional internal video latent |
| Notebooks Used | 25 — reused E001 latent representations; 27 — answer-model training and held-out evaluation; 28 — comparison and analysis |

## Purpose

E001 exposes a normalized 512-dimensional semantic projection for VideoQA, but its autoencoder also produces a 256-dimensional internal latent. That latent may preserve useful information that is not fully exposed by the semantic head.

**Research question:** Can a trained answer model use the student's internal latent effectively without first projecting it into CLIP space?

The hypothesis was that E001's frozen internal latent would support above-chance supervised VideoQA and retain most of the capability of its projected semantic representation.

## Design

E002 reuses E001's video-latent representations from Notebook 25. Each video latent is the arithmetic mean of its segment latents. The source student and its weights are unchanged; E002 trains only downstream answer models.

**Configuration and controls.**

| Setting | E001 reference | E002 | Purpose |
|---|---|---|---|
| Representation family | `student_semantic` | `student_latent` | Evaluate information before semantic projection |
| Video representation dimension | 512 | 256 | Use the student's internal latent |
| Semantic projection | Applied and normalized | Bypassed | Evaluate latent information directly through learned scoring |
| Source student | E001 semantic-selected checkpoint | Same | Retain the trained encoder |
| Video aggregation | Mean segment semantics, then normalize | Mean segment latents | Use each representation's Notebook 25 contract |
| New student training | E001 trains the source model | None | Reuse the same learned representation source |
| Selected supervised scorer | Interaction | Fusion MLP | Use the validation-selected scorer for each representation |
| Parameter-free cosine | Applicable | Not applicable | Latent and CLIP text vectors differ in dimension and coordinate space |

The source is E001's `student_video_latent_representations.csv`. Notebook 27 verifies its source experiment, Notebook 25 manifest, file size, and checksum before using it. E002 references the source artifact rather than creating a duplicate student training or representation-generation stage. Notebooks 24–26 are not separately executed for E002.

**Evaluation.** The learned scorer combines the 256-dimensional video latent with the fixed CLIP question-answer candidate embeddings. Its learned projections accommodate the different input dimensions. Direct cosine similarity is inappropriate: the internal latent has neither the dimension nor the shared coordinate system of the CLIP text vectors. No parameter-free projection is introduced to manufacture that comparison.

Downstream candidates are trained using training questions only. Validation accuracy selects the fusion MLP, which is then frozen before test prediction. Test labels are joined only after predictions are fixed. Evaluation uses the common held-out set of 8,564 questions from 1,000 videos.

Because E001 selects an interaction scorer and E002 selects a fusion MLP, their comparison evaluates two representation-and-scorer systems. It does not isolate the effect of bypassing the semantic projection while holding the classifier fixed.

**Evaluation integrity.** The checks cover source lineage, exact train/validation/test coverage, finite 256-dimensional latent values, split isolation, withheld test labels, and one valid prediction per held-out question. See [Notebook 25](25_Validate_Student_Representations.md) for the source representation contract and [Notebook 27](27_Representation_VideoQA.md) for artifact validation, method selection, and evaluation.

## Code Changes

E002 reuses the existing latent-input and learned-fusion evaluation path. It requires no change to the student architecture or training objective. The experiment-specific configuration selects E001's latent artifact in place of its semantic output.

**Pseudocode:**

```text
Resolve E001's Notebook 25 video-latent artifact.
Verify its identity, checksum, coverage, and 256-dimensional values.
For each question:
    Pair the video latent with the five CLIP question-answer embeddings.
Train compatible learned answer scorers using training labels only.
Choose the scorer with the highest validation accuracy and freeze it.
Generate test predictions before joining test labels for evaluation.
Do not compute direct cosine similarity between latent and CLIP text vectors.
```

Implementation: `27_Representation_VideoQA.ipynb`, Step 2, **Load and Validate Upstream Artifacts**, resolves and validates source representations; Step 4, **Align QA Records with Text and Video Representations**, aligns the inputs; and Step 5, **Validate Representation Families, Dimensions, and Split Coverage**, checks compatibility.

Step 8, **Generate Parameter-Free Predictions**, restricts cosine scoring to compatible representations. Step 9, **Train Learned Methods and Select on Validation**, implements learned projections and the `fusion_mlp` branch of `FusionModel`. Step 10, **Freeze the Selected Method and Generate Test Predictions**, applies the selected answer model. See [Notebook 27](27_Representation_VideoQA.md).

## Results

**Held-out VideoQA.**

| Evaluation | Correct / total | Accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Validation-selected supervised fusion MLP | 2,936 / 8,564 | **34.28%** | 73.3% |
| Parameter-free cosine | Not applicable | Not applicable | Not applicable |

The fusion MLP achieved 34.23% validation accuracy before held-out testing. Supervised CLIP-relative performance divides E002 accuracy by E000's supervised accuracy of 46.75% and expresses the ratio as a percentage. It supplements absolute accuracy rather than replacing it.

| Comparison | E002 accuracy change | Finding |
|---|---:|---|
| Versus E001's supervised semantic pipeline | −1.17 percentage points | The analysis does not establish a reliable difference after accounting for the set of comparisons. Different scorers also limit attribution. |
| Versus E000's supervised CLIP pipeline | −12.47 percentage points | The analysis supports lower accuracy for the latent-based student system. |

See [Results and Insights](Results_and_Insights.md) for detailed paired comparisons, uncertainty estimates, and statistical methods.

**Interpretation.** The internal latent supports above-chance five-choice answering and achieves performance close to E001's semantic pipeline despite its smaller dimension. Useful VideoQA information is therefore available before the semantic projection head. However, proximity in observed accuracy does not establish equivalent performance, and both student systems remain below the frozen-CLIP reference.

E002 alone cannot determine whether the latent or semantic representation is intrinsically more useful because their selected answer scorers differ. A comparison using the same answer-model architecture and training protocol for both representations could help separate representation effects from scorer effects.

The result applies to the frozen E001 source model and this evaluation protocol. It establishes the internal latent as a usable representation for learned answer scoring, while leaving the role of semantic projection distinct from the broader gap between student and CLIP performance.
