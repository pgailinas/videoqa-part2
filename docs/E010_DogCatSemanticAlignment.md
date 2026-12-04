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
| Representation | Matched 512-dimensional video vectors scored against CLIP text prompts for dog and cat |
| Notebook | 29_E010_DogCatSemanticAlignment.ipynb (planned; Colab) |

## Purpose

E000 and E003 have similar video-level representations, but paired teacher–student cosine similarity does not establish that either representation associates a video with a particular animal concept. E010 tests the narrower, interpretable question:

**Among NExT-QA videos selected because their annotations mention “dog” or “cat,” do the E000 CLIP and E003 student semantic video representations assign higher cosine similarity to the matching frozen CLIP text prompt than to the competing prompt?**

The working hypothesis is that E003 preserves enough of the CLIP-aligned semantic space to identify at least some dog and cat examples in the same way as E000. The minimum demonstration criterion is that both E000 and E003 rank the matching class prompt highest for at least one held-out dog candidate and one held-out cat candidate. Results across the full candidate set will also be reported; the minimum criterion alone will not support a broad recognition claim.

This is a text-guided concept-alignment check, not a new detector or a trained animal classifier. E010 reuses the already-generated E000 and E003 video representations and does not retrain either encoder.

## Design

**Data and candidate selection.** Use only the existing NExT-QA annotations and videos. Select a video when a whole-word match for dog, dogs, cat, or cats occurs in the question or the correct answer. In the source CSV, the answer field is an option index; resolve it to the corresponding a0–a4 text. Do not count a match found only in an incorrect answer choice.

The current scan produced these candidate counts:

| Split | Dog candidates | Cat candidates | Mention both |
|---|---:|---:|---:|
| Validation | 62 | 18 | 2 |
| Test | 106 | 46 | 2 |

A video can qualify for both concepts. Report those overlapping cases separately and exclude them from single-label dog-versus-cat accuracy. Annotation text identifies candidates and supplies weak labels; it is not an independent object annotation.

**Representations and prompts.** Reuse E000’s video-level CLIP vectors from Notebook 23 artifact set set_001 and E003’s video-level semantic vectors from Notebook 25. Both are 512-dimensional and are joined by video_id. E010 validates their source manifests, dimensions, split assignments, finite values, and complete candidate coverage before scoring.

Encode a fixed, balanced set of dog and cat text prompts with the same CLIP text encoder used for the project’s CLIP representations. Average the normalized prompt vectors within each class and normalize the resulting class vector. The exact prompt strings and model revision are recorded in the E010 configuration. Prompt wording is fixed before test scoring; validation may be used to confirm the procedure, but test outcomes must not be used to revise prompts.

For each candidate, compute cosine similarity from each video representation to the dog and cat class vectors. The higher-scoring class is the prediction. Report each class score, the top-score margin, per-class accuracy, macro accuracy, and E000–E003 prediction agreement. The video representation is scored without using its question or answer text; annotation text is used only to select and label the candidate.

**Splits and evaluation.** Use validation candidates to check the prompt-scoring procedure. Freeze the prompt configuration and scoring code before evaluating the test candidates. Report test results separately from validation. Do not train on these examples.

**FiftyOne display.** Install and pin FiftyOne in the Colab runtime, then build a small E010 dataset from the selected videos and their scores. The Colab FiftyOne App displays the video, split, annotation-derived concept, question IDs, E000/E003 predictions, class scores, and score margins. The Colab dataset is rebuilt from Drive inputs on each run; the local FiftyOne database is not an input. Save the reproducible CSV/JSON results and run manifest to the E010 Drive output directory.

**Artifact lineage.** Inputs are the NExT-QA question CSVs, the Colab-accessible compressed video archive, E000 Notebook 23 set_001 video representations, and E003 Notebook 25 student semantic representations. The notebook records source paths, artifact-set identifiers, checksums, prompt text, model revision, package versions, split counts, and output checksums.

## Code Changes

No existing notebook is changed for E010. Notebook 29 will implement candidate selection, prompt scoring, metrics, artifact persistence, and the FiftyOne display in one Colab run. Notebook 23 and Notebook 26 provide reference patterns for Colab setup, artifact validation, and semantic evaluation; their E000–E009 behavior remains unchanged.

**Pseudocode:**

    Load and validate E000, E003, and NExT-QA source artifacts.
    Select validation and test videos from question or correct-answer mentions.
    Encode the fixed dog/cat prompt set with the CLIP text encoder.
    For each selected video:
        Score its E000 and E003 vectors against both class vectors.
        Record predictions, class scores, margins, and annotation provenance.
    Use validation results to verify the scoring procedure.
    Freeze configuration and summarize held-out test results.
    Build and launch the E010 FiftyOne view in Colab.
    Save verified results and the run manifest to Google Drive.

Planned Notebook 29 sections are: configuration; Colab and Drive setup; video archive restoration; source-artifact validation; candidate selection; prompt encoding; scoring and metrics; FiftyOne dataset and App; output verification and completion summary. Exact step and function references will be added after the notebook is implemented.

## Results

E010 has not yet been executed. The candidate counts above define the evaluation scope; they are not model-recognition results. No accuracy, class score, or successful example is claimed yet.

Interpretation will distinguish the annotation-derived candidate label from verified visual ground truth. A successful dog example demonstrates a dog-prompt match for that candidate; aggregate test metrics are needed to assess whether the behavior extends across the selected examples. Because the candidate set is selected from QA text rather than independently object-labeled, conclusions will be limited to this NExT-QA-grounded evaluation.

The branch decision is pending the held-out results and review of representative FiftyOne examples.
