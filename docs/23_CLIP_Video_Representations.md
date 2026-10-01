---
title: 23 CLIP Video Representations
nav_order: 3
has_toc: false
---

# 23 CLIP Video Representations

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/23_CLIP_Video_Representations.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab" style="vertical-align: middle; margin-left: 8px;"/>
  </a>
</p>

> **Implementation status:** This page defines the expected Part 2 behavior for Notebook 23. The notebook implementation and generated artifacts must be validated against this specification before any run results are reported.

## Purpose

Notebook 23 will generate reusable, frozen CLIP vision representations for the exact NExT-QA video segments and frames used by the Part 2 student pipeline. It will consume the deterministic segment metadata produced by Notebook 22, sample a reproducible set of frames within each segment, encode those frames with the configured pretrained CLIP vision encoder, and preserve the provenance required to align every teacher representation with its source video, segment, and sampled frames.

The generated `clip_video` representations will support several downstream functions:

- semantic teacher targets for the student model in Notebook 24;
- the frozen-CLIP reference condition used to measure teacher performance and limitations;
- teacher–student agreement, retrieval, and embedding-quality diagnostics in Notebooks 25 and 26;
- parameter-free CLIP-video/CLIP-text similarity and supervised representation-based VideoQA evaluation in Notebook 27; and
- the CLIP component of hybrid CLIP-plus-autoencoder representation experiments.

CLIP representations are pretrained learned features. They provide supervisory targets and reference representations, but they are not independent semantic ground truth.

## Scope

Notebook 23 is responsible for frozen CLIP vision inference, exact frame and segment alignment, representation pooling, validation, provenance, and artifact generation.

It will not:

- train or fine-tune the CLIP model;
- train the student autoencoder or semantic head;
- use NExT-QA answer labels to generate vision representations;
- produce final VideoQA predictions or evaluation conclusions; or
- treat agreement with CLIP as proof of independent semantic correctness.

## Relationship to Notebooks 21 and 22

Notebook 21 generates normalized CLIP text representations for NExT-QA question-answer candidates and controlled text prompts. Notebook 22 defines deterministic video segments, split assignments, frame boundaries, and representative-frame metadata.

Notebook 23 will connect those artifact families by creating CLIP-compatible visual representations from the Notebook 22 segment definitions. Later notebooks can compare these visual representations with Notebook 21 text representations, use them as teacher targets, or combine them with student representations.

Notebook 23 must not independently redefine segment boundaries or silently use a different frame-sampling policy from the student pipeline.

## Notebook Configuration

Step 0 will define notebook-level controls for development-subset or full-dataset generation, deterministic subset size, accelerator requirements, verbose reporting, optional Google Drive writes, and safe resume or overwrite behavior.

Shared settings will come from `src/videoqa_part2_config.py`. The current defaults are:

| Setting | Current configuration |
|---|---|
| CLIP model | `openai/clip-vit-base-patch32` |
| Representation source | `clip_video` |
| Embedding dimension | 512 |
| Frame batch size | 16 |
| Pooling method | mean |
| Supported source extensions | `.mp4`, `.avi`, `.mov`, `.mkv` |
| Random seed | 42 |

The existing `CLIP_VIDEO_FRAMES_PER_VIDEO = 8` setting originated with whole-video sampling. The Part 2 implementation must make frame count and sampling scope explicit for segment-aligned generation. If the student consumes frames per segment, teacher and student processing must use the same segment records and exact sampled frame indices.

## Workflow Overview

The workflow diagram will be updated to reflect the final Notebook 23 implementation.

<a href="images/workflows/23_CLIP_Video_Representations_workflow.png" target="_blank">
  <img src="images/workflows/23_CLIP_Video_Representations_workflow.png" width="800" alt="Notebook 23 CLIP video representation workflow">
</a>

## Required Inputs

- shared Part 2 configuration;
- validated Notebook 22 segment metadata and its matching summary or manifest;
- restored NExT-QA source videos referenced by that metadata;
- frozen pretrained CLIP vision encoder and matching image processor;
- an explicit, deterministic frame-sampling policy; and
- the selected development or full-dataset scope.

Question-answer labels are not required for representation generation. Split labels are retained for provenance and downstream split enforcement.

## Expected Processing Workflow

1. Configure notebook execution controls.
2. Initialize the repository, runtime, and optional persistent storage.
3. Load the shared configuration and validated Notebook 22 segment metadata.
4. Select a deterministic development subset or the complete intended scope without mixing split roles.
5. Verify that each selected segment references an available, readable source video.
6. Define and record the exact frame-sampling policy used by both teacher and student processing.
7. Resolve sampled frame indices for every segment and verify them against segment and video bounds.
8. Load and freeze the configured CLIP vision encoder and image processor.
9. Generate frame-level CLIP image representations in batches under inference mode.
10. Normalize frame representations and pool them into normalized segment-level teacher representations.
11. Derive explicitly labeled video-level representations when required for reference, VideoQA, or hybrid experiments.
12. Validate dimensions, normalization, identifiers, alignment, split provenance, completeness, and finite values.
13. Save representations, provenance, and a machine-readable summary locally.
14. Promote only validated full-scope artifacts when persistent writes are enabled.
15. Display representative records and summarize the run without presenting CLIP agreement as independent correctness.

## Representation Levels

The implementation should distinguish representation granularity explicitly rather than treating all visual embeddings as interchangeable.

### Frame-level representations

Frame-level CLIP outputs are the direct frozen-encoder results for the exact sampled frames. They establish auditable alignment and support alternative pooling or temporal diagnostics. They may be retained in a compact cache or represented by a manifest plus a binary tensor format if CSV storage would be impractical.

### Segment-level representations

Segment-level representations are pooled from the exact frames assigned to one Notebook 22 segment. These are the primary semantic teacher targets for segment-based student training and teacher–student comparison.

### Video-level representations

Video-level representations are explicitly derived aggregates for the frozen-CLIP reference, retrieval, representation-based VideoQA, and hybrid experiments. Their aggregation policy and source-segment coverage must be recorded. A video-level vector must not be presented as an unpooled segment-level teacher target.

## Alignment and Provenance Requirements

Every persisted representation must retain or reference enough information to reconstruct its origin. Depending on representation level, this includes:

- representation identifier, level, and source (`clip_video`);
- CLIP model and processor configuration;
- dataset split and video identifier;
- source video path or stable source reference;
- Notebook 22 `segment_id` and segment index;
- segment timestamps and frame boundaries;
- exact sampled frame indices in deterministic order;
- requested and successfully decoded frame counts;
- sampling and pooling methods;
- embedding dimension and normalization method; and
- a configuration or artifact fingerprint sufficient to detect incompatible caches.

The notebook must fail or explicitly report an incomplete record when a required frame cannot be decoded. It must not silently substitute different frames in a way that breaks teacher/student alignment.

## Expected Validation

Before promotion, Notebook 23 should validate:

- required input and provenance fields;
- unique identifiers at each representation level;
- one expected segment-level representation per selected segment;
- complete coverage of the selected videos and segments;
- agreement between recorded and decoded frame indices;
- sampled frames within segment and video bounds;
- valid, unambiguous split assignments;
- loaded projection dimension against the configured dimension;
- numeric, finite, nonmissing embedding values;
- unit-normalized persisted representations within a defined tolerance;
- explicit handling of short or partially decodable segments;
- pooling from only the frames assigned to the corresponding segment or video; and
- compatibility with the Notebook 22 metadata/configuration fingerprint.

Structural validation establishes artifact integrity, not semantic correctness.

## Expected Artifacts

The current shared configuration defines these primary paths:

- local representation dataset: `outputs/representations/clip/video/clip_video_representations.csv`
- local summary: `outputs/representations/clip/video/clip_video_representation_summary.csv`
- persistent representation dataset: `representations/clip/video/clip_video_representations.csv` beneath the Part 2 Drive root
- persistent summary: `representations/clip/video/clip_video_representation_summary.csv` beneath the Part 2 Drive root

The implementation must make the row granularity of `clip_video_representations.csv` explicit. If both segment-level targets and video-level aggregates are persisted, they should use unambiguous representation-level fields or separate artifacts. A frame manifest or non-CSV tensor cache may also be needed for efficient frame-level provenance; additional artifact names must be added to the shared configuration before use.

The summary should record dataset mode and splits, the source Notebook 22 artifact and fingerprint, model and processor, sampling and pooling configuration, selected video/segment/frame counts, representation counts by level, embedding dimensions, frame failures, validation results, runtime, throughput, and artifact locations.

## Execution Modes

### Development mode

Development mode should use a deterministic, split-aware subset to verify decoding, exact alignment, batching, pooling, validation, local writes, and downstream schema compatibility. It must not overwrite shared full-scope artifacts.

### Full-dataset mode

Full-dataset mode should process the intended segments and videos from all required splits while preserving original split labels. Shared persistent artifacts may be written only when validation passes and Drive writes are explicitly enabled.

Generating a representation for a split does not authorize using that split for model training. Notebook 24 must train only on permitted training records; validation and test representations remain reserved for their defined evaluation roles.

## Downstream Uses

### Teacher-guided student training

Notebook 24 will use aligned segment-level CLIP representations as frozen semantic targets. CLIP parameters remain unchanged; gradients update only the student components defined by the active experiment.

### Frozen-CLIP reference

The same cache supports the R0 reference condition, measuring CLIP performance and limitations on matched held-out data.

### Semantic and retrieval diagnostics

Notebooks 25 and 26 may use these representations for teacher–student cosine agreement, positive-versus-negative separation, text-to-video and video-to-text retrieval, embedding-collapse checks, and controlled semantic discrimination. Teacher agreement must be reported separately from independent ground-truth accuracy.

### Representation-based VideoQA

Notebook 27 may compare normalized CLIP video representations with Notebook 21 CLIP text representations using parameter-free cosine similarity. The configuration also permits CLIP video inputs to supervised fusion classifiers; those results must be labeled as supervised task adaptation.

### Hybrid representations

The configuration supports `hybrid_clip_autoencoder` representations by independently normalizing and concatenating CLIP and autoencoder video embeddings. Notebook 23 therefore supplies a reusable component for hybrid experiments as well as standalone CLIP baselines.

## Experimental Boundaries

- The CLIP vision encoder is frozen and used only for inference in this workflow.
- Changing the model, processor, frame sampling, segment policy, pooling, or normalization creates a different representation condition and requires a distinct cache or regeneration.
- Teacher and student comparisons require exact segment and frame alignment.
- Cached representations must not be reused with incompatible Notebook 22 metadata.
- CLIP-derived supervision is not independent annotation ground truth.
- Video-level pooling may discard temporal order; temporal claims require separate order-sensitive evidence.
- Test representations may be generated for a frozen evaluation pipeline, but test labels must not influence training, model selection, or configuration decisions.

## Documentation Status

This page describes expected behavior, not completed results. Dataset counts, representation counts, validation outcomes, artifact sizes, throughput, and export success should be added only after the Part 2 implementation has been executed and its evidence retained.

## Future Enhancement — Pin the CLIP Model Revision

The notebook currently loads the configured Hugging Face CLIP model by model name, records the resolved repository revision, preserves that revision in representation provenance, and rejects checkpoint data generated with a different resolved revision.

A future enhancement should configure and pin an explicit Hugging Face repository revision for both the CLIP model and its image processor. The pinned revision should also be included in the representation-configuration fingerprint. This would guarantee that future full-dataset regeneration uses exactly the same model weights and preprocessing files, even if the upstream Hugging Face repository changes.
