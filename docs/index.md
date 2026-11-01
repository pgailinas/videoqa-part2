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

> **Project status:** Eight experiments (`E000`–`E007`) are complete. E007 found no benefit from replacing six-second frozen-CLIP segments with three-second segments, so the localization and denser-sampling branches are closed. See [Results and Insights](Results_and_Insights.md) for measured outcomes and [Experiment Roadmap](Experiment_Roadmap.md) for the next controlled condition.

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

The current matched reference remains `E000_CLIPBaseline` at 46.75% held-out supervised VideoQA accuracy. E007 reached 46.47% after doubling segment density with three-second non-overlapping windows, and the paired adjusted comparison was nonsignificant. The result rules out segment duration alone, under whole-video mean pooling, as the next supported bottleneck.

## Training Objective

The implemented student objective combines reconstruction and semantic distillation:

<p class="text-center">
  <em>L</em> =
  λ<sub>r</sub><em>L</em><sub>reconstruction</sub> +
  λ<sub>s</sub><em>L</em><sub>semantic</sub>
</p>

The semantic head and teacher representations are normalized for cosine-based comparison. The student's internal video representation remains separate from the CLIP-compatible semantic head so semantic supervision does not unnecessarily constrain the complete latent representation.

A temporal term remains available as a future controlled experiment:

<p class="text-center">
  <em>L</em> =
  λ<sub>r</sub><em>L</em><sub>reconstruction</sub> +
  λ<sub>s</sub><em>L</em><sub>semantic</sub> +
  λ<sub>t</sub><em>L</em><sub>temporal</sub>
</p>

The baseline design uses mean temporal pooling and therefore does not explicitly model frame order. A temporal objective belongs in a separately registered controlled experiment.

## Notebook Workflow

Part 2 uses coordinated text, video, student-training, and evaluation workflows. The overview below distinguishes external NExT-QA inputs from internal artifact dependencies and notebook execution paths.

<a href="images/overview/overview_pipeline.png" target="_blank">
  <img src="images/overview/overview_pipeline.png" width="1000" alt="ECE 551 Part 2 overview showing NExT-QA inputs, notebook dependencies, and execution paths">
</a>

Dashed arrows show external NExT-QA input data, dotted arrows show artifacts passed between notebooks, and solid arrows show notebook execution paths. Notebook 21 independently creates the shared CLIP text representations. Notebooks 22 and 23 prepare the aligned video inventory and frozen CLIP segment and video representations. From those common inputs, the project supports whole-video and question-localized frozen-CLIP evaluation, a derived student-latent evaluation, and a student-semantic workflow that includes training, representation generation, and semantic evaluation. Notebook 27 produces the held-out VideoQA results, and Notebook 28 performs the final read-only comparison of eligible methods and experiments.

| Notebook | Purpose |
|---|---|
| **21 – CLIP Text Representations** | Generate reusable NExT-QA question-and-answer embeddings. |
| **22 – Prepare Video Segments** | Define deterministic video segments, frame identifiers, sampling policies, and provenance. |
| **23 – CLIP Video Representations** | Cache frozen CLIP vision embeddings aligned with the exact frames and segments used by the student. |
| **24 – Train Teacher-Student Autoencoder** | Train every configured epoch, retain checkpoints, and select the student using the experiment's validation criterion. |
| **25 – Validate Student Representations** | Generate, aggregate, validate, fingerprint, and save student representations for one experiment. |
| **26 – Semantic Recognition Evaluation** | Generate semantic benchmark diagnostics for one experiment. |
| **27 – Representation VideoQA** | Generate and persist held-out NExT-QA results for an existing student experiment, a lineage-verified derived representation experiment, or a frozen-CLIP whole-video or question-localized condition. |
| **28 – Analyze Results** | Read, validate, and compare every eligible registered experiment without writing artifacts or lifecycle state. |

The principal workflow sequences are:

```text
CLIP baseline:    21 + (22 → 23) → 27 → 28
CLIP localization: 21 + (22 → 23) → 27 → 28
Derived latent:   21 + (22 → 23 → 24 → 25) → 27 → 28
Student semantic: 21 + (22 → 23 → 24 → 25 → 26) → 27 → 28
```

Notebook 21 can run independently of the 22 → 23 video-representation sequence. Notebook 26 supplies additional semantic evidence to Notebook 28 when applicable; Notebook 27 results are required for every analyzed experiment. Each notebook remains independently runnable, while shared configuration, standardized schemas, provenance fingerprints, validation gates, resumable checkpoints, and artifact manifests preserve compatibility across notebook boundaries.

## Experiment Design

The experimental program treats each retained condition as a separately registered experiment. `E000_CLIPBaseline` is the reserved frozen-CLIP reference, while trained and derived student conditions use sequential positive experiment IDs. Derived conditions preserve verified lineage to immutable source artifacts rather than duplicating them.

| Experiment type | Purpose |
|---|---|
| Frozen-CLIP baseline (`E000`) | Establish the matched reference under the identical Part 2 VideoQA protocol. |
| Question-localized frozen CLIP (`E005`–`E006`) | Test whether selecting one or two question-relevant segment vectors improves upon question-independent whole-video pooling. |
| Student-latent evaluation (`E002`) | Measure task information retained in E001's internal latent independently of its semantic projection interface. |
| Total-loss checkpoint selection | Select a trained student using validation total loss. |
| Semantic checkpoint selection | Select a trained student using validation semantic criteria. |
| Reconstruction-only student | Establish a matched student experiment without semantic teacher loss. |
| Reconstruction-loss ablation | Measure whether reconstruction supports generalization or information retention. |
| Controlled sampling comparison | E007 completed the three-second duration test without improving E000; denser sampling follow-ups are parked. |
| Temporal-objective experiment | Test whether explicit temporal supervision improves order-sensitive measures. |
| Alternative student architecture | Evaluate additional architectural complexity only when justified by earlier experiments. |

Architecture, sampling, loss weights, and other major variables will not be changed simultaneously when a controlled comparison requires causal interpretation.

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
