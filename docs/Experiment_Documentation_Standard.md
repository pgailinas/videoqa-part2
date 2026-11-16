---
title: Experiment Documentation Standard
nav_exclude: true
has_toc: true
---

# Experiment Documentation Standard

## Purpose

This document defines the required structure, evidence rules, naming convention, and metric presentation for ECE 551 Part 2 experiment pages. Experiment pages present the scientific research progression; notebook pages remain the implementation and reproducibility reference.

## File Location and Naming

Store every experiment page directly in `docs/`. Use the exact canonical experiment name from `experiment_registry.json` as the filename:

```text
docs/<canonical_experiment_name>.md
```

Examples:

```text
docs/E000_CLIPBaseline.md
docs/E001_SemanticSelection.md
docs/E009_QuestionConditionedTemporalAttention.md
```

Do not shorten the filename to an experiment ID, add a notebook number, or introduce a second label that differs from the registered canonical name.

## Page Header and Navigation

Use Jekyll front matter followed by one first-level heading:

```yaml
---
title: E009 — Question-Conditioned Temporal Attention
parent: Experiments
nav_order: 9
has_toc: true
---

# E009 — Question-Conditioned Temporal Attention
```

Use a reader-facing title containing the experiment ID and expanded short label. Every experiment page is a child of the `Experiments` landing page. Set `parent: Experiments` and assign `nav_order` from the numeric experiment ID, so E000 through E009 occupy child positions 0 through 9. The landing page owns top-level navigation position 10.

## Documentation Authority

Use this evidence order:

1. Canonical notebook code for implemented behavior, configuration, validation gates, and artifact handling.
2. Retained executed notebook outputs for observed results and completion evidence.
3. Immutable manifests, registries, configurations, validation reports, and checksums for provenance.
4. Corrected internal notebook Markdown and notebook description pages for explanation.
5. Project synthesis pages for cross-experiment interpretation.

Every quantitative claim must be traceable to retained execution evidence. Do not promote a planned value, development result, or notebook default into a completed experimental result.

## Required Page Structure

Use these sections in this order when applicable:

1. `## Research Problem`
2. `## Hypothesis`
3. `## Controlled Change`
4. `## Method`
5. `## Implementation`
6. `## Validation`
7. `## Results`
8. `## Statistical Comparisons`
9. `## Interpretation`
10. `## Contribution to the Research Program`

Remove a genuinely inapplicable section rather than adding empty or placeholder content.

### Research Problem

State the limitation, uncertainty, or prior result that motivated the experiment.

### Hypothesis

State the expected outcome and any prespecified success or stopping criterion. Do not rewrite the hypothesis after seeing the result.

### Controlled Change

Identify the reference experiment, the factor changed, and the important conditions held fixed. State when the comparison is not a single-factor controlled experiment.

### Method

Describe the representations, architecture, data splits, training, selection, evaluation scope, and source lineage required to understand the scientific condition.

### Implementation

Link to the relevant notebook and notebook description pages. Include only short, exact code excerpts that clarify the experimental design. Do not reproduce complete notebook cells.

### Validation

Summarize required coverage, split-isolation, provenance, numerical, artifact, persistence, and lifecycle gates. Distinguish required gates from optional diagnostics.

### Results

Report absolute accuracy and the matching CLIP-relative performance index together. Include supported confidence intervals and important descriptive measurements.

### Statistical Comparisons

Separate primary, secondary, and exploratory comparisons. Report absolute paired differences, confidence intervals when available, cluster-aware p-values, and multiple-comparison adjustments. Do not conduct statistical testing on normalized display indices.

### Interpretation

Explain what the evidence supports, what it does not establish, and the experiment's limitations. Treat negative and null results as valid outcomes.

### Contribution to the Research Program

Explain how the result motivated the next experiment, changed a priority, or closed a research branch.

## Metric Presentation

Always retain the underlying absolute accuracy. Define the CLIP-relative performance index within each method family:

```text
CLIP-relative performance = experiment accuracy / matching E000 accuracy × 100
```

- Use E000 supervised accuracy as 100% for validation-selected supervised methods.
- Use E000 parameter-free cosine accuracy as 100% for parameter-free methods.
- Label the value `CLIP-relative performance`; do not call it accuracy.
- Do not compare normalized values across method families as though they share one denominator.
- Reserve the chance-adjusted CLIP-relative score for `Results_and_Insights.md` only.
- Base confidence intervals and hypothesis tests on absolute paired results rather than normalized indices.

## Evidence and Interpretation Rules

- Label confirmatory, secondary, exploratory, and descriptive evidence explicitly.
- Keep validation selection metrics separate from held-out test metrics.
- Distinguish representation quality from supervised task adaptation.
- Do not present attention weights as verified temporal localization.
- Do not present teacher agreement, reconstruction quality, or pretrained embeddings as independent ground truth.
- Identify reused artifacts through their source experiment, producing stage, configuration, and checksum lineage.
- Link to `Results_and_Insights.md` for the consolidated analysis without duplicating its entire comparison matrix.

## Cross-Linking

Each experiment page must link to its relevant notebook description pages. Notebook description pages may link back to experiment pages when the notebook's active configuration or retained evidence is specific to that experiment. Use relative Markdown links so GitHub and GitHub Pages resolve the same files.
