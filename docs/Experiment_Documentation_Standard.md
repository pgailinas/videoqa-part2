---
title: Experiment Documentation Standard
nav_exclude: true
has_toc: true
---

# Experiment Documentation Standard

This standard applies to the canonical E000–E009 VideoQA experiments. Their pages use exactly four main sections, in this order: **Purpose**, **Design**, **Code Changes**, and **Results**. Configuration changes belong in Design; Code Changes explains implementation changes using pseudocode and precise source references by default. Results includes interpretation, limitations, and the documented branch decision. Keep experiment identity, reference condition, representation, and notebooks used in a short introductory table. Omit the Status row because E000–E009 are complete. Add subsections only when the content warrants them; do not turn every requirement below into a separate heading.

E010 is a named representation-space alignment diagnostic rather than a canonical registry experiment. Its page may use a diagnostic-specific structure covering purpose, evidence sources, alignment method, implementation, results, interpretation boundaries, and retained artifacts. It must still preserve source lineage, distinguish annotation-derived targets from manual review, and ground observed values in retained evidence. The E010 identifier preserves project chronology and navigation; it does not imply applicability of the canonical experiment lifecycle or four-section template.

Project-level scientific presentation follows the grouping established in Table III of the final paper:

| Group | Scientific objective | Conditions |
|---|---|---|
| A | Reference Baseline | E000 |
| B | CLIP Temporal Optimization | E005–E007 |
| C | Teacher–Student Representation Learning | E001–E004 |
| D | Alternative Student Methods | E008–E009 |
| E | Semantic Representation Analysis | E010 diagnostic |

Use this A–E order for the project narrative, experiment directory, consolidated results, and experiment-page sidebar. Each individual condition page must identify its scientific group in the introductory table. Numeric experiment IDs remain unchanged for chronological lookup; child `nav_order` follows the scientific grouping. Group E must remain visibly separate from the canonical E000–E009 held-out VideoQA program.

## Purpose

State the research question, the limitation or prior finding that motivated it, and the original hypothesis. Include any documented prespecified success or stopping criterion. Do not rewrite an expectation after seeing the outcome or describe a retrospectively reconstructed hypothesis as prespecified. A reference baseline may state its benchmark objective rather than an improvement hypothesis.

Explain each scientific investigation once. Preserve original experiment identifiers, canonical names, configurations, and results when changing presentation order. Describe parallel investigations and documented follow-ups without implying that experiment numbers define a causal sequence.

The E000–E009 canonical experiment program and the E010 diagnostic are complete. Unresolved questions may be identified as limitations or possible future research; they do not create queued experiments or implementation commitments.

## Design

**Identity and navigation.** Store each page directly in `docs/`, using the exact canonical experiment name from `experiment_registry.json`:

```text
docs/<canonical_experiment_name>.md
```

For example, use `docs/E009_QuestionConditionedTemporalAttention.md`. Do not replace the canonical filename with an ID alone, a notebook number, or an alternative label.

Use Jekyll front matter followed by one first-level heading:

```markdown
---
title: E005 — Question-Only Maximum Segment
parent: Experiments
nav_order: 1
has_toc: true
---

# E005 — Question-Only Maximum Segment

| Field | Value |
|---|---|
| Experiment | E005_QuestionOnlyMaxSegment |
| Scientific group | Group B — CLIP Temporal Optimization |
| Reference condition | [E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) |
| Representation | Shared frozen-CLIP six-second segment embeddings |
| Notebooks Used | 27 — VideoQA evaluation; 28 — comparison and analysis |
```

Use child `nav_order` to match the A–E scientific presentation: E000 uses 0; E005–E007 use 1–3; E001–E004 use 4–7; E008–E009 use 8–9; and E010 uses 10. The Experiments landing page retains top-level position 10; parent and child navigation orders are scoped independently. This ordering changes website presentation only and does not alter experiment identity, chronology, artifact paths, or notebook execution order.

**Approach and controls.** Explain the changed factor or factors, reference condition, important fixed conditions, representations, architecture, data splits, training, checkpoint selection, and evaluation scope. Identify the primary comparison and any secondary or exploratory comparisons. If aggregation, architecture, representation interface, and answer scorer change together, describe the complete system comparison and its attribution limits rather than claiming a single-factor test.

**Source lineage and applicability.** Identify reused artifacts by source experiment, producing stage, configuration fingerprint, and checksum lineage. Explain which stages were executed and which source artifacts were reused. Baseline, newly trained student, and derived experiments share the four-section structure but need different design details. Mark a relevant item as not applicable with a brief reason when necessary; avoid empty sections.

**Evaluation and validation.** Summarize the label boundary, selection protocol, evaluation families, and relevant coverage, split-isolation, provenance, numerical, artifact, persistence, and lifecycle checks. Distinguish required completion gates from optional diagnostics and distinguish passed gates from requirements merely stated in code. NExT-QA training labels may supervise downstream answer models; do not imply that those labels trained a student encoder unless the retained implementation establishes that condition. Keep test labels outside selection and training, with predictions frozen before test-label joining.

**Configuration changes.** Include the exact experiment-specific settings in Design, with the reference values where a comparison applies. Prefer a compact table with Setting, Reference Value, Experiment Value, and Reason columns; use a fenced configuration block when clearer. Identify the notebook and step or configuration module that supplies each setting, and distinguish executed values from defaults. Include relevant fixed settings and source-selection choices, such as the selected checkpoint or representation family. Keep complete configuration inventories in their authoritative records. Do not repeat the configuration assignments under Code Changes.

**Implementation references.** Link to relevant notebook descriptions and executable notebooks. Keep execution instructions on notebook pages; explain the scientific condition here. Place source-experiment and research references beside the claims they support, without requiring a separate Related Documentation section.

**Documentation responsibilities and links.**

Each experiment page links to the relevant notebook descriptions and, where available, executable notebooks, evidence records, source experiments, and related comparisons. Use relative Markdown links for repository documentation. External research references should support specific claims; distinguish papers used for the method from suggested background reading. Do not add references merely to fill a quota.

Maintain these responsibilities:

| Page | Responsibility |
|---|---|
| [Project home](index.md) | Concise research narrative, headline findings, conclusions, and external further reading |
| [Experiments](Experiments.md) | Experiment directory, relationship diagrams, completed research paths, branch decisions, and evidence boundaries |
| Individual experiment pages | Purpose, design and configuration, code changes, results, and interpretation |
| [Results and Insights](Results_and_Insights.md) | Consolidated quantitative comparisons, uncertainty, statistical analysis, and diagnostics |
| [Notebooks](Notebooks.md) and notebook descriptions | Execution relationships, processing, algorithms, inputs, outputs, validation, and reproducibility |
| Executable notebooks and retained records | Implementation, parameters, execution evidence, and generated artifacts |

The roadmap has been merged into Experiments; do not link to a separate roadmap page. Notebook descriptions may link back to experiments when their configurations or retained evidence are experiment-specific. Reuse existing documentation rather than adding duplicate accounts or new documentation layers. Refer to [Experiment Naming Standard](Experiment_Naming_Standard.md) for identity rules and [Project Directory Structure](Project_Directory_Structure.md) for storage rules.

## Code Changes

Explain the experiment-defining implementation changes using concise, clearly labeled **pseudocode** by default. Keep configuration values in Design. The goal is to show what changed scientifically without reproducing model loading, data handling, validation bookkeeping, or complete notebook cells.

For each relevant change:

1. Explain the changed behavior, its purpose, and the reference behavior where applicable.
2. Present a short fenced `text` block labeled **Pseudocode**. Preserve scientifically important details such as normalization, ordering, masking, tie handling, and label boundaries.
3. Identify the actual notebook filename, numbered step and heading, and a relevant function, class, or variable name. For shared modules, identify the file and function or class. Include useful variable names when the implementation is inline.
4. Link to the implementation. Use a verified commit-specific link or retained executed snapshot where available. Otherwise identify the current source clearly; do not invent a commit or imply that current code is identical to the historical run.

For example:

**Pseudocode:**

```text
For each question:
    Encode and normalize the question using frozen CLIP.
    Score its video's normalized segments against the question.
    Select the highest-scoring segment using deterministic tie handling.
    Use that segment for all five answer candidates.
```

Pair this explanation with readable notebook step and function references. Omit opaque cell IDs.

Include a short exact executable snippet only when an implementation detail is necessary to understand the condition and pseudocode would obscure it. Label executable snippets separately and use a fenced `python` block. Use a fenced `diff` block only for a verified historical comparison. Pseudocode is an explanation, not runnable code or proof of a historical edit.

Cover material changes to preprocessing, architecture, loss calculation, representation handling, aggregation, scoring, or evaluation, including changes in shared modules invoked by a notebook. Omit unrelated setup, installation, authentication, boilerplate, and unchanged utilities. Do not invent missing implementation or hide an evidence gap behind plausible pseudocode.

For configuration-only or artifact-reuse conditions, retain the heading and state briefly that the existing implementation was reused without code changes; identify its notebook location and source condition. For a baseline without a predecessor, summarize the core baseline implementation without inventing a prior version.

## Results

Report the key measurements and comparisons needed to assess the experiment, with links to retained evidence. Separate validation-selection measurements, development diagnostics, and held-out test results. Never substitute planned values or notebook defaults for observed results.

Use the source appropriate to each claim:

| Claim | Authoritative evidence |
|---|---|
| Implemented behavior, configuration, and validation logic | Canonical notebook code and shared implementation |
| Observed measurements and successful completion | Retained executed outputs and associated reports |
| Identity, source lineage, artifact integrity, and lifecycle | Registries, manifests, retained configurations, and checksums |
| Explanations | Corrected notebook Markdown and notebook description pages |
| Cross-experiment synthesis | Results and Insights, grounded in the retained evidence |

Resolve discrepancies using the underlying records; do not silently combine incompatible configurations or treat a synthesis page as a substitute for execution evidence.

**Metric presentation.** Always retain absolute accuracy and identify its evaluation family. Report the matching CLIP-relative performance alongside accuracy where an appropriate matched E000 reference exists:

```text
CLIP-relative performance = experiment accuracy / matching E000 accuracy × 100
```

Use E000 supervised accuracy as the denominator for validation-selected supervised methods, and E000 parameter-free cosine accuracy for parameter-free methods. Label the index **CLIP-relative performance**, not accuracy. Do not compare indices across families as though they share a denominator. If a metric or normalized index is inapplicable or unsupported, say so rather than inventing a value. Reserve chance-adjusted CLIP-relative scores for `Results_and_Insights.md`.

**Comparisons and statistical detail.** Keep individual experiment results accessible: report headline accuracy, correct/total counts where available, changes from the reference in percentage points, and plain-language findings. For example, use a compact comparison table with Evaluation, Accuracy Change from Reference, and Finding columns. Explain briefly that the comparison evaluates the same questions and accounts for questions sharing a video when that matches the retained analysis.

Keep confidence-interval columns, numerical p-values, permutation-test details, and multiple-comparison corrections in [Results and Insights](Results_and_Insights.md). That page must explain each statistical method before presenting its numerical values. Link to the relevant detailed analysis rather than repeating technical tables on each experiment page. This division changes presentation, not the retained evidence or analysis.

Identify primary, secondary, exploratory, and descriptive comparisons where relevant, using familiar language. Say whether the evidence supports an improvement or decline; do not describe lack of statistical significance as proof of equivalence or as the probability that a result occurred by chance. Base inference on paired outcomes rather than normalized display indices. Do not add undocumented statistical tests.

Include concise result tables or figures when useful. Individual pages retain the evidence needed for their conclusions; [Results and Insights](Results_and_Insights.md) owns the consolidated comparison matrix and broader diagnostics.

**Interpretation and limitations.**

Answer the research question using the observed evidence. Explain whether the documented success criterion was met, what the findings support, and what remains unresolved. Treat negative and null outcomes as valid findings.

Distinguish representation quality, teacher imitation, reconstruction quality, and supervised task adaptation. Do not describe teacher agreement, pretrained embeddings, or reconstruction quality as independent ground truth, and do not present attention weights as verified temporal localization. Distinguish frozen-CLIP variants from student representations when discussing the student-to-teacher gap.

State limitations that affect attribution or generalization, including different retained answer scorers, changed factors, and available evidence about training variability. Preserve the boundary between original expectations and observed outcomes.

Close with the experiment's scientific contribution and limitations. Keep interpretation focused on this experiment; reserve detailed cross-experiment synthesis for Results and Insights. A short, conditional description of a comparison that could resolve an open question is appropriate, without implying queued work or citing another experiment's finalized outcome. Do not infer that a negative result rules out all versions of a broader approach.



**Final-document presentation.** Describe methods and findings directly. Omit references to supplied pages, uploads, editing history, historical diffs, checked-in development defaults, and documentation-update execution. Keep workflow status, promotion, persistence inventories, and lifecycle completion on notebook or artifact records. Retain scientific safeguards such as split isolation, prediction freezing, normalization, and source identity.

Use concise training and validation summaries on individual experiment pages. Detailed diagnostic tables and metric explanations belong in Results and Insights. Preserve the distinction between student checkpoint selection and downstream answer-model selection. Document different checkpoint-selection rules as an attribution limitation when comparing architectures.
