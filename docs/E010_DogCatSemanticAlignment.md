---
title: E010 — Dog/Cat Semantic Alignment Diagnostic
parent: Experiments
nav_order: 10
has_toc: true
---

# E010 — Dog/Cat Semantic Alignment Diagnostic

| Field | Value |
|---|---|
| Diagnostic ID | `E010_DogCatSemanticAlignment` |
| Scientific group | Group E — Semantic Representation Analysis |
| Reference representation | [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) |
| Student representation | [E003 — Total-Loss Selection](E003_TotalLossSelection.md) |
| Alignment space | Matched 512-dimensional video and frozen-CLIP text embeddings |
| Evaluation scope | NExT-QA validation candidates selected by dog/cat annotation mentions |
| Notebook | [29 — Dog-Cat Semantic Alignment](29_Dog-Cat_Semantic_Alignment.md) ([executable notebook](https://github.com/pgailinas/videoqa-part2/blob/main/notebooks/29_Dog-Cat_Semantic_Alignment.ipynb)) |

E010 is a representation-space alignment diagnostic, not a canonical registry experiment. It does not train a model, create a new representation condition, enter the Notebook 24–28 lifecycle, or contribute a held-out VideoQA score. The `E010` identifier preserves chronological identity after E009.

The project shorthand “weight-space alignment” refers here to alignment within the learned 512-dimensional representation space. Notebook 29 compares embedding vectors and prompt projections; it does not compare neural-network parameter tensors.

## Diagnostic Purpose

E000 and E003 have substantial video-level cosine agreement, but aggregate teacher-student similarity does not establish whether the student preserves a particular concept distinction. E010 asks whether E000 frozen-CLIP video vectors and E003 student semantic vectors rank a matching dog or cat text prompt higher for validation videos selected from dog/cat annotation mentions.

The working expectation was that both representation families would favor the matching prompt on single-concept candidates, with E003 potentially showing weaker separation because it compresses the teacher representation. No prespecified numerical success threshold was retained. The diagnostic therefore reports the observed alignment pattern and its limits rather than making an experiment-level success decision.

## Evidence Sources

E010 reuses immutable upstream evidence without retraining or copying the encoders:

- E000 Notebook 23 `set_001` frozen-CLIP video representations;
- E003 Notebook 25 video-level semantic representations;
- NExT-QA validation questions and correct-answer text for candidate selection;
- fixed frozen-CLIP prompts, `a photo of a dog` and `a photo of a cat`; and
- the completed `e010_visual_review_labels.csv` inventory.

The retained execution verified the E000 shared manifest and registry entry, the E003 experiment manifest and completed Notebook 25 stage, source sizes and checksums, matching split assignments, and identical 5,440-video coverage. E010 itself intentionally uses a stage-local diagnostic manifest rather than an experiment registry entry or root lifecycle manifest.

The retained executed notebook is stored outside GitHub with the project’s execution evidence and contains the completed Steps 17–18 review analysis. Its review CSV contains 78 unique IDs that exactly match the scored validation candidates, with 55 dog, 14 cat, 2 both, 4 neither, and 3 unclear labels.

## Alignment Method

Whole-word matches for `dog`, `dogs`, `cat`, or `cats` are drawn from each validation question and its correct answer. Incorrect answer choices are excluded. This produces 78 candidates: 60 dog-only, 16 cat-only, and 2 annotation overlaps.

Both video representation families are normalized and scored against the normalized dog and cat prompt vectors. The signed margin is:

```text
dog-prompt cosine − cat-prompt cosine
```

A positive margin favors dog and a negative margin favors cat. Annotation overlaps are excluded from single-class weak-label rates. For the manual-review comparison, dog-only and cat-only review labels receive a matching-prompt interpretation; both, neither, and unclear labels remain descriptive.

| Setting | Retained value | Purpose |
|---|---|---|
| CLIP video source | E000 Notebook 23 `set_001` | Preserve the frozen-CLIP reference representation. |
| Student source | E003 Notebook 25 semantic vectors | Inspect the strongest retained supervised student source. |
| Scored split | Validation | Keep the diagnostic separate from held-out VideoQA. |
| Test scoring | Disabled | Prevent test candidates from guiding prompts or review. |
| Prompts | `a photo of a dog`; `a photo of a cat` | Use one fixed matched prompt pair. |
| Prompt encoder | `openai/clip-vit-base-patch32` at `3d74acf9a28c67741b2f4f2ea7635f0aaf6f0268` | Reproduce the named frozen-CLIP text space. |

E000 records its source model revision as unavailable, so exact checkpoint equality with the pinned prompt encoder cannot be established.

## Implementation

Notebook 29 Steps 2–6 verify upstream lineage, resolve correct-answer text, match whole-word dog/cat terms, and join the E000 and E003 vectors by split and video ID. Steps 8–11 encode the fixed prompts, compute cosine scores and signed margins, and prepare the annotation-derived review queue. Steps 12–14 save and checksum the core diagnostic artifacts. Steps 15–18 build the FiftyOne review dataset, export visualizations, validate the complete review CSV, and summarize prompt rankings by manual label.

The review path requires exactly one valid label for every scored candidate and rejects missing, extra, or duplicate IDs. The retained rerun validates all 78 labels and records the completed comparison used by the final synthesis.

## Results

The diagnostic verified all 78 validation candidates in a shared 512-dimensional space. Mean paired E000/E003 cosine was `0.85318`; this is a representation-agreement measurement, not dog/cat correctness.

### Annotation-Derived Prompt Separation

| Representation | Dog-only matching prompt | Cat-only matching prompt | Single-label matching prompt | Macro rate |
|---|---:|---:|---:|---:|
| E000 CLIP | 59/60 (98.3%) | 14/16 (87.5%) | 73/76 (96.1%) | 92.9% |
| E003 student | 60/60 (100%) | 0/16 (0%) | 60/76 (78.9%) | 50.0% |

E003 selected the dog prompt for every single-label annotation candidate. E000 made the annotation-matching choice for most dog-only and cat-only candidates. Because these targets come from question and correct-answer text, they are weak alignment evidence rather than visual ground truth.

### Completed Manual Review

| Visual label | n | E000 matching prompt higher | E003 matching prompt higher | E000 mean signed margin | E003 mean signed margin |
|---|---:|---:|---:|---:|---:|
| Dog | 55 | 54/55 (98.2%) | 55/55 (100%) | +0.036637 | +0.015166 |
| Cat | 14 | 13/14 (92.9%) | 0/14 (0%) | −0.027577 | +0.010461 |
| Dog or cat combined | 69 | 67/69 (97.1%) | 55/69 (79.7%) | Not aggregated | Not aggregated |

E003 favors the dog prompt on all 69 reviewed dog-or-cat videos, including every reviewed cat. E000 favors the visually matching prompt on 67 of 69. The completed review therefore confirms a class-asymmetric E003 response under this prompt pair within the selected sample.

## Interpretation Boundaries

E010 shows that high aggregate teacher-student cosine can coexist with loss of a specific concept distinction. It supports describing E003 as dog-prompt biased under this fixed prompt pair and candidate inventory. It does not establish a general dog/cat recognition rate, explain where the bias originates, or measure neural-network parameter alignment.

Candidate selection is annotation-driven rather than independently sampled, only 14 reviewed videos are cats, and E000’s exact source revision is unavailable. Both, neither, and unclear review labels have no single matching prompt and are excluded from matching-prompt rates. The diagnostic is complementary to the held-out VideoQA experiments and must not be ranked with E000–E009 accuracy results.

## Retained Artifacts

Notebook 29 retains its outputs under `E010_DogCatSemanticAlignment/notebook_29_dog_cat_alignment/`. Core artifacts include candidate and score tables, annotation-derived metrics, normalized prompt embeddings, resolved configuration, summary, and `e010_dog_cat_run_manifest.json`. Review outputs include the completed label CSV, prompt-score and grouped-summary tables, figure files, and checksum manifests.

The stage-local run manifest is the intended diagnostic artifact record. A canonical experiment registry entry and root `experiment_manifest.json` are not applicable to E010.
