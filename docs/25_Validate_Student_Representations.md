---
title: 25 Validate Student Representations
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

> **Implementation status:** Complete. The retained full-dataset execution restored the selected epoch-2 `teacher_guided_student_full` model, generated and validated student representations for all 41,231 segments and 5,440 videos, passed all 18 completion gates, saved and reloaded 17 verified artifacts, and promoted the complete artifact set to Google Drive. Notebook 26 and Notebook 27 handoffs are ready.

## 1. Purpose

Notebook 25 restores the validated teacher-guided student model produced by Notebook 24, applies the frozen model to the exact NExT-QA frame assignments established by Notebook 23, and generates standardized student representations for downstream evaluation.

The notebook preserves two representation families:

- the 256-dimensional internal latent representation used by the autoencoder reconstruction pathway; and
- the normalized 512-dimensional semantic representation produced by the student projection head in the frozen Contrastive Language–Image Pretraining (CLIP)-compatible space.

It generates both segment-level and video-level representations, verifies their coverage and integrity, computes authorized diagnostic evidence, and saves a fingerprinted artifact set for Notebook 26 semantic-recognition experiments and Notebook 27 representation-based Video Question Answering (VideoQA).

The internal latent and semantic representations remain separate because they support different experimental questions. Teacher agreement measures imitation of the frozen CLIP target, while reconstruction quality measures retained visual detail. Neither measurement independently establishes semantic correctness.

## 2. Scope and Dependencies

Notebook 25:

- initializes the project environment and restores or reuses the NExT-QA video cache;
- loads Notebook 22 segment metadata and Notebook 23 frame assignments and teacher targets;
- locates and validates the selected Notebook 24 student model or a permitted development checkpoint;
- reconstructs the Notebook 24 architecture from validated metadata;
- verifies compatibility among the model, source data, frame assignments, fingerprints, and active representation configuration;
- runs the frozen student in inference-only mode on the exact persisted frame assignments;
- generates segment latent and segment semantic representations;
- optionally retains ordered frame latents;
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
- **Notebook 24 — Train Teacher-Student Autoencoder:** provides the selected student model, architecture metadata, training configuration, validation evidence, and compatibility fingerprints.

The retained full run loaded the promoted Notebook 24 model from:

```text
/content/drive/MyDrive/VideoQA_Part2/training/
  notebook_24_teacher_student_autoencoder/
  teacher_guided_student_full/models/selected_student_model.pt
```

The model was selected at epoch 2 and had SHA-256 value:

```text
17466059bde4e8acd5eaef788a45abd097123a6ec2e0388cbb17b4926c8c25ab
```

### 2.3 Downstream Consumers

- **Notebook 26 — Semantic Recognition Evaluation:** consumes the validated student semantic representations for recognition, retrieval, teacher-agreement, and embedding-quality experiments.
- **Notebook 27 — Representation VideoQA:** consumes an explicitly selected video-level latent or semantic representation family.
- **Notebook 28 — Analyze Results:** compares the completed representation conditions, limitations, uncertainty, and computational cost.

### 2.4 Experimental Boundaries

- Representation generation is inference, not additional training.
- Test representations may be generated without exposing test diagnostics.
- Teacher agreement measures imitation of the frozen CLIP target, not independent correctness.
- Mean temporal and video aggregation do not explicitly model frame or segment order.
- Internal latent and semantic embeddings must not be mixed into one unnamed feature space.
- Representations generated by a development-trained model remain development artifacts and cannot replace full-training outputs.

## 3. Configuration

Step 0 contains only run-specific execution controls. Stable dataset, architecture, path, filename, schema, diagnostic, and tolerance constants are defined in `src/videoqa_part2_config.py`.

The retained full-dataset execution used the following configuration:

| Configuration item | Retained value |
|---|---|
| Representation schema version | 1 |
| Source segment experiment | `ae_seg6s_stride6_mlp_dev100` |
| Source training run | `teacher_guided_student_full` |
| Source training condition | `teacher_guided` |
| Source model | Selected model, epoch 2 |
| Representation run | `teacher_guided_student_full_full` |
| Dataset mode | `full` |
| Representation splits | `train`, `val`, `test` |
| Development videos per split | Not applicable |
| Frames per segment | 8 |
| Frame size | 128 × 128 |
| Batch size | 8 |
| Data-loader workers | 2 |
| Mixed precision | Enabled on CUDA using `float16` autocast |
| Internal latent dimension | 256 |
| Semantic dimension | 512 |
| Segment latent aggregation | Mean of frame latents |
| Video latent aggregation | Mean of segment latents |
| Video semantic aggregation | Mean, then L2 normalization |
| Inference shard size | 500 segments |
| Inference shard storage | Google Drive |
| Resume representation generation | Enabled |
| Optional frame archive | Disabled |
| Embedding-health diagnostics | Enabled |
| Teacher-agreement splits | `train`, `val` |
| Test diagnostics | Disabled |
| Persistent artifact promotion | Enabled |
| Random seed | 42 |

The run used an NVIDIA L4 GPU with 22.03 GB of reported memory. Deterministic PyTorch and cuDNN behavior were enabled, TF32 was disabled, and pinned memory was enabled.

### 3.1 Representation Families

| Representation | Level | Dimension | Definition |
|---|---|---:|---|
| Frame latent | Frame | 256 | Direct output of the frozen student frame encoder. |
| Segment latent | Segment | 256 | Mean of the eight ordered frame latents. |
| Segment semantic | Segment | 512 | L2-normalized semantic-head output from the segment latent. |
| Video latent | Video | 256 | Mean of all selected segment latents belonging to one video. |
| Video semantic | Video | 512 | L2-normalized mean of a video's segment semantic outputs. |

Tabular representation artifacts use stable `embedding_###` columns and retain representation source, level, dimension, model run, split, and aggregation metadata. Latent and semantic representations are stored in separate artifacts.

### 3.2 Development Mode

Development mode deterministically selects the configured number of videos independently from each of the training, validation, and test splits and retains every segment associated with the selected videos. It executes the complete generation, validation, save, reload, manifest, and downstream-handoff workflow.

Final representation artifacts remain local in development mode. Resumable working shards may be placed in Google Drive, but they do not constitute promotion of the verified artifact set.

### 3.3 Full-Dataset Mode

Full-dataset mode requires an eligible, validated full-training Notebook 24 selected-model artifact. It processes the complete validated Notebook 23 inventory and may promote outputs only after all required validation gates pass and persistent writes are explicitly enabled.

The retained run satisfied these requirements and processed all 41,231 segments from all 5,440 videos. It promoted the verified artifact set only after model compatibility, scope, inference, aggregation, integrity, diagnostic, count, manifest, and promotion-policy gates passed.

## 4. Required Inputs

- Shared Part 2 configuration from `src/videoqa_part2_config.py`.
- Run-specific execution controls from Notebook 25 Step 0.
- Restored NExT-QA source videos.
- Notebook 22 standardized segment metadata and source fingerprint.
- Notebook 23 segment representation data containing exact `sampled_frame_indices` and normalized teacher targets.
- Notebook 23 validation report and summary evidence.
- Notebook 24 `selected_student_model.pt` or a permitted compatible development checkpoint.
- Notebook 24 architecture metadata, training configuration, validation evidence, and compatibility fingerprints.
- A compatible PyTorch runtime; CUDA is used for efficient mixed-precision inference when available and required by the active execution policy.
- Google Drive access when upstream artifacts or resumable inference shards are stored there.
- Explicit write authorization for persistent representation promotion.

NExT-QA question-answer annotations and Notebook 21 text representations are not required by Notebook 25. They are consumed by later evaluation notebooks.

## 5. Processing Workflow

<a href="images/workflows/25_Validate_Student_Representations_workflow.png" target="_blank">
  <img src="images/workflows/25_Validate_Student_Representations_workflow.png" width="800" alt="Notebook 25 student representation generation and validation workflow">
</a>

1. **Step 0 — Configure Student Representation Generation:** define run-specific scope, diagnostic, resume, archive, and promotion controls.
2. **Step 1 — Initialize Environment and Restore Dataset:** clone the project environment, load shared configuration, mount Google Drive, and restore or verify the NExT-QA video cache.
3. **Step 2 — Load Notebook 22, Notebook 23, and Notebook 24 Inputs:** load source metadata, teacher artifacts, and the selected student-model payload.
4. **Step 3 — Define Student Representation Configuration:** resolve the architecture, diagnostic policy, artifact paths, shard paths, and configuration fingerprint.
5. **Step 4 — Verify Runtime and Configure Deterministic Inference:** select the compute device, configure reproducible execution, and enable compatible mixed precision and pinned memory.
6. **Step 5 — Validate Model, Data, and Fingerprint Compatibility:** validate identities, frame assignments, architecture fields, state-dictionary shapes, fingerprints, and source provenance.
7. **Step 6 — Select Development or Full-Dataset Scope:** construct deterministic split-specific inventories while preserving split isolation and the configured `train`, `val`, `test` order.
8. **Step 7 — Restore and Freeze the Selected Student Model:** rebuild the Notebook 24 architecture, load the validated state dictionary, disable gradients, and set evaluation mode.
9. **Step 8 — Build Inference Loaders and Run Smoke Tests:** decode the exact Notebook 23 frames and verify shapes, finite values, mean temporal pooling, semantic normalization, reconstruction ranges, teacher agreement, and frozen-model behavior.
10. **Step 9 — Generate Frame, Segment, and Semantic Representations:** run inference with progress reporting and resumable split-specific shards.
11. **Step 10 — Aggregate Segment Representations to Video Level:** independently aggregate the latent and semantic feature families using their configured rules.
12. **Step 11 — Validate Representation Coverage, Schemas, and Values:** verify coverage, identities, split membership, ordering, dimensions, finite values, normalization, duplicates, and aggregation reproducibility.
13. **Step 12 — Compute Embedding-Health and Teacher Diagnostics:** generate embedding-health, reconstruction, and authorized teacher-agreement evidence without exposing unauthorized test metrics.
14. **Step 13 — Save, Reload, and Verify Local Artifacts:** save the representation and report files, reload them, verify their schemas and fingerprints, and produce the artifact manifest.
15. **Step 14 — Promote Eligible Artifacts to Google Drive:** apply dataset-mode, completion-gate, and explicit-write controls before any persistent promotion.
16. **Step 15 — Apply Completion Gates and Summarize Handoff:** validate final completion and declare Notebook 26 and Notebook 27 readiness.

### 5.1 Model Restoration and Compatibility

The selected model payload contains the state dictionary and architecture metadata required to reconstruct the Notebook 24 student. Notebook 25 rejects incompatible architecture-critical fields, state-dictionary keys, tensor shapes, training-condition labels, fingerprints, or schema metadata.

The retained run confirmed all 17,339,203 model parameters, found no missing or unexpected state-dictionary keys, found no shape mismatches or nonfinite parameter values, and verified that the selected model was eligible for full-dataset representation generation. Weights loaded with strict key matching. The restored model remained frozen in evaluation mode and executed under `torch.inference_mode()`.

### 5.2 Exact Frame Alignment

Notebook 25 decodes only the ordered `sampled_frame_indices` persisted by Notebook 23. Direct frame seeking is accepted only when the decoder confirms the requested index; otherwise, the implementation falls back to verified sequential decoding.

Each segment retains its split, video identifier, segment identifier, segment index, and ordered frame assignments so the representation can be traced to the authoritative upstream record.

### 5.3 Resumable Inference Shards

Representation generation is divided into shards of up to 500 segments. Each shard records its split, index range, identities, configuration fingerprint, source fingerprints, model provenance, representations, and permitted diagnostics. Existing shards are resumed only when their metadata, identities, shapes, and fingerprints match the active run.

The retained full execution generated 84 new shards and resumed none:

| Split | Segments | Shards |
|---|---:|---:|
| `train` | 30,157 | 61 |
| `val` | 4,196 | 9 |
| `test` | 6,878 | 14 |
| **Total** | **41,231** | **84** |

The shards were stored under:

```text
/content/drive/MyDrive/VideoQA_Part2/representations/student/
  teacher_guided_student_full/full/shards
```

The optional frame-latent archive was disabled. Segment latents, segment semantics, permitted reconstruction metrics, and permitted teacher-agreement diagnostics were retained in the resumable shard set.

### 5.4 Aggregation Rules

The segment latent is the mean of the eight ordered frame latents. The video latent is the unweighted mean of all selected segment latents belonging to one video. The video semantic representation is the mean of the normalized segment semantic outputs followed by L2 normalization.

Aggregation occurs independently within each split. No video may span multiple splits. The retained run independently recomputed all aggregates with a maximum latent error of `0.0`, maximum semantic error of `0.0`, and maximum video semantic unit-norm error of approximately `2.72e-8`.

## 6. Validation and Retained Results

Notebook 25 does not report completion unless every gate required by the active execution mode passes.

### 6.1 Completion Gates

The retained full-dataset execution produced the following gate results:

| Gate | Required | Result |
|---|---:|---:|
| Model and data compatibility | Yes | Passed |
| Representation-scope validation | Yes | Passed |
| Frozen-model restoration | Yes | Passed |
| Inference smoke tests | Yes | Passed |
| Segment representation generation | Yes | Passed |
| Video representation aggregation | Yes | Passed |
| Representation integrity | Yes | Passed |
| Diagnostic validation | Yes | Passed |
| Diagnostic authorization | Yes | Passed |
| Segment artifact counts | Yes | Passed |
| Video artifact counts | Yes | Passed |
| Optional frame archive | No | Passed as not required |
| Local artifact verification | Yes | Passed |
| Artifact manifest saved | Yes | Passed |
| Promotion-policy validation | Yes | Passed |
| Persistent artifact promotion | Yes | Passed |
| Notebook 26 handoff | Yes | Passed |
| Notebook 27 handoff | Yes | Passed |

### 6.2 Representation Coverage

| Split | Videos | Segments | Latent dimension | Semantic dimension | Diagnostics computed |
|---|---:|---:|---:|---:|---:|
| `train` | 3,870 | 30,157 | 256 | 512 | Yes |
| `val` | 570 | 4,196 | 256 | 512 | Yes |
| `test` | 1,000 | 6,878 | 256 | 512 | No |
| **Total** | **5,440** | **41,231** | — | — | — |

All required segment-level and video-level artifacts had the expected record counts, canonical ordering, exact schemas, dimensions, finite numeric values, split membership, identities, and aggregation behavior. The retained outputs contained no duplicate segment identities or duplicate video identities within a split. No selected video or segment was missing or unexpected.

The maximum segment semantic unit-norm error was approximately `1.69e-7`; the maximum video semantic unit-norm error was approximately `2.72e-8`. The saved tabular data and in-memory matrices matched exactly, and independently recomputed latent and semantic video aggregates had zero observed difference.

### 6.3 Teacher Agreement

Teacher agreement was authorized and computed for the training and validation splits only.

| Split | Level | Count | Mean | Standard deviation | Minimum | Median | Maximum |
|---|---|---:|---:|---:|---:|---:|---:|
| `train` | Segment | 30,157 | 0.845203 | 0.055993 | 0.450741 | 0.853010 | 0.964074 |
| `val` | Segment | 4,196 | 0.802294 | 0.078412 | 0.423428 | 0.815015 | 0.956485 |
| `train` | Video | 3,870 | 0.867958 | 0.052752 | 0.601240 | 0.875684 | 0.968607 |
| `val` | Video | 570 | 0.828697 | 0.073637 | 0.429052 | 0.839161 | 0.952904 |

The notebook retained 34,353 segment-agreement records and 4,440 video-agreement records. The maximum difference between retained and independently recomputed segment cosine similarity was approximately `3.29e-7`. No teacher-agreement values or embedding-health diagnostics were generated for the test split.

Video-level mean teacher agreement was higher than segment-level agreement for both authorized splits. This is consistent with aggregation reducing segment-specific variation, but it does not independently establish greater semantic correctness.

### 6.4 Reconstruction Diagnostics

| Split | Metric | Count | Mean | Standard deviation | Minimum | Median | Maximum |
|---|---|---:|---:|---:|---:|---:|---:|
| `train` | Reconstruction MSE | 30,157 | 0.016863 | 0.007692 | 0.000704 | 0.015885 | 0.061922 |
| `train` | Reconstruction MAE | 30,157 | 0.092246 | 0.023880 | 0.018902 | 0.091089 | 0.199387 |
| `train` | Reconstruction PSNR | 30,157 | 18.225910 dB | 2.191560 | 12.081560 dB | 17.989996 dB | 31.523811 dB |
| `val` | Reconstruction MSE | 4,196 | 0.017593 | 0.008452 | 0.000784 | 0.016263 | 0.063903 |
| `val` | Reconstruction MAE | 4,196 | 0.094357 | 0.025306 | 0.022168 | 0.092686 | 0.205775 |
| `val` | Reconstruction PSNR | 4,196 | 18.084205 dB | 2.290867 | 11.944778 dB | 17.888002 dB | 31.054512 dB |

The close training and validation reconstruction summaries support stable reconstruction behavior for the selected model. They do not establish semantic recognition or downstream VideoQA performance.

### 6.5 Embedding Health

Embedding-health diagnostics covered the segment and video levels for both representation families on the authorized training and validation splits, producing eight diagnostic records.

- All latent and semantic values were finite.
- No zero-norm vectors were present.
- All normalized semantic vectors had mean norm 1.0.
- No zero-variance or near-zero-variance dimensions were detected.
- The 256-dimensional latent family remained unnormalized by design.
- The 512-dimensional semantic family satisfied the configured unit-norm tolerance.

These checks provide evidence against obvious numerical corruption or complete embedding collapse. Independent semantic evaluation remains assigned to Notebook 26.

### 6.6 Interpretation Boundaries

- Internal latent and semantic representations remain separate feature families.
- Teacher agreement measures imitation of the frozen CLIP target, not independent semantic correctness.
- Reconstruction quality measures retained visual detail, not question-answer performance.
- Mean temporal and video aggregation do not explicitly model frame or segment order.
- Test representations were generated, but test diagnostics were withheld.
- Semantic-recognition evaluation belongs to Notebook 26.
- Representation-based VideoQA belongs to Notebook 27.

### 6.7 Downstream Readiness

| Downstream notebook | Ready | Primary representation | Levels | Dimensions | Relevant artifact count |
|---|---:|---|---|---|---:|
| Notebook 26 — Semantic Recognition Evaluation | Yes | Student semantic | Segment and video | 512 | 6 |
| Notebook 27 — Representation VideoQA | Yes | Configured latent or semantic | Video | 256 or 512 | 6 |

The complete, promoted full-dataset artifacts—not the earlier development outputs—are the authoritative Notebook 26 and Notebook 27 inputs.

## 7. Generated Artifacts

The retained full run saved, reloaded, and verified 17 local artifacts under:

```text
/content/videoqa-part2/outputs/student_representations/
  teacher_guided_student_full/full/
```

The verified artifacts were promoted to:

```text
/content/drive/MyDrive/VideoQA_Part2/representations/student/
  teacher_guided_student_full/full/
```

| Artifact | Purpose | Location |
|---|---|---|
| `student_segment_latent_representations.csv` | One 256-dimensional internal latent representation per segment. | `representations/` |
| `student_video_latent_representations.csv` | One aggregated 256-dimensional internal latent representation per video. | `representations/` |
| `student_segment_semantic_representations.csv` | One normalized 512-dimensional semantic representation per segment. | `representations/` |
| `student_video_semantic_representations.csv` | One normalized aggregated 512-dimensional semantic representation per video. | `representations/` |
| `student_segment_inference_metrics.csv` | Segment reconstruction metrics, diagnostic authorization flags, and permitted teacher agreement. | `reports/` |
| `student_embedding_health_diagnostics.csv` | Norm, variance, near-zero, and constant-dimension diagnostics. | `reports/` |
| `student_segment_teacher_agreement.csv` | Authorized segment-level student-to-teacher agreement records. | `reports/` |
| `student_video_teacher_agreement.csv` | Authorized video-level student-to-teacher agreement records. | `reports/` |
| `student_teacher_agreement_summary.csv` | Split-level teacher-agreement summary. | `reports/` |
| `student_reconstruction_diagnostics_summary.csv` | Split-level reconstruction-quality summary. | `reports/` |
| `student_representation_shard_manifest.csv` | Inference-shard identities, ranges, paths, status, and sizes. | `reports/` |
| `student_representation_validation.csv` | Machine-readable representation validation results. | `reports/` |
| `student_representation_summary.csv` | Run scope, counts, dimensions, diagnostics, promotion, and handoff summary. | `reports/` |
| `student_representation_configuration.json` | Active inference, architecture, aggregation, diagnostic, and storage configuration. | `reports/` |
| `student_representation_fingerprints.json` | Source, model, inventory, configuration, schema, and output fingerprints. | `reports/` |
| `student_representation_schema.json` | Canonical metadata and embedding-column schemas for each representation family. | `reports/` |
| `student_representation_manifest.csv` | Verified paths, sizes, record counts, and SHA-256 checksums for the saved and promoted artifact set. | `reports/` |

The largest retained representation files were approximately 294.66 MB for segment semantic representations, 135.55 MB for segment latent representations, 38.97 MB for video semantic representations, and 18.05 MB for video latent representations. The optional `student_frame_latent_representations.pt` archive was disabled and is not part of the 17-artifact set.

Every promoted file matched the expected local size and SHA-256 checksum. Notebook 26 consumes the validated semantic artifacts. Notebook 27 consumes an explicitly configured video-level latent or semantic representation and must not infer the representation family solely from its dimensionality.
