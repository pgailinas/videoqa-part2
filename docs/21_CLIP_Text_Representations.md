---
title: 21 CLIP Text Representations
nav_order: 1
has_toc: false
---

# 21 CLIP Text Representations

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/21_CLIP_Text_Representations.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab" style="vertical-align: middle; margin-left: 8px;"/>
  </a>
</p>

## Purpose

This notebook generates reusable, normalized CLIP text representations for two Part 2 evaluation needs:

1. **NExT-QA question-answer candidates** used for representation-based multiple-choice VideoQA.
2. **Controlled concept and description prompts** used to evaluate whether the teacher-guided student representations support semantic recognition and language-space interpretation.

For each NExT-QA annotation record, the notebook constructs five combined question-answer inputs—one for each candidate answer—and encodes them using a frozen CLIP text encoder.

The notebook also encodes controlled prompts representing objects, actions, activities, and short video descriptions. These prompts provide a consistent text-space reference for evaluating student and teacher video representations without training the student directly on NExT-QA answer labels.

All generated embeddings are normalized for cosine-based comparison. The exact CLIP model, processor, prompt templates, output dimension, and normalization settings are recorded in the generated artifact manifest.

## Role in the Part 2 Workflow

Notebook 21 is the first stage in the Part 2 workflow:

```text
21 → 22 → 23 → 24 → 25 → 26 → 27 → 28
```

Notebook 21 is independent of video segmentation and can run before Notebook 22.

Its outputs are consumed primarily by:

- **Notebook 26 – Semantic Recognition Evaluation**, which uses controlled concept and description prompts to assess held-out semantic recognition and retrieval.
- **Notebook 27 – Representation VideoQA**, which uses NExT-QA question-answer candidate representations for multiple-choice VideoQA evaluation.

Notebook 21 generates text representations only. Video segments, teacher representations, and student representations are produced by later workflow stages.

## Step 0 — Notebook Configuration

Step 0 centralizes the notebook’s user-configurable settings.

Configuration should include:

- execution mode;
- dataset split or subset;
- deterministic sampling seed;
- frozen CLIP text model and processor;
- NExT-QA question-answer prompt template;
- controlled concept and description prompt definitions;
- batch size;
- output and artifact locations;
- overwrite or reuse behavior;
- artifact version or experiment identifier; and
- optional persistent-storage settings.

Development mode should use a deterministic subset suitable for validating the complete workflow. Full-dataset mode should generate the finalized shared text artifacts for all configured records.

The CLIP text encoder remains frozen in all Part 2 experiments unless a future experiment explicitly defines and reports a different condition.

## Workflow Overview

The following diagram summarizes the intended Notebook 21 workflow, including its required inputs, processing stages, and generated artifacts.

<a href="images/workflows/21_CLIP_Text_Representations_workflow.png" target="_blank">
  <img src="images/workflows/21_CLIP_Text_Representations_workflow.png" width="800" alt="Notebook 21 CLIP text representation workflow">
</a>

The Part 2 version of the workflow includes both NExT-QA question-answer candidates and controlled semantic prompts. Both record families are encoded by the same frozen CLIP text model but are stored separately because they have different schemas and downstream consumers.

## Required Inputs

- NExT-QA question-answer annotations
- Controlled concept and description prompt definitions
- Question-answer and semantic prompt templates
- Part 2 project configuration
- Frozen pretrained CLIP text encoder and processor

## Text Record Families

### NExT-QA question-answer candidates

For every NExT-QA annotation, the notebook constructs one combined text input for each candidate answer.

Each record should preserve sufficient metadata to identify:

- dataset split;
- video identifier;
- question identifier;
- question text;
- candidate index;
- candidate answer text;
- combined prompt text;
- ground-truth answer index, when retained for later evaluation; and
- prompt-template version.

Each NExT-QA annotation produces five question-answer candidate representation records.

### Controlled semantic prompts

Controlled prompts support held-out semantic recognition and language-space evaluation.

Prompt categories may include:

- objects;
- actions;
- activities;
- attributes;
- temporal concepts;
- interactions; and
- short video descriptions.

Each controlled prompt should have a stable identifier and retain:

- concept or description identifier;
- prompt category;
- canonical label;
- prompt text;
- template identifier;
- positive or negative grouping, when applicable; and
- evaluation-set provenance.

Controlled prompt definitions should be versioned so that later experiments can reproduce the exact text candidates used during evaluation.

## Processing Summary

1. Initialize the notebook environment and load Part 2 configuration.
2. Load and validate the NExT-QA annotations.
3. Load and validate the controlled prompt definitions.
4. Construct five question-answer candidate records for each configured NExT-QA annotation.
5. Construct controlled concept and description prompt records.
6. Validate record identifiers, categories, templates, splits, and expected counts.
7. Load the frozen pretrained CLIP text encoder and processor.
8. Encode all configured text records.
9. Normalize the generated text representations.
10. Validate representation dimensions, norms, missingness, duplicates, and numeric values.
11. Generate a representation summary.
12. Generate an artifact manifest containing model, prompt, configuration, schema, and provenance information.
13. Save the generated artifacts to the configured persistent artifact location.

## Validation Requirements

Notebook 21 should fail clearly if any required validation does not pass.

Validation should include:

- required annotation and prompt columns;
- unique record identifiers;
- expected five-candidate structure for every NExT-QA question;
- valid dataset splits;
- nonempty prompt text;
- recognized prompt categories and template identifiers;
- consistent representation dimensions;
- finite numeric values;
- nonzero vectors;
- normalized-vector norms within tolerance;
- expected record counts;
- duplicate-record detection; and
- agreement between the generated files, summary, and manifest.

The representation dimension must be read from the generated embeddings and recorded in the manifest. It should not be assumed to remain fixed if the configured CLIP model changes.

## Generated Artifacts

Notebook 21 generates the following shared Part 2 artifacts:

- `representations/clip/text/clip_text_qa_representations.csv`
- `representations/clip/text/clip_text_prompt_representations.csv`
- `representations/clip/text/clip_text_representation_summary.csv`
- `representations/clip/text/clip_text_manifest.json`

### Question-answer representations

`clip_text_qa_representations.csv` contains normalized CLIP text embeddings for NExT-QA question-answer candidates.

This artifact is consumed by Notebook 27.

### Controlled prompt representations

`clip_text_prompt_representations.csv` contains normalized CLIP text embeddings for controlled concepts, actions, activities, and descriptions.

This artifact is consumed by Notebook 26.

### Representation summary

`clip_text_representation_summary.csv` records high-level counts and validation information, including:

- record counts by source and split;
- prompt counts by category and template;
- representation dimensions;
- missing or invalid record counts; and
- normalization statistics.

### Artifact manifest

`clip_text_manifest.json` records the provenance needed to reproduce and validate the artifacts, including:

- CLIP model and processor identifiers;
- model revision, when available;
- embedding dimension;
- normalization method;
- prompt templates and versions;
- source annotation files;
- controlled prompt source and version;
- dataset splits;
- deterministic seed;
- artifact schemas;
- generation timestamp;
- code or repository revision, when available; and
- configuration values affecting the generated outputs.

## Downstream Use

| Artifact | Primary consumer | Purpose |
|---|---|---|
| NExT-QA question-answer representations | Notebook 27 | Parameter-free cosine VideoQA and optional fixed downstream evaluation |
| Controlled prompt representations | Notebook 26 | Object, action, activity, description, and retrieval evaluation |
| Representation summary | Notebooks 26–28 | Validation, reporting, and artifact checks |
| Artifact manifest | Notebooks 26–28 | Provenance, compatibility, and reproducibility checks |

Downstream notebooks should verify that the CLIP text model, representation dimension, prompt version, and normalization method are compatible with the video representations being evaluated.

## Execution Modes

### Development mode

Development mode generates representations for deterministic subsets of the configured data and prompts. It is intended to validate:

- prompt construction;
- schemas;
- model loading;
- representation generation;
- normalization;
- artifact writing; and
- downstream compatibility.

### Full-dataset mode

Full-dataset mode generates representations for all configured NExT-QA records and the complete controlled prompt set.

Final shared artifacts should be written to the configured persistent artifact location and accompanied by a matching summary and manifest.

## Experimental Boundaries

- CLIP text remains frozen during the initial Part 2 experiments.
- NExT-QA answer labels are not used to train the primary teacher-guided student.
- Controlled prompt embeddings provide language-space evaluation targets; they are not independent semantic ground truth.
- Independent recognition claims require an independently annotated benchmark or verified held-out concept subset.
- Teacher-student similarity measures agreement with the frozen teacher, not independent correctness.
- Any future fine-tuning of the text encoder must be treated as a separate experimental condition.
- Any supervised QA prediction head must be reported separately from parameter-free cosine evaluation.

## Notes

- Text representations should be generated once per exact model and prompt configuration and reused across compatible experiments.
- Question-answer and controlled-prompt artifacts should remain separate because their identifiers, schemas, and downstream purposes differ.
- Prompt wording can materially affect cosine-based evaluation; prompt templates must therefore be versioned and preserved.
- Changing the CLIP model, processor, normalization method, or prompt templates requires a new artifact version.
- Generated representations, summaries, and manifests should be treated as a single versioned artifact set.
- Large generated artifacts should not be committed to Git unless explicitly required; repository files should retain the code, lightweight prompt definitions, schemas, and documentation needed to reproduce them.

