---
title: E010 — Dog/Cat Semantic Alignment
parent: Experiments
nav_order: 10
has_toc: true
---

# E010 — Dog/Cat Semantic Alignment

| Field | Value |
|---|---|
| Experiment | E010_DogCatSemanticAlignment |
| Reference condition | E000 frozen CLIP video representation |
| Student condition | E003 total-loss-selected student semantic representation |
| Representation | Matched 512-dimensional video vectors scored against frozen CLIP dog/cat text prompts |
| Evaluation split | Validation |
| Notebook | 29_Dog-Cat_Semantic_Alignment.ipynb (Colab) |
| Status | Evaluation and visual-review comparison completed |

## Purpose

E000 and E003 have similar video-level representations, but paired teacher–student cosine similarity does not establish that either representation associates a video with a particular animal concept. E010 evaluates this question:

**For NExT-QA validation videos selected by dog/cat annotation mentions, do the E000 CLIP and E003 student semantic representations give the matching frozen CLIP text prompt a higher cosine score on videos visually reviewed as dogs or cats?**

E010 reuses the already-generated E000 and E003 video representations. It does not retrain either encoder. Candidate selection uses NExT-QA text; manual visual review supplies the labels used for the final prompt comparison.

## Design

**Candidates and review.** The validation candidate set contains 78 videos selected because dog or cat terms appear in NExT-QA question or correct-answer text. Its annotation-derived groups were 60 dog-only, 16 cat-only, and 2 with both terms. After inspecting the videos, all 78 received one visual-review label:

| Visual-review label | Videos |
|---|---:|
| Dog | 55 |
| Cat | 14 |
| Both | 2 |
| Neither | 4 |
| Unclear/inaccessible | 3 |
| **Total** | **78** |

Annotation mentions are weak candidate-selection labels, not verified object labels. The manually reviewed labels are used for the final results below.

**Representations and prompts.** E000 video vectors come from Notebook 23 artifact set set_001; E003 semantic vectors come from Notebook 25. Both are 512-dimensional and paired by video_id. Each video vector is scored against the frozen CLIP text embeddings for “a photo of a dog” and “a photo of a cat.” Prompt encoding used openai/clip-vit-base-patch32 at pinned revision 3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268.

The E000 artifact metadata recorded its model revision as unavailable. Therefore, exact revision equality between the source E000 video encoder and the pinned prompt encoder could not be confirmed; this is a provenance limitation.

For each representation, the signed margin is dog-prompt cosine minus cat-prompt cosine. A positive margin means the dog prompt scores higher; a negative margin means the cat prompt scores higher. Matching-prompt rates are calculated for visually reviewed dog and cat videos. Both, neither, and unclear cases are reported descriptively and excluded from that rate.

## Results

| Visual label | n | E000 mean signed margin | E000 matching prompt higher | E003 mean signed margin | E003 matching prompt higher |
|---|---:|---:|---:|---:|---:|
| Dog | 55 | +0.036637 | 54/55 (98.2%) | +0.015166 | 55/55 (100%) |
| Cat | 14 | −0.027577 | 13/14 (92.9%) | +0.010461 | 0/14 (0%) |

Across the 69 single-animal videos, E000 favored the visually matching prompt on 67/69 (97.1%); E003 did so on 55/69 (79.7%). E003’s dog prompt scored higher on all 69 dog-or-cat videos, including all 14 videos visually labeled cat. E000 distinguished the two labels substantially better in this reviewed sample.

**Conclusion.** E003 retains a dog-prompt preference on the reviewed dog videos, but does not preserve the dog/cat distinction: it also prefers the dog prompt on every reviewed cat. E010 therefore does not support a claim of balanced dog/cat semantic alignment for E003. The result is descriptive for this annotation-selected validation set; the cat group is small, and the unverified E000 model revision limits exact prompt-encoder provenance.

**Separate annotation-derived metrics.** Before visual review, the weak annotation targets yielded E000 accuracies of 98.3% for dog and 87.5% for cat, and E003 accuracies of 100% for dog and 0% for cat. These are mention-derived results, not visually verified recognition metrics, and should not be combined with the table above.

## FiftyOne Figures

Step 16 exports a supplementary shared PCA map with 156 points: one E000 and one E003 representation for each of the 78 videos. It colors by annotation-derived dog/cat/both target and uses marker shape for representation. This projection is exploratory and does not establish object recognition.

Step 17 exports the final E000-versus-E003 signed-margin plot. Each point is one video; the x-axis is the E000 signed margin, the y-axis is the E003 signed margin, and color represents the manual visual-review label (dog, cat, both, neither, or unclear). Zero lines indicate which prompt wins for each representation.

## Saved Artifacts

The notebook saves the core scoring artifacts, visual-review results, figures, and manifests under the E010 Notebook 29 output directory in Google Drive. The relevant visual-review artifacts are:

- e010_visual_review_prompt_scores.csv
- e010_visual_review_prompt_summary.csv
- e010_visual_review_prompt_manifest.json
- e010_fiftyone_e000_e003_shared_pca_dot_map.png
- e010_fiftyone_dot_map_manifest.json
- e010_fiftyone_signed_prompt_margin_comparison.png
- e010_fiftyone_signed_prompt_margin_manifest.json

The Step 16, Step 17, and Step 18 outputs reported successful Drive copies with matching SHA-256 checksums. The input review-label file, e010_visual_review_labels.csv, contains one label for each candidate video.

The notebook’s final Colab save state should be confirmed after the final output cells run so the executed notebook can be recovered along with the Drive artifacts.
