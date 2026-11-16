---
title: Notebook Documentation Standard
nav_exclude: true
has_toc: true
---

# Notebook Documentation Standard

## Purpose

This document defines the internal Markdown standard for the Part 2 notebooks and the structure, order, numbering, and appearance of their Markdown description pages. It is the single source of truth for creating or revising either documentation layer.

Executable notebook code is authoritative for implemented behavior. Retained executed outputs are authoritative for observed results. Internal notebook Markdown explains the executable workflow, while description pages explain how the notebook fits into the project without duplicating every cell.

## Documentation Authority

When documentation sources disagree, use this order:

1. Executable notebook code for implemented behavior, configuration, validation gates, and artifact handling.
2. Retained executed outputs for observed counts, metrics, completion state, and runtime evidence.
3. Internal notebook Markdown for the cell-by-cell explanation of the implementation.
4. Notebook description pages for the stable project-facing explanation.
5. Project synthesis pages for cross-notebook and cross-experiment interpretation.

Do not change executable code merely to make it agree with older prose. Record an apparent code defect separately and correct the documentation only after the intended behavior is established.

## Internal Notebook Markdown Standard

Every notebook must begin with one overview Markdown cell containing only the sections that apply to that notebook:

1. `# Notebook Overview — <Functional Title>`
2. `## Purpose`
3. `## Inputs`
4. `## Outputs` or `## Presentation Results` for a read-only notebook
5. `## Processing Workflow`
6. `## Downstream Consumers`, `## Interpretation Boundary`, or the applicable lifecycle policy

The overview must identify the active scientific condition when the checked-in Step 0 configuration targets a specific experiment or artifact set. It must distinguish reusable implementation behavior from run-specific authorization flags and must not present a development default as a retained scientific result.

Place one explanatory Markdown cell immediately before each major code cell. Use the heading form:

```markdown
### 🔷 Step N — Action-Oriented Title
```

The explanation beneath the heading must:

- state what the following code cell performs and why the operation exists;
- name important inputs, outputs, validation gates, and lifecycle effects;
- describe conditional branches explicitly, including when a method is not applicable;
- match the active code paths and supported configurations;
- distinguish train, validation, and held-out test uses;
- avoid duplicating line-by-line implementation details that are clear from the code; and
- avoid embedding changing result tables that belong in `Results_and_Insights.md` or an experiment page.

Internal Markdown may report a retained execution status when supported by an executed notebook or immutable artifacts, but quantitative results must remain traceable to those outputs. Safe checked-in defaults such as disabled persistent writes do not invalidate a separately retained authorized full execution.

Use platform-neutral terms such as “persistent storage” when behavior applies to both Google Drive and CARC. Retain a variable's historical name, such as `ENABLE_GOOGLE_DRIVE_WRITES`, only when referring to the literal code identifier.

Attention weights, teacher agreement, reconstruction quality, pretrained embeddings, and other model-derived diagnostics must not be described as independent ground truth. State the relevant interpretation boundary in the overview or before the affected analysis.

Before revising a description page, verify every internal Markdown cell against the corresponding code cell. After revision, recheck that Markdown-only changes did not alter code, execution counts, or outputs.

## Required Page Structure

Every Notebook Description page must contain the following seven primary sections in this order:

1. Purpose
2. Scope and Dependencies
3. Configuration
4. Required Inputs
5. Processing Workflow
6. Validation
7. Generated Artifacts

Use the section titles exactly as written. These sections apply to every notebook and must not be replaced with notebook-specific primary headings.

Notebook-specific material belongs in the most relevant primary section. Add a third-level subsection only when the material benefits from a distinct heading. Do not add empty, placeholder, or “Not applicable” subsections.

Examples of where existing material belongs include:

| Material | Standard location |
|---|---|
| Relationship to other notebooks | Scope and Dependencies |
| Experimental boundaries and exclusions | Scope and Dependencies |
| Development and full-dataset modes | Configuration |
| Model, sampling, or training parameters | Configuration |
| Dataset restoration | Required Inputs or Processing Workflow |
| Detailed processing stages | Processing Workflow |
| Checkpoint and resume behavior | Processing Workflow |
| Validation gates, schemas, and tolerances | Validation |
| Changing execution results | `Results_and_Insights.md` |
| Output paths and file schemas | Generated Artifacts |
| Downstream consumers | Generated Artifacts |
| Future implementation decisions | The relevant primary section |

## Page Header

Begin every page with Jekyll front matter, one first-level title, the standard Colab link, and an implementation-status callout.

### Front matter

```yaml
---
title: NN Notebook Title
parent: Notebooks
nav_order: NN
has_toc: false
---
```

- Replace `NN` with the two-digit notebook number.
- Set `parent: Notebooks` so notebook pages appear beneath the Notebooks landing page.
- Use the same notebook number for `nav_order` so child pages appear in workflow order.
- Match the title to the notebook filename and visible page title.
- Do not define the same `nav_order` for multiple notebook pages.

### Page title

Use exactly one first-level heading:

```markdown
# NN Notebook Title
```

### Colab link

Place the Colab link immediately below the page title:

```html
<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/NN_Notebook_Name.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open NN Notebook Title in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>
```

Use the repository path of the corresponding notebook and descriptive alternative text.

### Implementation status

Place one implementation-status callout directly below the Colab link:

```markdown
> **Implementation status:** Complete. Brief implementation statement without changing run results.
```

Use one of these status terms consistently:

- **Planned:** the notebook has not been implemented.
- **In progress:** implementation exists but has not completed the required validation.
- **Complete:** the notebook has been implemented and supported by retained validation evidence.

Do not describe planned behavior as completed work. State limitations or missing evidence directly.

## Section Numbering and Headings

Number every primary heading explicitly:

```markdown
## 1. Purpose
## 2. Scope and Dependencies
## 3. Configuration
## 4. Required Inputs
## 5. Processing Workflow
## 6. Validation
## 7. Generated Artifacts
```

Number optional third-level subsections according to their parent section:

```markdown
### 3.1 Development Mode
### 3.2 Full-Dataset Mode
```

- Use title case for headings.
- Do not skip heading levels.
- Do not number the page title.
- Do not create fourth-level headings unless a long technical section cannot remain readable without them.
- Do not add a primary section outside the seven-section structure.

## Content Requirements

### 1. Purpose

Explain what the notebook does, why it exists, and the main outcome it produces. Keep this section concise and distinguish learned representations or supervisory targets from independent ground truth when relevant.

### 2. Scope and Dependencies

Define the notebook’s responsibilities and explicit exclusions. Describe its relationship to upstream and downstream notebooks, including which artifacts it consumes or supplies. Include experimental boundaries here when they constrain the notebook’s interpretation.

### 3. Configuration

Document the user-controlled execution settings and the important shared configuration values. Use a table when several parameters must be compared. Include development, full-dataset, or full-training modes as subsections only when those modes exist.

### 4. Required Inputs

List the datasets, configuration modules, upstream artifacts, models, credentials, and runtime resources required to execute the notebook. Distinguish required inputs from optional services such as persistent Google Drive writes.

### 5. Processing Workflow

Describe the workflow as an ordered list. Include the workflow diagram before the list when an image is available. Put detailed implementation topics beneath numbered subsections only when needed.

### 6. Validation

State the validation gates, schemas, tolerances, completion criteria, and interpretation boundaries. Keep changing run status, measured values, and result tables in `Results_and_Insights.md`; link to that page when useful. Do not invent results for a planned notebook.

### 7. Generated Artifacts

List the files, schemas, reports, checkpoints, or representations produced by the notebook. Document local and persistent paths where appropriate. Identify downstream consumers and promotion requirements when those details affect how the artifacts are used.

## Formatting and Writing Rules

- Use paragraphs for explanation, numbered lists for sequences, and bullets for unordered requirements.
- Use tables for configurations, schemas, metrics, validation summaries, and artifact inventories.
- Enclose filenames, paths, field names, configuration variables, model identifiers, and literal values in backticks.
- Use sentence punctuation consistently in lists. Use semicolons only when list items form a single sentence.
- Define an abbreviation on first use unless it is already defined in the page title.
- Use present tense for implemented behavior and future tense for planned behavior.
- Reserve “must” for requirements and validation gates; use “should” for recommendations.
- Report exact counts, dimensions, checksums, and model revisions only when supported by retained evidence.
- Do not claim semantic correctness solely from teacher agreement, reconstruction quality, or pretrained embeddings.
- Avoid repeating the same explanation in multiple sections. Refer to the earlier section when necessary.

## Diagrams, Tables, and Code Blocks

Use this form for a workflow diagram:

```html
<a href="images/workflows/NN_Notebook_Name_workflow.png" target="_blank">
  <img src="images/workflows/NN_Notebook_Name_workflow.png" width="800" alt="Notebook NN workflow description">
</a>
```

- Use a width of `800` for primary workflow diagrams.
- Provide meaningful `alt` text for every image.
- Keep table column names concise and place units in the heading or value.
- Use fenced code blocks for commands, schemas, equations expressed as code, and multiline path examples.
- Specify a language after the opening fence when one applies.

## File Naming

Name each page after its corresponding notebook:

```text
docs/NN_Notebook_Name.md
notebooks/NN_Notebook_Name.ipynb
```

The numeric prefix, descriptive name, front-matter title, visible title, and Colab target must refer to the same notebook.

## Copyable Template

Copy the following template when creating or restructuring a Notebook Description page. Replace bracketed text and remove any optional subsection that is not needed.

```markdown
---
title: NN Notebook Title
parent: Notebooks
nav_order: NN
has_toc: false
---

# NN Notebook Title

<p>
  <strong>Open Notebook in Google Colab ➡️</strong>
  <a href="https://colab.research.google.com/github/pgailinas/videoqa-part2/blob/main/notebooks/NN_Notebook_Name.ipynb" target="_blank" rel="noopener noreferrer">
    <img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open NN Notebook Title in Google Colab" style="vertical-align: middle; margin-left: 8px;">
  </a>
</p>

> **Implementation status:** [Planned, In progress, or Complete]. [Brief evidence-based summary.]

## 1. Purpose

[What the notebook does, why it exists, and its main outcome.]

## 2. Scope and Dependencies

[Responsibilities, exclusions, upstream dependencies, and downstream relationships.]

## 3. Configuration

[Execution controls and important shared configuration.]

## 4. Required Inputs

- [Required dataset, artifact, model, service, or runtime resource.]

## 5. Processing Workflow

<a href="images/workflows/NN_Notebook_Name_workflow.png" target="_blank">
  <img src="images/workflows/NN_Notebook_Name_workflow.png" width="800" alt="Notebook NN workflow description">
</a>

1. [First processing stage.]
2. [Second processing stage.]
3. [Validation and completion stage.]

## 6. Validation

[Validation gates, completion criteria, and interpretation boundaries.]

## 7. Generated Artifacts

| Artifact | Purpose | Location |
|---|---|---|
| `[artifact name]` | [What it contains or supports.] | `[path]` |
```
