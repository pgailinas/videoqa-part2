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

> **Project status:** Part 2 is under active development. The research direction, workflow, and evaluation gates are defined, but experimental results and conclusions are not yet available.

## Research Question

Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for activity recognition and VideoQA?

## Research Objectives

The project will evaluate whether teacher-guided training can:

1. improve held-out semantic recognition over a reconstruction-only student;
2. preserve useful spatial and temporal video information;
3. support controlled text-based interpretation through a CLIP-compatible semantic space;
4. improve or maintain downstream VideoQA performance; and
5. remain computationally feasible in a Colab-first workflow.

The project does not initially claim unrestricted natural-language description of arbitrary videos. Instead, it focuses on measurable foundational capabilities such as semantic discrimination, retrieval, teacher agreement, temporal sensitivity, and multiple-choice VideoQA.

## Proposed Training Objective

The initial student objective combines reconstruction and semantic distillation:

$$
L = \lambda_r L_{\text{reconstruction}} + \lambda_s L_{\text{semantic}}
$$

A temporal term may be added later as a controlled experiment:

$$
L = \lambda_r L_{\text{reconstruction}}
  + \lambda_s L_{\text{semantic}}
  + \lambda_t L_{\text{temporal}}
$$

The semantic head and teacher representations will be normalized for cosine-based comparison. The student’s internal video representation will remain separate from the CLIP-compatible semantic head so that semantic supervision does not unnecessarily constrain the full spatio-temporal latent representation.

## Notebook Workflow

Part 2 uses a single ordered workflow:

| Notebook | Purpose |
|---|---|
| **21 – CLIP Text Representations** | Generate reusable NExT-QA question-and-answer embeddings and controlled concept or description prompts. |
| **22 – Prepare Video Segments** | Define deterministic video segments, frame identifiers, sampling policies, and optional activity metrics. |
| **23 – CLIP Teacher Representations** | Cache frozen CLIP vision embeddings aligned with the exact frames and segments used by the student. |
| **24 – Train Teacher-Student Autoencoder** | Train the configurable student encoder, decoder, semantic head, and optional temporal objective. |
| **25 – Validate Student Representations** | Validate artifact shapes, provenance, frame alignment, dataset splits, missingness, and schemas. |
| **26 – Semantic Recognition Evaluation** | Evaluate held-out object and action discrimination, retrieval, teacher agreement, and embedding quality. |
| **27 – Representation VideoQA** | Evaluate held-out NExT-QA using CLIP-text cosine similarity and, optionally, one fixed downstream prediction head. |
| **28 – Analyze Results** | Compare controlled experiments, ablations, question categories, temporal diagnostics, uncertainty, and compute cost. |

The execution order is:

```text
21 → 22 → 23 → 24 → 25 → 26 → 27 → 28
```

Each notebook is designed to remain independently runnable. An optional orchestration notebook may be added after the individual workflows and artifact interfaces have been validated.

## Controlled Experiments

The initial experimental program includes:

| ID | Experiment | Purpose |
|---|---|---|
| **R0** | Frozen CLIP reference | Establish teacher performance and limitations on matched held-out data. |
| **S0** | Reconstruction-only student | Establish a matched student baseline. |
| **S1** | Student with CLIP semantic distillation | Test whether teacher supervision improves held-out semantic recognition. |
| **S2** | Reconstruction-loss ablation | Measure whether reconstruction supports generalization or information retention. |
| **S3** | Controlled sampling comparisons | Evaluate segment duration and frame-sampling policies. |
| **S4** | Optional temporal objective | Test whether explicit temporal supervision improves order-sensitive measures. |
| **S5** | Optional alternative student | Evaluate additional architectural complexity only if supported by earlier evidence. |

Architecture, sampling, loss weights, and other major variables will not be changed simultaneously when a controlled comparison requires causal interpretation.

## Evaluation Strategy

Evaluation will distinguish teacher agreement from independent correctness.

### Semantic evaluation

The student will be evaluated using controlled object and activity concepts on held-out data. Where possible, an independently annotated benchmark or verified concept subset will provide semantic ground truth.

### VideoQA evaluation

The project will preserve the official NExT-QA video-level splits:

- Training videos support the primary student-training experiments without using QA labels.
- Validation data supports model development and controlled selection.
- Test data remains reserved until the experimental decisions are frozen.

Parameter-free CLIP-text cosine similarity is the primary shared-space VideoQA evaluation. Any learned QA prediction head will be reported separately as supervised task adaptation.

### Temporal evaluation

Temporal diagnostics may include original, shuffled, and reversed frame order. Sensitivity to frame order will not, by itself, be treated as proof of correct temporal understanding; results will be compared with independently labeled action or temporal measures where available.

### Additional measures

The project may also report:

- teacher-student cosine agreement;
- positive-versus-negative similarity separation;
- text-to-video and video-to-text retrieval;
- embedding-collapse diagnostics;
- reconstruction quality;
- accuracy by NExT-QA reasoning category;
- paired uncertainty intervals;
- GPU memory use;
- processing throughput;
- cache size; and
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

## Relationship to Part 1

Part 1 remains a completed and unchanged historical project. Part 2 retains selected utilities, dataset access, representation conventions, and evaluation code while introducing a new research question, student architecture, supervision strategy, workflow, and experimental program.

Part 1 results are useful context but are not automatically matched controls for Part 2.

[View the completed Part 1 repository](https://github.com/pgailinas/video-question-answering)

## Documentation Status

Documentation pages will be added as their corresponding notebooks are implemented and validated. Results, diagrams, and conclusions will be published only after they are supported by completed Part 2 experiments.

## Author

**Phil Gailinas**

- M.S. Computer Engineering candidate
- University of New Mexico
- Part 2 initiated in September 2026

## License

This project is intended for academic and research use.

