---
title: Home
nav_order: 0
---

# Learning and Evaluating Representations for VideoQA

This ECE 551 Part 2 project investigates whether a compact video autoencoder can learn useful semantic representations through alignment with a frozen CLIP teacher. Using NExT-QA, the investigation examines what the student retains, how representation quality should be evaluated, and whether temporal modeling or question conditioning improves Video Question Answering (VideoQA).

The research combines a teacher–student investigation with complementary tests of frozen-CLIP aggregation. The account below follows the five scientific groups established in Table III of the final paper rather than identifier or execution order. Original experiment identifiers remain fixed and link to the scientific details.

**IMPORTANT:** This documentation is part of the complete ECE 551 Part 2 VideoQA research and experimental framework available through the project's [public GitHub repository](https://github.com/pgailinas/videoqa-part2). The documentation and notebooks may be viewed on GitHub without an account. Running the notebooks in Google Colab requires a Google account; Notebooks 21–28 also support the configured CARC environment, while Notebook 29 uses Colab for FiftyOne-assisted review. Large datasets remain outside GitHub. The retained project artifacts are publicly readable from the [`VideoQA_Part2` Google Drive folder](https://drive.google.com/drive/folders/1sA0qPwQeIMXXqJrMMIKTWOBN0_obuMRJ); the checked-in Colab mode selectively stages each notebook's audited dependencies beneath `/content/VideoQA_Part2` without requiring GitHub or Drive credentials. The repository may also be cloned for inspection or execution in a compatible local Jupyter environment.

## Research Paper and Presentation

The research paper and overview presentation document the project
*Learning and Evaluating Representations for VideoQA*.

- [IEEE-Formatted Research Paper (PDF)](paper/ECE-551_Part2_VideoQA_Representation_Learning_and_Evaluation.pdf) —
  Comprehensive description of the research motivation, experimental methodology,
  implementation, comparative results, limitations, and conclusions.
- [Research Overview Presentation (PowerPoint)](paper/ECE-551_Part2_Overview_Slides.pptx) —
  Concise visual overview of the research objectives, experimental design,
  and principal findings.

## The Research Challenge

Answering a question about a video requires more than reconstructing its appearance. A useful representation must preserve evidence that distinguishes plausible answers, potentially across several moments. Reconstruction measures visual fidelity, while alignment with a pretrained teacher measures agreement with that teacher. Neither directly establishes that a student can select the correct answer.

The central question is therefore whether teacher-guided learning preserves semantic information that remains useful for held-out VideoQA. Student representation learning uses video and frozen-CLIP targets; supervised answer models subsequently use NExT-QA training labels. CLIP supplies learned supervisory signals, not independent ground truth.

## Group A — Reference Baseline

[E000 — Frozen CLIP Baseline](E000_CLIPBaseline.md) establishes the matched Part 2 reference. It evaluates both direct cosine scoring in a shared video–text space and a supervised answer model. This distinction separates the usefulness of a fixed representation interface from the capability added by task-specific training.

All experiments use the same held-out question inventory, with validation-based model selection and predictions frozen before test labels are joined. Comparisons account for questions belonging to the same video. These controls make the reference useful for interpreting student and temporal variants; historical Part 1 results provide background rather than interchangeable controls.

## Group B — CLIP Temporal Optimization

Whole-video averaging may dilute question-relevant moments. This group uses frozen CLIP so aggregation can be investigated without introducing student-training changes. [E005 — Question-Only Maximum Segment](E005_QuestionOnlyMaxSegment.md) selects one question-relevant segment. Its supervised point estimate falls below whole-video averaging, raising the possibility that hard selection discards useful context. [E006 — Question-Only Top-2 Segments](E006_QuestionOnlyTop2Segments.md) retains a second segment and recovers most of that descriptive deficit, but neither condition establishes an improvement over E000.

[E007 — CLIP Three-Second Segments](E007_CLIPThreeSecondSegments.md) addresses a related sampling question: might shorter segments preserve events obscured by six-second boundaries? The three-second condition increases both segment density and frame-sampling density because each segment still contributes eight sampled frames. It does not establish an improvement under whole-video averaging; the comparison does not isolate duration independently of sampling density or establish that temporal resolution is irrelevant to other aggregation mechanisms.

## Group C — Teacher–Student Representation Learning

### Learning Through Teacher–Student Alignment

[E001 — Semantic Selection](E001_SemanticSelection.md) tests a student trained jointly to reconstruct video frames and imitate frozen-CLIP segment representations. Its internal latent feeds a separate CLIP-compatible semantic head. The resulting representations support above-chance VideoQA, but a substantial gap remains relative to the teacher reference.

One possible explanation is competition between retaining reconstruction detail and learning semantic distinctions. [E004 — Semantic Only](E004_SemanticOnly.md) examines that hypothesis by removing reconstruction from the optimized objective while preserving the matched student design. It finds no supported held-out improvement. This narrows the explanation for the gap: removing the tested reconstruction objective is insufficient. It does not establish the causal benefit of teacher supervision, which would require a matched reconstruction-only control.

### Distinguishing Semantic Diagnostics from Task Utility

A second question concerns how to identify a useful student checkpoint. [E003 — Total-Loss Selection](E003_TotalLossSelection.md) reuses an earlier checkpoint from E001's training run rather than training a new architecture. The checkpoint favored by semantic validation has the higher direct-cosine point estimate, while minimum-total-loss selection produces significantly stronger supervised VideoQA. The direct-cosine difference does not remain significant after multiple-comparison correction. Checkpoint quality consequently depends on the evaluation interface.

A complementary investigation, [E002 — Student Latent](E002_StudentLatent.md), evaluates E001's internal latent instead of its semantic projection. Most of the supervised capability remains available before projection. Because the retained downstream scorers differ, this compares complete interfaces rather than isolating the projection alone. Together, these investigations distinguish information retained internally, information exposed in CLIP space, and information exploited by a learned answer model.

## Group D — Alternative Student Methods

The original student independently encodes frames and averages their representations, making its segment representation invariant to frame order. [E008 — Conv3D Autoencoder](E008_Conv3DAutoencoder.md) instead learns from ordered clips. The tested Conv3D condition does not establish a parameter-free improvement over E003. Both architecture and checkpoint selection differ: E008 selects by validation candidate discrimination, while E003 selects by minimum validation total loss. The supervised comparison additionally changes the retained answer scorer. Neither comparison isolates the effect of Conv3D architecture alone.

[E009 — Question-Conditioned Temporal Attention](E009_QuestionConditionedTemporalAttention.md) examines another point in the pipeline: how frozen E003 segments are combined for each answer candidate. It replaces fixed aggregation and the earlier scorer with learned attention over ordered segments. The resulting system does not establish an improvement over E003; because both aggregation and the answer scorer change, this comparison evaluates the complete attention interface. E008 and E009 therefore test complementary mechanisms—representation learning and downstream evidence use—rather than successive versions of the same model. Valid attention weights demonstrate model weighting, not verified temporal localization.

## Group E — Semantic Representation Analysis

[E010 — Dog/Cat Semantic Alignment](E010_DogCatSemanticAlignment.md) is a representation-space diagnostic rather than a canonical VideoQA experiment. It probes one concrete distinction that aggregate teacher cosine does not expose by scoring 78 annotation-selected validation videos against fixed dog and cat CLIP prompts using E000 and E003 video vectors, then comparing the rankings with a complete manual-review label inventory.

E000 favors the visually matching prompt on 67 of 69 reviewed dog-or-cat videos. E003 favors dog on all 69, including every reviewed cat. This reveals a dog-prompt bias in the E003 semantic space under the fixed prompt pair despite substantial E000/E003 cosine agreement. The result is limited to an annotation-selected sample with 14 reviewed cats and does not establish general object-recognition accuracy.

## Conclusions and Research Direction

The frozen-CLIP variants largely preserve baseline performance: [E006](E006_QuestionOnlyTop2Segments.md) reaches **46.57%** and [E007](E007_CLIPThreeSecondSegments.md) reaches **46.47%** supervised accuracy, compared with [E000](E000_CLIPBaseline.md) at **46.75%**, with neither difference statistically significant. This does not establish equivalence with the baseline. Teacher-guided students retain useful information but remain substantially below that reference. The strongest retained supervised student condition, [E003](E003_TotalLossSelection.md), uses the frame-wise Conv2D autoencoder with temporal averaging and reaches **37.42%** accuracy, or **80.0% CLIP-relative performance** within the supervised family. Thus, the tested changes to CLIP segment selection and sampling offer no demonstrated improvement over whole-video averaging, while the tested student approaches leave a substantial performance gap. These findings apply to the evaluated conditions; they do not rule out temporal modeling generally. Detailed measurements, statistical explanations, and comparison limits are presented in [Results and Insights](Results_and_Insights.md).

The E010 diagnostic further shows that high teacher-student similarity can coexist with a class-asymmetric concept response. The remaining research question is how to preserve distinctions between competing answers more directly. A candidate-ranking objective is one possible next hypothesis, while a reconstruction-only control would address the separate causal contribution of semantic supervision. These are possible directions beyond the completed E000–E009 experiment program and E010 diagnostic, not queued experiments or implementation commitments. [Experiments](Experiments.md) records the completed research paths, branch decisions, and evidence boundaries alongside links to each investigation.

## Further Reading

The following papers provide background on the dataset, visual–language alignment, teacher–student learning, and video representation learning. They are suggested reading, not a record of papers consulted during project development or methods reproduced in these experiments.

- **CLIP:** Radford et al. (ICML, 2021), [Learning Transferable Visual Models From Natural Language Supervision](https://proceedings.mlr.press/v139/radford21a.html). Introduces image–text representation learning underlying the project's frozen CLIP reference and teacher targets.
- **NExT-QA:** Xiao et al. (CVPR, 2021), [NExT-QA: Next Phase of Question-Answering to Explaining Temporal Actions](https://openaccess.thecvf.com/content/CVPR2021/html/Xiao_NExT-QA_Next_Phase_of_Question-Answering_to_Explaining_Temporal_Actions_CVPR_2021_paper.html). Introduces the benchmark and its emphasis on causal and temporal action reasoning.
- **Knowledge distillation:** Hinton, Vinyals, and Dean (2015), [Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531). Provides foundational background on transferring knowledge from teacher models to a student; the project's feature-alignment objective differs from the paper's output-distillation formulation.
- **Semantic guidance for video learning:** Li et al. (ICCV, 2023), [Unmasked Teacher: Towards Training-Efficient Video Foundation Models](https://arxiv.org/abs/2303.16058). Studies semantic guidance from an image foundation model for video representation learning; it is related research rather than an implementation evaluated here.
- **Video masked autoencoding:** Wang et al. (CVPR, 2023), [VideoMAE V2: Scaling Video Masked Autoencoders With Dual Masking](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_VideoMAE_V2_Scaling_Video_Masked_Autoencoders_With_Dual_Masking_CVPR_2023_paper.html). Provides a broader perspective on reconstruction-based video pretraining, using a different architecture and training regime from this project's compact autoencoders.

## Author

**Phil Gailinas** — M.S. Computer Engineering candidate, University of New Mexico. Part 2 initiated in September 2026.

## License

This project is intended for academic and research use.
