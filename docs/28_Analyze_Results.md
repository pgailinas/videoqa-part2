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

## 1. Purpose

Notebook 28 is the read-only analysis layer for the ten canonical Part 2 VideoQA experiments E000–E009. It loads each experiment's frozen Notebook 27 prediction table, reconstructs the common held-out NExT-QA records, evaluates every retained prediction method, and compares compatible experiments on identical test questions.

The notebook presents per-experiment metrics, method-family omnibus tests, labeled primary, secondary, and exploratory paired effects, rankings, error summaries, and comparative figures. It does not train models, generate predictions, select an experiment, create experiment analysis artifacts, or modify lifecycle metadata.

## 2. Scope and Dependencies

Notebook 27 supplies the frozen held-out prediction table used for each selected experiment. Notebook 28 treats that table as its analysis interface and does not independently audit upstream Notebook 25 or Notebook 26 evidence, experiment registries, lifecycle manifests, lineage, readiness signals, validation reports, configurations, checksums, or artifact manifests.

Notebook 28 is responsible for:

- selecting experiments from the fixed E000–E009 canonical VideoQA roster;
- aligning Notebook 27 predictions with the complete held-out NExT-QA test inventory;
- computing per-method accuracy, video-clustered bootstrap intervals, question-type results, choice distributions, and error summaries;
- comparing supervised and parameter-free methods within each experiment;
- ranking experiments and running a cluster-aware omnibus test within each method family;
- computing labeled primary, secondary, and optional exploratory paired effects; and
- displaying comparison tables and figures without writing experiment evidence.

E010 remains a separate Notebook 29 semantic diagnostic and is not included in the Notebook 28 VideoQA roster. Notebook 28 does not persist a `notebook_28_analysis` lifecycle stage.

## 3. Configuration

The shared Colab/CARC bootstrap and storage contract are documented in [Project Directory Structure](Project_Directory_Structure.md). Notebook 28 has no persistent-write authorization control.

The checked-in Colab `public_download` mode clones the public repository and indexes the public `VideoQA_Part2` artifact folder. It downloads only `representation_videoqa_predictions.csv` for each selected experiment—10 files for the default E000–E009 roster. Existing local files are reused. The `mounted` mode reads the same files from `/content/drive/MyDrive/VideoQA_Part2`, and CARC uses its configured filesystem roots.

| Setting | Default | Purpose |
|---|---:|---|
| `INCLUDE_EXPERIMENTS` | `()` | Uses the full fixed E000–E009 roster when empty or restricts analysis to named members. |
| `EXCLUDE_EXPERIMENTS` | `()` | Removes named experiments from the selected roster. |
| `PUBLIC_NOTEBOOK_28_EXPERIMENTS` | E000–E009 | Defines the canonical VideoQA analysis roster. |
| `PUBLIC_NOTEBOOK_27_PREDICTION_FILENAME` | `representation_videoqa_predictions.csv` | Defines the only experiment artifact downloaded by Notebook 28. |
| `PRIMARY_COMPARISONS` | Six prespecified pairs | Declares the main cross-experiment comparisons. |
| `SECONDARY_COMPARISONS` | Seven prespecified pairs | Declares supporting comparisons. |
| `REPORT_EXPLORATORY_ALL_PAIRS` | `True` | Displays remaining compatible pairs with an exploratory label. |
| `BOOTSTRAP_REPLICATES` | `2000` | Sets the video-clustered interval replicate count. |
| `PERMUTATION_REPLICATES` | `5000` | Sets cluster-aware omnibus and paired test replicates. |
| `CONFIDENCE_LEVEL` | `0.95` | Sets the percentile confidence level. |
| `RANDOM_SEED` | `42` | Controls deterministic resampling. |

Notebook 28 always analyzes frozen held-out predictions. It has no development-scope mode.

## 4. Required Inputs

- NExT-QA `test.csv` for held-out labels, video identities, and question types.
- One `experiments/<experiment>/notebook_27_videoqa/representation_videoqa_predictions.csv` for every selected E000–E009 experiment.
- `videoqa_part2_config.py` for canonical path resolution.
- A Colab or CARC runtime with NumPy, pandas, Matplotlib, access to the public repository, and access to the configured artifact root.

No GPU is required. The notebook analyzes retained tabular predictions and does not execute a neural model.

## 5. Processing Workflow

<a href="images/workflows/28_Analyze_Results_workflow.png" target="_blank">
  <img src="images/workflows/28_Analyze_Results_workflow.png" width="800" alt="Notebook 28 read-only analysis workflow using frozen Notebook 27 predictions">
</a>

1. Configure the fixed E000–E009 roster, optional filters, comparison tiers, and nonparametric uncertainty controls.
2. Initialize the execution environment and stage only the selected Notebook 27 prediction CSVs.
3. Load NExT-QA test metadata and align each prediction row with its held-out annotation.
4. Reshape supervised and retained parameter-free predictions into method-aware evaluation records.
5. Compute held-out accuracy, video-clustered bootstrap confidence intervals, question-type performance, choice distributions, and error summaries.
6. Compute paired supervised-versus-parameter-free effects within each experiment.
7. Rank experiments and run cluster-aware omnibus tests within method families.
8. Report primary, secondary, and exploratory paired comparisons and evaluate E009's prespecified supervised comparison with E003.
9. Display comparative figures and save the two published question-type figures.
10. Summarize selected experiments, loaded prediction files, evaluated methods, and comparisons.

## 6. Validation

Notebook 28 retains only the checks required to build valid analysis records:

| Check | Requirement |
|---|---|
| Prediction availability | Each selected experiment supplies its Notebook 27 prediction CSV. |
| Minimal schema | Prediction tables contain `annotation_id`, `video_id`, `method`, and `predicted_choice`. |
| Evaluation alignment | Annotation identifiers are unique, video identities agree with `test.csv`, choices are in range, and the complete held-out inventory is present. |
| Method scope | Retained methods within an experiment use the same annotation inventory. |
| Pairing scope | Cross-experiment comparisons use identical annotations, labels, and method families. |
| Statistical scope | Video-clustered inference keeps all questions for each sampled video; undeclared compatible pairs remain explicitly exploratory. |
| Read-only boundary | No experiment analysis artifact, lifecycle manifest, or registry is written or updated. |

These checks protect the calculations but do not recertify upstream provenance or artifact integrity. Notebook 27 and its producing workflow remain responsible for the prediction files' lifecycle and evidence contract. Statistical significance does not establish causality when experiments differ in uncontrolled ways.

Changing results and interpretation are maintained in [Results and Insights](Results_and_Insights.md).

## 7. Generated Artifacts

Notebook 28 writes no canonical experiment artifacts. It renders the loaded prediction-file inventory, per-experiment metrics and rankings, question-type results, error summaries, within-experiment comparisons, method-family omnibus tests, cross-experiment comparisons, and comparative figures in the active session.

Step 7 replaces these two published presentation images:

- `docs/images/graphs/28_question_type_accuracy_parameter_free.png`;
- `docs/images/graphs/28_question_type_accuracy_supervised.png`.

The figures are documentation presentation outputs, not canonical experiment evidence.
