---
title: Home
nav_order: 0
---

# Teacher-Guided Spatio-Temporal Autoencoder Learning for Unlabeled Video

## Project Overview

This ECE 551 Part 2 project investigates whether a configurable spatio-temporal autoencoder can acquire semantic knowledge from frozen CLIP vision representations while retaining spatial and temporal information useful for activity recognition and Video Question Answering (VideoQA).

The project uses a teacher-student learning framework:

- A frozen CLIP vision encoder serves as the semantic teacher.
- A compact spatio-temporal autoencoder serves as the student.
- A reconstruction objective encourages the student to retain visual information.
- A semantic distillation objective encourages a separate student head to produce CLIP-compatible representations.
- An optional temporal objective may be evaluated later if the initial experiments demonstrate a clear need.

The student-training videos do not require additional manual annotation. However, CLIP acquired semantic knowledge through prior image-text training, so its generated embeddings are treated as supervisory targets rather than independent ground truth.

> **Project status:** Active experimentation. Notebooks 21–23 have completed their full-dataset data and teacher-representation workflows. Notebook 24 has completed a 20-epoch full-dataset training run, retained every epoch checkpoint, and selected epoch 10 using validation-only semantic criteria. The existing Notebook 25 representation corpus and current Notebook 26 development diagnostics were generated from the earlier student model and remain valid historical artifacts; Notebook 25 must now regenerate representations for the epoch-10 model before current-model semantic and VideoQA evaluation proceeds.

## Research Question

Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for activity recognition and VideoQA?

## Research Objectives

The project evaluates whether teacher-guided training can:

1. improve held-out semantic recognition over a reconstruction-only student;
2. preserve useful spatial and temporal video information;
3. support controlled text-based interpretation through a CLIP-compatible semantic space;
4. improve or maintain downstream VideoQA performance; and
5. remain computationally feasible in a Colab-first workflow.

The project does not claim unrestricted natural-language description of arbitrary videos. Instead, it focuses on measurable foundational capabilities such as semantic discrimination, retrieval, teacher agreement, temporal sensitivity, reconstruction quality, and multiple-choice VideoQA.

## Current Results Snapshot

The completed pipeline currently provides the following verified evidence:

| Result | Verified value |
|---|---:|
| NExT-QA videos | 5,440 |
| NExT-QA question records | 47,692 |
| CLIP question-answer representations | 238,460 |
| Deterministic video segments | 41,231 |
| CLIP video segment representations | 41,231 |
| CLIP video representations | 5,440 |
| Student training videos | 3,870 |
| Student training segments | 30,157 |
| Student validation videos | 570 |
| Student validation segments | 4,196 |
| Completed training epochs | 20 |
| Retained epoch checkpoints | 20 |
| Semantic-selected student epoch | **10** |
| Validation candidate top-1 accuracy | **0.267614** |
| Validation candidate mean reciprocal rank | **0.511246** |
| Validation reconstruction MSE | **0.015611** |
| Validation reconstruction PSNR | **18.654293 dB** |
| Validation student-to-teacher cosine similarity | **0.768492** |
| Validation combined loss | **0.247119** |
| Verified Notebook 24 artifacts | 18 |
| Epoch-10 Notebook 25 representation corpus | Pending regeneration |

Notebook 24 trained through epoch 20 with early stopping disabled, retained every epoch model, and evaluated all retained checkpoints on the same 570 validation videos and 4,996 validation questions. Epoch 10 achieved the highest candidate top-1 accuracy and mean reciprocal rank. All required completion gates passed, and the selected model plus 17 supporting reports, figures, and manifest files were promoted to Google Drive.

The earlier full Notebook 25 run generated 41,231 segment representations and 5,440 video representations from the previously selected model. Those representations remain valid for that historical model but must not be relabeled as outputs of epoch 10. Notebook 25 must produce a new, separately identified corpus before the latest student is evaluated in Notebooks 26 and 27.

The results establish that the student can reconstruct held-out frames, approximate frozen CLIP targets, and achieve measurable validation candidate discrimination. Teacher agreement remains an imitation metric rather than independent proof of semantic correctness.

[View the current Results and Insights page](Results_and_Insights.md)

## Training Objective

The implemented student objective combines reconstruction and semantic distillation:

$$
L = \lambda_r L_{\text{reconstruction}} + \lambda_s L_{\text{semantic}}.
$$

The semantic head and teacher representations are normalized for cosine-based comparison. The student's internal video representation remains separate from the CLIP-compatible semantic head so semantic supervision does not unnecessarily constrain the complete latent representation.

A temporal term remains available as a future controlled experiment:

$$
L = \lambda_r L_{\text{reconstruction}}
  + \lambda_s L_{\text{semantic}}
  + \lambda_t L_{\text{temporal}}.
$$

The temporal term has not been added to the retained teacher-guided model. The current implementation uses mean temporal pooling and therefore does not explicitly model frame order.

## Notebook Workflow

Part 2 uses a single ordered workflow:

| Notebook | Purpose | Current status |
|---|---|---|
| **21 – CLIP Text Representations** | Generate reusable NExT-QA question-and-answer embeddings. | Full dataset complete |
| **22 – Prepare Video Segments** | Define deterministic video segments, frame identifiers, sampling policies, and provenance. | Full dataset complete |
| **23 – CLIP Video Representations** | Cache frozen CLIP vision embeddings aligned with the exact frames and segments used by the student. | Full dataset complete |
| **24 – Train Teacher-Student Autoencoder** | Train every configured epoch, retain each checkpoint, and select the student using validation semantic criteria. | Full 20-epoch run complete; epoch 10 selected |
| **25 – Validate Student Representations** | Generate, aggregate, validate, fingerprint, and save student representations. | Historical full run complete; epoch-10 regeneration pending |
| **26 – Semantic Recognition Evaluation** | Evaluate candidate discrimination, retrieval, teacher agreement, and embedding quality. | Historical development evaluation complete; epoch-10 evaluation pending |
| **27 – Representation VideoQA** | Evaluate held-out NExT-QA using configured student and reference representations. | Pending current Notebook 25 artifacts |
| **28 – Analyze Results** | Compare controlled experiments, ablations, question categories, temporal diagnostics, uncertainty, and compute cost. | Pending |

The execution order is:

```text
21 → 22 → 23 → 24 → 25 → 26 → 27 → 28
```

Each notebook is designed to remain independently runnable. Shared configuration, standardized schemas, provenance fingerprints, validation gates, resumable checkpoints, and artifact manifests preserve compatibility between notebook boundaries.

## Controlled Experiments

The experimental program includes:

| ID | Experiment | Purpose | Status |
|---|---|---|---|
| **R0** | Frozen CLIP reference | Establish teacher performance and limitations on matched held-out data. | Teacher artifacts complete; matched downstream evaluation remains required |
| **S0** | Reconstruction-only student | Establish a matched student baseline. | Pending |
| **S1** | Student with CLIP semantic distillation | Test whether teacher supervision improves held-out semantic recognition. | Epoch-10 training complete; representation regeneration and downstream evaluation pending |
| **S2** | Reconstruction-loss ablation | Measure whether reconstruction supports generalization or information retention. | Pending |
| **S3** | Controlled sampling comparisons | Evaluate segment duration and frame-sampling policies. | Optional follow-up |
| **S4** | Optional temporal objective | Test whether explicit temporal supervision improves order-sensitive measures. | Optional follow-up |
| **S5** | Optional alternative student | Evaluate additional architectural complexity only if supported by earlier evidence. | Optional follow-up |

Architecture, sampling, loss weights, and other major variables will not be changed simultaneously when a controlled comparison requires causal interpretation.

## Evaluation Strategy

Evaluation distinguishes teacher agreement from independent correctness.

### Semantic Evaluation

Notebook 26 evaluates the student using validation candidate separation, retrieval, teacher agreement, and embedding-health diagnostics. The latest Notebook 24 model must first be propagated through Notebook 25 so every comparison uses representations generated by the selected epoch-10 checkpoint.

The primary controlled comparison must include the frozen CLIP reference, the teacher-guided student, and a matched reconstruction-only student if the project is to determine whether semantic distillation caused an improvement.

### VideoQA Evaluation

The project preserves the official NExT-QA video-level splits:

- Training videos support student training without using question-answer labels.
- Validation data supports model development and controlled selection.
- Test data remains reserved until experimental decisions are frozen.

Parameter-free CLIP-text cosine similarity is the primary shared-space VideoQA evaluation. Any learned QA prediction head will be reported separately as supervised task adaptation. Notebook 27 will explicitly identify whether it consumes the 256-dimensional internal latent representation or the 512-dimensional semantic representation rather than inferring representation type from dimensionality alone.

### Temporal Evaluation

Temporal diagnostics may include original, shuffled, and reversed frame order. Sensitivity to frame order will not, by itself, be treated as proof of correct temporal understanding; results will be compared with independently labeled action or temporal measures where available.

The current student encodes frames independently and uses mean pooling. It therefore has no explicit mechanism for retaining frame order, which is an important limitation to test before introducing a temporal objective or sequence-aware architecture.

### Additional Measures

The project reports or plans to report:

- candidate-answer accuracy and mean reciprocal rank;
- teacher-student cosine agreement;
- positive-versus-negative similarity separation;
- text-to-video and video-to-text retrieval;
- embedding-collapse diagnostics;
- reconstruction quality;
- accuracy by NExT-QA reasoning category;
- paired uncertainty intervals;
- GPU memory use;
- processing throughput;
- cache and artifact sizes; and
- total training cost.

## Development Principles

- Preserve exact teacher/student frame and segment alignment.
- Store explicit artifact manifests and provenance.
- Cache teacher outputs once per exact sampling policy.
- Keep large datasets, model weights, representations, and checkpoints outside Git.
- Begin with a small deterministic subset before scaling.
- Change one major experimental factor at a time.
- Treat unsuccessful or limited results as valid research outcomes.
- Scale experiments only after held-out evidence justifies the compute cost.
- Keep run-specific controls in notebook Step 0 and stable constants in the shared configuration module.
- Keep every representation corpus tied to the exact selected-model fingerprint that generated it.
- Separate reconstruction quality, teacher agreement, semantic recognition, and VideoQA accuracy in all reporting.

## Relationship to Part 1

Part 1 remains a completed and unchanged historical project. Part 2 retains selected utilities, dataset access, representation conventions, and evaluation code while introducing a new research question, student architecture, supervision strategy, workflow, and experimental program.

Part 1 results provide useful context but are not automatically matched controls for Part 2. Differences in representation construction, training objectives, artifact interfaces, data scope, and evaluation conditions must be considered before making cross-project comparisons.

[View the completed Part 1 repository](https://github.com/pgailinas/video-question-answering)

## Documentation Status

Documentation pages and workflow diagrams are available for Notebooks 21–26. The Results and Insights page includes the latest Notebook 24 training and semantic-selection results and will continue to be updated as the epoch-10 representation and downstream evaluation workflows complete.

The next documentation updates should:

1. record the separately identified Notebook 25 epoch-10 representation run;
2. update Notebook 26 with matched semantic comparisons for the current model;
3. add Notebook 27 VideoQA results under clearly separated parameter-free and supervised conditions; and
4. replace interim interpretations with final conclusions only after Notebook 28 consolidates the evidence.

## Author

**Phil Gailinas**

- M.S. Computer Engineering candidate
- University of New Mexico
- Part 2 initiated in September 2026

## License

This project is intended for academic and research use.
