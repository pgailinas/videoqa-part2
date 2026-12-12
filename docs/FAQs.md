---
title: Frequently Asked Questions
nav_order: 30
has_toc: false
---

# Frequently Asked Questions

Short answers to questions about the research, experiment design, and notebook workflow. Detailed scientific conditions belong on the [experiment pages](Experiments.md), and implementation and execution details belong on the [notebook pages](Notebooks.md).

**On this page**

- [General](#general)
  - [What is the main research question?](#what-is-the-main-research-question)
  - [Is this project independent of the earlier project?](#is-this-project-independent-of-the-earlier-project)
  - [What does unlabeled video mean here?](#what-does-unlabeled-video-mean-here)
  - [What are the teacher and student models?](#what-are-the-teacher-and-student-models)
  - [Why retain both latent and semantic representations?](#why-retain-both-latent-and-semantic-representations)
  - [Does teacher agreement prove semantic correctness?](#does-teacher-agreement-prove-semantic-correctness)
  - [Does good reconstruction imply good question answering?](#does-good-reconstruction-imply-good-question-answering)
- [Experiments](#experiments)
  - [What defines an experiment?](#what-defines-an-experiment)
  - [How are the experiments scientifically grouped?](#how-are-the-experiments-scientifically-grouped)
  - [How does an experiment differ from a notebook?](#how-does-an-experiment-differ-from-a-notebook)
  - [When does a change require a new experiment ID?](#when-does-a-change-require-a-new-experiment-id)
  - [Do experiment IDs specify the method or selection rule?](#do-experiment-ids-specify-the-method-or-selection-rule)
  - [Must every experiment train a new student?](#must-every-experiment-train-a-new-student)
  - [Why use frozen CLIP as the reference?](#why-use-frozen-clip-as-the-reference)
  - [Why distinguish checkpoint selection from downstream evaluation?](#why-distinguish-checkpoint-selection-from-downstream-evaluation)
  - [Why keep the test split separate?](#why-keep-the-test-split-separate)
  - [What makes a comparison controlled?](#what-makes-a-comparison-controlled)
  - [Does an unsuccessful condition rule out the broader idea?](#does-an-unsuccessful-condition-rule-out-the-broader-idea)
  - [What does E010 establish about dog and cat concepts?](#what-does-e010-establish-about-dog-and-cat-concepts)
- [Notebooks](#notebooks)
  - [Can notebooks be run out of order?](#can-notebooks-be-run-out-of-order)
  - [What distinguishes shared artifacts from experiment artifacts?](#what-distinguishes-shared-artifacts-from-experiment-artifacts)
  - [Why are manifests and fingerprints needed?](#why-are-manifests-and-fingerprints-needed)
  - [Why do files in different experiments have the same name?](#why-do-files-in-different-experiments-have-the-same-name)
  - [Where are datasets and generated artifacts stored?](#where-are-datasets-and-generated-artifacts-stored)
  - [What distinguishes development mode from full-dataset mode?](#what-distinguishes-development-mode-from-full-dataset-mode)
  - [Why separate computation from persistent writes?](#why-separate-computation-from-persistent-writes)
  - [Can retained experiment artifacts be overwritten?](#can-retained-experiment-artifacts-be-overwritten)
  - [Is every generated file part of the scientific evidence?](#is-every-generated-file-part-of-the-scientific-evidence)
  - [Do all notebooks require a GPU?](#do-all-notebooks-require-a-gpu)
  - [Does the execution platform define an experiment?](#does-the-execution-platform-define-an-experiment)

## General

### What is the main research question?

The project investigates how video representations can retain information useful for VideoQA. It combines teacher-guided student learning with tests of frozen-CLIP aggregation and temporal modeling. See the [project overview](index.md).

### Is this project independent of the earlier project?

Yes. Its scientific comparisons use the conditions and evidence defined within this project. Earlier work provides background rather than a matched experimental control; an existing video archive can still serve as a read-only dataset source.

### What does unlabeled video mean here?

Student representation learning uses video and frozen-CLIP targets rather than question-answer labels as training targets. This is teacher-guided learning, not fully unsupervised learning. Downstream supervised answer models use training question-answer labels.

### What are the teacher and student models?

The teacher is a frozen pretrained CLIP vision encoder. The student is a convolutional autoencoder trained to produce a compact latent representation and a separate semantic output aligned with the teacher. Architecture and objective details belong on the relevant [experiment pages](Experiments.md).

### Why retain both latent and semantic representations?

The 256-dimensional latent supports reconstruction and learned downstream evaluation. The separate 512-dimensional semantic output is trained for alignment with CLIP, allowing direct comparison with CLIP text embeddings. These representations serve different purposes.

### Does teacher agreement prove semantic correctness?

No. It measures similarity to the teacher and can reproduce the teacher's limitations. Answer discrimination and VideoQA evaluation provide separate evidence of usefulness.

### Does good reconstruction imply good question answering?

No. Reconstructing visual appearance does not establish that a representation preserves the evidence needed to distinguish plausible answers. Reconstruction and question answering assess different properties.

## Experiments

### What defines an experiment?

An experiment is a uniquely identified scientific condition with a defined purpose, design, and evaluation. It may train a model, reuse an existing checkpoint, or evaluate shared representations. E010 is explicitly the Group E representation-space diagnostic rather than a canonical registry experiment. See the [Experiments page](Experiments.md).

### How are the experiments scientifically grouped?

The final paper organizes the conditions by objective: Group A is the E000 reference baseline; Group B contains E005–E007 CLIP temporal optimization; Group C contains E001–E004 teacher–student representation learning; Group D contains E008–E009 alternative student methods; and Group E contains the E010 semantic representation diagnostic. This A–E order guides the research narrative and result presentation. Numeric IDs remain unchanged and preserve chronological lookup; they are not the scientific reading order. E010 remains outside the canonical held-out VideoQA lifecycle and ranking.

### How does an experiment differ from a notebook?

An experiment defines the scientific condition; a notebook implements a reusable stage of the workflow. One experiment can use several notebooks, and one notebook can support several experiments.

### When does a change require a new experiment ID?

A materially different scientific condition that needs an independent comparison receives a new ID. Resuming a compatible execution or changing execution platforms does not by itself define a new experiment. See the [Experiment Naming Standard](Experiment_Naming_Standard.md).

### Do experiment IDs specify the method or selection rule?

No. The numeric ID identifies the experiment. Its description and recorded configuration define the architecture, objective, checkpoint selection, and evaluation settings.

### Must every experiment train a new student?

No. Reusing compatible shared representations or a retained checkpoint can isolate a downstream change without repeating training. Each experiment's Design section identifies what it reuses and what it changes.

### Why use frozen CLIP as the reference?

It provides a common reference for assessing whether student learning or a different aggregation method improves question answering. [E000](E000_CLIPBaseline.md) defines the baseline condition.

### Why distinguish checkpoint selection from downstream evaluation?

A checkpoint selected for one validation objective may behave differently under another answer interface. Recording the selection rule separately makes clear which decision produced the model being evaluated.

### Why keep the test split separate?

Model selection and tuning use training and validation data. Held-out test evaluation assesses the selected condition after those decisions are fixed, preventing test outcomes from guiding the design.

### What makes a comparison controlled?

A controlled comparison keeps relevant settings matched while changing the factor under investigation. If several factors differ, the interpretation must acknowledge that the comparison cannot isolate their individual effects.

### Does an unsuccessful condition rule out the broader idea?

No. Evidence applies to the architecture, objective, data, and evaluation actually tested. A condition that does not demonstrate an improvement does not establish that every approach to the broader idea will fail.

### What does E010 establish about dog and cat concepts?

E010 shows a dog-prompt bias in E003 for its fixed prompt pair and annotation-selected validation sample. E003 favors dog on all 69 reviewed dog-or-cat videos, including all 14 reviewed cats; E000 favors the visually matching prompt on 67 of 69. This is a targeted diagnostic, not a general dog/cat recognition benchmark. The complete 78-video review also includes both, neither, and unclear labels that do not have one matching prompt.

## Notebooks

### Can notebooks be run out of order?

A notebook can run when its required inputs are present and compatible. The route depends on the experiment: frozen-CLIP evaluation can reuse shared artifacts, while student conditions require the appropriate model and representations. See the [Notebooks page](Notebooks.md) for workflow dependencies.

### What distinguishes shared artifacts from experiment artifacts?

Shared artifacts are reusable inputs, such as text embeddings, segment metadata, and frozen-CLIP video representations. Experiment artifacts record outputs tied to a particular scientific condition and its upstream inputs.

### Why are manifests and fingerprints needed?

Manifests record what produced an artifact and which inputs it depends on. Fingerprints and checksums help detect incompatible or altered inputs before they are combined with other stages.

### Why do files in different experiments have the same name?

Their complete experiment and stage paths establish their identities. Stable filenames let notebooks consume a consistent interface; copies exported into one folder need enough experiment and stage context to remain distinguishable.

### Where are datasets and generated artifacts stored?

Large datasets, checkpoints, and generated representations remain outside Git. Shared and experiment-specific artifacts occupy separate locations under the configured project storage root. See the [Project Directory Structure](Project_Directory_Structure.md) for paths.

### What distinguishes development mode from full-dataset mode?

Development mode uses smaller, deterministic subsets to check behavior inexpensively. Full-dataset mode processes the experiment's defined scope; development checks do not substitute for that scientific evaluation.

### Why separate computation from persistent writes?

A notebook can generate and validate outputs before adding them to the retained artifact collection. Separate controls help prevent debugging or incompatible outputs from replacing trusted inputs. Each notebook page documents its write settings.

### Can retained experiment artifacts be overwritten?

Retained artifacts are treated as immutable evidence. A scientific change requires an independently identified condition or an explicitly versioned replacement with clear provenance, rather than a silent overwrite.

### Is every generated file part of the scientific evidence?

No. Some files hold primary evidence; others support validation, provenance, or recovery. Temporary working files do not automatically belong in the retained artifact collection.

For E010, the retained executed notebook, persisted score artifacts, complete 78-row review-label CSV, comparison tables, figures, and checksum manifests form linked evidence layers. The executed notebook is retained outside GitHub and records the completed review comparison for all 78 candidates.

### Do all notebooks require a GPU?

No. Training and visual feature extraction benefit substantially from a GPU, while metadata preparation and many checks on cached artifacts can use a CPU. Consult the relevant [notebook description](Notebooks.md) for requirements.

### Does the execution platform define an experiment?

No. Colab and CARC provide execution environments for the same scientific workflow. Platform-specific setup and storage controls belong on the notebook pages; the scientific condition defines the experiment.
