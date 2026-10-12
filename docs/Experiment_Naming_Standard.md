# Experiment Naming Standard

An experiment is one uniquely identified scientific condition with its own canonical artifacts and lifecycle manifest. Student experiments normally begin with Notebook 24 and proceed through Notebook 27. The reserved frozen-CLIP reference, `E000_CLIPBaseline`, begins in Notebook 27 because it consumes shared CLIP representations directly. Notebook 28 is a read-only examination of every eligible registered experiment and is not an experiment stage.

| Element | Format | Example |
|---|---|---|
| Experiment ID | `E` followed by three digits | `E001` |
| Short label | Concise PascalCase name | `SemanticSelection` |
| Folder name | `<experiment_id>_<short_label>` | `E001_SemanticSelection` |
| Display name | ID and readable title | `E001 — SemanticSelection` |

`E000` is reserved for the canonical frozen-CLIP baseline. New experimental conditions use the next available positive ID from `experiment_registry.json`.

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
- Treat Notebook 28 as read-only analysis: it discovers eligible experiments but does not create experiment directories, artifacts, stages, or registry updates.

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
└── E001_SemanticSelection/
    ├── experiment_manifest.json
    ├── notebook_24_training/
    ├── notebook_25_representations/
    ├── notebook_26_semantic_evaluation/
    └── notebook_27_videoqa/
```

Each producing notebook writes only within its experiment-stage directory. Completed canonical artifacts are immutable. Notebook 28 reads the registries, manifests, and Notebook 26–27 reports in place and presents comparative results without writing an analysis directory.

Historical `notebook_28_analysis` directories created by earlier notebook versions are not part of the current canonical layout and are ignored by the read-only implementation.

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

Each producing stage records its configuration fingerprint, upstream fingerprints, artifact-manifest path, and completion summary. Notebook 28 uses the registry, lifecycle state, and artifact manifests to validate eligibility; it never modifies them.
