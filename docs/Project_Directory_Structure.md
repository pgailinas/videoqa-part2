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
4. **Part 2 Artifact Storage** — the publicly readable Google Drive folder or an authorized mounted filesystem containing shared artifacts, experiment folders, checkpoints, representations, and evaluation results.

Temporary outputs reside in the active runtime. Reusable upstream artifacts reside in versioned shared sets, while each experiment has a uniquely identified folder containing its applicable producing stages.

The external Part 1 dataset archive is `PERSISTENT_ROOT/VideoQA_Project/NExT-QA/releases/NExTVideo_combined.zip`, outside the Part 2 project root. It is an immutable, read-only input; the configured public Hugging Face archive provides a fallback.

## GitHub Repository Structure

The GitHub repository is authoritative for implementation and documentation. The tables below describe its layout and storage roles; the [project home](index.md) introduces the research and documentation.

| Directory | Purpose |
|---|---|
| `datasets/` | Lightweight NExT-QA metadata, annotations, and the runtime video-cache location. Large archives are stored outside Git. |
| `docs/` | GitHub Pages content, notebook descriptions, standards, results, workflow diagrams, and the final IEEE-format paper. |
| `docs/paper/` | Final IEEE-format project paper. LaTeX sources and intermediate build files remain outside the repository. |
| `notebooks/` | Colab notebooks implementing the ordered Part 2 workflow. |
| `src/` | Shared configuration, schemas, validation utilities, path helpers, and reusable model or dataset code. |
| `README.md` | Repository overview and navigation entry point. |

Generated models, checkpoints, representation files, predictions, and large execution reports are excluded from Git. The finalized project paper is the deliberate exception and is retained at `docs/paper/ECE-551_Part2_VideoQA_Representation_Learning_and_Evaluation.pdf`.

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

Runtime artifacts may be deleted when the allocation or runtime ends. Retention is governed by [Output Validation and Promotion](#output-validation-and-promotion).

## Colab Artifact Access Modes

- `public_download` is the checked-in read-only mode. It clones GitHub anonymously and selectively stages each notebook's audited dependencies from public folder ID `1sA0qPwQeIMXXqJrMMIKTWOBN0_obuMRJ` beneath `/content/VideoQA_Part2`. Existing files are reused, canonical relative paths are preserved, and `ENABLE_GOOGLE_DRIVE_WRITES` must remain `False`.
- `mounted` preserves the existing Google Drive workflow. Colab mounts the current user's Drive and uses `/content/drive/MyDrive/VideoQA_Part2`; existing promotion gates continue to control writes.
- CARC retains its existing scratch and persistent filesystem paths and uses anonymous HTTPS for the public GitHub checkout.

The public artifact folder does not contain the external NExT-QA video archive. Notebooks that require source videos continue to reuse the configured read-only archive when available or use the existing public Hugging Face fallback, subject to the dataset terms.

## Persistent Project Structure

The Part 2 artifact root is `PERSISTENT_ROOT/VideoQA_Part2`. In checked-in Colab public-download mode, `PERSISTENT_ROOT=/content`, so selected dependencies retain their canonical paths beneath `/content/VideoQA_Part2`. In mounted Colab mode, it resolves to `/content/drive/MyDrive/VideoQA_Part2`. CARC uses the configured mounted filesystem root.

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
| `experiments/` | One uniquely identified folder per experiment, containing its applicable producing stages. |
| `experiment_registry.json` | Registry of assigned experiment IDs, labels, categories, paths, and status. |
| `experiment_manifest.json` | Experiment configuration, lineage, stage status, artifact references, checksums, and completion summaries. |
| `notebook_24_training/` | Student checkpoints, selected model, training history, validation reports, figures, and artifact manifest. |
| `notebook_25_representations/` | Model-specific representation shards, finalized representations, schemas, validation reports, and manifest. |
| `notebook_26_semantic_evaluation/` | Semantic-discrimination, retrieval, teacher-agreement, embedding-health, and comparison reports. |
| `notebook_27_videoqa/` | VideoQA predictions, learned task models when applicable, validation reports, and summaries. |
| `notebook_29_dog_cat_alignment/` | E010 candidate scores, prompt embeddings, review handoffs, visualizations, summaries, and checksum manifests. |

Stage responsibilities, including Notebook 28's read-only role, are defined under [Notebook Responsibilities](#notebook-responsibilities).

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
| Dog/cat alignment outputs | `experiments/E010_DogCatSemanticAlignment/notebook_29_dog_cat_alignment/` | Retains the validation-only concept-alignment analysis and review handoffs |

Shared-set compatibility and reuse are defined under [Shared Artifact Set Versioning](#shared-artifact-set-versioning).

## Shared Artifact Set Versioning

Notebooks 21–23 do not produce one permanent output for the entire project. They produce reusable artifact sets. A new set is required whenever an input or configuration change would alter the generated data. Failed or incomplete generation may be retried under the same configuration and set ID without overwriting completed canonical artifacts.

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

E010 is a diagnostic outlier rather than a canonical experiment. Notebook 29 writes `e010_dog_cat_run_manifest.json` inside `notebook_29_dog_cat_alignment/`; that stage-local record is the intended diagnostic manifest. E010 does not require a registry entry or root `experiment_manifest.json`.

### Notebook Responsibilities

| Notebooks | Responsibility |
|---|---|
| 21–23 | Produce and validate shared artifact sets, resolve shared-set paths, and update the applicable shared-set records. |
| 24–27 | Produce the applicable experiment stages, resolve paths from experiment identity and manifest, validate upstream fingerprints, and write outputs within their own local stage directories. |
| 28 | Discover eligible experiments through the registry, validate each applicable canonical handoff, and present comparisons. It creates no persistent output directory, writes no files, and updates no stage, manifest, registry, or lifecycle state. |
| 29 | Reuse verified E000 and E003 video representations for E010 validation scoring, persist its own analysis artifacts when authorized, and support FiftyOne-assisted manual review. |

Each experiment-producing stage updates only its own stage record using a staged, atomic manifest write. An experiment includes only the producing stages applicable to its condition; derived experiments retain verified references to their source artifacts.

### Output Validation and Promotion

Producing notebooks record artifact-relative paths, sizes, and SHA-256 checksums in their artifact manifests and validate outputs before promotion to the matching persistent shared-set or experiment-stage directory.

Promotion requires enabled controls and authorization for the active platform. Persistent Part 2 writes are restricted to `PERSISTENT_ROOT/VideoQA_Part2`. Under the current CARC policy, generated outputs remain in scratch; this structure does not authorize write-back to the persistent mirror or Google Drive.

Student representations record the exact selected-model fingerprint that produced them, and downstream evaluations retain that source lineage. Frozen-CLIP artifacts record the exact CLIP model revision and upstream artifact fingerprints.

### Artifact Lifecycle and Experiment Identity

Completed persistent output files are immutable. Registries and lifecycle manifests may receive controlled metadata and stage-status updates that preserve completed-output identity and provenance.

One experiment ID maps to one canonical folder, with no separate run IDs. Compatible checkpoint resumes continue the same experiment. A changed scientific condition or independently retained execution receives a new experiment ID and folder, following the [Experiment Naming Standard](Experiment_Naming_Standard.md).

## Experiment Registry

The registry is stored at `VideoQA_Part2/experiments/experiment_registry.json`. It is the concise discovery interface for experiment identity, category, path, and lifecycle state; detailed configuration, lineage, artifacts, and results remain in each experiment manifest and stage reports.

## Project Configuration

Shared paths, schemas, model constants, validation thresholds, filenames, and path helpers are centralized in:

```text
src/videoqa_part2_config.py
```

Notebook Step 0 contains choices expected to vary for the active workflow, such as data scope and promotion controls, plus experiment identity and objective where applicable.

The configuration module provides helpers that resolve:

- the experiment registry and experiment manifest;
- local and persistent experiment roots;
- Notebook 24–27 producing-stage directories and the E010 Notebook 29 analysis directory;
- checkpoint, model, representation, report, and manifest paths;
- shared Notebook 21–23 registry, set manifests, and versioned artifact paths.

Notebooks 21–29 use the shared-set and experiment-aware helpers appropriate to their workflows rather than constructing canonical source paths independently. Notebook 29 derives its E010 diagnostic output directory from the configured experiments storage root without registering a canonical experiment.

## Important Rules

- Use GitHub as the authority for code and documentation, Part 2 persistent storage for retained generated artifacts, and Hugging Face for public large-file distribution. See [Overview](#overview).
- Keep the external Part 1 dataset archive read-only. See [Overview](#overview).
- Keep shared sets separate from experiment artifacts. Reuse compatible, validated sets; version changed inputs or configurations. See [Shared Artifact Set Versioning](#shared-artifact-set-versioning).
- Assign one canonical folder per experiment ID, without separate run IDs; resume compatible checkpoints under the same identity. See [Artifact Lifecycle and Experiment Identity](#artifact-lifecycle-and-experiment-identity).
- Preserve completed output files and their provenance when updating lifecycle metadata. See [Artifact Lifecycle and Experiment Identity](#artifact-lifecycle-and-experiment-identity).
- Validate outputs, checksums, and model lineage before authorized promotion. CARC outputs currently remain in scratch. See [Output Validation and Promotion](#output-validation-and-promotion).
- Keep producing-stage responsibilities distinct from Notebook 28's read-only comparison role. See [Notebook Responsibilities](#notebook-responsibilities).
