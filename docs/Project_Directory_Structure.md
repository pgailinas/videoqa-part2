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

This document defines the active directory structure. The October 2026 migration inventoried 231 included files, copied them into the canonical structure, and independently verified their sizes and SHA-256 checksums. The pre-migration tree remains a temporary rollback source until configuration and notebook execution checks are complete.

## GitHub Repository Structure

The GitHub repository is the authoritative source for the project implementation.

```text
videoqa-part2/
├── datasets/
│   └── NExT-QA/
│       ├── metadata/
│       ├── questions/
│       └── videos/
├── docs/
│   ├── index.md
│   ├── Experiments.md
│   ├── Notebooks.md
│   ├── Experiment_Roadmap.md
│   ├── Project_Directory_Structure.md
│   ├── Experiment_Naming_Standard.md
│   ├── Experiment_Documentation_Standard.md
│   ├── Notebook_Documentation_Standard.md
│   ├── Results_and_Insights.md
│   ├── E000_CLIPBaseline.md
│   ├── ...
│   ├── E009_QuestionConditionedTemporalAttention.md
│   ├── 21_CLIP_Text_Representations.md
│   ├── 22_Prepare_Video_Segments.md
│   ├── 23_CLIP_Video_Representations.md
│   ├── 24_Train_Teacher-Student_Autoencoder.md
│   ├── 25_Validate_Student_Representations.md
│   ├── 26_Semantic_Recognition_Evaluation.md
│   ├── 27_Representation_VideoQA.md
│   ├── 28_Analyze_Results.md
│   └── images/
│       └── workflows/
│           ├── *.png
│           └── code/
│               └── *.mmd
├── notebooks/
│   ├── 21_CLIP_Text_Representations.ipynb
│   ├── 22_Prepare_Video_Segments.ipynb
│   ├── 23_CLIP_Video_Representations.ipynb
│   ├── 24_Train_Teacher-Student_Autoencoder.ipynb
│   ├── 25_Validate_Student_Representations.ipynb
│   ├── 26_Semantic_Recognition_Evaluation.ipynb
│   ├── 27_Representation_VideoQA.ipynb
│   └── 28_Analyze_Results.ipynb
├── src/
│   ├── __init__.py
│   ├── videoqa_part2_config.py
│   └── shared project modules
├── README.md
└── requirements.txt
```

Notebooks and documentation that have not yet been implemented are shown as target locations.

### GitHub Directory Purposes

| Directory | Purpose |
|---|---|
| `datasets/` | Lightweight NExT-QA metadata, annotations, and the runtime video-cache location. Large archives are stored outside Git. |
| `docs/` | GitHub Pages content, notebook descriptions, standards, results, and workflow diagrams. |
| `notebooks/` | Colab notebooks implementing the ordered Part 2 workflow. |
| `src/` | Shared configuration, schemas, validation utilities, path helpers, and reusable model or dataset code. |
| `README.md` | Repository overview and navigation entry point. |

Generated models, checkpoints, representation files, predictions, and large reports are excluded from Git.

## Runtime Structure

The notebook-managed repository uses `RUNTIME_ROOT/videoqa-part2`. In Colab, `RUNTIME_ROOT` defaults to `/content`; on CARC it points to the configured scratch location. Runtime outputs are temporary and mirror the persistent structure where practical. The tree below shows the Colab default.

```text
/content/videoqa-part2/
├── datasets/
│   └── NExT-QA/
│       └── videos/
└── outputs/
    ├── shared/
    │   ├── notebook_21_clip_text/
    │   │   └── set_001/
    │   ├── notebook_22_segments/
    │   │   └── set_001/
    │   └── notebook_23_clip_video/
    │       └── set_001/
    ├── experiments/
    │   ├── E000_CLIPBaseline/
    │   │   ├── experiment_manifest.json
    │   │   └── notebook_27_videoqa/
    │   ├── E001_SemanticSelection/
    │   │   ├── experiment_manifest.json
    │   │   ├── notebook_24_training/
    │   │   ├── notebook_25_representations/
    │   │   ├── notebook_26_semantic_evaluation/
    │   │   └── notebook_27_videoqa/
    │   └── E002_StudentLatent/
    │       ├── experiment_manifest.json
    │       └── notebook_27_videoqa/
    ├── E003_TotalLossSelection/
    │   ├── experiment_manifest.json
    │   ├── notebook_25_representations/
    │   ├── notebook_26_semantic_evaluation/
    │   └── notebook_27_videoqa/
    └── E004_SemanticOnly/
        ├── experiment_manifest.json
        ├── notebook_24_training/
        ├── notebook_25_representations/
        ├── notebook_26_semantic_evaluation/
        └── notebook_27_videoqa/
```

Runtime artifacts may be deleted when the allocation or runtime ends. A notebook must verify all files before promotion to persistent storage.

## Persistent Project Structure

The persistent Part 2 root is `PERSISTENT_ROOT/VideoQA_Part2`. In Colab, the default resolves to:

```text
/content/drive/MyDrive/VideoQA_Part2
```

### Target Persistent Structure

```text
VideoQA_Part2/
├── shared/
│   ├── shared_artifact_registry.json
│   ├── notebook_21_clip_text/
│   │   └── set_001/
│   │       ├── shared_artifact_manifest.json
│   │       ├── representations/
│   │       └── reports/
│   ├── notebook_22_segments/
│   │   └── set_001/
│   │       ├── shared_artifact_manifest.json
│   │       ├── metadata/
│   │       └── reports/
│   └── notebook_23_clip_video/
│       └── set_001/
│           ├── shared_artifact_manifest.json
│           ├── representations/
│           └── reports/
├── experiments/
│   ├── experiment_registry.json
│   ├── E000_CLIPBaseline/
│   │   ├── experiment_manifest.json
│   │   └── notebook_27_videoqa/
│   │       ├── representation_videoqa_configuration.json
│   │       ├── representation_videoqa_manifest.csv
│   │       ├── representation_videoqa_metrics.csv
│   │       ├── representation_videoqa_model.pt
│   │       ├── representation_videoqa_predictions.csv
│   │       ├── representation_videoqa_summary.csv
│   │       └── representation_videoqa_validation.csv
│   ├── E001_SemanticSelection/
│   │   ├── experiment_manifest.json
│   │   ├── notebook_24_training/
│   │   │   ├── checkpoints/
│   │   │   │   ├── latest_checkpoint.pt
│   │   │   │   ├── best_checkpoint.pt
│   │   │   │   └── epoch_checkpoints/
│   │   │   └── artifacts/
│   │   │       ├── models/
│   │   │       ├── reports/
│   │   │       └── reconstructions/
│   │   ├── notebook_25_representations/
│   │   │   ├── shards/
│   │   │   ├── representations/
│   │   │   └── reports/
│   │   ├── notebook_26_semantic_evaluation/
│   │   │   └── reports/
│   │   └── notebook_27_videoqa/
│   │       ├── representation_videoqa_configuration.json
│   │       ├── representation_videoqa_manifest.csv
│   │       ├── representation_videoqa_metrics.csv
│   │       ├── representation_videoqa_model.pt
│   │       ├── representation_videoqa_predictions.csv
│   │       ├── representation_videoqa_summary.csv
│   │       └── representation_videoqa_validation.csv
│   ├── E002_StudentLatent/
│       ├── experiment_manifest.json
│       └── notebook_27_videoqa/
│           ├── representation_videoqa_configuration.json
│           ├── representation_videoqa_manifest.csv
│           ├── representation_videoqa_metrics.csv
│           ├── representation_videoqa_model.pt
│           ├── representation_videoqa_predictions.csv
│           ├── representation_videoqa_summary.csv
│           └── representation_videoqa_validation.csv
│   ├── E003_TotalLossSelection/
│   │   ├── experiment_manifest.json
│   │   ├── notebook_25_representations/
│   │   ├── notebook_26_semantic_evaluation/
│   │   └── notebook_27_videoqa/
│   └── E004_SemanticOnly/
│       ├── experiment_manifest.json
│       ├── notebook_24_training/
│       ├── notebook_25_representations/
│       ├── notebook_26_semantic_evaluation/
│       └── notebook_27_videoqa/
├── archive/
│   └── legacy_notebook_28_20261013T181310Z/
│       ├── metadata_before_migration/
│       ├── E000_CLIPBaseline_notebook_28_analysis/
│       └── E001_SemanticSelection_notebook_28_analysis/
└── development/
│   └── legacy_dev100/
```

### Persistent Storage Directory Purposes

| Directory | Purpose |
|---|---|
| `archive/legacy_notebook_28_<timestamp>/` | Recoverable noncanonical Notebook 28 outputs and pre-migration lifecycle metadata retained outside experiment folders. |
| `development/legacy_dev100/` | Verified historical development artifacts retained outside formal experiments. |
| `shared/` | Versioned Notebook 21–23 artifact sets that may be reused by compatible experiments. |
| `shared_artifact_registry.json` | Registry of shared artifact-set IDs, producing notebooks, configuration fingerprints, manifests, and status. |
| `experiments/` | One immutable, uniquely identified folder for each end-to-end experiment. |
| `experiment_registry.json` | Registry of assigned experiment IDs, labels, categories, paths, and status. |
| `experiment_manifest.json` | Experiment configuration, lineage, stage status, artifact references, checksums, and completion summaries. |
| `notebook_24_training/` | Student checkpoints, selected model, training history, validation reports, figures, and artifact manifest. |
| `notebook_25_representations/` | Model-specific representation shards, finalized representations, schemas, validation reports, and manifest. |
| `notebook_26_semantic_evaluation/` | Semantic-discrimination, retrieval, teacher-agreement, embedding-health, and comparison reports. |
| `notebook_27_videoqa/` | VideoQA predictions, learned task models when applicable, validation reports, and summaries. |

Notebook 28 has no persistent output directory. It discovers eligible experiment manifests, reads the canonical Notebook 26 and 27 handoffs, and presents comparisons without writing files or finalizing lifecycle state. Historical `notebook_28_analysis/` directories produced by an earlier implementation were moved to the noncanonical `archive/` tree and removed from the experiment folders.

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

An experiment references shared sets explicitly:

```json
{
  "shared_inputs": {
    "clip_text": {
      "artifact_set_id": "set_001",
      "manifest_sha256": "..."
    },
    "segments": {
      "artifact_set_id": "set_001",
      "manifest_sha256": "..."
    },
    "clip_video": {
      "artifact_set_id": "set_001",
      "manifest_sha256": "..."
    }
  }
}
```

The set ID is a directory identifier, not a substitute for the configuration fingerprint. A notebook may reuse a set only after validating its manifest and checksum against the active experiment.

## Experiment Folder Requirements

Every canonical experiment folder must contain `experiment_manifest.json`. The manifest records:

- experiment ID, short label, display name, category, objective, and status;
- the controlled experimental changes;
- configuration and shared-input fingerprints;
- shared artifact-set IDs and manifest checksums;
- stage status and completion summaries;
- selected-model and representation fingerprints;
- stage artifact-manifest paths;
- legacy artifact paths when applicable; and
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

The registry is stored at:

```text
VideoQA_Part2/experiments/experiment_registry.json
```

It provides the discovery interface for Notebook 28 and contains only concise experiment-level information:

```json
{
  "schema_version": 1,
  "experiments": [
    {
      "experiment_id": "E000",
      "short_label": "CLIPBaseline",
      "category": "baseline",
      "path": "E000_CLIPBaseline",
      "status": "complete"
    },
    {
      "experiment_id": "E001",
      "short_label": "SemanticSelection",
      "category": "loss_selection",
      "path": "E001_SemanticSelection",
      "status": "complete"
    },
    {
      "experiment_id": "E002",
      "short_label": "StudentLatent",
      "category": "representation_ablation",
      "path": "E002_StudentLatent",
      "status": "complete"
    }
  ]
}
```

Detailed configuration, artifacts, and results remain in each experiment's manifest and stage reports.

`E002_StudentLatent` is intentionally smaller than E001. It owns its Notebook 27 artifacts while its manifest records verified lineage to E001's immutable Notebook 25 latent representation. It does not duplicate the source representation or create artificial Notebook 24–26 output directories.

## Notebook Artifact Flow

| Notebook | Primary outputs | Storage | Used by |
|---|---|---|---|
| **21** | Versioned CLIP question-answer representations and validation reports | Shared artifact set | Notebooks 24, 26, and 27 |
| **22** | Versioned segment metadata, split inventory, and provenance | Shared artifact set | Notebooks 23–25 |
| **23** | Versioned frame assignments and CLIP segment/video teacher representations | Shared artifact set | Notebooks 24–26 |
| **24** | Retained checkpoints, selected student model, training history, and selection reports | Experiment | Notebook 25 |
| **25** | Student latent and semantic representations at segment and video levels | Experiment | Notebooks 26 and 27 |
| **26** | Semantic discrimination, retrieval, geometry, and teacher-agreement reports | Experiment | Notebook 28 |
| **27** | VideoQA predictions, metrics, and optional task-model artifacts | Experiment | Notebook 28 |
| **28** | Read-only per-method metrics, paired comparisons, errors, and presentation figures | None; displayed in the notebook | Project report and matched-condition interpretation |

## Relationship Between Storage Locations

| GitHub Repository | Hugging Face Dataset Repository | Part 1 Read-Only Dataset Source | Part 2 Persistent Storage |
|---|---|---|---|
| Version-controlled notebooks | Public tutorial archives | Immutable NExT-QA video archive | Shared upstream artifacts |
| Shared Python modules | NExT-QA video archive fallback | — | Experiment manifests and registry |
| Dataset metadata and annotations | Project restoration archive | — | Checkpoints and selected models |
| Documentation and diagrams | Anonymous public downloads | — | Student representations |
| Configuration and path helpers | Large-file distribution | — | Semantic and VideoQA results |
| Source history | — | — | — |

Notebooks connect these storage roles. They execute version-controlled code from GitHub, restore NExT-QA videos from a local cache, the read-only Part 1 archive, or the Hugging Face fallback, write temporary outputs locally, and promote only validated artifacts to Part 2 persistent storage.

## Legacy Artifact Transition

Before the October 2026 migration, Part 2 artifacts used notebook- and run-specific paths such as:

```text
VideoQA_Part2/training/notebook_24_teacher_student_autoencoder/<legacy_name>/
VideoQA_Part2/checkpoints/notebook_24_teacher_student_autoencoder/<legacy_name>/
VideoQA_Part2/representations/student/<legacy_name>/<scope>/
VideoQA_Part2/evaluation/notebook_26_semantic_recognition/<legacy_name>/
```

The completed migration used the following controlled procedure:

1. inventory every existing artifact directory;
2. assign experiment IDs only after the inventory is complete;
3. record each legacy path and artifact checksum in the experiment manifest;
4. identify the selected-model fingerprint associated with every representation and evaluation artifact;
5. copy artifacts into the canonical experiment folder only when migration is required;
6. verify file counts, sizes, and SHA-256 checksums; and
7. retain the rollback location until canonical copies and all downstream references have been validated.

Canonical copies have passed independent count, size, and checksum verification. The legacy path examples above are historical only and must not be used by active notebook path helpers. Notebook 25 writes each retained representation corpus to its own experiment stage and must not overwrite or relabel a historical representation corpus.

## Project Configuration

Shared paths, schemas, model constants, validation thresholds, filenames, and path helpers are centralized in:

```text
src/videoqa_part2_config.py
```

Notebook Step 0 contains only run-specific choices expected to vary between experiments, including the experiment ID, label, data scope, objective, and promotion controls.

The configuration module should provide helpers that resolve:

- the experiment registry and experiment manifest;
- local and persistent experiment roots;
- Notebook 24–27 producing-stage directories;
- checkpoint, model, representation, report, and manifest paths;
- shared Notebook 21–23 registry, set manifests, and versioned artifact paths.

The configuration and Notebooks 21–28 use shared-set and experiment-aware helpers. Read-only storage preflight checks validate routing and reject active legacy paths before expensive execution begins.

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
- Legacy artifacts are inventoried and mapped before any migration or deletion.
