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

> **Implementation status:** In progress. The notebook implementation and local validation structure are complete; retained full-analysis execution evidence is not yet available.

## 1. Purpose

Notebook 28 performs the formal cross-experiment analysis for completed Part 2 experiments. It discovers registered experiments, validates their Notebook 26 semantic-evaluation and Notebook 27 held-out VideoQA handoffs, places compatible experiments into comparison cohorts, recomputes common-scope metrics, estimates paired differences and uncertainty, analyzes prediction agreement and errors, relates semantic diagnostics to downstream outcomes, and ranks experiments only within comparable cohorts.

The main outcome is a verified collection of tabular comparison, ranking, diagnostic, configuration, and manifest artifacts. Documentation figures are generated separately from these tables and are not Notebook 28 output artifacts.

## 2. Scope and Dependencies

Notebook 28 consumes completed persisted evidence; it does not train models, regenerate representations, rerun VideoQA inference, or modify any experiment artifact.

Notebook 26 supplies validation-split semantic diagnostics for each experiment. Notebook 27 supplies frozen held-out test predictions, task metrics, method-selection provenance, and the lifecycle readiness signal. The shared-artifact and experiment registries establish canonical identities, while each experiment manifest records immutable upstream sets and completed stages.

The notebook is responsible for:

- applying explicit experiment inclusion and exclusion rules;
- verifying experiment identity, completion state, artifact sizes, and SHA-256 checksums;
- constructing comparable cohorts from shared inputs, evaluation scope, representation definitions, metric schemas, and frozen test inventories;
- enforcing an identical evaluation scope within each cohort;
- computing per-experiment, question-type, paired, agreement, error, semantic-relationship, runtime-evidence, and artifact-cost results;
- ranking experiments within cohorts using held-out test accuracy and a deterministic tie-breaker; and
- saving, reloading, hashing, and conditionally persisting the completed analysis.

It does not produce a global ranking across incompatible cohorts. Associations between Notebook 26 diagnostics and Notebook 27 outcomes are descriptive and do not establish causality or independent semantic correctness.

## 3. Configuration

Step 0 contains the run-specific controls. Canonical repository, dataset, registry, experiment, and analysis paths are supplied by `videoqa_part2_config.py`.

| Setting | Default | Purpose |
|---|---:|---|
| `INCLUDE_EXPERIMENTS` | `()` | Uses all registered experiments when empty or restricts discovery to exact canonical names. |
| `EXCLUDE_EXPERIMENTS` | `()` | Removes specified registered experiments before eligibility validation. |
| `RUN_FULL_ANALYSIS` | `False` | Chooses a deterministic common development subset or the complete common test scope. |
| `DEVELOPMENT_QUESTION_COUNT` | `500` | Limits the common per-cohort question count in development mode. |
| `MINIMUM_COHORT_SIZE` | `2` | Requires at least two compatible experiments for comparative ranking. |
| `BOOTSTRAP_REPLICATES` | `2000` | Sets the paired bootstrap replicate count. |
| `CONFIDENCE_LEVEL` | `0.95` | Sets the paired percentile interval confidence level. |
| `RANDOM_SEED` | `42` | Controls deterministic subsetting and bootstrap sampling. |
| `VERBOSE` | `True` | Enables detailed validation output. |
| `ENABLE_GOOGLE_DRIVE_WRITES` | `False` | Separately authorizes persistent promotion of an eligible full analysis. |

### 3.1 Development Mode

Development mode selects the same deterministic annotation subset for every experiment in a cohort. It exercises the complete analysis and artifact-validation path but is never eligible for persistent promotion.

### 3.2 Full-Analysis Mode

Full-analysis mode uses every held-out test annotation in each comparable cohort. Persistent promotion additionally requires explicit write authorization, at least two eligible experiments per ranked cohort, passing required gates, and verified local artifacts.

## 4. Required Inputs

- NExT-QA `val.csv` and `test.csv` annotations for validation-scope evidence and held-out label/question-type attachment.
- For each candidate experiment, `semantic_evaluation_metrics.csv`, `semantic_evaluation_summary.csv`, and `semantic_evaluation_validation.csv` from Notebook 26.
- For each candidate experiment, `representation_videoqa_predictions.csv`, `representation_videoqa_metrics.csv`, `representation_videoqa_summary.csv`, and `representation_videoqa_validation.csv` from Notebook 27.
- Each experiment's `semantic_evaluation_configuration.json`, `semantic_evaluation_manifest.csv`, `representation_videoqa_configuration.json`, `representation_videoqa_manifest.csv`, and `experiment_manifest.json`.
- `shared_artifact_registry.json` and `experiment_registry.json` for canonical shared-set and experiment identity validation.
- `videoqa_part2_config.py` for canonical path resolution.
- A Colab runtime with NumPy, pandas, Google Drive access, and a `GITHUB_TOKEN` Colab secret that can read the private Part 2 repository.

No GPU is required because Notebook 28 analyzes retained tables and does not train or execute a neural model.

## 5. Processing Workflow

<a href="images/workflows/28_Analyze_Results_workflow.png" target="_blank">
  <img src="images/workflows/28_Analyze_Results_workflow.png" width="800" alt="Notebook 28 workflow from registered Notebook 26 and Notebook 27 experiment evidence through comparable cohorts, paired analysis, ranking, and verified analysis artifacts">
</a>

1. Configure experiment inclusion, development or full scope, minimum cohort size, bootstrap uncertainty, and persistent-write authorization.
2. Initialize the Colab environment, load canonical configuration, load registries, and discover selected registered experiments.
3. Validate experiment identities, completed Notebook 26 and 27 stages, required files, summaries, validation gates, and artifact manifests.
4. Build deterministic comparable cohorts from shared artifact identities, evaluation protocols, representation definitions, metric schemas, and exact test annotation inventories.
5. Load and combine verified Notebook 26 semantic reports and Notebook 27 VideoQA reports and predictions.
6. Attach NExT-QA test labels and question types using the canonical annotation-ID contract; validate coverage, uniqueness, scores, and common scope.
7. Recompute overall and question-type accuracy for each experiment on the selected common scope.
8. Compute every within-cohort paired accuracy difference, percentile bootstrap interval, correctness agreement, discordant counts, and exact McNemar test.
9. Summarize answer-choice confusions, prediction agreement, shared failures, and complementary successes.
10. Join Notebook 26 numeric semantic diagnostics to held-out outcomes, compute descriptive associations where supported, and inventory retained runtime and artifact-cost evidence.
11. Rank experiments within each cohort by held-out accuracy with canonical experiment name as the deterministic tie-breaker.
12. Save, reload, hash, and verify all local analysis artifacts.
13. Persist and checksum-verify an eligible full analysis when Google Drive writes are explicitly enabled.

## 6. Validation

| Gate | Requirement |
|---|---|
| Registry identity | Every analyzed experiment must have one unique registry entry whose ID, path, manifest SHA-256, and experiment manifest agree. |
| Upstream completion | Both `notebook_26_semantic_evaluation` and `notebook_27_videoqa` stages must be complete. |
| Full upstream scope | Notebook 26 and Notebook 27 summaries must report completed full-scope executions, and Notebook 27 must report Notebook 28 readiness. |
| Artifact integrity | Every consumed report and configuration must match the size and SHA-256 recorded by its upstream manifest. |
| Required upstream gates | Required rows in the Notebook 26 and Notebook 27 validation artifacts must all pass. |
| Cohort comparability | Shared sets, semantic scope, representation definition, VideoQA protocol, metric schemas, and exact frozen test inventories must match within a cohort. |
| Evaluation records | Every experiment must provide one valid finite-score prediction for every expected test annotation, with matching video identity and an in-range choice. |
| Common scope | All experiments within a cohort must use the exact same full or deterministic development annotation inventory. |
| Paired analysis | Every ranked cohort must contain at least one valid experiment pair with one-to-one annotation alignment. |
| Ranking boundary | Rankings and selections must be computed within cohorts; cross-cohort ranking is prohibited. |
| Artifact reload | Every generated CSV and JSON file must reload with its expected record count or payload. |
| Manifest verification | Every local artifact must match its recorded size and SHA-256 in `analysis_manifest.json`. |
| Persistent promotion | Only an explicitly authorized, validated full analysis may be copied to the canonical analysis directory. |

Measured rankings, effects, intervals, and semantic relationships vary by execution and belong in `Results_and_Insights.md`. A higher observed test accuracy identifies the selected experiment for a cohort under this protocol; it does not by itself establish why the experiment performed better.

## 7. Generated Artifacts

| Artifact | Purpose | Location |
|---|---|---|
| `experiment_comparison_metrics.csv` | Per-experiment common-scope VideoQA results joined to retained Notebook 26 numeric semantic diagnostics. | Notebook 28 `reports` directory. |
| `question_type_comparison.csv` | Per-experiment question counts, correct/error counts, and accuracy by NExT-QA question type. | Notebook 28 `reports` directory. |
| `paired_experiment_comparisons.csv` | Within-cohort paired effects, uncertainty intervals, agreement counts, and exact McNemar results. | Notebook 28 `reports` directory. |
| `prediction_error_analysis.csv` | Per-experiment error confusions and pairwise prediction-agreement summaries. | Notebook 28 `reports` directory. |
| `runtime_artifact_costs.csv` | Notebook 26/27 artifact counts and byte sizes plus runtime values when retained by upstream lifecycle evidence. | Notebook 28 `reports` directory. |
| `experiment_ranking.csv` | Deterministic held-out accuracy ranking within each comparable cohort. | Notebook 28 `reports` directory. |
| `comparative_analysis_summary.csv` | Cohort selections, descriptive semantic–VideoQA relationships, completion state, and persistence status. | Notebook 28 `reports` directory. |
| `selected_experiment.json` | One selected experiment per compatible cohort and the exact selection policy. | Notebook 28 `reports` directory. |
| `experiment_inclusion.csv` | Discovery, inclusion, eligibility, and exclusion reasons for candidate experiments. | Notebook 28 `reports` directory. |
| `comparability_validation.csv` | Cohort fingerprints, sizes, scope hashes, representation families, and ranking eligibility. | Notebook 28 `reports` directory. |
| `analysis_validation.csv` | Input, scope, pairing, ranking, reload, manifest, completion, and persistence gates. | Notebook 28 `reports` directory. |
| `analysis_configuration.json` | Reproducible analysis controls, selected experiments and cohorts, and configuration SHA-256. | Notebook 28 analysis directory. |
| `analysis_manifest.json` | Completion state and size/SHA-256 inventory for all generated analysis artifacts. | Notebook 28 analysis directory. |

Local artifacts are written beneath:

`/content/videoqa-part2/outputs/analysis/notebook_28`

An eligible authorized full analysis is promoted to:

`/content/drive/MyDrive/VideoQA_Part2/analysis/notebook_28`

The generated CSV files are the source data for later documentation figures. Notebook 28 does not persist figures as analysis outputs.
