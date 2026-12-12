---
title: Experiment Naming Standard
nav_exclude: true
has_toc: true
---

# Experiment Naming Standard

An experiment is one uniquely identified scientific condition with its own canonical artifacts and lifecycle manifest. Newly trained student experiments normally begin with Notebook 24 and proceed through Notebook 27. A derived experiment may begin later when it records verified lineage to an immutable source artifact. Frozen-CLIP conditions such as `E000_CLIPBaseline` and `E005_QuestionOnlyMaxSegment` begin in Notebook 27 because they consume shared CLIP representations directly. Notebook 28 is a read-only analysis of the fixed E000–E009 canonical VideoQA roster and is not an experiment stage.

| Element | Format | Example |
|---|---|---|
| Experiment ID | `E` followed by three digits | `E001` |
| Short label | Concise PascalCase name | `SemanticSelection` |
| Folder name | `<experiment_id>_<short_label>` | `E001_SemanticSelection` |
| Display name | ID and readable title | `E001 — SemanticSelection` |

`E000` is reserved for the canonical frozen-CLIP baseline. New experimental conditions use the next available positive ID from `experiment_registry.json`.

## Scope and Presentation Order

This standard records the identity, artifact, and lifecycle conventions used by the completed E000–E009 canonical experiment implementation. Registration, resume, and stage-completion instructions describe those implemented conventions; they do not constitute a plan to add experiments or modify completed artifacts.

### E010 Diagnostic Identifier

`E010_DogCatSemanticAlignment` is a project-local identifier for a representation-space alignment diagnostic implemented by Notebook 29. It reuses immutable E000 and E003 artifacts, performs no training or held-out VideoQA evaluation, and does not participate in the experiment registry or Notebook 24–28 lifecycle. Its `e010_dog_cat_run_manifest.json` is the diagnostic’s stage-local artifact record.

The `E010` prefix preserves chronological identity after E009. It does not convert the diagnostic into a canonical registered experiment, require a root `experiment_manifest.json`, or make the standard experiment-page template applicable. Documentation must identify E010 as a diagnostic wherever that distinction affects interpretation or artifact expectations.

Experiment identity is independent of presentation order. The [project home](index.md), [Experiments index](Experiments.md), and experiment-page sidebar follow the scientific groups established below. Numeric identifiers remain visible for chronological lookup. Reordering presentation never changes an assigned ID, canonical name, artifact path, configuration, result, or source lineage.

The project-wide scientific presentation order is:

| Group | Scientific objective | Conditions |
|---|---|---|
| A | Reference Baseline | E000 |
| B | CLIP Temporal Optimization | E005–E007 |
| C | Teacher–Student Representation Learning | E001–E004 |
| D | Alternative Student Methods | E008–E009 |
| E | Semantic Representation Analysis | E010 diagnostic |

These groups are documentation and analysis categories, not identity namespaces or lifecycle states. They do not change numeric allocation, canonical filenames, artifact layout, registry membership, or notebook execution dependencies. In particular, Group E does not make E010 a canonical VideoQA experiment.

## Rules

- Reserve `E000_CLIPBaseline` for the matched frozen-CLIP reference under the Part 2 VideoQA protocol.
- Assign all other IDs sequentially from `experiment_registry.json`, beginning with `E001`.
- Never reuse, renumber, or alter an assigned experiment ID.
- Do not create separate run IDs.
- Use the same experiment ID across every producing stage and artifact path belonging to that condition.
- Continue the same experiment for compatible checkpoint resumes.
- Assign a new experiment ID when a scientific condition changes or an execution is retained independently.
- Keep labels short, stable, readable, and independent of status or results.
- Store parameters, seed, hardware, lineage, checksums, status, and results in `experiment_manifest.json`, not in names.
- Never overwrite another experiment's artifacts.
- Treat Notebook 28 as read-only analysis: it selects from the fixed E000–E009 roster and does not create experiment directories, canonical artifacts, stages, or registry updates.

## Artifact File Names

Inside canonical storage, an artifact is identified by its complete experiment and stage path. Stage-local basenames such as `experiment_manifest.json` and `representation_videoqa_metrics.csv` remain stable interfaces used by notebooks and manifests.

When stage-produced artifacts are copied into a flat directory, attached to a review, or exported outside their canonical parent paths, prefix each copied filename with its experiment ID and producing notebook:

```text
<experiment_id>_N<notebook_number>_<canonical_filename>
```

Examples include `E001_N27_representation_videoqa_metrics.csv` and `E002_N27_representation_videoqa_validation.csv`. Experiment-root artifacts have no producing notebook and use `<experiment_id>_<canonical_filename>`, such as `E000_experiment_manifest.json`. Shared-artifact exports use `SHARED_N<notebook_number>_<artifact_set_id>_<canonical_filename>`, such as `SHARED_N23_set_001_shared_artifact_manifest.json`.

The prefix is an export convention, not authorization to rename canonical artifacts in place. Canonical renames require coordinated updates to producing notebooks, consuming notebooks, configuration helpers, manifest paths, sizes, and checksums.

The [Experiments page](Experiments.md) provides the human-readable inventory of assigned conditions, completed research paths, branch decisions, and evidence boundaries. The `experiment_registry.json` file is authoritative for canonical experiment identity allocation. E010’s Notebook 29 files remain identified by their diagnostic directory and stage-local manifest. This naming standard defines identity and artifact conventions; it does not prescribe additional experiments.

## Shared Artifact-Set Names

Reusable outputs from Notebooks 21–23 use sequential IDs scoped to their producing notebook:

```text
shared/notebook_21_clip_text/set_001/
shared/notebook_22_segments/set_001/
shared/notebook_23_clip_video/set_001/
```

A changed upstream configuration produces the next set, such as `set_002`. Set IDs are directory identifiers; compatibility is established by each set's manifest and configuration fingerprint.

## Artifact Layout

```text
experiments/
├── experiment_registry.json
├── E000_CLIPBaseline/
│   ├── experiment_manifest.json
│   └── notebook_27_videoqa/
├── E001_SemanticSelection/
│   ├── experiment_manifest.json
│   ├── notebook_24_training/
│   ├── notebook_25_representations/
│   ├── notebook_26_semantic_evaluation/
│   └── notebook_27_videoqa/
└── E002_StudentLatent/
    ├── experiment_manifest.json
    └── notebook_27_videoqa/
```

Each producing notebook writes only within its experiment-stage directory. Completed canonical artifacts are immutable. Notebook 28 reads one frozen Notebook 27 prediction CSV for each selected E000–E009 experiment and presents comparative results without writing an analysis directory.

Historical `notebook_28_analysis` directories created by earlier notebook versions are not part of the current canonical layout. They were removed from the experiment folders and retained only as recoverable evidence under `archive/legacy_notebook_28_20261013T181310Z/`.

## Experiment Manifests

Create `experiment_manifest.json` when an experiment is registered and update it atomically as producing stages complete.

### Student experiment

```json
{
  "schema_version": 1,
  "experiment_id": "E001",
  "short_label": "SemanticSelection",
  "display_name": "E001 — SemanticSelection",
  "category": "loss_selection",
  "objective": "Select the student checkpoint using validation semantic criteria.",
  "status": "complete",
  "configuration_sha256": "...",
  "stages": {
    "notebook_24_training": {"status": "complete"},
    "notebook_25_representations": {"status": "complete"},
    "notebook_26_semantic_evaluation": {"status": "complete"},
    "notebook_27_videoqa": {"status": "complete"}
  }
}
```

### Frozen-CLIP baseline

```json
{
  "schema_version": 1,
  "experiment_id": "E000",
  "experiment_name": "E000_CLIPBaseline",
  "short_label": "CLIPBaseline",
  "category": "baseline",
  "baseline_type": "clip",
  "objective": "Establish the matched frozen-CLIP VideoQA reference under the Part 2 protocol.",
  "status": "complete",
  "stages": {
    "notebook_24_training": {"status": "not_applicable"},
    "notebook_25_representations": {"status": "not_applicable"},
    "notebook_26_semantic_evaluation": {"status": "not_applicable"},
    "notebook_27_videoqa": {"status": "complete"}
  }
}
```

### Derived representation experiment

A derived experiment owns its downstream artifacts but references, rather than copies, the immutable source representation:

```json
{
  "schema_version": 1,
  "experiment_id": "E002",
  "experiment_name": "E002_StudentLatent",
  "category": "representation_ablation",
  "derivation_type": "representation_reuse",
  "source_lineage": {
    "source_experiment_name": "E001_SemanticSelection",
    "source_stage": "notebook_25_representations",
    "source_artifact_name": "student_video_latent_representations.csv",
    "video_representation_family": "student_latent",
    "factor_changed": "VideoQA interface changed from student_semantic to student_latent"
  },
  "stages": {
    "notebook_24_training": {"status": "not_applicable"},
    "notebook_25_representations": {"status": "not_applicable"},
    "notebook_26_semantic_evaluation": {"status": "not_applicable"},
    "notebook_27_videoqa": {"status": "complete"}
  }
}
```

The retained manifest additionally records the current source experiment manifest SHA-256, source-stage configuration SHA-256, and source-artifact SHA-256. A producing-stage configuration retains the source-manifest hash observed at execution time as historical provenance. Producing stages verify current registry-manifest agreement and compare immutable source configuration with the derived manifest through stable lineage fields. A metadata-only source-manifest hash change therefore does not require rewriting completed downstream artifacts.

Each producing stage records its configuration fingerprint, upstream fingerprints, artifact-manifest path, and completion summary. Those records support independent provenance review. Notebook 28 does not recertify them; it trusts the frozen Notebook 27 prediction CSVs as its analysis interface and never modifies lifecycle evidence.
