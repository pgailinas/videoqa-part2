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
- Order-sensitive Conv3D encoding and candidate-conditioned temporal attention provide completed temporal tests alongside the mean-pooled baseline.

The student-training videos do not require additional manual annotation. However, CLIP acquired semantic knowledge through prior image-text training, so its generated embeddings are treated as supervisory targets rather than independent ground truth.

> **Project status:** Ten experiments (`E000`–`E009`) are complete. Frozen CLIP remains strongest at 46.75% supervised accuracy. E007, E008, and E009 found no supported improvement from denser segmentation, the tested Conv3D student, or the tested temporal-attention interface. See [Results and Insights](Results_and_Insights.md) for the complete evidence and [Experiment Roadmap](Experiment_Roadmap.md) for branch dispositions and future priorities.

## Research Question

Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for activity recognition and VideoQA?

## Research Objectives

The project evaluates whether teacher-guided training can:

1. improve held-out semantic recognition over a reconstruction-only student;
2. preserve useful spatial and temporal video information;
3. support controlled text-based interpretation through a CLIP-compatible semantic space;
4. improve or maintain downstream VideoQA performance; and
5. remain computationally feasible in the supported Colab and CARC workflow.

The project does not claim unrestricted natural-language description of arbitrary videos. Instead, it focuses on measurable foundational capabilities such as semantic discrimination, retrieval, teacher agreement, temporal sensitivity, reconstruction quality, and multiple-choice VideoQA.

## Results and Execution Status

Measured outcomes, completed-run summaries, artifact counts, selected checkpoints, interpretation, and downstream readiness are maintained exclusively on the [Results and Insights page](Results_and_Insights.md).

Notebooks 21–28 support explicit Colab and CARC initialization. Their platform-aware paths have been runtime-validated in Colab. CARC runtime validation is complete for the full Notebook 23 E007 generation path and the Notebook 24 development reference run; other notebook paths retain the platform status recorded on their individual description pages.

## Training Objective

The implemented student objective combines reconstruction and semantic distillation:

<p class="text-center">
  <em>L</em> =
  λ<sub>r</sub><em>L</em><sub>reconstruction</sub> +
  λ<sub>s</sub><em>L</em><sub>semantic</sub>
</p>

The semantic head and teacher representations are normalized for cosine-based comparison. The student's internal video representation remains separate from the CLIP-compatible semantic head so semantic supervision does not unnecessarily constrain the complete latent representation.

The established Conv2D condition uses mean temporal pooling and is frame-order invariant. E008 replaces that encoder with order-sensitive clip-wise Conv3D, while E009 applies learned candidate-conditioned attention to E003's ordered segment sequence. Neither completed condition improved its prespecified reference.

## Notebook Workflow

Part 2 uses coordinated text, video, student-training, and evaluation workflows. The overview below distinguishes external NExT-QA inputs from internal artifact dependencies and notebook execution paths.

<a href="images/overview/overview_pipeline.png" target="_blank">
  <img src="images/overview/overview_pipeline.png" width="1000" alt="ECE 551 Part 2 overview showing NExT-QA inputs, notebook dependencies, and execution paths">
</a>

Dashed arrows show external NExT-QA input data, dotted arrows show artifacts passed between notebooks, and solid arrows show notebook execution paths. Notebook 21 independently creates the shared CLIP text representations. Notebooks 22 and 23 prepare the aligned video inventory and frozen CLIP segment and video representations. From those common inputs, the project supports whole-video and question-localized frozen-CLIP evaluation, a derived student-latent evaluation, and a student-semantic workflow that includes training, representation generation, and semantic evaluation. Notebook 27 produces the held-out VideoQA results, and Notebook 28 performs the final read-only comparison of eligible methods and experiments.

The [Notebooks page](Notebooks.md) provides the authoritative notebook index, responsibilities, dependencies, and links to the eight notebook description pages. Each notebook remains independently runnable, while shared configuration, standardized schemas, provenance fingerprints, validation gates, resumable checkpoints, and artifact manifests preserve compatibility across notebook boundaries.

## Experiment Design

The experimental program treats each retained condition as a separately registered experiment. `E000_CLIPBaseline` is the reserved frozen-CLIP reference, while trained and derived student conditions use sequential positive experiment IDs. Derived conditions preserve verified lineage to immutable source artifacts rather than duplicating them.

The [Experiments page](Experiments.md) indexes the completed conditions and their evidence pages. The [Experiment Roadmap](Experiment_Roadmap.md) records the experimental progression, completed branch decisions, parked work, and recommended next studies. Controlled comparisons change one major factor at a time when causal interpretation is required.

## Evaluation Strategy

Evaluation distinguishes teacher agreement from independent correctness.

### Semantic Evaluation

Notebook 26 evaluates one experiment using validation candidate separation, retrieval, teacher agreement, and embedding-health diagnostics against the fixed CLIP video benchmark. It does not perform the formal comparison among experiments.

Notebook 28 discovers all eligible registered experiments by default, verifies their handoffs and held-out scopes, and presents per-method and paired cross-experiment comparisons in memory. It creates no files and changes no manifests or registries. Causal interpretation still requires appropriately controlled experiments that differ only in the factor being studied.

### VideoQA Evaluation

The project preserves the official NExT-QA video-level splits:

- Training videos support student training without using question-answer labels.
- Validation data supports model development and controlled selection.
- Test data remains reserved until experimental decisions are frozen.

Parameter-free CLIP-text cosine similarity is the primary shared-space VideoQA evaluation. Any learned QA prediction head is reported separately as supervised task adaptation. Notebook 27 explicitly identifies whether it consumes the 256-dimensional internal latent representation or the 512-dimensional semantic representation rather than inferring representation type from dimensionality alone.

### Temporal Evaluation

E007 tested shorter frozen-CLIP segments, E008 introduced order-sensitive clip-wise Conv3D encoding, and E009 applied candidate-conditioned temporal attention to ordered E003 segment representations. None improved its prespecified reference. These results constrain the tested interfaces, not temporal modeling in general; future temporal claims still require controlled comparisons and independently meaningful temporal evidence.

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

Part 1 results are valid historical evidence and may be cited to avoid unnecessary repetition of completed experiments. They are not automatically matched controls for Part 2. Differences in representation construction, training objectives, artifact interfaces, data scope, and evaluation conditions must be stated before making cross-project comparisons or causal claims.

[View the completed Part 1 repository](https://github.com/pgailinas/video-question-answering)

## Documentation

Notebook descriptions, workflow diagrams, storage contracts, and experiment methodology are documented on their corresponding pages. Execution status, measured values, plots, and interpretation are maintained on the [Results and Insights page](Results_and_Insights.md).

## Author

**Phil Gailinas**

- M.S. Computer Engineering candidate
- University of New Mexico
- Part 2 initiated in September 2026

## License

This project is intended for academic and research use.
