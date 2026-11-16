---
title: 28 Analyze Results
parent: Notebooks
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

> **Implementation status:** Complete. The read-only notebook validates conventional, baseline, and derived experiments, reconstructs complete held-out results, performs cluster-aware all-experiment analysis, and presents prespecified and exploratory comparisons without writing artifacts or updating lifecycle state. Execution outcomes are maintained in [Results and Insights](Results_and_Insights.md).

> **Execution-platform status:** The platform-aware notebook completed the ten-experiment E000–E009 read-only examination in Colab, analyzing eighteen retained method results and 73 paired comparisons. CARC initialization is implemented and statically validated, pending its first CARC examination run.

## 1. Purpose

Notebook 28 is the read-only examination layer for completed Part 2 experiments. It discovers every eligible experiment in `experiment_registry.json`, verifies its persisted Notebook 26 and Notebook 27 evidence, reconstructs the complete held-out NExT-QA results, evaluates every retained prediction method, and compares all compatible experiments on identical test questions.

The notebook presents per-experiment metrics, method-family omnibus tests across all eligible experiments, labeled primary, secondary, and exploratory paired effects, rankings, error summaries, and comparative figures. It does not train models, generate predictions, select an experiment, create analysis files, or modify experiment manifests and registries.

## 2. Scope and Dependencies

Notebooks 21–27 generate and persist canonical project data. Notebook 28 consumes that immutable evidence and renders a reproducible examination in the active notebook session.

Notebook 26 supplies semantic-evaluation evidence for experiments that evaluate a student semantic representation. The registered frozen-CLIP baseline, frozen-CLIP localization, derived latent-only experiments, and derived representation-reuse experiments such as E009 explicitly mark their local Notebook 26 stage as not applicable. E009 separately verifies the E003 Notebook 25 source artifact it reuses. Notebook 27 supplies the frozen held-out predictions, metrics, method-selection provenance, validation report, and readiness signal required for every experiment.

Notebook 28 is responsible for:

- applying optional experiment inclusion and exclusion filters;
- discovering all registered experiments when the inclusion list is empty;
- validating experiment identity, lifecycle state, representation-family applicability, derived-source lineage, artifact manifests, checksums, and required upstream validation gates;
- reconstructing the complete held-out test inventory for every eligible experiment;
- computing per-method accuracy, video-clustered bootstrap intervals, question-type results, choice distributions, and error summaries;
- comparing supervised and parameter-free methods within each experiment with video-clustered inference;
- ranking experiments and running a cluster-aware omnibus test within each method family;
- computing labeled primary, secondary, and optional exploratory paired effects with video-clustered uncertainty, cluster sign-flip tests, Holm correction for prespecified comparisons, and descriptive question-level McNemar values; and
- displaying comparative tables and figures without writing files.

Notebook 28 does not persist a `notebook_28_analysis` stage. The obsolete Notebook 28 directories created by earlier implementations were removed from the canonical experiment folders and retained only as recoverable historical evidence under `archive/legacy_notebook_28_20261013T181310Z/`.

## 3. Configuration

The notebook supports both `colab` and `carc` execution. Step 0 defines the platform bootstrap before the shared configuration is imported:

| Setting | Purpose |
|---|---|
| `EXECUTION_PLATFORM` | Selects `colab` or `carc`. |
| `RUNTIME_ROOT` | Selects temporary runtime storage and the notebook-managed repository checkout location. |
| `PERSISTENT_ROOT` | Selects Google Drive's `MyDrive` root in Colab or the equivalent persistent filesystem root on CARC. |
| `GITHUB_TOKEN_PATH` | Remains `None` in Colab and identifies the protected GitHub token file on CARC. |

Colab reads `GITHUB_TOKEN` from Colab Secrets and mounts Google Drive when required. CARC reads the token from `GITHUB_TOKEN_PATH` and uses its mounted filesystems directly. The notebook exports the selected roots as `VIDEOQA_RUNTIME_ROOT` and `VIDEOQA_PERSISTENT_ROOT` before importing `videoqa_part2_config.py`, so downstream path construction is platform-independent. Notebook 28 remains read-only on both platforms and has no persistent-write authorization control.

Step 0 contains only read-only discovery and uncertainty controls. Canonical paths are resolved through `videoqa_part2_config.py`.

| Setting | Default | Purpose |
|---|---:|---|
| `INCLUDE_EXPERIMENTS` | `()` | Discovers every registered experiment when empty or restricts examination to exact canonical names. |
| `EXCLUDE_EXPERIMENTS` | `()` | Removes named experiments before eligibility validation. |
| `PRIMARY_COMPARISONS` | E001/E003, E000/E005, E005/E006, E000/E007, E003/E008, and E009/E003 | Declares the checkpoint-selection, localization, segment-duration, Conv3D, and temporal-attention comparisons. |
| `SECONDARY_COMPARISONS` | E000/E001, E000/E002, E000/E006, E001/E002, E001/E008, E009/E000, and E009/E006 | Declares supporting teacher-reference, representation-interface, architecture, and E009 reference comparisons. |
| `REPORT_EXPLORATORY_ALL_PAIRS` | `True` | Displays every remaining compatible pair with an explicit exploratory label. |
| `BOOTSTRAP_REPLICATES` | `2000` | Sets the replicate count for video-clustered accuracy and paired-difference intervals. |
| `PERMUTATION_REPLICATES` | `5000` | Sets the replicate count for cluster-aware omnibus and paired sign-flip tests. |
| `CONFIDENCE_LEVEL` | `0.95` | Sets the percentile confidence level. |
| `RANDOM_SEED` | `42` | Controls deterministic bootstrap and permutation resampling. |
| `VERBOSE` | `True` | Enables detailed validation and presentation output. |

Notebook 28 always examines complete persisted held-out results. It has no development-scope control and no persistent-write authorization control.

## 4. Required Inputs

- NExT-QA `test.csv` for held-out labels, video identities, and question types.
- For every eligible experiment, `representation_videoqa_predictions.csv`, `representation_videoqa_metrics.csv`, `representation_videoqa_summary.csv`, `representation_videoqa_validation.csv`, `representation_videoqa_configuration.json`, and `representation_videoqa_manifest.csv` from Notebook 27.
- For applicable student-semantic experiments, `semantic_evaluation_metrics.csv`, `semantic_evaluation_summary.csv`, `semantic_evaluation_validation.csv`, `semantic_evaluation_configuration.json`, and `semantic_evaluation_manifest.csv` from Notebook 26.
- Each experiment's `experiment_manifest.json`.
- `experiment_registry.json` for canonical discovery and identity validation.
- `videoqa_part2_config.py` for canonical path resolution.
- A Colab or CARC runtime with NumPy, pandas, Matplotlib, access to the configured persistent root, and private-repository authentication through the platform-specific token source.

No GPU is required. Notebook 28 analyzes retained tabular results and does not execute a neural model.

## 5. Processing Workflow

<a href="images/workflows/28_Analyze_Results_workflow.png" target="_blank">
  <img src="images/workflows/28_Analyze_Results_workflow.png" width="800" alt="Notebook 28 read-only all-experiment comparison workflow">
</a>

1. Configure optional experiment filters and nonparametric uncertainty controls.
2. Initialize the selected execution environment, load the canonical configuration and experiment registry, and discover registered experiments.
3. Validate experiment identity, registry-manifest agreement, representation-family applicability, derived-source lineage, required lifecycle states, upstream artifacts, full-scope summaries, validation gates, sizes, and SHA-256 checksums.
4. Load NExT-QA test metadata, reconstruct canonical annotation identifiers, and require exact held-out coverage for every eligible experiment.
5. Reshape each experiment's validation-selected supervised predictions and retained parameter-free predictions into method-aware evaluation records.
6. Compute complete held-out accuracy, video-clustered bootstrap confidence intervals, question-type performance, choice distributions, and error summaries.
7. Compute paired supervised-versus-parameter-free effects within each experiment using video-clustered intervals and cluster sign-flip tests.
8. Rank experiments and run one cluster-aware omnibus test within every method family represented by at least two eligible experiments.
9. Report the prespecified primary and secondary paired comparisons, apply Holm correction across those tests, evaluate E009's oriented supervised success criterion against E003, and label any remaining compatible pairs as exploratory.
10. Display comparative accuracy and question-type figures in the notebook session.
11. Summarize discovered experiments, eligible experiments, evaluated methods, method-family tests, experiment pairs, and paired comparisons while confirming that no persistent writes or lifecycle updates occurred.

## 6. Validation

| Gate | Requirement |
|---|---|
| Registry identity | Every analyzed experiment has one registry entry whose ID, path, manifest SHA-256, and experiment manifest agree. |
| Representation lineage | Every representation family is recognized. Derived experiments verify the current registered source manifest and compare immutable Notebook 27 configuration provenance through the stable source experiment, stage, stage-configuration, artifact, representation-family, and changed-factor fields. An execution-time source-manifest hash may differ after a metadata-only lifecycle update. |
| Notebook 26 lifecycle | Student-semantic experiments require a completed full Notebook 26 stage; frozen-CLIP, latent-only derived, and E009 representation-reuse experiments require an explicit local `not_applicable` state. |
| Notebook 27 lifecycle | Every experiment requires a completed full Notebook 27 stage and a positive Notebook 28 readiness signal. |
| Artifact integrity | Every consumed report and configuration matches the size and SHA-256 recorded by its upstream manifest. |
| Required upstream gates | Required Notebook 26 and Notebook 27 validation rows pass. |
| Evaluation records | Predictions provide unique in-range choices with exact annotation and video coverage for all 8,564 held-out questions. |
| Method scope | Retained methods within an experiment use the identical annotation inventory. |
| Pairing scope | Cross-experiment comparisons require identical annotations, labels, and method families. |
| Cluster scope | Every inference table identifies `video_id` as its resampling unit and reports the number of video clusters. |
| Comparison scope | Primary and secondary experiment pairs are disjoint; undeclared compatible pairs are explicitly exploratory. |
| Finite metrics | Accuracies and confidence-interval bounds are finite. |
| Test isolation | Notebook 28 evaluates only frozen Notebook 27 predictions and performs no model or method selection. |
| Read-only boundary | No analysis artifact, experiment manifest, or registry is written or updated. |

Ineligible automatically discovered experiments are reported and excluded. An explicitly included ineligible experiment stops execution rather than being silently omitted. Bootstrap intervals resample complete videos, paired permutation tests sign-flip complete video clusters, and omnibus permutations exchange experiment labels within each video. Exact McNemar values remain available only as descriptive question-level diagnostics. Statistical significance does not establish causality when experiments differ in uncontrolled ways.

Changing results and interpretation are maintained in [Results and Insights](Results_and_Insights.md).

## 7. Generated Artifacts

Notebook 28 generates no persistent artifacts. Its results are rendered in the active notebook session as:

- experiment eligibility and validation tables;
- per-experiment method metrics and rankings;
- question-type metrics and prediction-choice distributions;
- prediction-error summaries;
- within-experiment paired comparisons;
- method-family omnibus tests across all eligible experiments;
- primary, secondary, and exploratory cross-experiment paired comparisons; and
- comparative accuracy and question-type figures.

If a presentation snapshot is required, the executed notebook may be exported manually as HTML or PDF. Such an export is presentation material rather than a canonical experiment artifact.
