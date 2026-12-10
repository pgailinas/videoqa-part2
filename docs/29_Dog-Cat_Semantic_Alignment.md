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

Notebook 29 implements the [E010 — Dog/Cat Semantic Alignment diagnostic](E010_DogCatSemanticAlignment.md). It tests whether matched E000 frozen-CLIP video vectors and E003 student semantic vectors rank fixed dog and cat CLIP text prompts consistently with annotation-derived candidates and a complete manually reviewed candidate set.

This is a validation-only concept-alignment diagnostic. It does not train either representation, evaluate held-out VideoQA, or establish general object-recognition accuracy.

## 2. Scope and Dependencies

The notebook reuses E000 Notebook 23 `set_001` video representations and E003 Notebook 25 semantic representations. It selects candidate videos from whole-word dog or cat mentions in NExT-QA questions or correct-answer text, aligns both 512-dimensional representation families by video ID, and scores them against fixed frozen-CLIP prompts.

Validation candidates are the active scoring scope. Test annotations may be scanned to verify candidate selection, but test scoring remains disabled unless `RUN_TEST_EVALUATION` is explicitly enabled. Annotation mentions are weak selection labels rather than confirmation that an animal is visible. Manual review is a separate descriptive evidence layer.

E000 records its CLIP revision as unavailable. Notebook 29 pins the prompt encoder when it resolves the model, but cannot prove that this revision exactly matches the E000 video encoder.

## 3. Configuration

Colab Step 0 selects `ARTIFACT_ACCESS_MODE`. The checked-in `public_download` mode clones the public GitHub repository anonymously and stages eight required inputs from the public [`VideoQA_Part2` folder](https://drive.google.com/drive/folders/1sA0qPwQeIMXXqJrMMIKTWOBN0_obuMRJ) beneath `/content/VideoQA_Part2`: both registries, the Notebook 23 manifest and video vectors, the E000 and E003 manifests, and E003's Notebook 25 semantic vectors and manifest. The retained E010 visual-review labels are staged when available so the optional review-comparison steps can run. Existing files are reused, required files fail fast when absent, progress is reported every 30 seconds, and persistent writes remain disabled. The `mounted` mode retains the existing `/content/drive/MyDrive/VideoQA_Part2` path for authorized reads and writes.

The NExT-QA video cache is restored separately from the public dataset archive when it is not already available. It is not part of the nine-file Google Drive artifact list.

| Setting | Checked-in value | Effect |
|---|---|---|
| `EXPERIMENT_NAME` | `E010_DogCatSemanticAlignment` | Selects the E010 output namespace. |
| `SOURCE_CLIP_EXPERIMENT_NAME` | `E000_CLIPBaseline` | Selects frozen-CLIP video vectors. |
| `SOURCE_CLIP_VIDEO_ARTIFACT_SET_ID` | `set_001` | Selects the six-second Notebook 23 artifact set. |
| `SOURCE_STUDENT_EXPERIMENT_NAME` | `E003_TotalLossSelection` | Selects the student source condition. |
| `SOURCE_STUDENT_REPRESENTATION` | `semantic` | Uses E003 video-level semantic vectors. |
| `PUBLIC_ARTIFACT_REQUIRED_RELATIVE_PATHS` | Eight source files | Declares the exact required files staged from the public artifact folder. |
| `PUBLIC_ARTIFACT_OPTIONAL_RELATIVE_PATHS` | E010 review-label file | Stages the completed review labels when available without blocking initial scoring. |
| `PUBLIC_ARTIFACT_DOWNLOAD_ESTIMATE_MINUTES` | `10` | Displays a conservative first-run artifact estimate before downloads begin. |
| `PUBLIC_ARTIFACT_PROGRESS_INTERVAL_SECONDS` | `30` | Reports completed-file progress during public restoration. |
| `ANNOTATION_SPLITS` | `("val", "test")` | Scans both annotation inventories for candidate provenance. |
| `RUN_TEST_EVALUATION` | `False` | Restricts scoring to validation candidates. |
| `MAX_CANDIDATES_PER_SPLIT` | `None` | Retains every eligible candidate. |
| `DOG_PROMPTS` | `("a photo of a dog",)` | Defines the dog prompt class. |
| `CAT_PROMPTS` | `("a photo of a cat",)` | Defines the cat prompt class. |
| `EXCLUDE_OVERLAPPING_FROM_CLASS_METRICS` | `True` | Excludes dog-and-cat overlaps from single-class rates. |
| `ENABLE_FIFTYONE` | `True` | Builds the review dataset and visualizations. |
| `LAUNCH_FIFTYONE_APP` | `True` | Opens the FiftyOne App for manual visual review. |
| `ENABLE_GOOGLE_DRIVE_WRITES` | `False` | Keeps persistent writes disabled by default. |

## 4. Required Inputs

- `src/videoqa_part2_config.py`, the shared-artifact registry, and the experiment registry.
- NExT-QA validation and test question CSVs with `question`, `answer`, and `a0`–`a4` fields.
- E000 Notebook 23 `set_001` `clip_video_representations.csv`, its shared-artifact manifest, and the E000 experiment manifest.
- E003 Notebook 25 `student_video_semantic_representations.csv`, its representation manifest, and the E003 experiment manifest.
- The NExT-QA video archive when FiftyOne review is enabled.
- The CLIP model and matching processor named by the E000 source artifact for prompt encoding.
- `e010_visual_review_labels.csv` for Steps 17–18; the file must contain one valid, duplicate-free manual-review label for every scored candidate.
- Access to either the public artifact folder or mounted Google Drive; mounted storage is required for explicitly authorized persistent copies.

## 5. Processing Workflow

<a href="images/workflows/29_Dog-Cat_Semantic_Alignment_workflow.png" target="_blank">
  <img src="images/workflows/29_Dog-Cat_Semantic_Alignment_workflow.png" width="800" alt="Notebook 29 dog-cat semantic alignment, FiftyOne review, and artifact workflow">
</a>

1. Validate the E010 identity, source conditions, split policy, prompts, display settings, and write controls.
2. Initialize Colab, restore the video cache, load shared configuration, and resolve runtime and persistent paths.
3. Verify the shared and experiment registries, source manifests, source checksums, stage completion, and annotation files.
4. Load E000 and E003 video representations; require unique, finite, nonzero 512-dimensional vectors with identical video and split coverage.
5. Resolve correct-answer text and select whole-word dog or cat mentions from questions or correct answers, retaining overlap and annotation provenance.
6. Align enabled candidates to both representation families and normalize the vectors.
7. Measure embedding health and paired E000/E003 cosine agreement as diagnostics.
8. Resolve and pin the frozen CLIP prompt encoder, encode the dog and cat prompts, and validate the normalized prompt vectors.
9. Compute dog and cat cosine scores, winning classes, and signed margins for each representation.
10. Summarize annotation-derived class separation, excluding overlap candidates from single-class accuracy.
11. Build a review queue that prioritizes disagreements and low-margin cases while retaining annotation evidence.
12. Save, reload, and checksum the candidate, score, metric, prompt-vector, configuration, summary, and manifest artifacts.
13. When authorized, copy the verified artifacts to persistent storage and confirm destination checksums.
14. Build and launch the FiftyOne dataset, then export the shared E000/E003 principal component analysis (PCA) map.
15. Conduct manual visual review outside the notebook and record one completed label for each scored candidate in `e010_visual_review_labels.csv`.
16. Validate exact duplicate-free review-label coverage, plot signed E000/E003 prompt margins by review label, compare prompt rankings with the reviewed dog/cat labels, and save the review artifacts.

## 6. Validation

Notebook 29 requires source identity and checksum agreement, E003 Notebook 25 completion, matching 5,440-video coverage, consistent split assignments, finite nonzero vectors, a 512-dimensional shared space, exact candidate joins, and test-gate compliance. Prompt vectors must be finite, normalized, and dimensionally compatible. Saved tables are reloaded and checked for row counts, schemas, file sizes, and SHA-256 values before persistence.

The implementation verifies the E000 and E003 lifecycle records. E010 is intentionally outside the canonical experiment registry and uses the stage-local `e010_dog_cat_run_manifest.json` to record diagnostic output checksums.

Teacher-student cosine measures representation agreement, annotation-derived accuracy uses weak text labels, and manual review describes only the reviewed videos. None is independent proof of general dog/cat recognition.

See [Results and Insights](Results_and_Insights.md) for retained measured values and [E010](E010_DogCatSemanticAlignment.md) for scientific interpretation.

## 7. Generated Artifacts

The notebook writes to the `notebook_29_dog_cat_alignment/` stage directory beneath the E010 runtime experiment root and, when authorized, copies verified artifacts to the corresponding persistent experiment directory.

| Artifact | Purpose |
|---|---|
| `e010_dog_cat_candidates.csv` | Candidate identities and annotation provenance. |
| `e010_dog_cat_video_scores.csv` | E000/E003 prompt scores, predictions, and margins. |
| `e010_dog_cat_metrics.csv` | Annotation-derived separation summaries. |
| `e010_dog_cat_prompt_embeddings.npz` | Normalized dog and cat prompt vectors. |
| `e010_dog_cat_configuration.json` | Resolved source, split, prompt, model, and output configuration. |
| `e010_dog_cat_summary.json` | Concise execution summary. |
| `e010_dog_cat_run_manifest.json` | Artifact paths, sizes, and SHA-256 values. |
| `e010_fiftyone_e000_e003_shared_pca_dot_map.png` | Supplementary shared PCA visualization. |
| `e010_fiftyone_dot_map_manifest.json` | PCA figure provenance and checksum. |
| `e010_fiftyone_signed_prompt_margin_comparison.png` | Signed E000/E003 prompt-margin visualization. |
| `e010_fiftyone_signed_prompt_margin_manifest.json` | Signed-margin figure provenance and checksum. |
| `e010_visual_review_prompt_scores.csv` | Current-code visual-review join and per-video scores. |
| `e010_visual_review_prompt_summary.csv` | Current-code visual-review group summary. |
| `e010_visual_review_prompt_manifest.json` | Visual-review artifact checksums. |

The live FiftyOne dataset and App session are runtime objects rather than canonical retained artifacts. No downstream notebook consumes these files; they are terminal diagnostic evidence used by the Notebook 29 description, the E010 experiment page, and project-level results documentation.
