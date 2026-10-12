# Experiment Naming Standard

An experiment is one uniquely identified, end-to-end Part 2 pipeline covering Notebooks 24–28. Notebooks 21–23 provide versioned shared inputs; Notebook 28 records the final per-experiment results analysis. Compatible checkpoint resumes and Colab reconnections continue the same experiment.

| Element | Format | Example |
|---|---|---|
| Experiment ID | `E` followed by three digits | `E002` |
| Short label | Concise PascalCase name | `SemanticSelection` |
| Folder name | `<experiment_id>_<short_label>` | `E002_SemanticSelection` |
| Display name | ID and readable title | `E002 — Semantic Checkpoint Selection` |

Examples: `E001_TotalLossSelection`, `E002_SemanticSelection`, `E003_ReconstructionOnly`.

## Rules

- Assign IDs sequentially from `experiment_registry.json`.
- Never reuse, renumber, or alter an assigned experiment ID.
- Do not create separate run IDs.
- Use the same experiment ID across Notebooks 24–28 and all experiment artifact paths.
- Continue the same experiment for compatible checkpoint resumes.
- Assign a new experiment ID when a scientific condition changes or an execution is retained independently.
- Keep labels short, stable, readable, and independent of status or results.
- Store parameters, seed, hardware, lineage, checksums, status, and results in `experiment_manifest.json`, not in names.
- Never overwrite another experiment's artifacts.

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
└── E002_SemanticSelection/
    ├── experiment_manifest.json
    ├── notebook_24_training/
    ├── notebook_25_representations/
    ├── notebook_26_semantic_evaluation/
    ├── notebook_27_videoqa/
    └── notebook_28_analysis/
```

Each notebook writes only within its experiment-stage directory. Completed artifacts are immutable. Notebook 28 may discover several eligible manifests in one run, but it validates, analyzes, persists, and finalizes each experiment independently.

## Experiment Manifest

Create `experiment_manifest.json` when the experiment is registered and update it atomically as stages complete.

```json
{
  "schema_version": 1,
  "experiment_id": "E002",
  "short_label": "SemanticSelection",
  "display_name": "E002 — Semantic Checkpoint Selection",
  "category": "loss_selection",
  "objective": "Evaluate validation-semantic checkpoint selection.",
  "experimental_changes": {
    "selection_metric": "validation_candidate_top1_accuracy"
  },
  "shared_inputs": {
    "clip_text": {"artifact_set_id": "set_001", "manifest_sha256": "..."},
    "segments": {"artifact_set_id": "set_001", "manifest_sha256": "..."},
    "clip_video": {"artifact_set_id": "set_001", "manifest_sha256": "..."}
  },
  "status": "running",
  "configuration_sha256": "...",
  "stages": {
    "notebook_24_training": {"status": "complete", "artifact_manifest": "notebook_24_training/artifacts/artifact_manifest.csv"},
    "notebook_25_representations": {"status": "pending"},
    "notebook_26_semantic_evaluation": {"status": "pending"},
    "notebook_27_videoqa": {"status": "pending"},
    "notebook_28_analysis": {"status": "pending"}
  },
  "legacy_artifacts": []
}
```

Each stage records its status, configuration fingerprint, upstream fingerprints, artifact-manifest path, and completion summary. Notebook 28 uses the registry and manifests to validate eligibility before producing each experiment's independent analysis stage.
