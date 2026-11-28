---
title: 29 Dog-Cat Semantic Alignment
parent: Notebooks
nav_order: 29
has_toc: false
---

# 29 Dog-Cat Semantic Alignment

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/29_Dog-Cat_Semantic_Alignment.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open 29 Dog-Cat Semantic Alignment in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

## 1. Purpose

Notebook 29 evaluates whether the E003 student semantic representation preserves dog-versus-cat information present in the E000 CLIP video representation. It scores NExT-QA video candidates against frozen CLIP text prompts for dog and cat, compares the two video representations, and provides a FiftyOne interface for visual review.

The experiment is designed to find concrete examples where a visible dog is identified as a dog by both representations, while also examining cat examples and prediction failures.

## 2. Scope and Dependencies

- **Experiment:** E010 — Dog-Cat Semantic Alignment.
- **Execution:** Google Colab. The notebook restores the compressed NExT-QA video archive from Google Drive to Colab runtime storage for video review.
- **Scored split:** Validation only. Test scoring is disabled unless explicitly enabled in Step 0.
- **Candidate scope:** Videos selected from NExT-QA annotations containing dog/cat references. These are annotation-derived candidate labels, not verified visual labels.
- **Source representations:** E000 CLIP video representations and E003 student semantic representations, both 512-dimensional and paired by video ID.
- **Prompt encoder:** Frozen `openai/clip-vit-base-patch32`, loaded at the pinned model revision recorded in the notebook configuration.
- **Visualization:** FiftyOne runs in the Colab notebook and uses the restored local video files plus E010 scores and review fields.

This notebook consumes completed upstream artifacts; it does not train the student model or regenerate the E000/E003 representations.

## 3. Configuration

Step 0 selects the E010 experiment, E000 and E003 source artifacts, annotation splits, dog/cat prompts, candidate limit, test-scoring gate, FiftyOne settings, and Google Drive write control.

The initial run scores validation candidates only, with no candidate cap. Dog/cat matches are found in configured NExT-QA question and answer text fields. `ENABLE_GOOGLE_DRIVE_WRITES` controls whether finalized local E010 artifacts are copied to the experiment’s Google Drive output directory in Step 14; it does not trigger a recomputation of scores.

## 4. Required Inputs

- Verified E000 CLIP video representation artifact set `set_001`.
- Completed E003 Notebook 25 student semantic representations and their manifest.
- NExT-QA question annotations for the configured splits.
- The compressed NExT-QA video archive in Google Drive, restored to the Colab runtime by Step 1.
- The Part 2 configuration module and its path, registry, and validation helpers.

The notebook verifies source manifests, checksums, artifact coverage, video IDs, embedding dimensions, and split assignments before scoring.

## 5. Processing Workflow

1. Configure E010 and initialize Colab, Google Drive, the Part 2 repository, and the local NExT-QA video cache.
2. Resolve and verify E000, E003, and annotation inputs.
3. Select dog/cat candidate videos from validation annotations and align their E000 and E003 vectors by video ID.
4. Validate embedding health and measure paired teacher/student cosine similarity and geometry diagnostics.
5. Encode the configured dog/cat prompts with the pinned frozen CLIP text model. Score each candidate video representation against both prompt vectors.
6. Compute annotation-derived dog/cat metrics and build a review queue for model agreements, disagreements, and overlapping candidates.
7. Save and validate the E010 CSV, JSON, and prompt-embedding artifacts locally; optionally persist them to Google Drive.
8. Build the E010 FiftyOne dataset in Colab for video-level inspection.

## 6. Validation and Interpretation

Validation checks cover input manifests and hashes, unique and aligned video IDs, 512-dimensional finite nonzero vectors, unit-normalized prompt vectors, candidate coverage, scoring gates, and output checksums.

For the initial validation run, 78 candidate videos were scored: 60 dog-only, 16 cat-only, and 2 overlapping candidates. Against the annotation-derived labels, E000 achieved 98.3% dog accuracy and 87.5% cat accuracy; E003 achieved 100% dog accuracy and 0% cat accuracy. E003 predicted dog for every scored candidate. These figures describe agreement with the annotation-derived candidate targets, not verified object-recognition accuracy.

Visual review has confirmed two videos with visible dogs for which both models predict dog (video IDs `9409566840` and `2834146886`). Other reviewed cases show why visual checking matters: a visible cat was predicted as dog by both models in video `4136617240`, while another cat-target candidate (`8604794910`) contained neither a visible dog nor cat.

Paired cosine similarity measures overall representation alignment; dog/cat prompt scores on visually checked clips address concept recognition. A high paired cosine does not by itself establish dog/cat recognition. FiftyOne review and scatterplots are qualitative support and should be interpreted alongside these quantitative checks.

## 7. Generated Artifacts

The notebook writes these artifacts under the E010 Notebook 29 output directory:

- `e010_dog_cat_candidates.csv` — candidate annotations and matched evidence.
- `e010_dog_cat_video_scores.csv` — E000/E003 dog and cat scores, predictions, margins, and review fields.
- `e010_dog_cat_metrics.csv` — annotation-derived split and condition metrics.
- `e010_dog_cat_prompt_embeddings.npz` — frozen CLIP dog/cat prompt vectors.
- `e010_dog_cat_summary.json` — run summary and interpretation limits.
- `e010_dog_cat_configuration.json` — configuration and provenance.
- `e010_dog_cat_run_manifest.json` — artifact sizes and SHA-256 checksums.

Step 14 copies and verifies these seven files in Google Drive when writes are enabled. The FiftyOne dataset and active App view are runtime objects; the App display itself is not a persisted artifact. Final dog-thumbnail screenshots and side-by-side E000/E003 embedding dot maps remain visualization deliverables to capture or generate for the completed results package.
