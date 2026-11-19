---
title: Experiment Documentation Standard
nav_exclude: true
has_toc: true
---

# Experiment Documentation Standard

Experiment pages document individual scientific investigations. Use exactly four main sections, in this order: **Purpose**, **Design**, **Code Changes**, and **Results**. Configuration changes belong in Design; added or modified implementation code belongs in Code Changes. Results includes interpretation, limitations, and the documented branch decision. Keep experiment identity and status in a short introductory table. Add subsections only when the content warrants them; do not turn every requirement below into a separate heading.

## Purpose

State the research question, the limitation or prior finding that motivated it, and the original hypothesis. Include any documented prespecified success or stopping criterion. Do not rewrite an expectation after seeing the outcome or describe a retrospectively reconstructed hypothesis as prespecified. A reference baseline may state its benchmark objective rather than an improvement hypothesis.

Explain each scientific investigation once. Preserve original experiment identifiers, canonical names, configurations, and results when changing presentation order. Describe parallel investigations and documented follow-ups without implying that experiment numbers define a causal sequence.

The E000–E009 program is complete. Unresolved questions may be identified as limitations or possible future research; they do not create queued experiments or implementation commitments.

## Design

**Identity and navigation.** Store each page directly in `docs/`, using the exact canonical experiment name from `experiment_registry.json`:

```text
docs/<canonical_experiment_name>.md
```

For example, use `docs/E009_QuestionConditionedTemporalAttention.md`. Do not replace the canonical filename with an ID alone, a notebook number, or an alternative label.

Use Jekyll front matter followed by one first-level heading:

```markdown
---
title: E009 — Question-Conditioned Temporal Attention
parent: Experiments
nav_order: 9
has_toc: true
---

# E009 — Question-Conditioned Temporal Attention

| Field | Value |
|---|---|
| Experiment | E009_QuestionConditionedTemporalAttention |
| Status | Complete |
| Reference / source | E003_TotalLossSelection |
```

Use the experiment's numeric ID for child `nav_order`: E000–E009 use 0–9. The Experiments landing page retains top-level position 10. This sidebar order supports lookup; the narrative and experiment groups may use a different reading order.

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

Include the implementation code added or modified to implement the experiment. This section records the scientific implementation change; it is distinct from the configuration settings documented in Design.

For each relevant change:

1. Identify the notebook filename and numbered step or cell heading. For shared implementation, also identify the source file and function or class.
2. Explain what was added or modified, why it implements the experiment, and the reference implementation being compared.
3. Include the exact relevant code in a fenced `python` block. Include enough surrounding context to understand the computation. A complete changed function, class, or coherent code block may be necessary; a link or brief paraphrase alone does not satisfy this requirement.
4. For modified behavior, describe the previous behavior or include a concise before/after excerpt or verified diff when it helps explain the change. Use fenced `diff` blocks only for an actual verified comparison.
5. Link to the implementation used for the retained experiment, using a known commit or executed notebook snapshot where available. Do not assume that current notebook code is identical to historical executed code.

Cover material changes to preprocessing, model architecture, loss calculation, representation handling, aggregation, answer scoring, and evaluation logic when they implement the experimental condition. Include changes made in shared modules invoked by the notebook, not only the notebook call site.

Omit unrelated setup, installation, authentication, boilerplate, and unchanged utility code. Preserve code accurately; do not invent missing code, fabricate a historical diff, or silently simplify executable logic. Mark omitted portions explicitly outside an excerpt or with clearly identified omission comments. If the retained implementation or prior version is unavailable, identify the evidence gap rather than claiming that a reconstructed excerpt is exact.

For configuration-only or artifact-reuse conditions, keep the heading and briefly state that the existing implementation was reused without code changes, identifying the reused notebook path and applicable source condition. For E000 or another reference condition with no earlier comparison, identify it as the baseline implementation and include the core experiment-defining code without inventing a predecessor.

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

**Uncertainty and comparisons.** Label primary confirmatory, secondary, exploratory, and descriptive evidence. Report supported absolute paired differences, confidence intervals, video-cluster-aware p-values, and the applicable multiple-comparison adjustment. State the difference direction and units, distinguishing percentage points from relative percentages. Base inference on absolute paired outcomes, not normalized display indices. Do not add undocumented statistical tests or describe nonsignificance as proof of equivalence.

Include concise result tables or figures when useful. Individual pages retain the evidence needed for their conclusions; [Results and Insights](Results_and_Insights.md) owns the consolidated comparison matrix and broader diagnostics.

**Interpretation and limitations.**

Answer the research question using the observed evidence. Explain whether the documented success criterion was met, what the findings support, and what remains unresolved. Treat negative and null outcomes as valid findings.

Distinguish representation quality, teacher imitation, reconstruction quality, and supervised task adaptation. Do not describe teacher agreement, pretrained embeddings, or reconstruction quality as independent ground truth, and do not present attention weights as verified temporal localization. Distinguish frozen-CLIP variants from student representations when discussing the student-to-teacher gap.

State limitations that affect attribution or generalization, including different retained answer scorers, changed factors, and available evidence about training variability. Preserve the boundary between original expectations and observed outcomes.

Close with the experiment's contribution and documented branch decision: establishing a reference, motivating a supported follow-up, clarifying a parallel question, or concluding a tested branch. Do not infer that a negative result rules out all versions of a broader approach.

