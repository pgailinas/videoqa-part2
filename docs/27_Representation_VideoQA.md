---
title: 27 Representation VideoQA
parent: Notebooks
nav_order: 27
has_toc: false
---

# 27 Representation VideoQA

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/27_Representation_VideoQA.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open 27 Representation VideoQA in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

## 1. Purpose

Notebook 27 is the canonical producer of representation-based VideoQA results. It aligns NExT-QA records with immutable CLIP text representations and either a fixed video vector or an ordered segment sequence, evaluates parameter-free cosine only when the scientific condition defines that interface, trains and selects a supervised prediction method on validation data, freezes the selected method, and evaluates the held-out test split.

The notebook supports the following experiment paths:

- an existing student-semantic experiment whose upstream Notebook 25 and 26 stages are validated;
- creation of a derived student-latent experiment from a verified immutable Notebook 25 artifact owned by its source experiment; or
- creation of the reserved `E000_CLIPBaseline` experiment directly from shared Notebook 21 and 23 CLIP artifacts; or
- creation of `E005_QuestionOnlyMaxSegment`, which encodes each pure question with frozen CLIP and selects one existing Notebook 23 segment vector for all five candidate answers;
- creation of `E006_QuestionOnlyTop2Segments`, which averages the two most question-relevant segment vectors; or
- creation of `E007_CLIPThreeSecondSegments`, which uses verified Notebook 22 and 23 `set_002` three-second artifacts with whole-video mean pooling.
- creation of `E009_QuestionConditionedTemporalAttention`, which reuses E003's immutable ordered segment-semantic representations and learns candidate-specific soft temporal attention without updating E003.

Notebook 28 subsequently reads these retained results without changing them.

## 2. Scope and Dependencies

Notebook 27 is responsible for:

- resolving or registering the requested experiment;
- validating shared and experiment-specific provenance;
- aligning train, validation, and test QA records with text and video representations;
- constructing five-choice candidate and grouped-question datasets;
- generating parameter-free cosine predictions when the configured condition defines that interface;
- constructing padded, masked, variable-length segment batches for E009;
- learning E009 candidate-conditioned temporal attention while keeping E003 representations frozen;
- training enabled supervised fusion candidates on the training split;
- selecting the learned method exclusively from validation accuracy;
- freezing all evaluated methods before test-label access;
- computing held-out metrics and bootstrap uncertainty;
- saving, reloading, hashing, and conditionally persisting canonical artifacts; and
- recording the immutable `notebook_27_videoqa` stage.

For an existing student-semantic representation, the notebook consumes the completed Notebook 25 representation stage and validates the Notebook 26 lifecycle handoff. A derived student-latent experiment validates its source experiment, completed source Notebook 25 stage, exact latent artifact fingerprint, source configuration identity, and shared-input agreement; its own Notebooks 24–26 stages are `not_applicable`. E009 similarly verifies E003's completed Notebook 25 stage and exact segment-semantic artifact, but records its own Notebooks 24–26 as `not_applicable` because it neither retrains E003 nor creates new representations. For E000 and E005–E007, Notebooks 24–26 are also `not_applicable`, and the experiments are created and completed by Notebook 27 from shared artifacts.

The notebook does not regenerate shared question-answer or video embeddings, retrain the teacher-guided student, or perform cross-experiment analysis. E005 and E006 perform frozen CLIP text inference only to create experiment-local pure-question vectors used for segment selection. E007 consumes the separately versioned three-second Notebook 23 vectors directly. E009 attention weights are model diagnostics and are not independently verified temporal ground truth.

## 3. Configuration

The shared Colab/CARC bootstrap and storage contract are documented in [Project Directory Structure](Project_Directory_Structure.md). Notebook-specific controls follow.

Colab Step 0 selects `ARTIFACT_ACCESS_MODE`. The checked-in `public_download` mode clones the public GitHub repository anonymously and stages only the artifacts derived from the active experiment, source experiment, representation family, and aggregation method. The checked-in E009 development condition downloads ten files from the public [`VideoQA_Part2` folder](https://drive.google.com/drive/folders/1sA0qPwQeIMXXqJrMMIKTWOBN0_obuMRJ) beneath `/content/VideoQA_Part2`: six shared lifecycle/data files, the experiment registry, and three E003 source files. Its target E009 manifest is intentionally not staged because this configuration uses the documented unregistered local-development path. Existing files are reused, required files fail fast when absent, progress is reported every 30 seconds, and persistent writes remain disabled. The `mounted` mode retains the existing `/content/drive/MyDrive/VideoQA_Part2` path for authorized reads and writes. CARC retains its configured filesystem roots.

All run-specific controls are defined in Step 0. Stable paths, filenames, supported representation families, and lifecycle locations come from `videoqa_part2_config.py`.

| Setting | Purpose |
|---|---|
| `EXPERIMENT_NAME` | Selects an existing experiment or names an explicitly authorized new baseline, localization, or derived experiment. |
| `EXPERIMENT_CATEGORY` / `EXPERIMENT_OBJECTIVE` | Define identity metadata when creating an experiment. |
| `CREATE_NEW_EXPERIMENT` | Authorizes registration of a new canonical experiment. |
| `SOURCE_EXPERIMENT_NAME` | Identifies the immutable source experiment for a derived representation evaluation. |
| `SOURCE_CLIP_TEXT_ARTIFACT_SET_ID` | Selects the immutable Notebook 21 text set. |
| `SOURCE_SEGMENT_ARTIFACT_SET_ID` | Selects the segment metadata set used to verify ordered temporal lineage. |
| `SOURCE_CLIP_VIDEO_ARTIFACT_SET_ID` | Selects the immutable Notebook 23 video set. |
| `PUBLIC_ARTIFACT_REQUIRED_RELATIVE_PATHS` | Derives the exact shared, lifecycle, and selected representation files staged in public-download mode. |
| `PUBLIC_ARTIFACT_DOWNLOAD_ESTIMATE_MINUTES` | Displays the conservative ten-minute first-run estimate before downloads begin. |
| `PUBLIC_ARTIFACT_PROGRESS_INTERVAL_SECONDS` | Reports completed-file progress every 30 seconds. |
| `VIDEO_REPRESENTATION_FAMILY` | Selects `clip`, `student_latent`, or `student_semantic`. |
| `VIDEO_AGGREGATION_METHOD` | Selects `whole_video_mean`, `question_max_segment`, `question_top_k_segments`, or `question_answer_temporal_attention`. |
| `LOCALIZATION_TOP_K` | Selects the number of segments averaged by `question_top_k_segments`; inactive for other aggregation methods. |
| `QUESTION_TEXT_TEMPLATE` | Defines the pure-question input used only for question-conditioned localization. |
| `RUN_FULL_VIDEOQA_EVALUATION` | Chooses deterministic development subsets or complete splits. |
| Development question counts | Bound train, validation, and test development scopes. |
| `ENABLED_LEARNED_METHODS` | Defines candidates eligible for validation-only selection. |
| Training hyperparameters | Control epochs, batch size, optimizer, hidden dimension, and dropout. |
| Attention hyperparameters | For E009, control attention heads, layers, feed-forward dimension, sinusoidal positional encoding, and padding-mask behavior. |
| `RANDOM_SEED` / `BOOTSTRAP_REPLICATES` | Control deterministic sampling and uncertainty estimates. |
| `ENABLE_GOOGLE_DRIVE_WRITES` | Separately authorizes canonical persistence. |

The baseline, localization, and derived-experiment creation paths require `CREATE_NEW_EXPERIMENT = True`, full evaluation, and persistent writes before a canonical stage can be completed. Existing experiment reruns must comply with completed-stage immutability.

### 3.1 Development Mode

Development mode selects deterministic, label-stratified subsets. It validates the full workflow locally but cannot complete the canonical stage.

### 3.2 Full-Dataset Mode

Full mode evaluates every available record in each split. Persistent promotion additionally requires all gates to pass and persistent writes to be explicitly enabled.

## 4. Required Inputs

All runs require:

- NExT-QA `train.csv`, `val.csv`, and `test.csv`;
- `clip_text_representations.csv` from Notebook 21;
- `clip_video_representations.csv` from Notebook 23, or `clip_video_segment_representations.csv` for question-localized CLIP;
- the corresponding shared artifact manifests and shared registry;
- `experiment_registry.json`; and
- `videoqa_part2_config.py`.

Existing student-semantic runs additionally require:

- `student_video_semantic_representations.csv` from Notebook 25;
- `student_representation_manifest.csv`;
- an existing experiment manifest whose Notebook 26 stage has an accepted lifecycle state.

Derived student-latent runs instead require the source experiment's:

- `student_video_latent_representations.csv` and `student_representation_manifest.csv` from Notebook 25;
- completed Notebook 25 configuration fingerprint and artifact checksum evidence; and
- source experiment manifest and registry entry.

E009 requires the source E003 experiment's:

- `student_segment_semantic_representations.csv` with `segment_id`, `segment_index`, `sampled_frame_indices`, split, video identity, and 512 semantic dimensions;
- completed Notebook 25 representation manifest and exact artifact SHA-256;
- source experiment manifest and registry entry; and
- verified contiguous segment ordering for every scoped video.

The derived run records the source experiment manifest SHA-256 observed at execution time together with the stable source experiment, source stage, stage-configuration, artifact, representation-family, and changed-factor fields. The execution-time manifest hash is historical provenance. If later metadata-only lifecycle maintenance changes the current source manifest hash, the completed Notebook 27 configuration and artifacts remain immutable; downstream validation must revalidate the current source manifest while comparing the stable lineage fields.

E000 and E007 use their configured shared CLIP video vectors directly. E005 and E006 use shared CLIP segment vectors and create one pure-question embedding per scoped question before selecting the maximum-similarity segment or averaging the top-k segments. E009 uses E003 student artifacts but does not require a local Notebook 26 stage because it is a derived representation-reuse experiment. None of these paths retrains a representation learner.

The public dependency list follows the same branches. Hard-localization runs stage `clip_video_segment_representations.csv`; other runs stage `clip_video_representations.csv`. Derived runs stage only the selected source experiment representation and its Notebook 25 manifest. Direct student runs stage the selected video-level student family and its manifest. A target experiment manifest is required except for the checked-in unregistered E009 development path. The NExT-QA question CSVs come from the repository's `datasets` sparse-checkout directory rather than Google Drive.

## 5. Processing Workflow

<a href="images/workflows/27_Representation_VideoQA_workflow.png" target="_blank">
  <img src="images/workflows/27_Representation_VideoQA_workflow.png" width="800" alt="Notebook 27 representation-based VideoQA workflow">
</a>

1. Configure experiment identity, source artifact sets, representation family, evaluation scope, learned methods, uncertainty, and persistence.
2. Initialize the environment, load configuration, and resolve shared and experiment paths.
3. Resolve an existing experiment or register an authorized baseline, localization, or derived experiment.
4. Validate applicable lifecycle states, manifests, fingerprints, checksums, source files, and derived-source lineage.
5. Normalize NExT-QA records, select development or full scopes, seal test labels, and validate split isolation.
6. Load and align CLIP text vectors with the selected CLIP or student representation family; for E005 and E006, encode pure questions and select one or the top-k existing segments per question; for E009, retain every ordered E003 segment vector.
7. Validate representation dimensions, finite values, nonzero norms, uniqueness, and complete split coverage.
8. Construct candidate-level records and grouped five-choice samples, padding variable-length E009 sequences only within each batch.
9. Generate parameter-free cosine predictions only when the configured scientific condition defines that interface; E009 explicitly records it as not applicable.
10. Train enabled supervised candidates on training data and select a method only from validation accuracy. E009 applies deterministic positional encodings and candidate-conditioned cross-attention with a valid-segment mask.
11. Freeze methods and generate test predictions before joining sealed test labels; retain E009 attention weights and top-attended segment identifiers as diagnostics.
12. Validate coverage, isolation, and applicable attention gates, then compute accuracy, question-type results, and bootstrap intervals.
13. Save, reload, hash, and verify the local artifacts.
14. For an authorized full run, persist the artifacts and atomically complete the Notebook 27 experiment stage.

## 6. Validation

| Gate | Requirement |
|---|---|
| Experiment identity | Configuration, manifest, and registry identity agree, or an explicitly authorized baseline, localization, or derived experiment is registered consistently. |
| Upstream lifecycle | Student-semantic runs require completed Notebook 25 and Notebook 26 evidence; E000, E005–E007, derived latent-only experiments, and E009 require the appropriate local upstream stages to be explicitly `not_applicable`, with E009 separately validating E003's source Notebook 25 stage. |
| Derived-source lineage | A derived experiment identifies one registered source experiment and verifies its source stage, artifact path, size, SHA-256, configuration fingerprint, shared inputs, and stable execution-time lineage fields. |
| Artifact integrity | All applicable upstream and generated files match recorded sizes and SHA-256 values. |
| QA schema and isolation | Each question has five choices and a valid label, split identifiers are disjoint, and test labels remain sealed until prediction freeze. |
| Representation alignment | Every candidate has one text vector and every question receives either one video vector or one complete ordered segment sequence. E005 and E006 require one question-conditioned selection shared across all five candidates; E009 requires contiguous ordered E003 segments aligned to every candidate. |
| Temporal attention | E009 attention values are finite, normalized over valid unmasked segments, aligned with segment metadata, and allowed to vary by answer candidate. Padding cannot receive attention mass. |
| Numeric health | Representations and scores are finite and vectors are nonzero. |
| Method selection | Learned candidates use training data and are selected only on validation accuracy. |
| Prediction coverage | Exactly one in-range prediction exists for every scoped test annotation. |
| Persistent promotion | Only an authorized, validated full run may create the canonical completed stage. |

The parameter-free baseline is available only when video and text dimensions match and the experiment defines parameter-free cosine as a valid interface. E009 intentionally does not. Accuracy values belong in [Results and Insights](Results_and_Insights.md).

## 7. Generated Artifacts

| Artifact | Purpose |
|---|---|
| `representation_videoqa_predictions.csv` | Frozen test predictions and candidate scores for the selected supervised and applicable parameter-free methods; localized runs record selected segments, while E009 records per-candidate attention weights and top-attended segment identifiers. |
| `representation_videoqa_metrics.csv` | Overall and question-type held-out metrics with uncertainty. |
| `representation_videoqa_summary.csv` | Completion, representation, selected-method, scope, accuracy, and persistence summary. |
| `representation_videoqa_model.pt` | Frozen selected supervised model and configuration identity. |
| `representation_videoqa_validation.csv` | Consolidated source, alignment, isolation, prediction, and persistence gates. |
| `representation_videoqa_configuration.json` | Complete evaluation protocol and deterministic configuration fingerprint. |
| `representation_videoqa_manifest.csv` | Paths, byte sizes, and SHA-256 checksums for generated artifacts. |
| `experiment_manifest.json` | Canonical experiment lifecycle with the completed Notebook 27 stage. |
| `experiment_registry.json` | Registry entry and refreshed manifest checksum. |

Development artifacts remain local. Full artifacts are persisted only after every required gate passes. Notebook 28 consumes the frozen `representation_videoqa_predictions.csv` for each selected E000–E009 experiment and produces no canonical experiment files.
