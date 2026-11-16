---
title: Frequently Asked Questions
nav_order: 30
has_toc: true
---

# Frequently Asked Questions

This page answers cross-cutting questions about the Part 2 research design, experiment system, representations, and artifacts. Notebook-specific behavior is documented on the [Notebooks pages](Notebooks.md), and experiment findings are documented on the [experiment pages](Experiments.md).

---

## General

### What is the main research question?

The project asks whether a spatio-temporal autoencoder can acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining visual information useful for semantic recognition and VideoQA.

### What does “unlabeled video” mean in this project?

The student is trained without using NExT-QA question-answer labels as training targets. Frozen CLIP video representations provide semantic supervision, so the workflow is teacher-guided rather than fully unsupervised.

### Is Part 2 a standalone project?

Yes. Part 2 recreates or verifies its required data and artifacts locally. Completed Part 1 results may be explicitly cited as historical evidence to avoid unnecessary repetition, provided their configuration, scope, and comparability limits are stated. They are not silently treated as matched Part 2 controls.

### What are the teacher and student models?

The teacher is a frozen pretrained CLIP vision encoder. The student is a smaller convolutional autoencoder with a 256-dimensional internal latent representation and a separate 512-dimensional normalized semantic head trained to approximate the CLIP target.

### Do frozen CLIP and the student use the same video segmentation?

Yes for the matched student experiments and E000 reference. E000–E006 and E008 use Notebook 22 and 23 `set_001`: the same six-second, non-overlapping segment records and eight ordered frame indices per segment. E009 reuses E003's verified `set_001`-derived segment-semantic representations. The fixed-aggregation conditions mean-pool segments into one video vector, while E009 retains the ordered segment sequence for attention. E007 alone uses the three-second `set_002` artifacts; no student was trained on those segments because E007 did not pass its improvement gate.

### Does teacher agreement prove semantic correctness?

No. Teacher agreement measures how closely the student imitates frozen CLIP. It does not prove that either model correctly understands the video, and it can reproduce the teacher’s errors or limitations. Candidate discrimination, retrieval, and VideoQA provide additional evidence.

### Why are both 256-dimensional and 512-dimensional representations retained?

They serve different purposes. The 256-dimensional latent is the student’s compact internal representation for reconstruction and downstream experiments. The 512-dimensional semantic output is normalized and compatible with CLIP text and video embeddings. Using 512 dimensions everywhere would increase storage and computation while removing this useful separation of roles.

### What is an experiment?

An experiment is one uniquely identified end-to-end scientific condition spanning Notebooks 24–27. Compatible checkpoint resumes and Colab reconnections remain part of the same experiment. A scientifically meaningful change that must be retained independently receives a new experiment ID.

### What is the experiment naming convention?

Experiments use `E###_ShortLabel`, such as the retained `E001_SemanticSelection` experiment. Parameters, hardware, lineage, checksums, status, and results belong in `experiment_manifest.json`, not in the folder name. See the [Experiment Naming Standard](Experiment_Naming_Standard.md).

### Why do different experiments contain files with the same basename?

Canonical identity comes from the complete experiment and stage path, so stable interface names such as `experiment_manifest.json` and `representation_videoqa_metrics.csv` intentionally recur in separate experiment folders. When files are exported, downloaded, attached, or otherwise flattened, prefix the copied name with the experiment ID and notebook number, such as `E001_N27_representation_videoqa_metrics.csv`. Do not rename canonical files in place without migrating every manifest and consumer that references them.

### Do experiment IDs determine the selection rule?

No. Experiment IDs are assigned sequentially and do not inherently encode a model, checkpoint, or selection rule. The short label, experiment registry, and experiment manifest define the scientific condition. The retained `E001_SemanticSelection` experiment selects its checkpoint by validation candidate-answer accuracy with mean reciprocal rank as the tie-breaker.

### What is the difference between a shared artifact set and an experiment stage?

Notebooks 21–23 create reusable, immutable shared artifact sets such as text embeddings, segment metadata, and CLIP video targets. Notebooks 24–27 create experiment-specific stages tied to one experiment ID and its exact upstream fingerprints.

### Where are persistent artifacts stored?

Reusable inputs are stored under `VideoQA_Part2/shared/`. Experiment outputs are stored under `VideoQA_Part2/experiments/<experiment_name>/`. Large datasets, checkpoints, and generated representations remain outside Git. See the [Project Directory Structure](Project_Directory_Structure.md).

### Why are manifests and fingerprints necessary?

They prevent models, frames, representations, configurations, and evaluation results from incompatible executions being silently combined. Each completed stage records its configuration, upstream identities, file checksums, and completion status.

### What does `created_and_verified` mean?

It means the full-scope stage was generated, validated, persisted to its canonical experiment location, reloaded, and checksum-verified. It does not mean that the entire experiment is complete; later notebook stages may still be pending.

### Can a completed experiment stage be overwritten?

Normally, no. Completed full-scope stages are treated as immutable. If a scientific setting, selected model, input fingerprint, or output contract changes, the corrected work should receive a new experiment identity or another explicitly versioned artifact set rather than silently replacing the completed evidence.

### Why are full runs and persistent writes separately authorized?

Full-scope computation and persistent promotion are separate controls so an execution can be validated before it changes the retained artifact collection. A full run may use authorized recovery storage, but final promotion still requires compatible inputs, a valid experiment identity, successful validation gates, and explicit write authorization.

### Where should the original NExT-QA video archive be stored?

The authoritative archive is the existing immutable Part 1 file at `PERSISTENT_ROOT/VideoQA_Project/NExT-QA/releases/NExTVideo_combined.zip`. Part 2 treats it as a narrowly scoped read-only external dataset input and falls back to the configured public Hugging Face archive when that source is unavailable. Restoration copies the archive into temporary runtime storage before extraction; Part 2 does not maintain another persistent copy in its shared artifact sets or experiments.

### Does a successful notebook run imply that every generated file is scientifically necessary?

No. Some files are primary scientific artifacts, while others support validation, provenance, safe resumption, or auditability. Primary data should remain need-to-have. Supporting files should be retained only when they establish compatibility, reproducibility, recovery, or completion without duplicating information already recorded elsewhere.

### What is the difference between a run directory and an artifact set or experiment stage?

A run directory is a working location used during execution. An artifact set or experiment stage is a validated, named interface with a manifest and stable provenance. Temporary shards and intermediate files may exist in the run directory without becoming part of the persistent scientific interface.

### What is the difference between development and full-dataset mode?

Development mode uses deterministic subsets for inexpensive debugging and validation. Full-dataset mode processes the complete authorized scope and is required before persistent experiment artifacts can be registered as a completed stage.

### Can the notebooks be run out of order?

Normally, no. Notebooks 21–23 create the shared inputs. Student experiments follow `24 → 25 → 26 → 27`. Frozen-CLIP experiments such as E000 and E005–E007 begin at Notebook 27 because they use shared CLIP artifacts directly. Notebook 28 can then examine all eligible completed experiments. A later producing notebook may run independently only when all applicable upstream artifacts, manifests, and fingerprints are present and compatible.

### Why are test diagnostics withheld?

The test split is reserved for final evaluation. Withholding test diagnostics prevents test performance from influencing model selection, hyperparameters, or other experimental decisions.

### Do all notebooks require a GPU?

No. CLIP video generation, student training, and full student inference benefit substantially from a GPU. Metadata preparation, validation, manifest inspection, and many cached-representation evaluations can run on a CPU. Each notebook documents or checks its own runtime requirements.

### Which execution platforms are supported?

Notebooks 21–28 explicitly support `colab` and `carc`. Colab uses `/content`, Google Drive, and the `GITHUB_TOKEN` secret. CARC uses the configured scratch runtime root, persistent filesystem root, and protected token file. The selected roots are injected before the shared configuration is imported, so artifact paths retain the same relative structure on both platforms.

### When are persistent writes allowed?

Persistent writes require explicit authorization and a validated full-dataset run. The compatibility setting remains named `ENABLE_GOOGLE_DRIVE_WRITES`; on CARC it authorizes writes beneath the configured persistent filesystem root. Development runs remain local. Files are copied or staged, checksum-verified, and then recorded in the appropriate shared or experiment manifest.

---

## Experiments and Results

### What is the difference between an experiment and a notebook?

An experiment is one scientific condition with an immutable identity, configuration, lineage, and result. A notebook is reusable implementation machinery that can produce or evaluate multiple experiments. For example, Notebook 27 evaluates E000 through E009, while each experiment page explains one condition and its controlled comparison. See the [Experiments index](Experiments.md) and [Notebooks index](Notebooks.md).

### Why is E000 the reference baseline?

[E000](E000_CLIPBaseline.md) evaluates frozen CLIP under the same 8,564-question held-out protocol used by every retained experiment. It therefore supplies the matched reference for absolute gaps and CLIP-relative performance. The differently scoped Part 1 CLIP result remains historical context rather than the Part 2 denominator.

### What does CLIP-relative performance mean?

It expresses an experiment's accuracy as a percentage of the matching E000 method-family result, with E000 defined as 100%. Parameter-free results use E000 parameter-free cosine as their denominator; supervised results use E000 supervised accuracy. The underlying absolute accuracy is always retained, and statistical tests operate on paired absolute correctness rather than normalized percentages.

### Why is the chance-adjusted CLIP-relative score shown only on Results and Insights?

The chance-adjusted index is a secondary synthesis measure that compares improvement above the 20% five-choice chance level. Keeping it on [Results and Insights](Results_and_Insights.md) prevents individual experiment pages from accumulating competing headline metrics. It is descriptive and is not used for confidence intervals, hypothesis tests, or success decisions.

### Do the E007–E009 results show that temporal information is irrelevant?

No. They rule out three specific tested mechanisms: denser segmentation under fixed mean pooling, the tested Conv3D autoencoder, and the tested downstream attention interface. They do not rule out every temporal objective, sequence architecture, teacher, or dataset. Negative results should be interpreted at the scope of their controlled changes.

### Why are some notebook stages marked not applicable?

A stage is not applicable when the experiment legitimately begins later in the workflow. E000 and E005–E007 use shared frozen-CLIP artifacts directly in Notebook 27. E002 reuses E001's verified latent, and E009 reuses E003's verified ordered segment representations. Marking earlier stages not applicable makes the lineage explicit without duplicating immutable artifacts.
