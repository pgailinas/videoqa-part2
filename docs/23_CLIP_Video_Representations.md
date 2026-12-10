---
title: 23 CLIP Video Representations
parent: Notebooks
nav_order: 23
has_toc: false
---

# 23 CLIP Video Representations

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/23_CLIP_Video_Representations.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open 23 CLIP Video Representations in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

## 1. Purpose

Notebook 23 generates reusable, frozen CLIP vision representations for the NExT-QA video segments defined by Notebook 22. It uses the exact source videos and deterministic segment records produced by Notebook 22, resolves eight reproducible frame indices within each segment, and verifies that those frames are decodable before creating the final input inventory.

For each segment, the notebook encodes the resolved frames with the frozen CLIP vision encoder, normalizes the frame embeddings, mean-pools them into one segment embedding, and normalizes the pooled result. These segment-level `clip_video` representations are the primary frozen semantic teacher targets for student training.

The notebook also mean-pools the normalized segment embeddings belonging to each video and normalizes the result to create one explicitly labeled video-level representation per source video. These video-level representations support frozen-CLIP reference, retrieval, representation-based VideoQA, and hybrid CLIP-plus-autoencoder experiments.

CLIP representations are pretrained learned features. They provide supervisory targets and reference representations, but they are not independent semantic ground truth.

## 2. Scope and Dependencies

Notebook 23 implements:

- deterministic development-subset or full-dataset selection;
- exact alignment with Notebook 22 video and segment records;
- decodable frame-boundary verification and documented boundary correction;
- frozen CLIP vision inference;
- normalized frame-to-segment and segment-to-video pooling;
- resumable checkpoint generation;
- structural, numerical, alignment, provenance, and checkpoint validation;
- local artifact generation; and
- guarded, checksum-verified promotion of validated full-dataset artifacts to the configured persistent root.

It does not:

- train or fine-tune CLIP;
- train the student autoencoder or semantic head;
- use NExT-QA answer labels to generate vision representations;
- produce final VideoQA predictions or evaluation conclusions; or
- treat agreement with CLIP as proof of independent semantic correctness.

### 2.1 Relationship to Notebooks 21 and 22

Notebook 21 generates normalized CLIP text representations for NExT-QA question-answer candidates and controlled text prompts. Notebook 22 defines deterministic video segments, split assignments, timestamps, declared frame boundaries, and representative-frame metadata.

Notebook 23 consumes the Notebook 22 segment artifact and creates CLIP-compatible visual representations. It preserves the declared Notebook 22 segment boundary and separately records an effective decodable boundary when container metadata overstates the available trailing frames. The exact resolved frame indices persisted by Notebook 23 are the authoritative teacher inputs that the student pipeline must reproduce.

Notebook 23 does not consume Notebook 21 artifacts during representation generation. Later notebooks can compare Notebook 23 visual representations with Notebook 21 text representations, use the segment representations as teacher targets, or combine CLIP and student representations.

### 2.2 Experimental Boundaries

- The CLIP vision encoder is frozen and used only for inference.
- Changing the model, processor, frame count, sampling policy, boundary policy, Notebook 22 source metadata, pooling, or normalization creates a different representation condition and requires regeneration.
- Teacher-student comparisons require the exact resolved segment and frame alignment recorded by Notebook 23.
- Cached representations must not be reused with incompatible source metadata, input inventories, configurations, model revisions, or checkpoint versions.
- CLIP-derived supervision is not independent annotation ground truth.
- Video-level pooling discards temporal order; temporal claims require separate order-sensitive evidence.
- Test representations may be generated for a frozen evaluation pipeline, but test labels must not influence training, model selection, or configuration decisions.

## 3. Configuration

The shared Colab/CARC bootstrap and storage contract are documented in [Project Directory Structure](Project_Directory_Structure.md). Notebook-specific controls follow.

Colab Step 0 selects `ARTIFACT_ACCESS_MODE` and derives the exact public inputs from `SOURCE_SEGMENT_ARTIFACT_SET_ID`. The checked-in `public_download` mode clones the public GitHub repository anonymously and downloads only `shared/shared_artifact_registry.json`, the selected Notebook 22 `shared_artifact_manifest.json`, and the selected `training_metadata.csv` beneath `/content/VideoQA_Part2`. It does not mirror unrelated shared sets, experiments, transfers, or archived artifacts. The `mounted` mode retains the existing `/content/drive/MyDrive/VideoQA_Part2` path for authorized reads and writes. CARC retains its configured filesystem roots.

Shared settings are loaded from `src/videoqa_part2_config.py`; execution controls are defined in Step 0.

The checked-in public-access configuration selects Colab generation, restores the three audited Notebook 22 dependency files beneath `/content/VideoQA_Part2`, uses local checkpoints, and disables persistent writes and new-set creation. Generation remains supported in Colab and CARC; Colab promotion remains a separate explicit configuration. The retained E007 CARC execution evidence is unchanged.

The notebook has two explicit lifecycle modes:

| Setting | Purpose |
|---|---|
| `WORKFLOW_MODE` | Selects GPU-backed `generate` behavior or checksum-verified `promote` behavior. |
| `PROMOTION_SOURCE_DIR` | In promotion mode, identifies the transferred directory containing the four generated CSVs and `carc_generation_manifest.json`. |
| `SOURCE_SEGMENT_ARTIFACT_SET_ID` | Selects the immutable Notebook 22 input set. |
| `CLIP_VIDEO_ARTIFACT_SET_ID` | Selects the Notebook 23 destination set. |
| `PUBLIC_ARTIFACT_REQUIRED_RELATIVE_PATHS` | Derives the shared registry, source manifest, and segment-metadata paths for the selected Notebook 22 set. |
| `PUBLIC_ARTIFACT_DOWNLOAD_ESTIMATE_MINUTES` | Provides the selective-download first-run estimate. |
| `PUBLIC_ARTIFACT_PROGRESS_INTERVAL_SECONDS` | Sets the selective-download heartbeat interval. |

| Setting | Implemented configuration |
|---|---|
| Source segment artifact set | `SOURCE_SEGMENT_ARTIFACT_SET_ID` |
| Destination artifact set | `CLIP_VIDEO_ARTIFACT_SET_ID` |
| CLIP model | `openai/clip-vit-base-patch32` |
| Resolved model revision | Recorded in the generated set manifest |
| Representation source | `clip_video` |
| Representation scope | `aligned_segments_and_videos` |
| Embedding dimension | 512 |
| Frames per segment | 8 |
| Frame sampling | `uniform_bin_centers_within_segment` |
| Frame-boundary policy | `verify_max_requested_and_resample_within_decodable_bounds_v1` |
| Frame batch size | 16 |
| Segment pooling | mean, followed by unit normalization |
| Video pooling | mean, followed by unit normalization |
| Decode-error handling | fail on unresolved exact-frame decoding errors |
| Checkpoint interval | 100 newly encoded videos |
| Checkpoint compatibility version | 2 |
| Random seed | 42 |

Step 0 also controls `REQUIRE_CUDA`, `DEVELOPMENT_SUBSET_SIZE`, `GENERATE_FULL_DATASET`, `VERBOSE`, checkpoint enablement and resume, `CHECKPOINT_INTERVAL_VIDEOS`, `CHECKPOINT_STORAGE`, `ENABLE_GOOGLE_DRIVE_WRITES`, and `CREATE_NEW_ARTIFACT_SET`. The notebook validates the Notebook 22 set manifest and resolved inventory rather than relying on a directory label as proof of scope.

### 3.1 Dataset Scope

#### Development mode

Development mode reproducibly samples the configured number of unique videos from the evaluation split and retains every Notebook 22 segment belonging to those videos. It exercises restoration, frame-boundary verification, exact decoding, CLIP inference, pooling, checkpointing, validation, local saving, and downstream schema compatibility. Development artifacts remain local and cannot overwrite the shared full-dataset artifacts.

#### Full-dataset mode

Full-dataset mode processes every selected Notebook 22 record across the `train`, `val`, and `test` splits while preserving the original split labels. Persistent checkpoints and final artifact promotion are controlled separately. Promotion requires full mode, explicit authorization, successful representation validation, saved local artifacts, a saved summary, and a complete checkpoint.

Generating representations for a split does not authorize using that split for model training. Notebook 24 must train only on permitted training records; validation and test representations remain reserved for their defined evaluation roles.

### 3.2 Generation and Promotion Modes

In `generate` mode, the notebook performs CLIP inference, validation, local serialization, and checkpoint completion in Colab or CARC. For a validated full-dataset CARC run, Step 12 writes `carc_generation_manifest.json` beside the four CSV files. That transport manifest records the source and destination set identities, source-manifest and source-metadata fingerprints, representation configuration, checkpoint identity, artifact sizes, and artifact checksums. The implemented E007 path refuses direct persistent promotion from CARC generation mode.

In `promote` mode, Colab loads the selected Notebook 22 shared set, then Step 12 validates the transferred files against `carc_generation_manifest.json`. Promotion requires full scope, persistent-write authorization, new-set authorization, an absent destination set, exact artifact inventory and canonical relative paths, a complete source checkpoint, and matching sizes, checksums, set identities, and source fingerprints. It stages the four CSVs, atomically creates the immutable destination, writes its manifest, registers it, and verifies the promoted checksums. Promotion mode does not rerun CLIP inference.

The promotion workflow runs only notebook Steps 0, 1, and 12. Steps 2–11 and 13 belong to generation and reporting and must not be rerun merely to publish transferred artifacts.

### 3.3 Model Revision and Reproducibility

The notebook loads the CLIP model and matching processor by the configured Hugging Face model name without an explicit `revision` argument. It records the model configuration's resolved commit hash when available, or `unavailable` otherwise, and carries that value into representation provenance and checkpoint compatibility checks.

Recording the resolved model revision helps trace generated artifacts, but does not pin the model or processor for a later regeneration. Loading the same model name again can resolve to different upstream files if the repository changes. Reuse therefore depends on compatible recorded provenance and fingerprints, not on the model name alone.

## 4. Required Inputs

- CLIP vision model: `openai/clip-vit-base-patch32` and its matching image processor;
- NExT-QA videos: `NExTVideo_combined.zip`;
- segment metadata: `training_metadata.csv`;
- shared-set provenance: `shared_artifact_manifest.json` and `shared_artifact_registry.json`; and
- run configuration: `src/videoqa_part2_config.py` and Notebook Step 0.

Question-answer labels and Notebook 21 text embeddings are not required for generation. Split labels are retained for provenance and downstream split enforcement.

Generation additionally requires the source videos, CLIP model, and a CUDA-capable runtime when `REQUIRE_CUDA=True`. Promotion instead requires the transferred four CSVs and matching `carc_generation_manifest.json`; it does not require source-video restoration or CLIP inference.

## 5. Processing Workflow

<a href="images/workflows/23_CLIP_Video_Representations_workflow.png" target="_blank">
  <img src="images/workflows/23_CLIP_Video_Representations_workflow.png" width="800" alt="Notebook 23 CLIP video representation workflow">
</a>

### 5.1 Implemented Processing Workflow

1. Configure workflow mode, dataset scope, source and destination sets, CUDA use, checkpointing, resume behavior, checkpoint storage, and artifact authorization.
2. Prepare the execution environment and load the verified Notebook 22 shared set. In generation mode, restore or reuse the NExT-QA video cache; in promotion mode, validate the transferred source directory instead.
3. Define the aligned representation, deterministic sampling, boundary-resolution, pooling, checkpoint, and artifact policies.
4. Verify Python, PyTorch, CUDA, Transformers, OpenCV, Pillow, tqdm, and the required CLIP classes.
5. Select either all Notebook 22 segments or every segment belonging to a deterministic evaluation-split development sample.
6. Generate provisional uniform-bin-center frame assignments for every selected segment.
7. Probe the highest requested frame of every selected video. When direct seeking cannot confirm the exact frame, fall back to sequential decoding.
8. When sequential decoding establishes an earlier decodable endpoint, preserve the declared endpoint, reduce the effective endpoint, and recompute all eight uniform-bin-center indices for the affected segment.
9. Fingerprint the source metadata, selected segment identifiers, exact resolved input inventory, representation configuration, and checkpoint run.
10. Load the configured CLIP model and matching image processor, freeze every model parameter, and verify a normalized 512-dimensional image embedding.
11. Open each source video, decode every requested frame exactly, and refuse silent neighboring-frame substitution.
12. Generate normalized frame embeddings in batches, mean-pool the assigned frames into normalized segment embeddings, and checkpoint complete videos in resumable shards.
13. Mean-pool each video's ordered normalized segment embeddings and normalize the result to create one video-level representation.
14. Run the complete validation suite and stop before saving if any check fails.
15. Save, reload, and verify the segment representations, video representations, validation report, and summary locally.
16. Inspect reproducible samples and split-level coverage.
17. In full-dataset generation mode, write a transport manifest for the four verified local CSVs. In authorized promotion mode, validate the transferred inventory and fingerprints, stage the four artifacts beneath the persistent root, and atomically create the immutable shared set and registry entry.
18. Report the completed configuration, boundary resolution, checkpoint status, fingerprints, artifact sizes, promotion status, and downstream uses.

Items 3–16 and 18 describe the generation branch. The promotion branch executes only configuration, initialization, and item 17's transferred-artifact validation and publication behavior.

### 5.2 Representation Levels

#### Frame-level representations

Frame-level CLIP embeddings are generated under inference mode for the exact resolved frame indices. They are normalized and cached in memory while the corresponding video's segment representations are constructed. Notebook 23 does not persist a separate frame-level representation artifact.

#### Segment-level representations

Each segment representation is the normalized mean of its eight normalized CLIP frame embeddings. Segment records preserve their source identifiers, split, video path, temporal metadata, declared and effective frame boundaries, exact sampled indices, decode counts, boundary policy, pooling policy, CLIP model and resolved revision, and 512 `clip_video_###` values.

These records are the primary frozen CLIP teacher targets for segment-based student training.

#### Video-level representations

Each video representation is the normalized mean of the normalized segment representations belonging to that video in deterministic segment-index order. Video records preserve both `video` for downstream compatibility and `video_id` for Notebook 22 alignment, along with source-segment identifiers, frame-assignment counts, sampling and hierarchical pooling policies, CLIP provenance, and 512 `clip_video_###` values.

Video-level aggregates support reference, retrieval, representation-based VideoQA, and hybrid experiments. They are not substitutes for the aligned segment-level teacher targets.

### 5.3 Exact Frame Alignment and Boundary Resolution

Notebook 22 supplies declared segment and frame boundaries based on source metadata. Some MP4 containers report a frame count that is slightly larger than the number of frames OpenCV can actually decode.

Notebook 23 handles this condition before calculating the resolved input fingerprint:

1. It creates provisional bin-centered assignments from the declared bounds.
2. It directly probes the highest requested frame for each selected video.
3. If direct seeking cannot verify the exact index, it decodes sequentially to distinguish a seek limitation from an unavailable trailing frame.
4. If the stream ends early, it records the actual decodable frame count, reduces only the affected segment endpoint, and recomputes all eight frame indices within the effective range.
5. It preserves `declared_end_frame_idx`, records the effective `end_frame_idx`, marks `frame_boundary_adjusted`, and includes the correction in the resolved input and checkpoint fingerprints.
6. Step 6 still performs exact decoding of every requested frame and stops on any unresolved failure.

The policy does not silently clamp one failed index or substitute a neighboring frame. It deterministically resamples the complete affected segment so teacher and student inputs can remain aligned.

### 5.4 Checkpoint and Resume Behavior

Checkpointing is enabled by default. Complete videos are committed in shards after the configured number of newly encoded videos. A video is added to a shard only after every selected segment for that video has been encoded successfully.

The checkpoint manifest records the run identity, committed shards, completed videos and segments, timing, and completion status. Resume is allowed only when the source, resolved inputs, configuration, model revision, and checkpoint compatibility metadata match the active run.

Checkpoints are stored beneath the selected artifact set and dataset mode. Local checkpoint storage uses the active runtime root; the retained E007 CARC generation used scratch:

```text
<RUNTIME_ROOT>/videoqa-part2/outputs/shared/notebook_23_clip_video/<artifact_set_id>/checkpoints/<dataset_mode>/<checkpoint_run_sha256>/
```

When `CHECKPOINT_STORAGE="google_drive"` is explicitly authorized, the equivalent persistent checkpoint root is `<PERSISTENT_ROOT>/VideoQA_Part2/shared/notebook_23_clip_video/<artifact_set_id>/checkpoints/<dataset_mode>/`. Checkpoint shards are recovery data rather than promoted downstream representation artifacts. They may be archived or removed after final artifact promotion has been verified.

## 6. Validation

Step 8 validates:

- segment and video representation counts;
- complete identifier coverage and uniqueness;
- required segment and video provenance;
- numeric, finite, nonmissing 512-dimensional embeddings;
- segment and video unit norms within `1e-5`;
- representation levels, sources, model names, and resolved revision;
- eight unique, decoded frame assignments within every effective segment and video boundary;
- declared-versus-effective boundary consistency;
- boundary-policy and adjustment-flag consistency;
- exact agreement between resolved Step 4 inputs and generated segment provenance;
- adjusted-video, adjusted-segment, and removed-position totals;
- source-video path availability;
- the `video` and `video_id` alias relationship;
- exact segment-to-video aggregation provenance; and
- checkpoint manifest identity, coverage, and completion.

Structural validation establishes artifact integrity, not semantic correctness.

After all four retained CSVs are written, Notebook 23 reloads them and verifies their schemas, row counts, segment and video identifiers, numeric embeddings, JSON-serialized provenance lists, validation results, and summary metrics. Persistent promotion requires this serialized-artifact verification to pass.

Run-specific coverage, boundary-resolution counts, generation timing, artifact sizes, and checksums are maintained in [Results and Insights](Results_and_Insights.md). The notebook description retains the validation contract rather than one execution snapshot.

## 7. Generated Artifacts

Notebook 23 creates four retained artifacts under the local directory:

```text
<RUNTIME_ROOT>/videoqa-part2/outputs/shared/notebook_23_clip_video/<artifact_set_id>/
```

| Artifact | Purpose | Location |
|---|---|---|
| `clip_video_segment_representations.csv` | One aligned CLIP teacher representation per segment. | Local video output; promoted `representations/` |
| `clip_video_representations.csv` | One derived CLIP representation per video. | Local video output; promoted `representations/` |
| `clip_video_representation_validation.csv` | Complete structural, numerical, alignment, provenance, and checkpoint validation results. | Local video output; promoted `representations/` |
| `clip_video_representation_summary.csv` | Configuration, fingerprints, counts, timing, checkpoint, validation, and artifact summary. | Local video output; promoted `representations/` |
| `carc_generation_manifest.json` | Transport inventory, provenance fingerprints, sizes, and checksums for a validated full-dataset generation run. | Local output in full generation mode; consumed but not promoted in promotion mode |
| `shared_artifact_manifest.json` | Artifact-set identity, provenance, relative paths, sizes, and checksums. | Promoted artifact-set root only |
| `shared_artifact_registry.json` | Canonical registration of the completed immutable shared set. | Part 2 shared root for promoted sets only |

Validated full-dataset artifacts are promoted to the shared persistent directory only when full mode and explicit promotion are both enabled:

```text
<PERSISTENT_ROOT>/VideoQA_Part2/shared/notebook_23_clip_video/<artifact_set_id>/
```

Development runs retain the four CSV files locally and do not create a transport manifest. A validated full generation run also creates `carc_generation_manifest.json`. Promotion uses staging, verifies file sizes and SHA-256 checksums, writes `shared_artifact_manifest.json`, and registers the immutable set in `shared/shared_artifact_registry.json`. The implemented promotion path refuses to overwrite or re-register an existing destination set.

### 7.1 Downstream Uses

#### Teacher-guided student training

Notebook 24 uses the aligned segment-level CLIP representations as frozen semantic targets. CLIP parameters remain unchanged; gradients update only the student components defined by the active experiment. Student inputs must use the exact resolved segment frame indices persisted by Notebook 23.

#### Frozen-CLIP reference

The same artifacts support the frozen-CLIP reference condition, measuring CLIP performance and limitations on matched held-out data.

#### Semantic and retrieval diagnostics

Notebooks 25 and 26 may use these representations for teacher-student cosine agreement, positive-versus-negative separation, text-to-video and video-to-text retrieval, embedding-collapse checks, and controlled semantic discrimination. Teacher agreement must be reported separately from independent ground-truth accuracy.

#### Representation-based VideoQA

Notebook 27 may compare normalized CLIP video representations with Notebook 21 CLIP text representations using parameter-free cosine similarity. The configuration also permits CLIP video inputs to supervised fusion classifiers; those results must be labeled as supervised task adaptation.

#### Hybrid representations

The video-level CLIP artifacts can provide the CLIP component of hybrid CLIP-plus-autoencoder experiments. Any concatenation or fusion procedure must independently normalize and clearly identify its component representations.
