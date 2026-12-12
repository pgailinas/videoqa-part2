---
title: 25 Validate Student Representations
parent: Notebooks
nav_order: 25
has_toc: false
---

# 25 Validate Student Representations

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/25_Validate_Student_Representations.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open 25 Validate Student Representations in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

## 1. Purpose

Notebook 25 restores the validated teacher-guided student model produced by Notebook 24, applies the frozen model to the exact NExT-QA frame assignments established by Notebook 23, and generates standardized student representations for downstream evaluation.

The notebook preserves two representation families:

- the 256-dimensional internal latent representation used by the autoencoder reconstruction pathway; and
- the normalized 512-dimensional semantic representation produced by the student projection head in the frozen Contrastive Language–Image Pretraining (CLIP)-compatible space.

It generates both segment-level and video-level representations, verifies their coverage and integrity, computes authorized diagnostic evidence, and publishes the minimized seven-file handoff shown in the workflow diagram for Notebook 26 semantic-recognition experiments and Notebook 27 representation-based Video Question Answering (VideoQA).

The internal latent and semantic representations remain separate because they support different experimental questions. Teacher agreement measures imitation of the frozen CLIP target, while reconstruction quality measures retained visual detail. Neither measurement independently establishes semantic correctness.

## 2. Scope and Dependencies

Notebook 25:

- initializes the project environment and restores or reuses the NExT-QA video cache;
- loads Notebook 22 segment metadata and Notebook 23 frame assignments and teacher targets;
- resolves and validates either a published Notebook 24 selected model or one exact retained epoch checkpoint from a separately identified source experiment;
- creates or validates a checkpoint-derived output experiment without copying or modifying the source model;
- reconstructs the Notebook 24 architecture from validated metadata;
- verifies compatibility among the model, source data, frame assignments, fingerprints, and active representation configuration;
- runs the frozen student in inference-only mode on the exact persisted frame assignments;
- generates segment latent and segment semantic representations;
- optionally retains ordered frame latents for architectures that expose them; E008's Conv3D path does not;
- aggregates segment representations into deterministic video-level representations;
- validates schemas, coverage, identities, values, normalization, aggregation, and provenance;
- computes embedding-health, reconstruction, and authorized teacher-agreement diagnostics;
- saves and reloads the local artifacts before declaring completion; and
- promotes artifacts only when the execution mode, validation gates, and write controls permit it.

Notebook 25 does not:

- train, fine-tune, or select the student model;
- execute or fine-tune the CLIP teacher;
- generate new teacher targets;
- resample frames independently from Notebook 23;
- merge video representations with question-answer records;
- train a VideoQA prediction head;
- use test diagnostics for model selection or configuration tuning;
- perform the controlled semantic-recognition experiments assigned to Notebook 26; or
- claim semantic correctness from reconstruction quality or teacher agreement alone.

### 2.1 Relationship to Part 1 Notebook 04

Notebook 25 adapts the validation pattern established by Part 1 Notebook 04: load authoritative inputs, standardize representation schemas, validate split and identifier integrity, verify dimensions and numerical values, produce summary evidence, and prepare downstream-compatible artifacts.

Part 2 adds representation generation because Notebook 24 deliberately ends after training and selected-model validation. Notebook 25 must therefore generate the representations that it subsequently validates. It also preserves separate internal and semantic feature families, enforces Notebook 23's exact frame assignments, and verifies Notebook 24 compatibility fingerprints.

### 2.2 Upstream Dependencies

- **Notebook 22 — Prepare Video Segments:** provides segment identities, split labels, source-video paths, and temporal metadata.
- **Notebook 23 — CLIP Video Representations:** provides the authoritative ordered frame assignments, normalized 512-dimensional teacher targets, validation evidence, and source fingerprints.
- **Notebook 24 — Train Teacher-Student Autoencoder:** provides the published selected student model and retained per-epoch checkpoints with compatibility fingerprints.

For a direct experiment, the selected model is resolved from the same canonical experiment:

```text
<PERSISTENT_ROOT>/VideoQA_Part2/experiments/
  <experiment>/notebook_24_training/artifacts/models/selected_student_model.pt
```

For a checkpoint-derived experiment such as `E003_TotalLossSelection`, the output experiment is distinct from the source training experiment. Notebook 25 reads the exact retained source checkpoint without copying it:

```text
<PERSISTENT_ROOT>/VideoQA_Part2/experiments/
  E001_SemanticSelection/notebook_24_training/checkpoints/
    epoch_checkpoints/epoch_002_model.pt
```

The source registry, source manifest, Notebook 24 stage fingerprint, checkpoint payload, epoch number, model fingerprint, size, and SHA-256 checksum must agree. Generated representations and lifecycle updates are written only beneath the output experiment.

### 2.3 Downstream Consumers

- **Notebook 26 — Semantic Recognition Evaluation:** consumes the validated student semantic representations for recognition, retrieval, teacher-agreement, and embedding-quality experiments.
- **Notebook 27 — Representation VideoQA:** consumes the configured video-level latent or semantic representations, or ordered segment-semantic representations for a derived attention condition such as E009.
- **Notebook 28 — Analyze Results:** compares frozen held-out predictions across the E000–E009 conditions and reports video-clustered uncertainty and paired statistical comparisons.

### 2.4 Experimental Boundaries

- Representation generation is inference, not additional training.
- Test representations may be generated without exposing test diagnostics.
- Teacher agreement measures imitation of the frozen CLIP target, not independent correctness.
- E008's Conv3D segment encoder is frame-order sensitive; the later arithmetic mean across segments is segment-order invariant.
- Internal latent and semantic embeddings must not be mixed into one unnamed feature space.
- Representations generated by a development-trained model remain development artifacts and cannot replace full-training outputs.

## 3. Configuration

The shared Colab/CARC bootstrap and storage contract are documented in [Project Directory Structure](Project_Directory_Structure.md). Notebook-specific controls follow.

Colab Step 0 selects `ARTIFACT_ACCESS_MODE`. The checked-in `public_download` mode clones the public GitHub repository anonymously and stages only Notebook 25's audited dependencies from the public [`VideoQA_Part2` folder](https://drive.google.com/drive/folders/1sA0qPwQeIMXXqJrMMIKTWOBN0_obuMRJ) beneath `/content/VideoQA_Part2`. For the checked-in E008 published-model run, this is ten files: seven Notebook 22–23 shared files, the experiment registry, the E008 experiment manifest, and `selected_student_model.pt`. Existing files are reused, required files fail fast when absent, progress is reported every 30 seconds, and persistent writes remain disabled. The `mounted` mode retains the existing `/content/drive/MyDrive/VideoQA_Part2` path for authorized reads and writes. CARC retains its configured filesystem roots.

Step 0 contains only run-specific execution controls. Stable dataset, architecture, path, filename, schema, diagnostic, and tolerance constants are defined in `src/videoqa_part2_config.py`.

The checked-in Step 0 configuration generates representations from E008's published selected Conv3D model. Both the output experiment and source training experiment are `E008_Conv3DAutoencoder`; `SOURCE_MODEL_EPOCH = None` and `SOURCE_MODEL_SELECTION_RULE = "published_selected_model"`. Both shared input sets are `set_001`. E003 is a separate checkpoint-reuse example, not the active configuration.

Step 0 selects the experiment and execution scope:

| Execution control | Purpose |
|---|---|
| `EXPERIMENT_NAME` | Selects the canonical output experiment; the checked-in value is `E008_Conv3DAutoencoder`. |
| `EXPERIMENT_CATEGORY` | Records the output experiment category. |
| `EXPERIMENT_OBJECTIVE` | Records the scientific objective. |
| `CREATE_NEW_EXPERIMENT` | Authorizes guarded registration when the checkpoint-derived target does not yet exist. |
| `SOURCE_TRAINING_EXPERIMENT_NAME` | Selects the immutable experiment whose completed Notebook 24 stage supplies the model; the checked-in value is `E008_Conv3DAutoencoder`. |
| `SOURCE_MODEL_EPOCH` | Selects one exact retained epoch checkpoint; the checked-in value `None` uses the source experiment's published selected model. |
| `SOURCE_MODEL_SELECTION_RULE` | Declares and validates the source-selection policy. The checked-in value is `published_selected_model`; `minimum_validation_total_loss` validates an exact epoch against the source training history. |
| `SOURCE_SEGMENT_ARTIFACT_SET_ID` | Selects the Notebook 22 shared set. |
| `SOURCE_CLIP_VIDEO_ARTIFACT_SET_ID` | Selects the Notebook 23 shared set. |
| `PUBLIC_ARTIFACT_REQUIRED_RELATIVE_PATHS` | Derives the exact shared, lifecycle, source-model, and conditional selection-evidence files staged in public-download mode. |
| `PUBLIC_ARTIFACT_DOWNLOAD_ESTIMATE_MINUTES` | Displays the conservative ten-minute first-run estimate before downloads begin. |
| `PUBLIC_ARTIFACT_PROGRESS_INTERVAL_SECONDS` | Reports completed-file progress every 30 seconds. |
| `RUN_FULL_REPRESENTATION_GENERATION` | Chooses development or complete generation. |
| `DEVELOPMENT_VIDEO_COUNT_PER_SPLIT` | Sets development videos per split. |
| `SAVE_FRAME_LATENT_ARCHIVE` | Optionally retains frame-level latent tensors in internal working storage; it does not add a downstream output artifact. |
| `ENABLE_TEST_DIAGNOSTICS` | Separately authorizes test diagnostics. |
| `REQUIRE_CUDA` | Requires GPU inference when enabled. |
| `VERBOSE` | Controls detailed progress output. |
| `RESUME_REPRESENTATION_GENERATION` | Reuses compatible completed shards. |
| `INFERENCE_SHARD_STORAGE` | Selects local or authorized persistent shards. |
| `ENABLE_GOOGLE_DRIVE_WRITES` | Authorizes full-scope persistent writes. |

Stable implementation settings remain centralized in `videoqa_part2_config.py`:

| Configuration item | Implemented value |
|---|---|
| Representation schema version | 1 |
| Frames per segment | 8 |
| Frame size | 128 × 128 |
| Batch size | 8 |
| Data-loader workers | 2 |
| Mixed precision | Enabled on CUDA using `float16` autocast |
| Internal latent dimension | 256 |
| Semantic dimension | 512 |
| Segment latent construction | Architecture-specific: mean of frame latents for Conv2D; learned clip latent for E008 Conv3D |
| Video latent aggregation | Mean of segment latents |
| Video semantic aggregation | Mean, then L2 normalization |
| Inference shard size | 500 segments |
| Embedding-health diagnostics | Enabled |
| Teacher-agreement splits | `train`, `val` |
| Random seed | 42 |

Deterministic PyTorch and cuDNN behavior, TF32 policy, mixed precision, pinned memory, batching, and worker settings are recorded in the summary provenance and compatibility fingerprints.

For the E003 checkpoint-reuse condition, the output is `E003_TotalLossSelection`, the source is `E001_SemanticSelection`, the source epoch is `2`, and the rule is `minimum_validation_total_loss`. These settings identify the retained E001 checkpoint; they do not retrain the student or change E008's published model.

### 3.1 Representation Families

| Representation | Level | Dimension | Definition |
|---|---|---:|---|
| Frame latent | Frame | 256 | Output of the frozen Conv2D frame encoder when that architecture exposes it; not available for E008 Conv3D. |
| Segment latent | Segment | 256 | Architecture-specific internal segment representation; E008 uses a learned Conv3D clip latent. |
| Segment semantic | Segment | 512 | L2-normalized semantic-head output from the segment latent. |
| Video latent | Video | 256 | Mean of all selected segment latents belonging to one video. |
| Video semantic | Video | 512 | L2-normalized mean of a video's segment semantic outputs. |

Tabular representation artifacts use stable `embedding_###` columns and retain representation source, level, dimension, model run, split, and aggregation metadata. Latent and semantic representations are stored in separate artifacts.

### 3.2 Development Mode

Development mode deterministically selects the configured number of videos independently from each of the training, validation, and test splits and retains every segment associated with the selected videos. It executes the complete generation, validation, save, reload, manifest, and downstream-handoff workflow.

Final representation artifacts remain local in development mode. Resumable working shards may be placed beneath the persistent root, but they do not constitute promotion of the verified artifact set.

### 3.3 Full-Dataset Mode

Full-dataset mode requires an eligible canonical model from a validated full Notebook 24 training run. The source may be its published selected-model artifact or an exact retained epoch checkpoint. It processes the complete validated Notebook 23 inventory and may promote outputs only after all required validation gates pass and persistent writes are explicitly enabled.

Promotion occurs only after model compatibility, scope, inference, aggregation, integrity, diagnostic, count, manifest, and promotion-policy gates pass.

## 4. Required Inputs

The public inputs are intentionally minimized and match the workflow diagram. Shared lifecycle files are listed once even when they establish provenance for more than one upstream artifact family.

| Input group | Required files or resources | Purpose |
|---|---|---|
| NExT-QA videos | `NExTVideo_combined.zip` | Restores the source videos used for exact persisted frame decoding. |
| Segment metadata | `training_metadata.csv` | Supplies segment identities, splits, temporal bounds, and source-video paths. |
| CLIP video targets | `clip_video_segment_representations.csv`<br>`clip_video_representation_validation.csv`<br>`clip_video_representation_summary.csv` | Supplies exact frame assignments, normalized teacher targets, and validated upstream evidence. |
| Notebook 24 model | `selected_student_model.pt` or `epoch_checkpoints/epoch_NNN_model.pt` | Supplies the frozen student weights and compatibility metadata from the configured source experiment. |
| Checkpoint-selection evidence | `training_history.csv` and Notebook 24 `artifact_manifest.csv` | Validates the retained epoch and selection evidence when `minimum_validation_total_loss` is configured, as in E003. |
| Shared lifecycle | `shared_artifact_manifest.json`<br>`shared_artifact_registry.json` | Resolves and verifies the Notebook 22 and Notebook 23 shared artifact sets. |
| Experiment lifecycle | Source and target `experiment_manifest.json` plus `experiment_registry.json` | Verifies the Notebook 24 source, records immutable checkpoint lineage, optionally registers the target, and records stage status. |
| Run configuration | `videoqa_part2_config.py` and Notebook Step 0 | Supplies stable settings and run-specific scope, diagnostic, resume, and write controls. |

A compatible PyTorch runtime is required; CUDA is used for efficient mixed-precision inference when available and required by policy. Public-download mode stages upstream inputs beneath `/content`; mounted Colab and CARC execution continue to use their configured persistent roots. Explicit write authorization is required for persistent shards or promotion.

The public dependency list follows the configured source policy. A published-model run downloads `selected_student_model.pt`; an epoch-based run downloads only the named `epoch_NNN_model.pt`. The `minimum_validation_total_loss` rule additionally downloads `training_history.csv` and Notebook 24's `artifact_manifest.csv`. Source and target manifests are deduplicated when they identify the same experiment.

NExT-QA question-answer annotations and Notebook 21 text representations are not required by Notebook 25. They are consumed by later evaluation notebooks.

## 5. Processing Workflow

<a href="images/workflows/25_Validate_Student_Representations_workflow.png" target="_blank">
  <img src="images/workflows/25_Validate_Student_Representations_workflow.png" width="800" alt="Notebook 25 student representation generation and validation workflow">
</a>

1. **Step 0 — Configure Student Representation Generation:** define the output experiment, source training experiment, exact model epoch, registration, scope, diagnostic, resume, internal frame-latent retention, and promotion controls.
2. **Step 1 — Initialize Environment and Restore Dataset:** clone the project environment, load shared configuration, initialize persistent storage, and restore or verify the NExT-QA video cache.
3. **Step 2 — Load Notebook 22, Notebook 23, and Notebook 24 Inputs:** verify the source experiment, resolve the exact model artifact, create or validate the checkpoint-derived target, record source lineage, and load the model payload.
4. **Step 3 — Define Student Representation Configuration:** resolve the architecture, diagnostic policy, artifact paths, shard paths, and configuration fingerprint.
5. **Step 4 — Verify Runtime and Configure Deterministic Inference:** select the compute device, configure reproducible execution, and enable compatible mixed precision and pinned memory.
6. **Step 5 — Validate Model, Data, and Fingerprint Compatibility:** validate identities, frame assignments, architecture fields, state-dictionary shapes, fingerprints, and source provenance.
7. **Step 6 — Select Development or Full-Dataset Scope:** construct deterministic split-specific inventories while preserving split isolation and the configured `train`, `val`, `test` order.
8. **Step 7 — Restore and Freeze the Selected Student Model:** rebuild the Notebook 24 architecture, load the validated state dictionary, disable gradients, and set evaluation mode.
9. **Step 8 — Build Inference Loaders and Run Smoke Tests:** decode the exact Notebook 23 frames and verify architecture-specific shapes, finite values, segment-latent construction, semantic normalization, reconstruction ranges, teacher agreement, and frozen-model behavior.
10. **Step 9 — Generate Frame, Segment, and Semantic Representations:** run inference with progress reporting and resumable split-specific shards.
11. **Step 10 — Aggregate Segment Representations to Video Level:** independently aggregate the latent and semantic feature families using their configured rules.
12. **Step 11 — Validate Representation Coverage, Schemas, Values, and Aggregation:** verify coverage, identities, split membership, ordering, dimensions, finite values, normalization, duplicates, and aggregation reproducibility.
13. **Step 12 — Compute Embedding-Health and Teacher-Agreement Diagnostics:** generate embedding-health, reconstruction, and authorized teacher-agreement evidence without exposing unauthorized test metrics.
14. **Step 13 — Save, Reload, and Verify Local Artifacts:** save the four representation files, validation report, summary, and artifact manifest; reload them and verify their schemas, provenance, sizes, and fingerprints.
15. **Step 14 — Persist Verified Notebook 25 Artifacts:** apply dataset-mode, completion-gate, and explicit-write controls before any persistent promotion.
16. **Step 15 — Validate Completion and Finalize the Experiment Stage:** validate final completion and declare Notebook 26 and Notebook 27 readiness.

### 5.1 Model Restoration and Compatibility

A published selected-model payload contains both the state dictionary and architecture metadata. A retained epoch payload contains a model-only state dictionary plus the training-run compatibility fingerprints; Notebook 25 reconstructs its architecture from the shared canonical settings and verifies every state-dictionary key and tensor shape. Both source types are rejected for incompatible training identity, exact epoch, training condition, fingerprints, schema metadata, or artifact hash.

Restoration verifies parameter counts, state-dictionary keys and shapes, finite values, and full-dataset eligibility. Weights load with strict key matching. The restored model remains frozen in evaluation mode and executes under `torch.inference_mode()`.

### 5.2 Exact Frame Alignment

Notebook 25 decodes only the ordered `sampled_frame_indices` persisted by Notebook 23. Direct frame seeking is accepted only when the decoder confirms the requested index; otherwise, the implementation falls back to verified sequential decoding.

Each segment retains its split, video identifier, segment identifier, segment index, and ordered frame assignments so the representation can be traced to the authoritative upstream record.

### 5.3 Resumable Inference Shards

Representation generation is divided into shards of up to 500 segments. Each shard records its split, index range, identities, configuration fingerprint, source fingerprints, model provenance, representations, and permitted diagnostics. Existing shards are resumed only when their metadata, identities, shapes, and fingerprints match the active run.

Shards for a persistent run are stored under:

```text
<PERSISTENT_ROOT>/VideoQA_Part2/experiments/
  <experiment>/notebook_25_representations/shards
```

Optional frame latents are controlled by Step 0 and remain in internal working or resumable-shard storage. They are not part of the minimized downstream handoff. Segment latents, segment semantics, permitted reconstruction metrics, and permitted teacher-agreement diagnostics are retained in each compatible resumable shard.

### 5.4 Aggregation Rules

The Conv2D segment latent is the mean of eight ordered frame latents; the E008 segment latent is learned jointly from the ordered clip by Conv3D. For either architecture, the video latent is the unweighted mean of all selected segment latents belonging to one video. The video semantic representation is the mean of normalized segment semantic outputs followed by L2 normalization.

Aggregation occurs independently within each split. No video may span multiple splits. Validation independently recomputes every aggregate and applies the configured numerical tolerances.

## 6. Validation

Notebook 25 declares completion only when every gate required by the active mode passes.

### 6.1 Compatibility and Scope

- The source experiment manifest and registry agree and identify a completed full Notebook 24 stage.
- The target experiment is registered and agrees with the source-model provenance. For a checkpoint-derived condition, its identity is distinct from the source training experiment and its exact source checkpoint lineage is recorded.
- The source model type, epoch, selection rule, architecture, configuration fingerprint, artifact SHA-256, state dictionary, and input fingerprints agree.
- A `minimum_validation_total_loss` source must equal the deterministic minimum in the checksum-verified Notebook 24 training history.
- Notebook 22 and Notebook 23 manifests match the experiment's recorded shared inputs.
- Development or full scope is deterministic, split-preserving, and internally consistent.

### 6.2 Frozen Inference and Coverage

- The restored student is in evaluation mode with no trainable parameters or retained gradients.
- Smoke tests verify shapes, finite reconstructions and embeddings, pooling, semantic normalization, reconstruction bounds, and authorized teacher agreement.
- Segment and video artifacts provide exact expected coverage, canonical ordering, unique identities, and no missing or unexpected records.

### 6.3 Representation Integrity

- Latent and semantic tables have exact schemas and configured dimensions.
- Values are finite; semantic vectors satisfy unit-norm tolerance.
- Independently recomputed segment-to-video aggregation matches saved values.
- Embedding-health checks cover norms, variance, zero vectors, near-zero dimensions, and constant dimensions.

### 6.4 Diagnostic Boundaries

Reconstruction measures retained visual detail. Teacher agreement measures imitation of frozen CLIP. Neither proves semantic correctness. Diagnostics are generated only for authorized splits; test diagnostics remain withheld by default. Mean pooling does not explicitly model frame or segment order.

### 6.5 Persistence and Handoff

Local artifacts must save, reload, and match their manifest sizes and SHA-256 checksums. Persistent writes require full scope and explicit authorization. The experiment manifest is updated only after the Notebook 25 stage is complete and compatible with Notebook 26 and Notebook 27. Run-specific coverage and diagnostic measurements are maintained in [Results and Insights](Results_and_Insights.md).

## 7. Generated Artifacts

Local artifacts are saved, reloaded, and verified under:

```text
<RUNTIME_ROOT>/videoqa-part2/outputs/experiments/
  <experiment>/notebook_25_representations/
```

Authorized full-scope artifacts are promoted to:

```text
<PERSISTENT_ROOT>/VideoQA_Part2/experiments/
  <experiment>/notebook_25_representations/
```

| Artifact | Purpose | Location |
|---|---|---|
| `student_segment_latent_representations.csv` | One 256-dimensional internal latent representation per segment. | `representations/` |
| `student_video_latent_representations.csv` | One aggregated 256-dimensional internal latent representation per video. | `representations/` |
| `student_segment_semantic_representations.csv` | One normalized 512-dimensional semantic representation per segment. | `representations/` |
| `student_video_semantic_representations.csv` | One normalized aggregated 512-dimensional semantic representation per video. | `representations/` |
| `student_representation_validation.csv` | Machine-readable representation validation results. | `reports/` |
| `student_representation_summary.csv` | Run scope, counts, dimensions, diagnostics, promotion, and handoff summary. | `reports/` |
| `student_representation_manifest.csv` | Verified paths, sizes, record counts, and SHA-256 checksums for the saved and promoted artifact set. | `reports/` |

The public local handoff contains exactly these seven files. Detailed inference metrics, embedding-health measurements, reconstruction evidence, teacher-agreement evidence, configuration, schemas, fingerprints, and shard inventories remain in memory or internal working storage and are summarized or embedded as provenance in the validation, summary, and manifest files. Optional frame latents likewise remain internal rather than becoming an eighth public output.

For an authorized full-dataset run with persistent writes enabled, Notebook 25 may first register a validated checkpoint-derived experiment and then updates its `experiment_manifest.json` and `experiment_registry.json` after stage completion. The target manifest records the source experiment, Notebook 24 stage fingerprint, checkpoint name, checkpoint epoch, checkpoint SHA-256, representation family, and changed factor. These lifecycle files are conditional updates, not additional local representation artifacts. Every promoted file must match the expected local size and SHA-256 checksum. Notebook 26 consumes the validated semantic artifacts. Notebook 27 consumes the explicitly configured video-level representation or ordered segment-semantic sequence and must not infer the representation family solely from dimensionality.
