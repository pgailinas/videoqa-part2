---
title: 28 Analyze Results
nav_order: 28
has_toc: false
---

# 28 Analyze Results

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/28_Analyze_Results.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open 28 Analyze Results in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

> **Implementation status:** Complete. A full E001 analysis evaluated 8,564 held-out test questions for two retained prediction methods, verified 14 local artifacts, and verified the completed persistent experiment stage.

## 1. Purpose

Notebook 28 evaluates every eligible completed Part 2 experiment independently. It validates the Notebook 26 semantic-evaluation and Notebook 27 held-out VideoQA handoffs, reconstructs the canonical NExT-QA test records, evaluates every retained Notebook 27 prediction method, computes uncertainty and error analyses, generates experiment-specific figures, and records a verified analysis stage inside each experiment folder.

The notebook does not require multiple experiments, rank experiments, or select a winning experiment. When one experiment retains both validation-selected supervised predictions and parameter-free predictions, Notebook 28 reports their paired within-experiment comparison.

## 2. Scope and Dependencies

Notebook 28 consumes completed persisted evidence. It does not train models, regenerate representations, or rerun VideoQA inference.

Notebook 26 supplies the semantic-evaluation completion evidence and retained diagnostic metrics. Notebook 27 supplies frozen held-out predictions, metrics, method-selection provenance, and the Notebook 28 readiness signal. The experiment registry establishes canonical discovery, while each experiment manifest records immutable upstream inputs and stage completion.

The notebook is responsible for:

- applying explicit experiment inclusion and exclusion rules;
- validating experiment identity, completion state, required files, validation gates, sizes, and SHA-256 checksums;
- reconstructing and validating the complete held-out test inventory independently for each experiment;
- evaluating every retained prediction method on an identical per-experiment question scope;
- computing overall accuracy, bootstrap intervals, question-type results, choice distributions, paired method effects, and error patterns;
- generating experiment-specific evaluation figures;
- saving, reloading, hashing, and verifying each local analysis stage; and
- conditionally persisting and registering each eligible full analysis.

Notebook 28 does not make causal claims from teacher agreement or choose an experiment for later use. Cross-experiment comparisons, when required by the research design, must use separately matched conditions and are not part of this notebook's completion criteria.

## 3. Configuration

Step 0 contains the run-specific controls. Canonical repository, dataset, registry, and experiment paths are supplied by `videoqa_part2_config.py`.

| Setting | Default | Purpose |
|---|---:|---|
| `INCLUDE_EXPERIMENTS` | `()` | Uses every registered experiment when empty or restricts discovery to exact canonical names. |
| `EXCLUDE_EXPERIMENTS` | `()` | Removes specified registered experiments before eligibility validation. |
| `RUN_FULL_ANALYSIS` | `False` | Chooses a deterministic development subset or the complete held-out test scope. |
| `DEVELOPMENT_QUESTION_COUNT` | `500` | Limits each experiment's deterministic development question inventory. |
| `BOOTSTRAP_REPLICATES` | `2000` | Sets the accuracy and paired-difference bootstrap replicate count. |
| `CONFIDENCE_LEVEL` | `0.95` | Sets the percentile interval confidence level. |
| `RANDOM_SEED` | `42` | Controls deterministic subsetting and bootstrap sampling. |
| `VERBOSE` | `True` | Enables detailed validation output. |
| `ENABLE_GOOGLE_DRIVE_WRITES` | `False` | Separately authorizes persistent promotion of eligible full analyses. |

### 3.1 Development Mode

Development mode selects a deterministic held-out subset independently for each experiment. It exercises metric, figure, artifact, and validation paths but remains local.

### 3.2 Full-Analysis Mode

Full-analysis mode evaluates every held-out test annotation available to each eligible experiment. Persistent promotion additionally requires explicit write authorization and verified local artifacts. If an identical completed stage already exists, the notebook verifies and reuses it without overwriting immutable artifacts.

## 4. Required Inputs

- NExT-QA `test.csv` for held-out labels, video identities, and question types.
- For each candidate experiment, `semantic_evaluation_metrics.csv`, `semantic_evaluation_summary.csv`, and `semantic_evaluation_validation.csv` from Notebook 26.
- For each candidate experiment, `representation_videoqa_predictions.csv`, `representation_videoqa_metrics.csv`, `representation_videoqa_summary.csv`, and `representation_videoqa_validation.csv` from Notebook 27.
- Each experiment's `semantic_evaluation_configuration.json`, `semantic_evaluation_manifest.csv`, `representation_videoqa_configuration.json`, `representation_videoqa_manifest.csv`, and `experiment_manifest.json`.
- `experiment_registry.json` for canonical experiment discovery and identity validation.
- `videoqa_part2_config.py` for canonical path resolution.
- A Colab runtime with NumPy, pandas, Matplotlib, Google Drive access, and a `GITHUB_TOKEN` Colab secret that can read the private Part 2 repository.

No GPU is required because Notebook 28 analyzes retained predictions and does not train or execute a neural model.

## 5. Processing Workflow

<a href="images/workflows/28_Analyze_Results_workflow.png" target="_blank">
  <img src="images/workflows/28_Analyze_Results_workflow.png" width="800" alt="Notebook 28 per-experiment analysis workflow">
</a>

1. Configure experiment inclusion, development or full scope, uncertainty, and persistent-write authorization.
2. Initialize the Colab environment, load canonical configuration and the experiment registry, and discover selected experiments.
3. Validate experiment identity, completed Notebook 26 and 27 stages, required files, summaries, required validation gates, and artifact manifests.
4. Load NExT-QA test metadata, reconstruct canonical annotation identifiers, and validate exact held-out coverage independently for every experiment.
5. Reshape the validation-selected supervised predictions and any retained parameter-free predictions into a method-aware evaluation table.
6. Compute overall accuracy, bootstrap confidence intervals, question-type performance, and choice distributions for each retained method.
7. Analyze method-specific errors and, when two compatible methods exist, compute their paired difference, bootstrap interval, agreement, and exact McNemar result.
8. Generate experiment-specific accuracy, question-type, and choice-distribution figures.
9. Save, reload, hash, and verify every local experiment analysis artifact.
10. Persist and register each eligible full experiment analysis when Google Drive writes are enabled, or verify and reuse an identical completed stage.

## 6. Validation

| Gate | Requirement |
|---|---|
| Registry identity | Every analyzed experiment must have one unique registry entry whose ID, path, manifest SHA-256, and experiment manifest agree. |
| Upstream completion | Both `notebook_26_semantic_evaluation` and `notebook_27_videoqa` must be complete. |
| Full upstream scope | Notebook 26 and Notebook 27 summaries must report completed full executions, and Notebook 27 must report Notebook 28 readiness. |
| Artifact integrity | Every consumed report and configuration must match the size and SHA-256 recorded by its upstream manifest. |
| Required upstream gates | Required Notebook 26 and Notebook 27 validation rows must all pass. |
| Evaluation records | Predictions must provide unique, in-range choices with exact annotation and video coverage for the expected held-out test records. |
| Method scope | Every retained method within an experiment must use the identical annotation inventory. |
| Finite metrics | Overall accuracies and bootstrap interval bounds must be finite. |
| Test isolation | Notebook 28 evaluates only frozen Notebook 27 test predictions; it does not perform model or method selection. |
| Artifact reload | Every generated CSV and JSON file must reload with its expected record count or payload. |
| Manifest verification | Every local and promoted artifact must match its recorded size and SHA-256 in `analysis_manifest.json`. |
| Immutable rerun | A completed matching persistent stage must be checksum-verified and reused; it must not be overwritten. |

Changing execution results belong in `Results_and_Insights.md`. Accuracy indicates performance under the retained protocol; it does not by itself establish why one representation or method performed better.

## 7. Generated Artifacts

| Artifact | Purpose | Location |
|---|---|---|
| `evaluation_predictions.csv` | Method-aware held-out predictions, labels, question types, and correctness. | Experiment Notebook 28 `reports` directory. |
| `evaluation_metrics.csv` | Overall method counts, accuracy, and bootstrap confidence intervals. | Experiment Notebook 28 `reports` directory. |
| `question_type_metrics.csv` | Per-method counts, errors, and accuracy by NExT-QA question type. | Experiment Notebook 28 `reports` directory. |
| `prediction_choice_distribution.csv` | Per-method predicted-answer-choice counts. | Experiment Notebook 28 `reports` directory. |
| `prediction_error_analysis.csv` | Per-method question-type and answer-choice confusion counts. | Experiment Notebook 28 `reports` directory. |
| `method_comparison.csv` | Optional paired supervised-versus-parameter-free effects, uncertainty, agreement, and McNemar result. | Experiment Notebook 28 `reports` directory. |
| `analysis_summary.csv` | Completion state, method and question counts, highest observed method, and upstream metric inventory. | Experiment Notebook 28 `reports` directory. |
| `analysis_validation.csv` | Required input, scope, metric, isolation, and selection-boundary gates. | Experiment Notebook 28 `reports` directory. |
| `generated_figures.csv` | Inventory of generated experiment-specific figures. | Experiment Notebook 28 `reports` directory. |
| `method_accuracy.png` | Overall held-out accuracy by retained method. | Experiment Notebook 28 `figures` directory. |
| `question_type_accuracy.png` | Held-out question-type accuracy by retained method. | Experiment Notebook 28 `figures` directory. |
| `prediction_choice_distribution.png` | Predicted-answer-choice distribution by retained method. | Experiment Notebook 28 `figures` directory. |
| `analysis_configuration.json` | Reproducible analysis controls, upstream configuration identities, and configuration SHA-256. | Experiment Notebook 28 stage directory. |
| `analysis_manifest.json` | Completion state and size/SHA-256 inventory for all generated analysis artifacts. | Experiment Notebook 28 stage directory. |

Local artifacts are written beneath:

`/content/videoqa-part2/outputs/experiments/<experiment>/notebook_28_analysis`

An eligible authorized full analysis is promoted to:

`/content/drive/MyDrive/VideoQA_Part2/experiments/<experiment>/notebook_28_analysis`

The completed stage is recorded as `notebook_28_analysis` in that experiment's manifest, and the experiment registry hash and completion status are updated atomically.
