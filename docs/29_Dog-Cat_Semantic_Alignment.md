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

Notebook 29 evaluates whether E000 CLIP video representations and E003 student semantic representations rank the CLIP dog or cat text prompt higher for NExT-QA validation videos. Annotation text selects the candidates; manual visual review provides the labels for the final comparison.

The notebook uses FiftyOne in Colab to inspect videos and create two figures: a supplementary shared PCA map and a signed-margin plot colored by visual-review label.

## 2. Scope and Dependencies

- **Experiment:** E010 — Dog-Cat Semantic Alignment.
- **Execution:** Google Colab. Step 1 restores the compressed NExT-QA video archive from Google Drive to Colab runtime storage for video review.
- **Scored split:** Validation only; test scoring is disabled for this run.
- **Candidate set:** 78 validation videos selected from NExT-QA question/correct-answer mentions of dog or cat.
- **Source representations:** E000 CLIP video representations and E003 student semantic representations, each 512-dimensional and paired by video ID.
- **Prompt encoder:** Frozen openai/clip-vit-base-patch32; the prompt-encoding revision is pinned in the E010 configuration.
- **Visual-review input:** e010_visual_review_labels.csv, with one label per candidate: dog, cat, both, neither, or unclear.
- **Visualization:** FiftyOne runs in the Colab notebook using the restored local video files and E010 score/review fields.

The notebook consumes completed upstream artifacts; it does not train the student or regenerate the E000/E003 representations.

## 3. Configuration and Inputs

Step 0 controls the E010 experiment, source artifact IDs, annotation splits, dog/cat prompts, candidate cap, test-scoring gate, FiftyOne settings, and Google Drive writes.

Required inputs are the verified E000 set_001 video representation artifacts, the completed E003 Notebook 25 semantic representations, NExT-QA question annotations, the compressed video archive in Google Drive, and the completed visual-review CSV. The notebook validates source manifests, checksums, candidate coverage, video IDs, embedding dimensions, and split assignments before scoring.

The prompt encoder used the pinned revision 3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268. The E000 source artifact metadata reported its revision as unavailable, so exact revision equality could not be confirmed.

## 4. Processing Workflow

1. Initialize Colab, mount Google Drive, update the Part 2 repository, and restore the local NExT-QA video cache.
2. Resolve and validate E000, E003, and annotation inputs; align representations by video ID.
3. Select the 78 validation candidates and compute E000/E003 dog and cat cosine scores.
4. Validate embedding health and report paired representation and geometry diagnostics.
5. Encode the configured dog/cat prompts with the pinned frozen CLIP text model.
6. Build the E010 FiftyOne review dataset and candidate review queue.
7. Step 14 saves and verifies the core E010 scoring artifacts in Drive when Google Drive writes are enabled.
8. Step 16 creates a supplementary shared E000/E003 PCA map. Each candidate contributes two points; marker shape distinguishes representation and color shows the NExT-QA annotation-derived target.
9. Step 17 creates the final signed-margin plot using visual-review labels for color. The x-axis is E000’s dog-minus-cat cosine margin and the y-axis is E003’s. Positive values favor dog; negative values favor cat. The plot and checksum manifest are copied to Drive and verified.
10. Step 18 joins visual-review labels to the prompt scores, reports results by label, and saves a per-video score table, summary, and manifest to Drive.

## 5. Completed Visual Review and Prompt Results

The 78 candidate videos received these visual-review labels:

| Label | Count |
|---|---:|
| Dog | 55 |
| Cat | 14 |
| Both | 2 |
| Neither | 4 |
| Unclear/inaccessible | 3 |

Matching-prompt rates apply only to dog-only and cat-only videos:

| Visual label | E000 CLIP | E003 student |
|---|---:|---:|
| Dog: dog prompt higher | 54/55 (98.2%) | 55/55 (100%) |
| Cat: cat prompt higher | 13/14 (92.9%) | 0/14 (0%) |
| Dog-or-cat combined | 67/69 (97.1%) | 55/69 (79.7%) |

E003 favors the dog prompt for all 69 dog-or-cat videos, including every reviewed cat. This indicates a dog-prompt bias in this sample rather than preservation of the dog/cat distinction. E000 is substantially more balanced on the reviewed candidates. Both, neither, and unclear cases are descriptive and do not have a single matching prompt.

The earlier annotation-derived metrics are separate: E000 reached 98.3% dog and 87.5% cat accuracy; E003 reached 100% dog and 0% cat accuracy on the single-label weak targets. Those labels come from QA text, not visual confirmation.

These findings describe a small, annotation-selected validation sample, especially the 14 reviewed cats. They do not establish general recognition accuracy. The E000 source model revision was recorded as unavailable, so exact revision equality with the pinned CLIP prompt encoder remains unverified.

## 6. Generated Artifacts and Persistence

Core E010 artifacts include candidate and video-score CSVs, metrics, prompt embeddings, configuration, summary, and run manifest. Visual-review comparison outputs are:

- e010_visual_review_prompt_scores.csv
- e010_visual_review_prompt_summary.csv
- e010_visual_review_prompt_manifest.json

Figures and their manifests are:

- e010_fiftyone_e000_e003_shared_pca_dot_map.png
- e010_fiftyone_dot_map_manifest.json
- e010_fiftyone_signed_prompt_margin_comparison.png
- e010_fiftyone_signed_prompt_margin_manifest.json

The Step 16 PCA output is supplementary. The Step 17 signed-margin figure is the primary alignment visualization because it shows which prompt each representation favors and uses manually reviewed labels for color.

Step 14, Step 16, Step 17, and Step 18 outputs reported successful Google Drive copies with matching SHA-256 checksums. The FiftyOne dataset and live App are runtime objects; the notebook itself must also be saved in Colab with its final outputs so the executed analysis is recoverable.
