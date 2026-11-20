# Experiment Naming Standard

An experiment is one uniquely identified scientific condition with its own canonical artifacts and lifecycle manifest. Newly trained student experiments normally begin with Notebook 24 and proceed through Notebook 27. A derived experiment may begin later when it records verified lineage to an immutable source artifact. Frozen-CLIP conditions such as `E000_CLIPBaseline` and `E005_QuestionOnlyMaxSegment` begin in Notebook 27 because they consume shared CLIP representations directly. Notebook 28 is a read-only examination of every eligible registered experiment and is not an experiment stage.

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

## Artifact File Names

Inside canonical storage, an artifact is identified by its complete experiment and stage path. Stage-local basenames such as `experiment_manifest.json` and `representation_videoqa_metrics.csv` remain stable interfaces used by notebooks and manifests.

When artifacts are copied into a flat directory, attached to a review, or exported outside their canonical parent paths, prefix each copied filename with its experiment ID and producing notebook:

```text
<experiment_id>_N<notebook_number>_<canonical_filename>
```

Examples include `E000_experiment_manifest.json`, `E001_N27_representation_videoqa_metrics.csv`, and `E002_N27_representation_videoqa_validation.csv`. Shared-artifact exports use `SHARED_N<notebook_number>_<artifact_set_id>_<canonical_filename>`, such as `SHARED_N23_set_001_shared_artifact_manifest.json`.

The prefix is an export convention, not authorization to rename canonical artifacts in place. Canonical renames require coordinated updates to producing notebooks, consuming notebooks, configuration helpers, manifest paths, sizes, and checksums.

## Experiment Program Inventory

The inventory distinguishes assigned experiment IDs from planned conditions and longer-term proposals. An `E###` identifier denotes a retained or specifically planned experimental condition. A `P###` identifier is a planning reference only; it does not reserve an experiment ID or create a registry entry.

| ID | Canonical name | Condition and scientific value | Required execution | Status |
|---|---|---|---|---|
| `E000` | `E000_CLIPBaseline` | Establishes the matched frozen-CLIP reference under the exact Part 2 VideoQA protocol. This is the benchmark required to measure the student-to-teacher performance gap. | Notebook 27 | Complete |
| `E001` | `E001_SemanticSelection` | Evaluates the epoch-10 teacher-guided student semantic representation. This establishes whether the implemented student transfers useful CLIP-compatible information to held-out VideoQA. | Notebooks 24–27 | Complete |
| `E002` | `E002_StudentLatent` | Evaluates E001's unconstrained 256-dimensional internal video latent. Comparison with E001 separates information retained internally from information exposed by the CLIP-compatible semantic head. | Notebook 27 using verified E001 Notebook 25 lineage | Complete |
| `E003` | `E003_TotalLossSelection` | Evaluates the retained epoch-2 checkpoint selected by minimum validation total loss. Comparison with E001 isolates the downstream value of semantic checkpoint selection while holding the original training run fixed. | Notebooks 25–27 using verified E001 Notebook 24 lineage | Complete |
| `E004` | `E004_SemanticOnly` | Removes reconstruction loss while retaining semantic teacher supervision. Comparison with E001 tests whether reconstruction regularizes semantic learning or competes with it under the matched Part 2 protocol. | Notebooks 24–27 | Complete |
| `E005` | `E005_QuestionOnlyMaxSegment` | Replaces E000's question-independent whole-video mean with the single CLIP segment most similar to a pure question embedding. It tests hard question-conditioned localization without video re-encoding or student training. | Notebook 27 using verified Notebook 21 and 23 shared artifacts | Complete |
| `E006` | `E006_QuestionOnlyTop2Segments` | Averages the two CLIP segments most similar to each pure question. Comparison with E005 tests whether retaining more localized context recovers the loss from hard single-segment selection. | Notebook 27 using verified Notebook 21 and 23 `set_001` artifacts | Complete |
| `E007` | `E007_CLIPThreeSecondSegments` | Replaces E000's six-second non-overlapping segments with three-second segments while retaining whole-video mean pooling. It tests whether finer input granularity preserves useful temporal evidence. | Notebooks 22, 23, and 27 using separately versioned `set_002` artifacts | Complete |
| `E008` | `E008_Conv3DAutoencoder` | Replaces independent Conv2D frame encoding and mean pooling with a clip-wise Conv3D teacher-student autoencoder while retaining the matched six-second inputs, teacher targets, losses, latent interfaces, splits, and evaluation protocol. It did not improve upon E003 in held-out supervised VideoQA. | Notebooks 24–27 | Complete |
| `E009` | `E009_QuestionConditionedTemporalAttention` | Reuses E003's frozen ordered segment-level semantic representations and replaces fixed whole-video aggregation with learned question-and-answer-conditioned temporal attention. It tests whether candidate-specific soft evidence selection can recover temporal information hidden by arithmetic mean pooling and hard top-k localization. | Notebook 27 using verified E003 Notebook 25 lineage | Planned |

E000 through E008 are assigned immutable identities with completed manifests and registry entries. E009 is the next specifically planned identity and becomes immutable when its manifest and registry entry are created. Remaining planned names become immutable when their manifests and registry entries are created. Derived experiments must record their source experiment, source stage, source artifact or checkpoint fingerprint, and the exact factor changed. They must not copy upstream artifacts in a way that obscures their lineage. E009 must reference E003's immutable Notebook 25 segment-semantic artifact rather than copying or relabeling it.

### Future Proposal Identifiers

| Proposal | Potential condition | Scientific purpose |
|---|---|---|
| `P001` | Semantic-only student | Completed as `E004_SemanticOnly`; reconstruction removal did not materially change held-out VideoQA relative to E001. |
| `P002` | Semantic-loss weight sweep | Determines whether the present reconstruction-to-semantic balance contributes to the teacher-performance gap. |
| `P003` | Contrastive or ranking objective | Tests whether direct candidate separation is more effective than cosine imitation alone. |
| `P004` | Hard-negative training | Tests whether emphasizing difficult incorrect answers improves the negative answer margin. |
| `P005` | Sequence-aware temporal encoder | Completed as `E008_Conv3DAutoencoder`; joint clip-wise Conv3D encoding did not improve held-out supervised VideoQA relative to E003. |
| `P006` | Frame-order diagnostics | Parked for the current mean-pooled model because reversal and shuffling cannot change arithmetic frame or segment means. |
| `P007` | Increased student capacity | Tests whether compression or limited capacity is the principal source of the CLIP gap. |
| `P008` | Alternative temporal pooling | Compares mean pooling with attention, recurrent, or learned pooling while holding the frame encoder fixed. |
| `P009` | Segment and frame-sampling study | First controlled condition completed as E007; three-second segmentation did not improve E000, so denser follow-ups are parked. |
| `P010` | Alternative teacher or ensemble | Determines whether the findings are specific to the selected CLIP teacher. |
| `P011` | Cross-dataset evaluation | Tests whether the learned representations generalize beyond NExT-QA. |
| `P012` | Compute-efficiency comparison | Quantifies accuracy, runtime, storage, and inference cost relative to frozen CLIP. |
| `P014` | Question-only top-k localization | Completed as E006; top-2 averaging recovered most of E005's supervised loss but did not improve significantly on E000. |
| `P015` | Question-and-answer localization | Incorporated into planned `E009_QuestionConditionedTemporalAttention` as candidate-specific soft evidence selection rather than hard segment selection. |
| `P016` | Student localization transfer | Applies the winning parameter-free localization rule to the retained E003 student without retraining it. |
| `P017` | Learned question-conditioned attention | Promoted to planned `E009_QuestionConditionedTemporalAttention`, using frozen E003 ordered segment representations and downstream VideoQA supervision. |

Proposal identifiers may be reordered, combined, or retired without affecting the experiment registry. When a proposal is approved for retained execution, it receives the next available `E###` identifier rather than reusing its `P###` number.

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

Each producing notebook writes only within its experiment-stage directory. Completed canonical artifacts are immutable. Notebook 28 reads the registries, manifests, and Notebook 26–27 reports in place and presents comparative results without writing an analysis directory.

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

The retained manifest additionally records the current source experiment manifest SHA-256, source-stage configuration SHA-256, and source-artifact SHA-256. A producing-stage configuration retains the source-manifest hash observed at execution time as historical provenance. Notebook 28 requires the current source manifest to agree with its registry entry and compares the immutable producing-stage configuration with the current derived manifest through stable lineage fields. A metadata-only source-manifest hash change therefore does not require rewriting completed downstream artifacts.

Each producing stage records its configuration fingerprint, upstream fingerprints, artifact-manifest path, and completion summary. Notebook 28 uses the registry, lifecycle state, and artifact manifests to validate eligibility; it never modifies them.
