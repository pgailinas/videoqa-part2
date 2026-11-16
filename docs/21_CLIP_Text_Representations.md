---
title: 21 CLIP Text Representations
parent: Notebooks
nav_order: 21
has_toc: false
---

# 21 CLIP Text Representations

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/21_CLIP_Text_Representations.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open 21 CLIP Text Representations in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

> **Implementation status:** Complete. Notebook 21 implements validated CLIP text generation with versioned, immutable shared artifact sets.

> **Execution-platform status:** Colab development execution was revalidated after the platform update; CARC initialization is implemented and statically validated, pending its first CARC execution.

## 1. Purpose

Notebook 21 generates reusable, normalized CLIP text representations for NExT-QA multiple-choice question-answer candidates.

For every NExT-QA annotation, the notebook constructs five combined text inputs—one for each candidate answer—using the following format:

```text
Question: <question>
Answer: <candidate answer>
```

The matching tokenizer and frozen pretrained CLIP text encoder convert each combined input into a normalized 512-dimensional representation. The resulting records form a reusable Part 2 text-representation dataset.

NExT-QA annotations provide the only ground-truth labels used by this workflow. CLIP embeddings are learned model representations and do not provide an additional source of ground truth.

## 2. Scope and Dependencies

Notebook 21 constructs the NExT-QA question-answer candidate records, encodes them with the frozen CLIP text encoder, validates the resulting representation dataset, and saves the completed artifacts. It does not process video files, generate video segments, train a model, or produce VideoQA predictions.

The completed text representations are consumed by Notebook 24 for validation-only semantic checkpoint selection, Notebook 26 for semantic recognition evaluation, and Notebook 27 for formal VideoQA evaluation.

The notebook operates under these experimental boundaries:

- NExT-QA annotations are the only ground-truth source.
- The pretrained CLIP text encoder is frozen and used only for representation extraction.
- CLIP representations are learned features, not independent semantic labels or ground truth.
- Each question-answer candidate is encoded independently using the same fixed text template.
- Changing the CLIP model, tokenizer, normalization method, or question-answer template creates a different representation condition and requires regeneration.
- Any future fine-tuning or supervised QA prediction head must be treated and reported as a separate experimental condition.

## 3. Configuration

The notebook supports both `colab` and `carc` execution. Step 0 defines the platform bootstrap before the shared configuration is imported:

| Setting | Purpose |
|---|---|
| `EXECUTION_PLATFORM` | Selects `colab` or `carc`. |
| `RUNTIME_ROOT` | Selects temporary runtime storage and the notebook-managed repository checkout location. |
| `PERSISTENT_ROOT` | Selects Google Drive's `MyDrive` root in Colab or the equivalent persistent filesystem root on CARC. |
| `GITHUB_TOKEN_PATH` | Remains `None` in Colab and identifies the protected GitHub token file on CARC. |

Colab reads `GITHUB_TOKEN` from Colab Secrets and mounts Google Drive when required. CARC reads the token from `GITHUB_TOKEN_PATH` and uses its mounted filesystems directly. The notebook exports the selected roots as `VIDEOQA_RUNTIME_ROOT` and `VIDEOQA_PERSISTENT_ROOT` before importing `videoqa_part2_config.py`, so downstream path construction is platform-independent. `ENABLE_GOOGLE_DRIVE_WRITES` retains its historical name for compatibility; on CARC it authorizes writes beneath `PERSISTENT_ROOT` rather than Google Drive.

Step 0 defines the notebook-level execution controls:

| Setting | Purpose |
|---|---|
| `REQUIRE_CUDA` | Requires a CUDA-capable GPU when enabled. |
| `DEVELOPMENT_SUBSET_SIZE` | Sets the number of annotations used in development mode. |
| `GENERATE_FULL_DATASET` | Selects development-subset or full-dataset generation. |
| `CLIP_TEXT_ARTIFACT_SET_ID` | Selects the versioned Notebook 21 shared artifact set. |
| `VERBOSE` | Controls detailed progress reporting. |
| `ENABLE_GOOGLE_DRIVE_WRITES` | Authorizes persistent access for a complete-dataset run. |
| `CREATE_NEW_ARTIFACT_SET` | Separately authorizes creation of a previously absent shared set. |

Model identifiers, NExT-QA schema fields, batch size, random seed, and output paths are loaded from the shared Part 2 configuration module rather than redefined in the notebook. The CLIP text encoder remains frozen throughout representation generation.

### 3.1 Development Mode

Development mode selects a deterministic subset from the configured evaluation split. It validates repository and dataset access, question-answer record construction, model loading and inference, representation generation and normalization, validation logic, and local artifact writing. Development runs cannot promote persistent shared artifacts.

### 3.2 Full-Dataset Mode

Full-dataset mode processes all NExT-QA train, validation, and test annotations. With both persistent-write and new-set authorization, it may create a previously absent artifact set. A completed shared set is immutable and is verified rather than overwritten.

## 4. Required Inputs

- `src/videoqa_part2_config.py` and the Notebook Step 0 execution controls.
- NExT-QA `train.csv`, `val.csv`, and `test.csv` question-answer annotations.
- Pretrained `openai/clip-vit-base-patch32` text model and matching CLIP processor/tokenizer.
- Private-repository access through the Colab `GITHUB_TOKEN` secret or the protected CARC token file.
- A CUDA-capable GPU when `REQUIRE_CUDA` is enabled.
- Optional persistent-storage access when full-run artifact writes are enabled.

## 5. Processing Workflow

The following diagram summarizes the Notebook 21 inputs, processing stages, and generated artifacts.

<a href="images/workflows/21_CLIP_Text_Representations_workflow.png" target="_blank">
  <img src="images/workflows/21_CLIP_Text_Representations_workflow.png" width="800" alt="Notebook 21 CLIP text representation workflow">
</a>

1. Configure notebook execution controls.
2. Authenticate to GitHub, clone or update the private Part 2 repository, and load the shared configuration.
3. Initialize the selected persistent-storage interface only when writes are enabled.
4. Load and combine the NExT-QA train, validation, and test annotations.
5. Define and display the active CLIP text representation configuration.
6. Verify the Python, PyTorch, CUDA, GPU, Transformers, and CLIP runtime dependencies.
7. Select the development subset or complete NExT-QA dataset.
8. Construct five combined question-answer candidate records per annotation.
9. Load the frozen pretrained CLIP text encoder and matching processor.
10. Generate and normalize the CLIP text representations in batches.
11. Validate the generated representation dataset.
12. Save, reload, and verify the local representation dataset and summary.
13. For an authorized full run, verify or create the immutable shared artifact set and registry entry.
14. Display representative records and summarize the completed run.

### 5.1 Question-Answer Candidate Records

Each NExT-QA annotation contains one question, five candidate answers, and one ground-truth answer index. Notebook 21 expands each annotation into five records so that every candidate answer receives its own combined question-answer text representation.

Each generated record retains:

- a unique representation record identifier;
- dataset split;
- video identifier;
- question identifier;
- annotation identifier;
- complete question text;
- candidate-answer text;
- candidate index;
- combined question-answer text;
- ground-truth answer index;
- ground-truth answer text; and
- representation source.

The representation columns use the standardized naming pattern `clip_text_000` through `clip_text_511`.

## 6. Validation

Notebook 21 validates the generated dataset before the completed files are saved. The checks include:

- required NExT-QA fields;
- valid development or full-dataset selection;
- one record for each of the five answer choices per annotation;
- unique representation record identifiers;
- `question_answer` text type for every record;
- expected representation row count;
- numeric embedding columns;
- missing embedding values;
- duplicate record identifiers; and
- generated embedding dimensionality.

Before persistent promotion, Notebook 21 reloads both retained local CSV files and verifies the representation columns, row count, record identifiers, embedding columns, and summary records against the validated in-memory results.

Persistent completion additionally requires matching sizes and SHA-256 checksums, a valid `shared_artifact_manifest.json`, exactly one matching entry in `shared_artifact_registry.json`, and containment beneath the canonical Part 2 shared root. Run-specific counts and measurements are maintained in [Results and Insights](Results_and_Insights.md).

## 7. Generated Artifacts

| Artifact | Purpose | Location |
|---|---|---|
| `clip_text_representations.csv` | Retained NExT-QA metadata and one normalized 512-dimensional representation for every question-answer candidate. | Local text output; `representations/` when promoted |
| `clip_text_representation_summary.csv` | Configuration and high-level validation results for the representation artifact. | Local text output; `representations/` when promoted |
| `shared_artifact_manifest.json` | Artifact-set identity, provenance, relative paths, sizes, and checksums. | Promoted artifact-set root only |
| `shared_artifact_registry.json` | Canonical registration of the completed immutable shared artifact set. | Part 2 shared root for promoted sets only |

The summary records the dataset mode and included splits, NExT-QA ground-truth source, CLIP model and batch size, representation scope and answer mode, representation and annotation counts, unique video count, answer choices per question, embedding dimensions, and missing embedding values.

Repository-local outputs are written to:

```text
<RUNTIME_ROOT>/videoqa-part2/outputs/representations/clip/text/
```

When persistent writes are enabled, outputs are written exclusively to:

```text
<PERSISTENT_ROOT>/VideoQA_Part2/shared/notebook_21_clip_text/<artifact_set_id>/
```

Only `clip_text_representations.csv` and `clip_text_representation_summary.csv` are retained for local development runs. The manifest and shared-registry entry are lifecycle outputs created or verified only when a complete run is explicitly authorized for persistent promotion.

The shared registry is `<PERSISTENT_ROOT>/VideoQA_Part2/shared/shared_artifact_registry.json`. Notebook 21 does not read from or write to Part 1 experimental storage. Large generated representation artifacts remain outside Git.

Generate the full representation artifact once for an exact model and text-template configuration, preserve the representation CSV and matching summary as a pair, and reuse them across compatible analyses. Retain the notebook, configuration, documentation, and lightweight schemas in Git so the artifacts can be reproduced.
