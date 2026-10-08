---
title: Frequently Asked Questions
nav_order: 30
has_toc: true
---

# Frequently Asked Questions

This page answers common questions about the Part 2 research design, notebook workflow, representations, experiments, and artifacts. Questions are divided into **General** and **Notebook Functions**.

> **Search:** Use the documentation search field to search this page or the complete project documentation. Each question is indexed separately. Search terms such as `dimensions`, `checkpoint`, `Google Drive`, `semantic`, or a notebook number can be used to locate related answers.

---

## General

### What is the main research question?

The project asks whether a spatio-temporal autoencoder can acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining visual information useful for semantic recognition and VideoQA.

### What does “unlabeled video” mean in this project?

The student is trained without using NExT-QA question-answer labels as training targets. Frozen CLIP video representations provide semantic supervision, so the workflow is teacher-guided rather than fully unsupervised.

### Is Part 2 a standalone project?

Yes. Part 1 provides historical context and selected design precedents, but Part 2 recreates or verifies its required data and artifacts locally. Part 1 results are not silently treated as Part 2 evidence.

### What are the teacher and student models?

The teacher is a frozen pretrained CLIP vision encoder. The student is a smaller convolutional autoencoder with a 256-dimensional internal latent representation and a separate 512-dimensional normalized semantic head trained to approximate the CLIP target.

### Does teacher agreement prove semantic correctness?

No. Teacher agreement measures how closely the student imitates frozen CLIP. It does not prove that either model correctly understands the video, and it can reproduce the teacher’s errors or limitations. Candidate discrimination, retrieval, and VideoQA provide additional evidence.

### Why are both 256-dimensional and 512-dimensional representations retained?

They serve different purposes. The 256-dimensional latent is the student’s compact internal representation for reconstruction and downstream experiments. The 512-dimensional semantic output is normalized and compatible with CLIP text and video embeddings. Using 512 dimensions everywhere would increase storage and computation while removing this useful separation of roles.

### What is an experiment?

An experiment is one uniquely identified end-to-end scientific condition spanning Notebooks 24–27. Compatible checkpoint resumes and Colab reconnections remain part of the same experiment. A scientifically meaningful change that must be retained independently receives a new experiment ID.

### What is the experiment naming convention?

Experiments use `E###_ShortLabel`, such as `E002_SemanticSelection`. Parameters, hardware, lineage, checksums, status, and results belong in `experiment_manifest.json`, not in the folder name. See the [Experiment Naming Standard](Experiment_Naming_Standard.md).

### What is the difference between E001 and E002?

Both originate from the same teacher-guided training trajectory. E001 retains the checkpoint selected by validation total loss, while E002 retains the checkpoint selected by validation candidate-answer accuracy with mean reciprocal rank as the tie-breaker. Their different identities preserve the different scientific selection rules.

### What is the difference between a shared artifact set and an experiment stage?

Notebooks 21–23 create reusable, immutable shared artifact sets such as text embeddings, segment metadata, and CLIP video targets. Notebooks 24–27 create experiment-specific stages tied to one experiment ID and its exact upstream fingerprints.

### Where are persistent artifacts stored?

Reusable inputs are stored under `VideoQA_Part2/shared/`. Experiment outputs are stored under `VideoQA_Part2/experiments/<experiment_name>/`. Large datasets, checkpoints, and generated representations remain outside Git. See the [Project Directory Structure](Project_Directory_Structure.md).

### Why are manifests and fingerprints necessary?

They prevent models, frames, representations, configurations, and evaluation results from incompatible executions being silently combined. Each completed stage records its configuration, upstream identities, file checksums, and completion status.

### What is the difference between development and full-dataset mode?

Development mode uses deterministic subsets for inexpensive debugging and validation. Full-dataset mode processes the complete authorized scope and is required before persistent experiment artifacts can be registered as a completed stage.

### Can the notebooks be run out of order?

Normally, no. The expected order is `21 → 22 → 23 → 24 → 25 → 26 → 27 → 28`. A later notebook may be run independently only when all required upstream artifact sets, experiment stages, manifests, and fingerprints are already present and compatible.

### Why are test diagnostics withheld?

The test split is reserved for final evaluation. Withholding test diagnostics prevents test performance from influencing model selection, hyperparameters, or other experimental decisions.

### Do all notebooks require a GPU?

No. CLIP video generation, student training, and full student inference benefit substantially from a GPU. Metadata preparation, validation, manifest inspection, and many cached-representation evaluations can run on a CPU. Each notebook documents or checks its own runtime requirements.

### What is a storage preflight?

A storage preflight is a read-only validation that resolves expected paths, checks manifests and fingerprints, confirms stage readiness, and detects legacy routing before an expensive notebook run. It does not generate representations, train models, or modify Google Drive.

### When are Google Drive writes allowed?

Persistent writes require explicit authorization and a validated full-dataset run. Development runs remain local. Files are copied or staged, checksum-verified, and then recorded in the appropriate shared or experiment manifest.

### Where should changing execution results be documented?

Changing results belong in [Results and Insights](Results_and_Insights.md). Notebook description pages document stable purpose, configuration, inputs, workflow, validation, and generated artifacts rather than the status of a particular execution.

### Where can I find the latest conclusions?

See [Results and Insights](Results_and_Insights.md). Interpretations remain interim until the required controlled Notebook 26, Notebook 27, and Notebook 28 evaluations are complete.

---

## CLIP Text Representations (Notebook 21)

### What does Notebook 21 do?

[Notebook 21](21_CLIP_Text_Representations.md) generates normalized CLIP text representations for each NExT-QA question paired with each of its five candidate answers. It publishes a reusable shared text artifact set for semantic selection and downstream evaluation.

### Why does Notebook 21 generate five representations per question?

NExT-QA is a five-choice task. Encoding each question-answer candidate creates the text-side vectors needed to rank the correct answer against four alternatives in the shared CLIP-compatible space.

---

## Video Segment Preparation (Notebook 22)

### What does Notebook 22 do?

[Notebook 22](22_Prepare_Video_Segments.md) converts the video inventory into deterministic segment metadata. It records segment boundaries, split membership, sampling information, validation results, and provenance without training a model.

### Does Notebook 22 duplicate the video dataset?

No. Its principal outputs are metadata and validation artifacts. The source video archive may be restored for inspection and verification, but the shared segment artifact set does not contain another complete copy of the videos.

---

## CLIP Video Teacher Representations (Notebook 23)

### What does Notebook 23 do?

[Notebook 23](23_CLIP_Video_Representations.md) uses the frozen CLIP vision model to generate aligned segment and video teacher representations. It also persists the exact frame assignments required to keep teacher and student inputs aligned.

### Why does Notebook 23 retain checkpoints and shards?

Full video encoding is expensive and can be interrupted by a Colab disconnect. Shards and a checkpoint manifest allow compatible work to resume without recomputing completed videos.

---

## Teacher-Student Autoencoder Training (Notebook 24)

### What does Notebook 24 do?

[Notebook 24](24_Train_Teacher-Student_Autoencoder.md) trains the student using reconstruction and teacher-guided semantic objectives, retains resumable and every-epoch checkpoints, evaluates retained epochs with validation-only semantic criteria, and saves the selected model and training evidence.

### Is the Notebook 24 autoencoder based on Conv2D or Conv3D?

The current student processes sampled frames with two-dimensional convolutions and aggregates them across time. It does not use three-dimensional convolutions to model local motion directly. Conv3D or another sequence-aware encoder is a possible future controlled experiment.

### Why retain every Notebook 24 epoch checkpoint?

Training loss and downstream semantic usefulness can favor different epochs. Retaining every epoch allows validation semantic selection after training instead of restricting the experiment to the checkpoint with the lowest combined loss.

### How is the Notebook 24 model selected?

Training control monitors validation total loss, while the retained E002 model is selected using validation candidate top-1 accuracy with candidate mean reciprocal rank as a tie-breaker. Test annotations are excluded from selection.

### Can Notebook 24 resume after a Colab disconnect?

Yes, when compatible resumable checkpoints were written to persistent storage. A resumed run restores the model, optimizer, scheduler, scaler, epoch, history, random state, and fingerprints needed to continue the same experiment safely.

### Is a skipped mixed-precision optimizer update a failure?

Not necessarily. Automatic mixed precision can detect non-finite gradients, skip one unsafe optimizer update, and reduce its gradient scale. An occasional isolated skip is protective; repeated or increasing skips require investigation of data, loss values, learning rate, and numerical stability.

---

## Student Representation Generation and Validation (Notebook 25)

### What does Notebook 25 do?

[Notebook 25](25_Validate_Student_Representations.md) restores the selected frozen student, generates frame-derived segment representations, aggregates video representations, validates schemas and coverage, computes authorized diagnostics, and persists the completed experiment representation stage.

### What representations does Notebook 25 produce?

Its primary outputs are 256-dimensional segment and video latent representations plus 512-dimensional normalized segment and video semantic representations. An optional frame-latent archive can be enabled separately.

### Does Notebook 25 prove that the student learned useful semantics?

No. Notebook 25 proves that the selected model can generate complete, finite, correctly shaped, fingerprinted representations. Teacher-agreement diagnostics are informative, but controlled semantic recognition belongs to Notebook 26 and VideoQA evaluation belongs to Notebook 27.

---

## Semantic Recognition Evaluation (Notebook 26)

### What does Notebook 26 do?

[Notebook 26](26_Semantic_Recognition_Evaluation.md) evaluates cached reference and student representations using candidate-answer discrimination, retrieval, teacher agreement, embedding-health, geometry, paired comparisons, and uncertainty estimates.

### Why is a matched control still needed in Notebook 26?

Comparing the teacher-guided student only with frozen CLIP does not isolate the effect of semantic distillation. A matched reconstruction-only student is needed to determine whether teacher guidance caused an improvement over the same architecture and data without semantic loss.

### Does Notebook 26 require a GPU?

Notebook 26 primarily evaluates cached representations and generally does not require the expensive video decoding and model inference used by Notebooks 23–25. A GPU may accelerate some operations, but the notebook should remain feasible on a CPU for ordinary evaluation scopes.

---

## Representation-Based VideoQA (Notebook 27)

### What will Notebook 27 do?

Notebook 27 will evaluate representation-based VideoQA using explicitly selected latent or semantic video representations. It is expected to adapt the Part 1 Notebook 07 evaluation approach while enforcing the Part 2 experiment manifests, representation identities, and test-authorization rules.

---

## Comparative Analysis (Notebook 28)

### What will Notebook 28 do?

Notebook 28 will discover eligible experiment manifests and compare completed experiments, conditions, ablations, uncertainty, runtime, and limitations. It is expected to adapt the comparative role of Part 1 Notebook 08 without treating notebook stages as separate experiments.
