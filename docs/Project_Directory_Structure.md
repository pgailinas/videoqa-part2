---
title: Project Directory Structure
nav_order: 1
---

# Project Directory Structure

## Overview

The VideoQA Part 2 project uses four complementary storage roles:

1. **GitHub Repository** — version-controlled notebooks, source code, documentation, configuration, and lightweight dataset support files.
2. **Hugging Face Dataset Repository** — public archives used to restore large tutorial resources.
3. **Part 1 Persistent Dataset Source** — the immutable NExT-QA video archive used only as a read-only external input.
4. **Part 2 Persistent Project Storage** — shared artifacts, experiment folders, checkpoints, representations, and evaluation results beneath the selected platform's persistent root.

Temporary notebook outputs are written inside the active runtime. Persistent writes are restricted to the configured Part 2 persistent root. The only authorized Part 1 dependency is read-only access to `VideoQA_Project/NExT-QA/releases/NExTVideo_combined.zip` beneath that root; the configured public Hugging Face archive remains the fallback. Shared upstream artifacts are generated once per exact configuration, stored as versioned artifact sets, and reused by compatible experiments. Every controlled experiment receives one uniquely identified end-to-end folder.

## GitHub Repository Structure

The GitHub repository is authoritative for implementation and documentation. Its top-level layout is summarized in the repository [README](../README.md).

| Directory | Purpose |
|---|---|
| `datasets/` | Lightweight NExT-QA metadata, annotations, and the runtime video-cache location. Large archives are stored outside Git. |
| `docs/` | GitHub Pages content, notebook descriptions, standards, results, and workflow diagrams. |
| `notebooks/` | Colab notebooks implementing the ordered Part 2 workflow. |
| `src/` | Shared configuration, schemas, validation utilities, path helpers, and reusable model or dataset code. |
| `README.md` | Repository overview and navigation entry point. |

Generated models, checkpoints, representation files, predictions, and large reports are excluded from Git.

## Runtime Structure

The notebook-managed repository uses `RUNTIME_ROOT/videoqa-part2`. In Colab, `RUNTIME_ROOT` defaults to `/content`; on CARC it points to configured scratch storage. Runtime outputs are temporary and mirror the persistent structure:

```text
RUNTIME_ROOT/videoqa-part2/
├── datasets/
│   └── NExT-QA/videos/
└── outputs/
    ├── shared/<producer>/<artifact_set_id>/
    └── experiments/<experiment_name>/<stage>/
```

Runtime artifacts may be deleted when the allocation or runtime ends. A notebook must verify all files before promotion to persistent storage.

## Persistent Project Structure

The persistent Part 2 root is `PERSISTENT_ROOT/VideoQA_Part2`; in Colab this normally resolves beneath `/content/drive/MyDrive`.

```text
VideoQA_Part2/
├── shared/
│   ├── shared_artifact_registry.json
│   └── <producer>/<artifact_set_id>/
│       ├── shared_artifact_manifest.json
│       └── <artifacts and reports>/
├── experiments/
│   ├── experiment_registry.json
│   └── <experiment_name>/
│       ├── experiment_manifest.json
│       └── <applicable producing stages>/
├── archive/
└── development/
```

### Persistent Storage Directory Purposes

| Directory | Purpose |
|---|---|
| `archive/` | Recoverable noncanonical historical material retained outside active experiment folders. |
| `development/` | Development artifacts retained outside formal experiments. |
| `shared/` | Versioned Notebook 21–23 artifact sets that may be reused by compatible experiments. |
| `shared_artifact_registry.json` | Registry of shared artifact-set IDs, producing notebooks, configuration fingerprints, manifests, and status. |
| `experiments/` | One immutable, uniquely identified folder for each end-to-end experiment. |
| `experiment_registry.json` | Registry of assigned experiment IDs, labels, categories, paths, and status. |
| `experiment_manifest.json` | Experiment configuration, lineage, stage status, artifact references, checksums, and completion summaries. |
| `notebook_24_training/` | Student checkpoints, selected model, training history, validation reports, figures, and artifact manifest. |
| `notebook_25_representations/` | Model-specific representation shards, finalized representations, schemas, validation reports, and manifest. |
| `notebook_26_semantic_evaluation/` | Semantic-discrimination, retrieval, teacher-agreement, embedding-health, and comparison reports. |
| `notebook_27_videoqa/` | VideoQA predictions, learned task models when applicable, validation reports, and summaries. |

Notebook 28 has no persistent output directory. It discovers eligible experiment manifests, reads canonical handoffs, and presents comparisons without writing files or finalizing lifecycle state.

Canonical artifact identity includes the complete experiment and stage path, so the same stable basename may appear under multiple experiments. Copies exported into a flat directory must use the portable prefix convention in [Experiment Naming Standard](Experiment_Naming_Standard.md), for example `E001_N27_representation_videoqa_metrics.csv`. Export prefixes do not change the canonical filenames referenced by manifests.

## Shared and Experiment-Specific Artifacts

| Artifact class | Storage | Reason |
|---|---|---|
| NExT-QA video archive | Read-only Part 1 source or public Hugging Face fallback; temporary runtime copy and extracted cache | External dataset restoration rather than a Part 2 artifact |
| CLIP question-answer representations | `shared/notebook_21_clip_text/<artifact_set_id>/` | Reused when the model, text template, tokenizer, and annotation configuration match |
| Segment metadata | `shared/notebook_22_segments/<artifact_set_id>/` | Reused when the dataset version and segmentation policy match |
| CLIP video teacher representations | `shared/notebook_23_clip_video/<artifact_set_id>/` | Reused when the source segment set, vision model, preprocessing, and frame-sampling policy match |
| Student checkpoints and selected model | `experiments/<experiment>/notebook_24_training/` | Produced by one experiment configuration |
| Student representations | `experiments/<experiment>/notebook_25_representations/` | Must remain tied to the exact selected-model fingerprint |
| Semantic evaluation | `experiments/<experiment>/notebook_26_semantic_evaluation/` | Measures one experiment's representations |
| VideoQA outputs | `experiments/<experiment>/notebook_27_videoqa/` | Measures one experiment under the configured task protocol |

Shared artifacts remain immutable and fingerprinted. An experiment manifest records the exact shared artifact-set IDs and manifest checksums it consumes.

## Shared Artifact Set Versioning

Notebooks 21–23 do not produce one permanent output for the entire project. They produce reusable artifact sets. A new set is required whenever an input or configuration change would alter the generated data.

| Notebook | Create a new artifact set when... |
|---|---|
| **21** | The CLIP model revision, tokenizer, question-answer text template, answer formatting, or annotation version changes. |
| **22** | The dataset version, segment duration, stride, minimum duration, or segmentation policy changes. |
| **23** | The source Notebook 22 set, CLIP vision model, preprocessing, frames per segment, or frame-sampling policy changes. |

Artifact-set IDs are assigned sequentially within the producing notebook directory:

```text
shared/notebook_23_clip_video/
├── set_001/
└── set_002/
```

Each `shared_artifact_manifest.json` records:

- artifact-set ID and producing notebook;
- source artifact-set IDs and manifest checksums;
- complete configuration fingerprint;
- output paths, sizes, and SHA-256 checksums;
- schema version and record counts; and
- completion status and timestamps.

Experiment manifests reference shared sets by artifact-set ID and manifest checksum. The set ID is a directory identifier, not a substitute for the configuration fingerprint; reuse requires validating both the manifest and checksum against the active experiment.

## Experiment Folder Requirements

Every canonical experiment folder must contain `experiment_manifest.json`. The manifest records:

- experiment ID, short label, display name, category, objective, and status;
- the controlled experimental changes;
- configuration and shared-input fingerprints;
- shared artifact-set IDs and manifest checksums;
- stage status and completion summaries;
- selected-model and representation fingerprints;
- stage artifact-manifest paths;
- timestamps and runtime information retained by the notebooks.

Every notebook stage:

1. resolves its paths from the experiment ID and manifest;
2. validates upstream fingerprints before execution;
3. writes only inside its local stage directory;
4. saves an artifact manifest containing relative paths, sizes, and SHA-256 checksums;
5. promotes only validated outputs to the matching persistent stage directory; and
6. updates only its own stage record in the experiment manifest using a staged, atomic write.

Completed persistent artifacts are immutable. A changed scientific condition or independently retained execution receives a new experiment ID and folder.

## Experiment Registry

The registry is stored at `VideoQA_Part2/experiments/experiment_registry.json`. It is the concise discovery interface for experiment identity, category, path, and lifecycle state; detailed configuration, lineage, artifacts, and results remain in each experiment manifest and stage reports.

## Project Configuration

Shared paths, schemas, model constants, validation thresholds, filenames, and path helpers are centralized in:

```text
src/videoqa_part2_config.py
```

Notebook Step 0 contains only run-specific choices expected to vary between experiments, including the experiment ID, label, data scope, objective, and promotion controls.

The configuration module provides helpers that resolve:

- the experiment registry and experiment manifest;
- local and persistent experiment roots;
- Notebook 24–27 producing-stage directories;
- checkpoint, model, representation, report, and manifest paths;
- shared Notebook 21–23 registry, set manifests, and versioned artifact paths.

Notebooks 21–28 use these shared-set and experiment-aware helpers rather than constructing canonical paths independently.

## Important Rules

- GitHub is authoritative for code and documentation.
- The Part 1 NExT-QA archive is an immutable, read-only external dataset input.
- Part 2 persistent storage is authoritative for generated artifacts retained beyond a runtime.
- Hugging Face is used for public large-file distribution.
- Shared artifact sets and experiment-specific artifacts remain separate.
- Notebooks 21–23 generate a new shared set only when their exact inputs or configuration change.
- Compatible experiments reuse validated shared sets by artifact-set ID and manifest checksum.
- One experiment ID maps to one canonical experiment folder.
- There are no separate run IDs.
- Compatible checkpoint resumes continue the same experiment.
- Completed persistent artifacts are immutable.
- Every promoted artifact is recorded with a relative path, size, and SHA-256 checksum.
- Representation and evaluation artifacts must identify the exact selected-model fingerprint that produced them.
- Notebook 28 discovers experiments through the registry, validates each applicable handoff, and performs its comparison without persistent writes.
