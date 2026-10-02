---
title: 23 CLIP Video Representations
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

> **Implementation status:** Complete. Notebook 23 generated, validated, and promoted full-dataset CLIP representations for all 5,440 NExT-QA videos and 41,231 Notebook 22 segments. The retained execution completed 45 validation checks without failure.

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
- guarded, checksum-verified promotion of validated full-dataset artifacts to Google Drive.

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

Shared settings are loaded from `src/videoqa_part2_config.py`; execution controls are defined in Step 0.

| Setting | Implemented configuration |
|---|---|
| Source segment experiment | `ae_seg6s_stride6_mlp_dev100` |
| CLIP model | `openai/clip-vit-base-patch32` |
| Resolved model revision in retained run | `3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268` |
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

The source experiment name is a legacy physical path inherited from the existing experiment convention. Despite the `dev100` suffix, the loaded Notebook 22 metadata contains the complete inventory of 41,231 segments and 5,440 videos. Notebook 23 fingerprints the source file and resolved input inventory rather than relying on that name as proof of scope.

### 3.1 Execution Modes

#### Development mode

Development mode reproducibly samples the configured number of unique videos from the evaluation split and retains every Notebook 22 segment belonging to those videos. It exercises restoration, frame-boundary verification, exact decoding, CLIP inference, pooling, checkpointing, validation, local saving, and downstream schema compatibility. Development artifacts remain local and cannot overwrite the shared full-dataset artifacts.

#### Full-dataset mode

Full-dataset mode processes every selected Notebook 22 record across the `train`, `val`, and `test` splits while preserving the original split labels. Persistent checkpoints and final artifact promotion are controlled separately. Promotion requires full mode, explicit authorization, successful representation validation, saved local artifacts, a saved summary, and a complete checkpoint.

Generating representations for a split does not authorize using that split for model training. Notebook 24 must train only on permitted training records; validation and test representations remain reserved for their defined evaluation roles.

### 3.2 Future Enhancement — Pin the CLIP Model Revision

The notebook loads the configured Hugging Face CLIP model by model name, records the resolved repository revision, preserves that revision in representation provenance, and rejects incompatible checkpoint data.

A future enhancement should configure and pin an explicit Hugging Face repository revision for both the CLIP model and its image processor. The pinned revision should be included explicitly in the representation-configuration fingerprint. This would guarantee that future regeneration uses exactly the same model weights and preprocessing files even if the upstream Hugging Face repository changes.

## 4. Required Inputs

- shared Part 2 configuration;
- validated Notebook 22 segment metadata;
- NExT-QA source videos referenced by the selected segment records;
- the selected development or full-dataset execution controls;
- the pretrained CLIP vision model and matching image processor; and
- the deterministic sampling, boundary-resolution, and pooling policies.

Question-answer labels and Notebook 21 text embeddings are not required for generation. Split labels are retained for provenance and downstream split enforcement.

## 5. Processing Workflow

<a href="images/workflows/23_CLIP_Video_Representations_workflow.png" target="_blank">
  <img src="images/workflows/23_CLIP_Video_Representations_workflow.png" width="800" alt="Notebook 23 CLIP video representation workflow">
</a>

### 5.1 Implemented Processing Workflow

1. Configure dataset scope, CUDA use, checkpointing, resume behavior, checkpoint storage, and artifact promotion.
2. Mount Google Drive, prepare the Colab environment, restore or reuse the NExT-QA video cache, and load Notebook 22 metadata.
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
15. Save the segment representations, video representations, validation report, and summary locally.
16. Inspect reproducible samples and split-level coverage.
17. For an explicitly authorized full-dataset run, stage all four artifacts in Google Drive, verify their sizes and SHA-256 checksums, replace the shared artifacts, and verify the promoted set.
18. Report the completed configuration, boundary resolution, checkpoint status, fingerprints, artifact sizes, promotion status, and downstream uses.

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

Development checkpoints may be stored locally. Persistent Google Drive checkpointing is recommended for full-dataset generation:

```text
VideoQA_Part2/checkpoints/notebook_23_clip_video_representations/<mode>/run_<fingerprint>/
```

Checkpoint shards are recovery data rather than downstream representation artifacts. Notebook 23 retains them after successful completion; they may be archived or removed after final artifact promotion has been verified.

## 6. Validation and Results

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

### 6.1 Retained Full-Dataset Execution

The retained full-dataset execution completed successfully with the following results.

#### Coverage

| Split | Videos | Segments | Frame assignments |
|---|---:|---:|---:|
| `train` | 3,870 | 30,157 | 241,256 |
| `val` | 570 | 4,196 | 33,568 |
| `test` | 1,000 | 6,878 | 55,024 |
| **Total** | **5,440** | **41,231** | **329,848** |

#### Boundary verification

- videos verified: 5,440;
- direct-seek verification: 5,402;
- sequential exact fallback: 0;
- sequential early boundaries found: 38;
- boundary-adjusted videos: 38;
- boundary-adjusted segments: 38; and
- overstated trailing frame positions removed: 208.

#### Generation and validation

- segment embeddings: 41,231;
- video embeddings: 5,440;
- embedding dimensions: 512;
- checkpoint interval: 100 videos;
- checkpoint shards: 55;
- checkpoint compatibility version: 2;
- videos encoded during the retained run: 5,440;
- videos resumed during the retained run: 0;
- generation time: 5,620.5 seconds, approximately 1 hour 33 minutes 41 seconds;
- validation checks: 45;
- validation checks passed: 45; and
- artifact promotion: successful.

#### Artifact sizes

| Artifact | Retained size |
|---|---:|
| `clip_video_segment_representations.csv` | 409.33 MB |
| `clip_video_representations.csv` | 58.93 MB |
| `clip_video_representation_summary.csv` | 3.52 KB |

The validation CSV is intentionally small relative to the representation datasets.

#### Reproducibility identifiers

| Identifier | SHA-256 |
|---|---|
| Source metadata | `96250321020b569fc13ded1d0e66c5d22dc8a951210158e80de3d5a1c0e23146` |
| Selected segments | `45c1ce5f7b36e9fb15a123674a8c17b3da9db64275a49c65841e170f33468cc4` |
| Resolved input inventory | `ba4f715da0ed2ead847d246c891bc1050522baede9be437df920e3527ecf2deb` |
| Representation configuration | `b534f319bf003f435db68904b1535d5bb4579aeeae17b3751a9a1736fa2ab253` |
| Checkpoint run | `c0cb094ad1677039b84462169d7b11364fc6863273f62e92728a537d01cbca96` |

The completed checkpoint was stored under:

```text
/content/drive/MyDrive/VideoQA_Part2/checkpoints/notebook_23_clip_video_representations/full/run_c0cb094ad1677039
```

## 7. Generated Artifacts

Notebook 23 creates four artifacts under the local directory:

```text
outputs/representations/clip/video/
```

| Artifact | Contents |
|---|---|
| `clip_video_segment_representations.csv` | One aligned CLIP teacher representation per segment |
| `clip_video_representations.csv` | One derived CLIP representation per video |
| `clip_video_representation_validation.csv` | Complete validation results |
| `clip_video_representation_summary.csv` | Configuration, fingerprints, counts, timing, checkpoint, validation, and artifact summary |

Validated full-dataset artifacts are promoted to the shared persistent directory only when full mode and explicit promotion are both enabled:

```text
/content/drive/MyDrive/VideoQA_Part2/representations/clip/video/
```

Promotion uses a run-specific staging directory, verifies file sizes and SHA-256 checksums before replacement, backs up existing shared artifacts, verifies the promoted set, and restores prior artifacts if replacement fails.

### 7.1 Downstream Uses

#### Teacher-guided student training

Notebook 24 will use the aligned segment-level CLIP representations as frozen semantic targets. CLIP parameters remain unchanged; gradients update only the student components defined by the active experiment. Student inputs must use the exact resolved segment frame indices persisted by Notebook 23.

#### Frozen-CLIP reference

The same artifacts support the frozen-CLIP reference condition, measuring CLIP performance and limitations on matched held-out data.

#### Semantic and retrieval diagnostics

Notebooks 25 and 26 may use these representations for teacher-student cosine agreement, positive-versus-negative separation, text-to-video and video-to-text retrieval, embedding-collapse checks, and controlled semantic discrimination. Teacher agreement must be reported separately from independent ground-truth accuracy.

#### Representation-based VideoQA

Notebook 27 may compare normalized CLIP video representations with Notebook 21 CLIP text representations using parameter-free cosine similarity. The configuration also permits CLIP video inputs to supervised fusion classifiers; those results must be labeled as supervised task adaptation.

#### Hybrid representations

The video-level CLIP artifacts can provide the CLIP component of hybrid CLIP-plus-autoencoder experiments. Any concatenation or fusion procedure must independently normalize and clearly identify its component representations.
