---
title: Frequently Asked Questions
nav_order: 30
has_toc: true
---

# Frequently Asked Questions

This page answers common questions about the Part 2 research design, experiments, results, notebook workflow, representations, and artifacts. Questions are divided into **General**, **Experiments and Results**, and **Notebook Functions**.

---

## General

### What is the main research question?

The project asks whether a spatio-temporal autoencoder can acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining visual information useful for semantic recognition and VideoQA.

### What does “unlabeled video” mean in this project?

The student is trained without using NExT-QA question-answer labels as training targets. Frozen CLIP video representations provide semantic supervision, so the workflow is teacher-guided rather than fully unsupervised.

### Is Part 2 a standalone project?

Yes. Part 2 recreates or verifies its required data and artifacts locally. Completed Part 1 results may be explicitly cited as historical evidence to avoid unnecessary repetition, provided their configuration, scope, and comparability limits are stated. They are not silently treated as matched Part 2 controls.

### What are the teacher and student models?

The teacher is a frozen pretrained CLIP vision encoder. The student is a smaller convolutional autoencoder with a 256-dimensional internal latent representation and a separate 512-dimensional normalized semantic head trained to approximate the CLIP target.

### Do frozen CLIP and the student use the same video segmentation?

Yes for the matched student experiments and E000 reference. E000–E006 and E008 use Notebook 22 and 23 `set_001`: the same six-second, non-overlapping segment records and eight ordered frame indices per segment. E009 reuses E003's verified `set_001`-derived segment-semantic representations. The fixed-aggregation conditions mean-pool segments into one video vector, while E009 retains the ordered segment sequence for attention. E007 alone uses the three-second `set_002` artifacts; no student was trained on those segments because E007 did not pass its improvement gate.

### What is E007, and why does it use three-second segments instead of frame reversal?

The established E001/E003 Conv2D student independently encodes frames and arithmetic-mean-pools the frame latents within each segment. Its fixed video representation also mean-pools segment representations. Reversing or shuffling either order cannot change those means, so a reversal test on that pipeline has a predetermined null result and would not test a live uncertainty. E008 and E009 subsequently supplied separate order-sensitive Conv3D and attention conditions.

`E007_CLIPThreeSecondSegments` changed the shared segment duration and matching non-overlapping stride from six seconds to three seconds while retaining eight frames per segment and every other E000 setting. It tested whether useful temporal detail was being lost before representation learning. E007 reached 46.47% supervised accuracy versus 46.75% for E000 and 42.15% parameter-free accuracy versus 42.18% for E000. The prespecified paired comparison was nonsignificant after Holm correction, so the experiment did not justify a matched three-second student or an automatic two-second condition. Frame reversal remains uninformative for the mean-pooled Conv2D condition because arithmetic mean is permutation-invariant.

### Which notebooks and platforms does E007 use?

Notebook 22 ran in Colab and published the three-second segment `set_002`. Notebook 23 performed full GPU-intensive CLIP generation on CARC using local scratch and the read-only Google Drive mirror; its checksum-verified files were then promoted through Colab. Notebook 27 created the E007 experiment artifacts in Colab, and Notebook 28 completed the read-only E000-versus-E007 comparison in Colab. Notebook 21 was reused unchanged; Notebooks 24–26 were not part of this frozen-CLIP experiment.

### How does E007 avoid overwriting the six-second artifacts?

The existing Notebook 22 and 23 `set_001` directories and E000–E006 experiment directories remain immutable. E007 created producer-local Notebook 22 and 23 `set_002` artifact sets after unused-ID preflight and created only `experiments/E007_CLIPThreeSecondSegments/`. Notebook 22 and 23 local outputs and checkpoints were scoped beneath `set_002`. Completed files were checksum-verified before manifests were created, and the shared and experiment registries received new entries rather than replacement entries.

### What determines whether a three-second student experiment follows E007?

The prespecified gate required E007 to exceed E000 on the primary validation-selected supervised comparison, the paired 95% video-clustered interval to exclude zero in E007's favor, and the Holm-adjusted cluster-permutation `p` value to be below 0.05. E007 was instead 0.28 percentage points lower and had `p_adjusted = 1.0`. The gate failed, so the project will not retrain the student on three-second segments and will not automatically proceed to two-second segments.

### Does teacher agreement prove semantic correctness?

No. Teacher agreement measures how closely the student imitates frozen CLIP. It does not prove that either model correctly understands the video, and it can reproduce the teacher’s errors or limitations. Candidate discrimination, retrieval, and VideoQA provide additional evidence.

### Why are both 256-dimensional and 512-dimensional representations retained?

They serve different purposes. The 256-dimensional latent is the student’s compact internal representation for reconstruction and downstream experiments. The 512-dimensional semantic output is normalized and compatible with CLIP text and video embeddings. Using 512 dimensions everywhere would increase storage and computation while removing this useful separation of roles.

### What is an experiment?

An experiment is one uniquely identified end-to-end scientific condition spanning Notebooks 24–27. Compatible checkpoint resumes and Colab reconnections remain part of the same experiment. A scientifically meaningful change that must be retained independently receives a new experiment ID.

### What is the experiment naming convention?

Experiments use `E###_ShortLabel`, such as the retained `E001_SemanticSelection` experiment. Parameters, hardware, lineage, checksums, status, and results belong in `experiment_manifest.json`, not in the folder name. See the [Experiment Naming Standard](Experiment_Naming_Standard.md).

### Why do different experiments contain files with the same basename?

Canonical identity comes from the complete experiment and stage path, so stable interface names such as `experiment_manifest.json` and `representation_videoqa_metrics.csv` intentionally recur in separate experiment folders. When files are exported, downloaded, attached, or otherwise flattened, prefix the copied name with the experiment ID and notebook number, such as `E001_N27_representation_videoqa_metrics.csv`. Do not rename canonical files in place without migrating every manifest and consumer that references them.

### Do experiment IDs determine the selection rule?

No. Experiment IDs are assigned sequentially and do not inherently encode a model, checkpoint, or selection rule. The short label, experiment registry, and experiment manifest define the scientific condition. The retained `E001_SemanticSelection` experiment selects its checkpoint by validation candidate-answer accuracy with mean reciprocal rank as the tie-breaker.

### What is the difference between a shared artifact set and an experiment stage?

Notebooks 21–23 create reusable, immutable shared artifact sets such as text embeddings, segment metadata, and CLIP video targets. Notebooks 24–27 create experiment-specific stages tied to one experiment ID and its exact upstream fingerprints.

### Where are persistent artifacts stored?

Reusable inputs are stored under `VideoQA_Part2/shared/`. Experiment outputs are stored under `VideoQA_Part2/experiments/<experiment_name>/`. Large datasets, checkpoints, and generated representations remain outside Git. See the [Project Directory Structure](Project_Directory_Structure.md).

### Why are manifests and fingerprints necessary?

They prevent models, frames, representations, configurations, and evaluation results from incompatible executions being silently combined. Each completed stage records its configuration, upstream identities, file checksums, and completion status.

### What does `created_and_verified` mean?

It means the full-scope stage was generated, validated, persisted to its canonical experiment location, reloaded, and checksum-verified. It does not mean that the entire experiment is complete; later notebook stages may still be pending.

### Can a completed experiment stage be overwritten?

Normally, no. Completed full-scope stages are treated as immutable. If a scientific setting, selected model, input fingerprint, or output contract changes, the corrected work should receive a new experiment identity or another explicitly versioned artifact set rather than silently replacing the completed evidence.

### Why do notebook defaults disable full runs and Google Drive writes?

The safe defaults make accidental expensive computation and persistent overwrites less likely. A user must deliberately enable the full scope and persistent writes after confirming the experiment name, source artifact sets, and run settings.

### Where should the original NExT-QA video archive be stored?

The authoritative archive is the existing immutable Part 1 file at `PERSISTENT_ROOT/VideoQA_Project/NExT-QA/releases/NExTVideo_combined.zip`. Part 2 treats it as a narrowly scoped read-only external dataset input and falls back to the configured public Hugging Face archive when that source is unavailable. Restoration copies the archive into temporary runtime storage before extraction; Part 2 does not maintain another persistent copy in its shared artifact sets or experiments.

### Does a successful notebook run imply that every generated file is scientifically necessary?

No. Some files are primary scientific artifacts, while others support validation, provenance, safe resumption, or auditability. Primary data should remain need-to-have. Supporting files should be retained only when they establish compatibility, reproducibility, recovery, or completion without duplicating information already recorded elsewhere.

### What is the difference between a run directory and an artifact set or experiment stage?

A run directory is a working location used during execution. An artifact set or experiment stage is a validated, named interface with a manifest and stable provenance. Temporary shards and intermediate files may exist in the run directory without becoming part of the persistent scientific interface.

### What happens if notebook numbers change later?

Notebook numbers describe the current execution order; they should not be treated as scientific identities. Experiment IDs, artifact-set IDs, manifests, and fingerprints provide the durable identity. Future directory revisions should prefer functional stage names or manifest-resolved paths so renumbering a notebook does not redefine the artifacts.

### What is the difference between development and full-dataset mode?

Development mode uses deterministic subsets for inexpensive debugging and validation. Full-dataset mode processes the complete authorized scope and is required before persistent experiment artifacts can be registered as a completed stage.

### Can the notebooks be run out of order?

Normally, no. Notebooks 21–23 create the shared inputs. Student experiments follow `24 → 25 → 26 → 27`. Frozen-CLIP experiments such as E000 and E005–E007 begin at Notebook 27 because they use shared CLIP artifacts directly. Notebook 28 can then examine all eligible completed experiments. A later producing notebook may run independently only when all applicable upstream artifacts, manifests, and fingerprints are present and compatible.

### Are preflight cells still required?

The temporary storage-preflight cells were useful while the directory migration was being verified. They are not a substitute for the notebooks' permanent validation gates. Normal execution must still validate source identities, containment, manifests, fingerprints, write authorization, and completion requirements before using or persisting artifacts.

### Why are test diagnostics withheld?

The test split is reserved for final evaluation. Withholding test diagnostics prevents test performance from influencing model selection, hyperparameters, or other experimental decisions.

### Do all notebooks require a GPU?

No. CLIP video generation, student training, and full student inference benefit substantially from a GPU. Metadata preparation, validation, manifest inspection, and many cached-representation evaluations can run on a CPU. Each notebook documents or checks its own runtime requirements.

### Which execution platforms are supported?

Notebooks 21–28 explicitly support `colab` and `carc`. Colab uses `/content`, Google Drive, and the `GITHUB_TOKEN` secret. CARC uses the configured scratch runtime root, persistent filesystem root, and protected token file. The selected roots are injected before the shared configuration is imported, so artifact paths retain the same relative structure on both platforms.

### Does CARC support mean the notebooks have been run on CARC?

CARC runtime validation is now complete for the full Notebook 23 E007 generation path and for the Notebook 24 development reference run. Notebook 23 generated 80,065 three-second segment representations for 5,440 videos on CARC without the prior odd-geometry scaler warnings, completed 55 checkpoint shards, and passed all artifact validation gates before Colab promotion. This does not imply that every notebook and every full experiment path has run on CARC; each notebook's description records its own platform status.

### When are persistent writes allowed?

Persistent writes require explicit authorization and a validated full-dataset run. The compatibility setting remains named `ENABLE_GOOGLE_DRIVE_WRITES`; on CARC it authorizes writes beneath the configured persistent filesystem root. Development runs remain local. Files are copied or staged, checksum-verified, and then recorded in the appropriate shared or experiment manifest.

### Where can I find the latest conclusions?

See the [Experiment Roadmap](Experiment_Roadmap.md) for completed branch decisions and future priorities, and [Results and Insights](Results_and_Insights.md) for the full retained evidence. The matched E000–E009 Notebook 28 analysis covers ten experiments, eighteen methods, and 73 compatible paired comparisons. Frozen CLIP remains strongest at 46.75% supervised accuracy. E003 is the strongest student at 37.42%; E009 temporal attention reached 36.71%, and E008 Conv3D reached 33.92%. E005–E007 did not improve frozen CLIP, E008 did not improve E003, and E009 failed its prespecified E003 improvement criterion.

---

## Experiments and Results

### What is the difference between an experiment and a notebook?

An experiment is one scientific condition with an immutable identity, configuration, lineage, and result. A notebook is reusable implementation machinery that can produce or evaluate multiple experiments. For example, Notebook 27 evaluates E000 through E009, while each experiment page explains one condition and its controlled comparison. See the [Experiments index](Experiments.md) and [Notebooks index](Notebooks.md).

### Why is E000 the reference baseline?

[E000](E000_CLIPBaseline.md) evaluates frozen CLIP under the same 8,564-question held-out protocol used by every retained experiment. It therefore supplies the matched reference for absolute gaps and CLIP-relative performance. The differently scoped Part 1 CLIP result remains historical context rather than the Part 2 denominator.

### Which student experiment performed best?

[E003](E003_TotalLossSelection.md) is the strongest supervised student at 37.42%. It reuses E001's epoch-2 minimum-validation-total-loss checkpoint. E001 remains higher under parameter-free cosine, demonstrating that direct CLIP-space utility and learned downstream utility can prefer different checkpoints.

### What does CLIP-relative performance mean?

It expresses an experiment's accuracy as a percentage of the matching E000 method-family result, with E000 defined as 100%. Parameter-free results use E000 parameter-free cosine as their denominator; supervised results use E000 supervised accuracy. The underlying absolute accuracy is always retained, and statistical tests operate on paired absolute correctness rather than normalized percentages.

### Why is the chance-adjusted CLIP-relative score shown only on Results and Insights?

The chance-adjusted index is a secondary synthesis measure that compares improvement above the 20% five-choice chance level. Keeping it on [Results and Insights](Results_and_Insights.md) prevents individual experiment pages from accumulating competing headline metrics. It is descriptive and is not used for confidence intervals, hypothesis tests, or success decisions.

### Why do E001 and E003 favor different checkpoints?

[E001](E001_SemanticSelection.md) selected epoch 10 using validation candidate discrimination, while [E003](E003_TotalLossSelection.md) uses epoch 2, which minimized validation total loss. Epoch 10 is higher under parameter-free cosine, but epoch 2 is significantly higher with supervised interaction scoring. The result shows that reconstruction loss, teacher cosine, direct candidate separation, and learned task adaptation measure different properties.

### What does E002 reveal about the student latent?

[E002](E002_StudentLatent.md) evaluates E001's 256-dimensional internal latent without retraining the student. It retains most of E001's supervised VideoQA capability, and the retained E001 advantage does not remain significant after correction. Useful task information therefore exists before the 512-dimensional semantic projection head.

### Did removing reconstruction loss help in E004?

No supported improvement was observed. [E004](E004_SemanticOnly.md) is nearly tied with E001 under both retained interfaces. It shows that reconstruction regularization neither materially helped nor harmed held-out VideoQA in this matched ablation. It does not answer whether semantic teacher supervision helps relative to a reconstruction-only student.

### Did question-based localization help in E005 or E006?

Not reliably. [E005](E005_QuestionOnlyMaxSegment.md) slightly increased the parameter-free point estimate but reduced supervised accuracy. [E006](E006_QuestionOnlyTop2Segments.md) restored most of that supervised loss. Neither condition significantly improved upon E000 after correction, so the hard question-only localization branch stopped.

### What did E007 establish about three-second segments?

[E007](E007_CLIPThreeSecondSegments.md) showed that doubling frozen-CLIP segment density from six-second to three-second windows did not improve whole-video mean-pooled VideoQA. This closes the tested fixed-sampling branch, but it does not establish that temporal resolution is irrelevant to every order-sensitive model.

### Is E008 actually temporal and order-sensitive?

Yes. [E008](E008_Conv3DAutoencoder.md) jointly encodes each ordered eight-frame clip with Conv3D and therefore differs from the permutation-invariant Conv2D temporal mean used by E001 and E003. Its later arithmetic mean across segment representations remains segment-order invariant. E008 successfully validated the architecture but did not improve upon E003.

### Did E009 temporal attention improve performance?

No. [E009](E009_QuestionConditionedTemporalAttention.md) learned finite, candidate-specific attention over E003's ordered segment sequence, but its held-out accuracy was 0.71 percentage points below E003. The prespecified E009-over-E003 success criterion failed, and the paired difference was not statistically significant.

### Do the E007–E009 results show that temporal information is irrelevant?

No. They rule out three specific tested mechanisms: denser segmentation under fixed mean pooling, the tested Conv3D autoencoder, and the tested downstream attention interface. They do not rule out every temporal objective, sequence architecture, teacher, or dataset. Negative results should be interpreted at the scope of their controlled changes.

### Why are some notebook stages marked not applicable?

A stage is not applicable when the experiment legitimately begins later in the workflow. E000 and E005–E007 use shared frozen-CLIP artifacts directly in Notebook 27. E002 reuses E001's verified latent, and E009 reuses E003's verified ordered segment representations. Marking earlier stages not applicable makes the lineage explicit without duplicating immutable artifacts.

### What experiment should come next?

No additional experiment has been assigned. The [Experiment Roadmap](Experiment_Roadmap.md) prioritizes compute-efficiency measurement and, if another performance experiment is justified, a prespecified candidate-ranking or hard-negative objective. A matched reconstruction-only control remains useful only if the final paper requires a causal estimate of semantic teacher supervision.

---

## CLIP Text Representations (Notebook 21)

### What does Notebook 21 do?

[Notebook 21](21_CLIP_Text_Representations.md) generates normalized CLIP text representations for each NExT-QA question paired with each of its five candidate answers. It publishes a reusable shared text artifact set for semantic selection and downstream evaluation.

### Why does Notebook 21 generate five representations per question?

NExT-QA is a five-choice task. Encoding each question-answer candidate creates the text-side vectors needed to rank the correct answer against four alternatives in the shared CLIP-compatible space.

### Why are the question and candidate answer encoded together?

The combined text expresses the meaning of one complete answer choice in the context of its question. Encoding answers alone would discard the question context and would make similarities across unrelated questions difficult to interpret.

### Why are Notebook 21 embeddings normalized?

Normalization makes dot products equivalent to cosine similarity and establishes a consistent interface for candidate ranking and retrieval. Downstream notebooks still verify norms rather than assuming that every stored row is valid.

### Can every experiment reuse the same Notebook 21 artifact set?

Yes, provided the CLIP model, tokenizer, question-answer template, dataset records, schema, and fingerprints match. A change to any of those defining inputs requires a new shared text artifact set.

### Why does Notebook 21 create a shared artifact set instead of an experiment stage?

The text representations do not depend on a trained student or checkpoint-selection rule. Publishing them once as an immutable shared input avoids recomputing and duplicating identical data for every experiment.

---

## Video Segment Preparation (Notebook 22)

### What does Notebook 22 do?

[Notebook 22](22_Prepare_Video_Segments.md) converts the video inventory into deterministic segment metadata. It records segment boundaries, split membership, sampling information, validation results, and provenance without training a model.

### Does Notebook 22 duplicate the video dataset?

No. Its principal outputs are metadata and validation artifacts. The source video archive may be restored for inspection and verification, but the shared segment artifact set does not contain another complete copy of the videos.

### Why store segment metadata instead of extracted video clips?

Metadata is smaller, deterministic, and sufficient to reproduce the required frame sampling from the source videos. Persisting thousands of derived clips would duplicate video content, increase storage costs, and create another object that could drift from the recorded sampling policy.

### How does Notebook 22 make segmentation reproducible?

It records stable video and segment identifiers, split membership, temporal boundaries, sampling settings, source provenance, and validation counts. Later notebooks consume that exact inventory rather than independently recomputing segment boundaries.

### Why inspect sample videos before processing the full dataset?

Sample inspection catches archive, codec, duration, boundary, and frame-sampling problems before they become thousands of invalid records. It is a diagnostic step; it does not authorize changing the deterministic full-run policy silently.

### Is `training_metadata_validation.csv` required?

It is useful when detailed per-record validation evidence is needed, but it is not the primary segment interface. The essential outputs are the deterministic segment metadata, summary, and the manifest or registry information needed to verify the shared artifact set.

---

## CLIP Video Teacher Representations (Notebook 23)

### What does Notebook 23 do?

[Notebook 23](23_CLIP_Video_Representations.md) uses the frozen CLIP vision model to generate aligned segment and video teacher representations. It also persists the exact frame assignments required to keep teacher and student inputs aligned.

### Why does Notebook 23 retain checkpoints and shards?

Full video encoding is expensive and can be interrupted by a Colab disconnect. Shards and a checkpoint manifest allow compatible work to resume without recomputing completed videos.

### Why must Notebook 23 use Notebook 22's exact frame assignments?

The CLIP teacher target is meaningful only when it describes the same sampled visual input later presented to the student. Independently resampling frames would weaken provenance and could make teacher/student differences reflect input mismatch rather than learning.

### How are segment and video CLIP representations related?

Notebook 23 encodes the assigned frames, aggregates them into segment representations, and then aggregates aligned segment representations into a video representation. The summaries record the dimensions, coverage, and aggregation policy used at each level.

### Should Notebook 23 shards be written to persistent storage?

Local shards are preferred during ordinary processing because they reduce persistent-storage traffic. Persistent shards are appropriate only when explicitly authorized recovery across runtime loss is worth the added I/O and storage. Final verified full-scope artifacts are promoted separately.

### Does resuming Notebook 23 change the resulting representation corpus?

It should not. Resume is allowed only when the source artifact set, CLIP model, processor, sampling configuration, schema, and checkpoint fingerprints are compatible. Completed videos are reused; incompatible shards must not be merged.

---

## Teacher-Student Autoencoder Training (Notebook 24)

### What does Notebook 24 do?

[Notebook 24](24_Train_Teacher-Student_Autoencoder.md) trains the student using reconstruction and teacher-guided semantic objectives, retains resumable and every-epoch checkpoints, evaluates retained epochs with validation-only semantic criteria, and saves the selected model and training evidence.

### Is the Notebook 24 autoencoder based on Conv2D or Conv3D?

Notebook 24 supports both architectures. E001, E003, and E004 use the established frame-wise Conv2D encoder with temporal mean pooling. E008 uses a clip-wise Conv3D encoder that jointly processes the ordered eight-frame segment. E008 completed successfully but did not improve upon E003, so additional Conv3D scaling is parked.

### Why retain every Notebook 24 epoch checkpoint?

Training loss and downstream semantic usefulness can favor different epochs. Retaining every epoch allows validation semantic selection after training instead of restricting the experiment to the checkpoint with the lowest combined loss.

### How is the Notebook 24 model selected?

Training control monitors validation total loss, while the retained semantic-selection model is selected using validation candidate top-1 accuracy with candidate mean reciprocal rank as a tie-breaker. Test annotations are excluded from selection.

### Why can two experiments use checkpoints from the same training trajectory?

Checkpoint selection is itself a scientific decision. Two experiments may share training history and retained epoch checkpoints yet preserve different selected models because they apply different validation-only selection rules. Each experiment records the rule and selected-model fingerprint explicitly.

### Can two experiment IDs share a training trajectory?

Yes. Separate experiment identities may reference the same training trajectory when their retained scientific conditions, such as model-selection criteria, differ. Provenance checks determine whether particular checkpoints are byte-for-byte or tensor-for-tensor equivalent; names alone are never used to assume equivalence.

### What is the difference between an epoch checkpoint and `selected_student_model.pt`?

An epoch checkpoint is a resumable or evaluable snapshot from a specific epoch. `selected_student_model.pt` is the promoted model chosen by the experiment's declared selection rule. Downstream notebooks use the selected-model fingerprint rather than guessing the source epoch from a filename.

### Why does Notebook 24 separate the training monitor from the selection metric?

The training monitor supports optimization control and health checks, while the selection metric chooses the retained scientific model. Keeping them separate allows the project to ask whether the lowest loss checkpoint is also the most useful semantically without using test data.

### What happens if training finishes but artifact promotion fails?

The local run may still contain recoverable checkpoints and reports, but the experiment stage is not complete until required artifacts are copied, checksum-verified, and recorded in the manifest and registry. A partial promotion must not be presented as a completed stage.

### Can Notebook 24 resume after a Colab disconnect?

Yes, when compatible resumable checkpoints were written to persistent storage. A resumed run restores the model, optimizer, scheduler, scaler, epoch, history, random state, and fingerprints needed to continue the same experiment safely.

### Is a skipped mixed-precision optimizer update a failure?

Not necessarily. Automatic mixed precision can detect non-finite gradients, skip one unsafe optimizer update, and reduce its gradient scale. An occasional isolated skip is protective; repeated or increasing skips require investigation of data, loss values, learning rate, and numerical stability.

---

## Student Representation Generation and Validation (Notebook 25)

### What does Notebook 25 do?

[Notebook 25](25_Validate_Student_Representations.md) restores the selected frozen student, generates frame-derived segment representations, aggregates video representations, validates schemas and coverage, computes authorized diagnostics, and persists the completed experiment representation stage.

### What representations does Notebook 25 produce?

Its primary outputs are 256-dimensional segment and video latent representations plus 512-dimensional normalized segment and video semantic representations. An optional frame-latent archive can be enabled separately.

### Does Notebook 25 prove that the student learned useful semantics?

No. Notebook 25 proves that the selected model can generate complete, finite, correctly shaped, fingerprinted representations. Teacher-agreement diagnostics are informative, but controlled semantic recognition belongs to Notebook 26 and VideoQA evaluation belongs to Notebook 27.

### How does Notebook 25 prove which selected model generated the representations?

It records the selected-model file checksum, model-state and configuration fingerprints, source epoch when available, upstream artifact identities, and representation configuration. Provenance should be confirmed from those fields rather than from the experiment folder name alone.

### Why are Notebook 25 inference shards local by default?

Local shards provide efficient recovery during the active runtime without creating many persistent intermediate files. Only an explicitly authorized full run may persist its validated final representation stage or Drive-based recovery shards.

### Can Notebook 25 resume after a disconnect?

Yes, when compatible shards and a checkpoint manifest are available. Resume validation must confirm the selected model, dataset scope, segment and CLIP-video artifact sets, schema, dimensions, and inference configuration before reusing completed work.

### Why is the frame-level latent archive optional?

The primary downstream interfaces use segment- and video-level representations. Frame-level latents can be large and are not required for the current Notebook 26 or Notebook 27 workflow, so they should be saved only for a defined analysis that needs them.

### Why are test diagnostics disabled in Notebook 25?

Representation generation may cover the test videos because Notebook 27 needs test representations, but labels must not be used to compute test diagnostics during representation development. This separates data preparation from test-set model evaluation.

### Which Notebook 25 artifacts are the essential interface?

The four segment/video latent and semantic representation tables are the primary data products. A concise manifest, configuration or fingerprint record, validation summary, and experiment-stage record are needed to prove compatibility and completion. Optional frame archives, verbose per-record diagnostics, and temporary shards should be retained only when they serve a defined recovery or analysis purpose.

---

## Semantic Recognition Evaluation (Notebook 26)

### What does Notebook 26 do?

[Notebook 26](26_Semantic_Recognition_Evaluation.md) evaluates one experiment's cached student semantic representations against the fixed CLIP video benchmark using candidate-answer discrimination, retrieval, teacher agreement, embedding health, geometry, and paired benchmark diagnostics.

### What happened to the R0, S0, and S1 labels?

They were removed because they mixed shared benchmarks, experimental models, and future ablations into one condition-label system. Notebook 26 now uses descriptive names: the fixed `clip_video_benchmark` and the selected experiment's `experiment_student_semantic` representation. A reconstruction-only model is registered as its own experiment.

### Is the CLIP benchmark another experiment?

No. It is a shared, fixed reference produced by Notebook 23. Notebook 26 uses it to characterize one experiment's student representation, but the benchmark does not receive an experiment ID and is not treated as a competing trained student.

### Does Notebook 26 compare experiments?

No. It produces validation metrics and within-experiment benchmark diagnostics for one student experiment at a time. Notebook 28 is the sole notebook responsible for verifying comparability and comparing eligible registered experiments.

### Why does Notebook 26 still compute experiment-minus-benchmark differences?

Paired differences summarize how one experiment behaves relative to the same fixed CLIP benchmark on identical validation examples. They are diagnostic measurements, not the final comparison among experiments and not causal evidence about a training choice.

### Is Notebook 26 candidate top-1 accuracy the final VideoQA result?

No. It is a validation diagnostic based on similarity between cached video representations and five question-answer text candidates. Formal held-out VideoQA evaluation, including the authorized test split and any learned prediction interface, belongs to Notebook 27.

### Why does Notebook 26 withhold test diagnostics?

Notebook 26 is a validation-stage characterization tool. Keeping test labels hidden prevents semantic diagnostics from influencing experiment selection before Notebook 27 performs the frozen downstream evaluation.

### Does Notebook 26 require a GPU?

Notebook 26 primarily evaluates cached representations and generally does not require the expensive video decoding and model inference used by Notebooks 23–25. A GPU may accelerate some operations, but the notebook should remain feasible on a CPU for ordinary evaluation scopes.

### Must Notebook 26 be rerun after terminology changes?

Not necessarily. Renaming presentation labels does not invalidate already verified numeric results. Persisted artifacts retain their historical schema and checksums; future runs use the corrected descriptive labels. A rerun is needed only when the scientific inputs, scope, calculations, or required artifact interface change.

---

## Representation-Based VideoQA (Notebook 27)

### What does Notebook 27 do?

[Notebook 27](27_Representation_VideoQA.md) evaluates representation-based VideoQA using an explicitly selected latent, semantic, or frozen-CLIP video representation. It can also select one existing CLIP segment per question or average a configured number of top-ranked segments. It adapts the Part 1 Notebook 07 evaluation approach while enforcing Part 2 experiment manifests, representation identities, validation-only method selection, frozen test prediction, and test-authorization rules.

### Why must Notebook 27 identify latent and semantic representations explicitly?

The 256-dimensional latent and 512-dimensional semantic representation have different meanings and interfaces. Dimension alone should not be used to infer which family is being evaluated; the configuration and manifest must name it directly.

### What is the difference between parameter-free and learned VideoQA evaluation?

Parameter-free evaluation ranks CLIP-compatible question-answer text using similarity to a video representation. A learned prediction head introduces supervised task adaptation. Notebook 27 reports these separately because they answer different scientific questions.

### When may Notebook 27 use the test split?

Only after the experiment configuration, selected model, representation family, and evaluation procedure are frozen and the notebook explicitly authorizes test evaluation. Test results must not feed back into checkpoint or hyperparameter selection.

### Does Notebook 27 evaluate one experiment or all experiments?

One experiment at a time. A conventional student run writes metrics tied to its Notebook 25 representation fingerprints. A derived run such as E002 may register a new experiment while referencing a verified immutable representation from its source experiment. E000 and E005–E007 create frozen-CLIP experiments directly from shared Notebook 21 and 23 artifacts. Notebook 28 later discovers and compares all eligible completed forms.

---

## Comparative Analysis (Notebook 28)

### What does Notebook 28 do?

Notebook 28 discovers every eligible registered experiment by default, reconstructs the held-out evaluation records, reports per-method metrics and uncertainty, compares retained methods within each experiment, and performs paired comparisons across experiments within the same method family. It adapts the comparative role of Part 1 Notebook 08 without treating notebook stages as experiments.

### Does Notebook 28 write results or update experiment lifecycle state?

No. Notebook 28 is a read-only examination. It reads the canonical Notebook 26 and 27 handoffs, presents tables and figures in the notebook, and performs no Google Drive writes, artifact creation, manifest changes, or registry changes. Exporting the rendered notebook to HTML or PDF is a separate manual presentation action.

### Why are formal comparisons deferred to Notebook 28?

Deferral keeps Notebooks 24–27 focused on producing one internally valid experiment record. Notebook 28 can then apply the same inclusion rules, metric definitions, uncertainty methods, and reporting format across every eligible experiment.

### How does Notebook 28 decide whether experiments are comparable?

It verifies experiment identity, registry hashes, representation-family applicability, derived-source lineage, applicable Notebook 26 state, completed Notebook 27 state, required files, configuration identity, manifests, validation gates, and full held-out coverage. Differences that are intentional experimental factors are reported; incompatible records are excluded.

### Why can a derived experiment's execution-time source-manifest hash differ from the current source-manifest hash?

A completed Notebook 27 configuration records the source manifest that existed when the derived run executed. Later metadata-only lifecycle maintenance can legitimately change the current source manifest and registry hash without changing the source stage, representation artifact, or scientific condition. Notebook 28 verifies the current source manifest against the registry, then compares the immutable execution-time configuration through stable lineage fields: source experiment, stage, stage-configuration fingerprint, artifact name and SHA-256, representation family, and changed factor. Completed Notebook 27 artifacts are not rewritten merely to chase a mutable lifecycle-manifest hash.

### What happens when an experiment is incomplete or incompatible?

Notebook 28 excludes it from the affected comparison and reports the reason rather than filling missing values, silently mixing scopes, or treating a partial run as equivalent to a completed experiment. An explicitly included but ineligible experiment causes a failure so the requested scope cannot be silently changed.

### Can Notebook 28 make causal claims?

Only when the compared experiments form an appropriate controlled design and differ in the factor being studied. Statistical significance cannot repair confounding caused by different data, architectures, optimization budgets, selection policies, or evaluation scopes.
