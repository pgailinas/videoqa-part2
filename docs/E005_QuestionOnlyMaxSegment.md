---
title: E005 — Question-Only Maximum Segment
parent: Experiments
nav_order: 5
has_toc: true
---

# E005 — Question-Only Maximum Segment

| Field | Value |
|---|---|
| Experiment | `E005_QuestionOnlyMaxSegment` |
| Reference Condition | [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) |
| Representation | Shared frozen-CLIP six-second segment embeddings |
| Notebooks Used | 27 — VideoQA evaluation; 28 — comparison and analysis |

## Purpose

E000 averages all six-second CLIP segments into one question-independent video vector. Irrelevant segments may dilute the moment needed to answer a particular question.

E005 asks whether selecting a single question-relevant segment improves upon whole-video averaging. The hypothesis is that the CLIP segment most similar to the pure question will improve both parameter-free and supervised VideoQA relative to E000. The supplied description does not specify a separate numerical success threshold.

## Design

E005 reuses the immutable six-second Notebook 23 `set_001` segment embeddings underlying the E000 reference, shared CLIP question-answer representations, data splits, and downstream evaluation protocol. It replaces question-independent whole-video aggregation with hard question-only maximum-segment selection.

**Configuration.** The experiment-defining settings are shown below. They describe E005, not the current notebook's checked-in E009 development defaults.

| Setting or design choice | E000 reference | E005 condition | Reason |
|---|---|---|---|
| `EXPERIMENT_NAME` | `E000_CLIPBaseline` | `E005_QuestionOnlyMaxSegment` | Preserve separate experiment identities |
| `VIDEO_REPRESENTATION_FAMILY` | `clip` | `clip` | Keep the frozen representation family fixed |
| `VIDEO_AGGREGATION_METHOD` | `whole_video_mean` | `question_max_segment` | Change the evidence supplied to answer scoring |
| Shared Notebook 23 source | Six-second `set_001` | Same six-second `set_001` segment source | Avoid re-encoding video or changing segmentation |
| Localization text | No question-conditioned selection | `Question: {question}` | Select evidence using the question alone |
| Effective localization count | Not applicable | One segment | Test hard maximum-segment selection |
| Candidate evidence | One whole-video vector for all five choices | One selected segment vector for all five choices | Keep localization independent of the proposed answer |

In the current implementation, `question_max_segment` forces `EFFECTIVE_LOCALIZATION_TOP_K = 1`; the general `LOCALIZATION_TOP_K` setting does not turn E005 into a top-two experiment. E005 consumes shared artifacts directly rather than a source student experiment. Notebooks 24–26 are not applicable.

**Selection and scoring.** A frozen CLIP text encoder represents each pure question. For its source video, normalized segment vectors are scored against that normalized question vector. The highest-scoring segment becomes the video input for all five answer candidates. Stable segment ordering and stable score sorting give deterministic tie handling. Candidate text representations remain the shared question-answer embeddings; the pure-question embedding is used for localization only.

The selected vector supports both parameter-free candidate cosine scoring and learned fusion candidates. Supervised candidates train on training labels and are selected on validation accuracy only. Test predictions are frozen before test labels are joined. Both comparisons with E000 are reported within their respective evaluation families; independently selected supervised methods represent complete retained systems rather than automatically isolating aggregation alone.

**Validation and evidence.** The supplied E005 page reports that Notebook 27 verified shared CLIP manifests, complete segment coverage for every question, deterministic one-segment selection, selected-segment membership, finite values, exact train/validation/test inventories, split isolation, label withholding, complete frozen predictions, artifact reloads, checksums, persistence, and lifecycle completion. These are retained-result statements from that page; the current unexecuted notebook supplies implementation evidence rather than fresh proof that E005 gates passed.

See [Notebook 27](27_Representation_VideoQA.md) for representation alignment, localization validation, supervised selection, and held-out prediction generation, and [Notebook 28](28_Analyze_Results.md) for paired comparisons. The [executable Notebook 27](../notebooks/27_Representation_VideoQA.ipynb) is the implementation reference. Full configuration fingerprints and checksums belong to the retained experiment artifacts.

## Code Changes

E005 replaces the whole-video evidence supplied to answer scoring with a question-conditioned segment. The pseudocode below summarizes the relevant implementation; it is explanatory rather than executable. Configuration values remain in Design.

The implementation reference is [Notebook 27](../notebooks/27_Representation_VideoQA.ipynb), with processing details in its [description page](27_Representation_VideoQA.md). The supplied current notebook supports E005 through a shared hard-localization path also used by E006. Its checked-in Step 0 defaults select E009 development mode, not the completed E005 run. The locations below identify the current implementation, not a verified historical commit diff.

**Enable single-segment localization.** Step 1 — Initialize Environment and Resolve Canonical Paths; code cell `n27-code-04`, variables `IS_HARD_LOCALIZATION` and `EFFECTIVE_LOCALIZATION_TOP_K`. The shared implementation forces the effective selection count to one for `question_max_segment`.

**Pseudocode:**

```text
If aggregation is question-only maximum-segment selection:
    Require frozen CLIP video representations.
    Set the effective number of selected segments to one.
```

**Encode the question and select its evidence.** Step 4 — Align QA Records with Text and Video Representations; code cell `n27-code-10`, inside `if IS_HARD_LOCALIZATION:`. Locate `question_matrix`, `segment_groups`, and `selected_positions`.

**Pseudocode:**

```text
For each question:
    Format the pure question using the configured text template.
    Encode it with frozen CLIP and normalize the projected text vector.

    Load its video's existing segment vectors.
    Order segments by segment index, then segment ID.
    Normalize each segment vector.
    Compute cosine similarity between each segment and the question.
    Select the highest-scoring segment.
        Break score ties using the established segment order.

    Retain the selected vector and its segment ID, index, and score.
```

The current shared code uses stable descending score sorting and takes the effective top-k entries. For E005, k is one; averaging the selected entries and renormalizing therefore preserves the selected segment's direction. It also checks coverage, dimensions, finite values, and nonzero norms. Answer choices and ground-truth answers are not used to select the segment.

**Share the selected evidence across answer candidates.** Step 6 — Construct Candidate-Level Representation Datasets; code cell `n27-code-14`. Locate the hard-localization `video_lookup` and candidate `video_embedding` assignment.

**Pseudocode:**

```text
For each question:
    Retrieve its selected segment vector and selection metadata.
    For each of its five answer candidates:
        Use the same selected segment as the video representation.
        Attach that candidate's existing question-answer text vector.
        Preserve the selected-segment metadata.
    Verify that all five candidates received the same selection.
```

Downstream parameter-free cosine scoring and learned answer models consume these candidate datasets. This distinguishes question-only localization from candidate-specific attention: the video evidence is fixed across the five choices. Full encoding, data handling, validation, training, and persistence code remains in the notebook.

## Results

| Evaluation | Correct / total | Test accuracy | CLIP-relative performance |
|---|---:|---:|---:|
| Parameter-free cosine | 3,650 / 8,564 | 42.62% | 101.1% |
| Validation-selected supervised interaction | 3,924 / 8,564 | 45.82% | 98.0% |

CLIP-relative performance expresses accuracy as a percentage of E000's accuracy within the same evaluation family; 100% matches the reference. The selected supervised method reached 45.70% validation accuracy.

**Comparison with E000.**

| Evaluation | Accuracy change from E000 | Finding |
|---|---:|---|
| Parameter-free cosine | +0.44 percentage points | No statistically supported improvement |
| Supervised | −0.93 percentage points | No statistically supported decline |

The comparisons evaluate both methods on the same questions and account for questions sharing a video. E005's small accuracy changes could reflect variation across the evaluated videos. The tests did not establish an improvement or decline relative to E000; this does not demonstrate that the methods are equivalent.

See [Results and Insights](Results_and_Insights.md) for detailed statistical comparisons, confidence intervals, and analysis methods.

**Interpretation and limitations.**

The hypothesis is not supported. Hard localization produces a slightly higher parameter-free accuracy and a lower supervised accuracy, but neither difference establishes a reliable change from E000. Selecting one moment may discard useful context; the observed differences alone do not establish that mechanism.

**Contribution and branch decision.**

E005 motivated [E006's top-two condition](E006_QuestionOnlyTop2Segments.md): retain question relevance while restoring some temporal context. A CLIP-relative performance value above 100% does not by itself establish an improvement.

