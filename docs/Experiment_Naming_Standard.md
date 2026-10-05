# Experiment Naming Standard

An experiment represents an end-to-end Part 2 pipeline. Individual notebooks are stages within the experiment.

| Element | Format | Example |
|---|---|---|
| Experiment ID | `E` followed by three digits | `E002` |
| Run ID | Experiment ID followed by `R` and two digits | `E002R01` |
| Short label | Concise PascalCase name | `SemanticSelection` |
| Folder name | `<experiment_id>_<short_label>` | `E002_SemanticSelection` |
| Display name | Experiment ID and readable title | `E002 — Semantic Checkpoint Selection` |

Examples:

- `E001R01` — first run of `E001_LossSelection`
- `E002R02` — second run of `E002_SemanticSelection`

## Rules

- Assign experiment IDs sequentially from the experiment registry.
- Never reuse or change an assigned experiment ID.
- Use the same experiment and run IDs across every notebook stage and artifact directory.
- Retain the run ID when resuming from a compatible checkpoint.
- Assign a new run ID for another seed, repeat execution, or replacement run.
- Assign a new experiment ID when the scientific design changes.
- Keep labels short, readable, stable, and independent of status or results.
- Store parameters, objectives, categories, lineage, legacy names, and results in `experiment_manifest.json`, not in folder names.
- Assign final IDs only after existing experiment pipelines and artifact folders have been inventoried.

Detailed experiment behavior and quantification are defined by the manifest rather than by the naming convention.

## Experiment Manifest

Each canonical experiment folder contains `experiment_manifest.json`, which stores configuration, lineage, stage status, artifacts, and results.

```json
{
  "experiment_id": "E002",
  "run_id": "E002R01",
  "short_label": "SemanticSelection",
  "category": "model_selection",
  "baseline_experiment_id": "E001",
  "objective": "Evaluate semantic checkpoint selection.",
  "experimental_changes": ["selection.primary_metric"],
  "status": "running",
  "stages": {
    "training": "complete",
    "representation_generation": "pending",
    "semantic_evaluation": "pending",
    "videoqa_evaluation": "pending"
  }
}
```

- Create and validate the manifest when the experiment is registered.
- Have each notebook update its stage, artifacts, checksums, and results.
- Final analysis reads the registry and manifests rather than parsing folder names.
