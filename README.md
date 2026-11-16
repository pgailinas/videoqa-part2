# ECE 551 Part 2: Teacher-Guided Video Representation Learning

This repository contains the second phase of an ECE 551 Video Question Answering research project. Part 2 investigates whether a compact video autoencoder can acquire CLIP-compatible semantic information from unlabeled NExT-QA video while retaining visual information useful for semantic recognition and downstream VideoQA.

## Project Status

The shared full-dataset pipeline through Notebook 23 and all ten registered experiments, `E000_CLIPBaseline` through `E009_QuestionConditionedTemporalAttention`, are complete. The program includes frozen-CLIP references and localization conditions, trained Conv2D and Conv3D students, checkpoint and loss ablations, a derived latent evaluation, and learned temporal attention over verified E003 segment representations. Notebook 28 discovers and compares every eligible experiment without writing artifacts or changing lifecycle state.

| Notebook | Purpose | Status |
|---|---|---|
| **21 — CLIP Text Representations** | Generate reusable CLIP question-answer candidate embeddings. | Full dataset complete |
| **22 — Prepare Video Segments** | Generate deterministic segment metadata and sampling provenance. | Full dataset complete |
| **23 — CLIP Video Representations** | Generate frame-aligned frozen CLIP teacher targets. | Full dataset complete |
| **24 — Train Teacher-Student Autoencoder** | Train and select the teacher-guided student model. | Full dataset complete |
| **25 — Validate Student Representations** | Generate, aggregate, validate, and promote student representations. | E001, E003, E004, and E008 full datasets complete and persisted |
| **26 — Semantic Recognition Evaluation** | Compare semantic discrimination, retrieval, agreement, and embedding quality. | E001, E003, E004, and E008 full evaluations complete and persisted |
| **27 — Representation VideoQA** | Evaluate frozen representations on NExT-QA. | E000 through E009 full evaluations complete and persisted |
| **28 — Analyze Results** | Read and compare all eligible completed experiment results. | Read-only ten-experiment, eighteen-method, 73-comparison analysis complete |

Under the identical 8,564-question protocol, frozen CLIP remains strongest at 46.75% supervised accuracy. The strongest student is E003 at 37.42%, followed by E009 temporal attention at 36.71%. E008 Conv3D reached 33.92%. E005–E007 did not significantly improve frozen CLIP, E008 did not improve E003, and E009 did not satisfy its prespecified E003 improvement criterion. Exact absolute, CLIP-relative, chance-adjusted, uncertainty, and paired-comparison results are maintained in [Results and Insights](docs/Results_and_Insights.md).

## Research Question

Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for activity recognition and VideoQA?

## Teacher-Student Method

The implemented pipeline uses:

- a frozen CLIP vision encoder as the semantic teacher;
- a configurable Conv2D frame-wise or Conv3D clip-wise student encoder;
- an architecture-matched reconstruction decoder;
- either mean temporal pooling or learned clip-wise temporal encoding; and
- a separate normalized semantic head that maps the pooled latent into the 512-dimensional CLIP space.

The teacher-guided objective is:

<p align="center">
  <em>L</em> =
  λ<sub>r</sub><em>L</em><sub>reconstruction</sub> +
  λ<sub>s</sub><em>L</em><sub>semantic</sub>
</p>

where reconstruction loss is frame-level mean squared error and semantic loss is cosine distance between the student output and the frozen CLIP segment target.

CLIP is not executed or fine-tuned during student training. Notebook 23 generates the immutable teacher targets in advance using exactly the same persisted frame assignments later consumed by the student.

## Current Full-Dataset Results

### Dataset and Teacher Artifacts

| Measure | Verified value |
|---|---:|
| NExT-QA videos | 5,440 |
| NExT-QA annotations | 47,692 |
| CLIP question-answer representations | 238,460 |
| Six-second video segments (`set_001`) | 41,231 |
| Three-second video segments (`set_002`) | 80,065 |
| Six-second CLIP segment teacher representations (`set_001`) | 41,231 |
| Three-second CLIP segment representations (`set_002`) | 80,065 |
| CLIP video representations | 5,440 |

### Selected E001 Teacher-Guided Student

The full student run trained on 30,157 segments from 3,870 training videos. It used 4,196 segments from 570 validation videos for scheduling, early stopping, and checkpoint selection. The test split did not influence training or model selection.

| Metric | Retained result |
|---|---:|
| Selected epoch | 10 |
| Retained/evaluated epochs | 20 |
| Selection metric | Validation candidate top-1 accuracy |
| Validation candidate top-1 accuracy | 0.267614 |
| Validation candidate mean reciprocal rank | 0.511246 |
| Validation reconstruction MSE | 0.015611 |
| Validation reconstruction MAE | 0.086979 |
| Validation reconstruction PSNR | 18.654293 dB |
| Validation student-to-teacher cosine | 0.768492 |

### Student Representation Corpus

Notebook 25 applied the selected epoch-10 model to the complete dataset and persisted the verified E001 representation stage.

| Representation | Records | Dimension | Normalized |
|---|---:|---:|---:|
| Segment latent | 41,231 | 256 | No |
| Segment semantic | 41,231 | 512 | Yes |
| Video latent | 5,440 | 256 | No |
| Video semantic | 5,440 | 512 | Yes |

The full representation stage completed its required validation and promotion gates. Test representations were generated, but test diagnostics were intentionally withheld until the authorized Notebook 27 evaluation.

Notebook 27 completed the same full train, validation, and test scope for all ten experiments. E009 reused E003's verified ordered segment-semantic artifact for candidate-conditioned temporal attention; E008 supplied the Conv3D student condition. Every learned method was selected on validation data before test prediction, and every completed stage passed artifact and lifecycle validation. Notebook 28 then compared eighteen retained method results across ten experiments in memory and reported 73 compatible paired comparisons. Exact metrics and uncertainty are maintained in [Results and Insights](docs/Results_and_Insights.md).

Teacher agreement remains an imitation metric rather than independent semantic ground truth. E004 isolates removal of reconstruction loss while retaining semantic supervision; it is not a reconstruction-only control. Part 1 reconstruction-only results therefore remain historical context rather than a matched Part 2 estimate of teacher guidance. Matched representation-family evaluations remain necessary for direct Part 2 comparisons.

## Repository Layout

```text
.
├── datasets/
│   └── NExT-QA/
│       ├── metadata/       # Lightweight dataset metadata
│       ├── questions/      # Official NExT-QA question splits
│       └── videos/         # Local cache placeholder; videos are not tracked
├── docs/                   # GitHub Pages documentation and workflow diagrams
├── notebooks/              # Ordered Part 2 Colab notebooks
├── src/                    # Shared configuration and reusable utilities
├── requirements.txt
└── README.md
```

Large videos, model weights, checkpoints, generated representations, and other runtime artifacts are intentionally excluded from Git.

## Notebook Workflow

The project coordinates text, video, student-training, and evaluation workflows. The overview distinguishes external NExT-QA inputs from internal artifact dependencies and notebook execution paths.

<a href="docs/images/overview/overview_pipeline.png">
  <img src="docs/images/overview/overview_pipeline.png" width="1000" alt="ECE 551 Part 2 overview showing NExT-QA inputs, notebook dependencies, and execution paths">
</a>

Dashed arrows show external NExT-QA input data, dotted arrows show artifacts passed between notebooks, and solid arrows show notebook execution paths. Notebook 21 independently creates the shared CLIP text representations. Notebooks 22 and 23 prepare the aligned video inventory and frozen CLIP video representations. From those common inputs, the project supports a direct CLIP baseline, a derived student-latent evaluation, and a student-semantic workflow that includes training, representation generation, and semantic evaluation. Notebook 27 produces the held-out VideoQA results, and Notebook 28 performs the final read-only comparison of eligible methods and experiments.

The principal workflow sequences are:

```text
CLIP baseline:    21 + (22 → 23) → 27 → 28
Derived latent:   21 + (22 → 23 → 24 → 25) → 27 → 28
Student semantic: 21 + (22 → 23 → 24 → 25 → 26) → 27 → 28
```

Notebook 21 can run independently of the 22 → 23 video-representation sequence. Notebook 26 supplies additional semantic evidence to Notebook 28 when applicable; Notebook 27 results are required for every analyzed experiment. Each notebook is independently runnable and uses explicit validation gates at its artifact boundaries. Long-running training and inference stages support compatible checkpoint or shard resume behavior.

The primary documentation pages are available under [`docs/`](docs/):

- [Project home](docs/index.md)
- [Experiments](docs/Experiments.md)
- [Notebooks](docs/Notebooks.md)
- [Notebook 21](docs/21_CLIP_Text_Representations.md)
- [Notebook 22](docs/22_Prepare_Video_Segments.md)
- [Notebook 23](docs/23_CLIP_Video_Representations.md)
- [Notebook 24](docs/24_Train_Teacher-Student_Autoencoder.md)
- [Notebook 25](docs/25_Validate_Student_Representations.md)
- [Notebook 26](docs/26_Semantic_Recognition_Evaluation.md)
- [Notebook 27](docs/27_Representation_VideoQA.md)
- [Notebook 28](docs/28_Analyze_Results.md)
- [Experiment documentation standard](docs/Experiment_Documentation_Standard.md)
- [Experiment roadmap](docs/Experiment_Roadmap.md)
- [Results and Insights](docs/Results_and_Insights.md)

## Configuration

Shared Part 2 paths, architecture settings, filenames, schemas, validation tolerances, and stable defaults are centralized in:

```text
src/videoqa_part2_config.py
```

The same module defines the authoritative read-only Part 1 NExT-QA archive input at `PERSISTENT_ROOT/VideoQA_Project/NExT-QA/releases/NExTVideo_combined.zip`. This is a narrowly scoped dataset dependency, not a Part 2 artifact or write destination. The configured public Hugging Face archive remains the fallback when that persistent source is unavailable.

Notebook Step 0 cells should contain only run-specific controls that may change between executions, such as:

- development versus full-dataset scope;
- source experiment or training-run identity;
- checkpoint resume authorization;
- optional diagnostic controls; and
- persistent-storage promotion authorization.

Changing data, frame assignments, preprocessing, architecture, loss weights, optimizer, seed, or split policy defines a different experimental condition and must produce compatible provenance and fingerprints.

## Colab and CARC Execution

Notebooks 21–28 support explicit `colab` and `carc` execution. The complete retained experiment program and final Notebook 28 analysis have been exercised in Colab. CARC runtime validation includes the full Notebook 23 E007 generation path and a Notebook 24 development reference run; individual notebook pages record the remaining platform-specific execution status.

Every Step 0 cell selects `EXECUTION_PLATFORM`, `RUNTIME_ROOT`, `PERSISTENT_ROOT`, and `GITHUB_TOKEN_PATH` before the shared configuration is imported. Colab uses `/content`, Google Drive, and the `GITHUB_TOKEN` secret. CARC uses its scratch runtime root, mounted persistent filesystem, and protected token file. Both platforms preserve notebook-managed repository cloning and the same artifact, manifest, and experiment methodology.

Typical initialization performs the following operations:

1. Validate the selected platform and roots.
2. Authenticate through the Colab secret or CARC token file.
3. Clone or fast-forward the notebook-managed Part 2 repository checkout.
4. Export the selected roots and load `src/videoqa_part2_config.py`.
5. Mount or validate persistent storage when upstream artifacts, checkpoints, shards, or promotion are required.
6. Restore or verify the complete 5,440-video NExT-QA cache when a notebook consumes video.
7. Validate every upstream artifact and fingerprint before computation begins.

The isolated persistent-storage root is organized into versioned shared sets and canonical experiments. The following tree shows the Colab path; CARC uses the same relative layout beneath its configured `PERSISTENT_ROOT`:

```text
/content/drive/MyDrive/VideoQA_Part2
├── shared/notebook_21_clip_text/set_001
├── shared/notebook_22_segments/set_001
├── shared/notebook_23_clip_video/set_001
├── experiments/E000_CLIPBaseline
├── experiments/E001_SemanticSelection
├── experiments/E002_StudentLatent
├── experiments/E003_TotalLossSelection
├── experiments/E004_SemanticOnly
├── experiments/E005_QuestionOnlyMaxSegment
├── experiments/<future_experiment>
└── development/legacy_dev100
```

Part 2 notebooks must never write to the Part 1 `VideoQA_Project` directory beneath either platform's persistent root. Their only authorized dependency beneath that directory is read-only access to the immutable NExT-QA archive named above. Every Part 2 cache, artifact, representation, model, report, manifest, registry, and experiment output remains under the established Part 2 locations.

## Local Environment

For repository inspection and lightweight utilities:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The full notebooks expect the configured NExT-QA videos and generated upstream artifacts. Those files are not included in the repository.

## Experimental Controls

Each retained scientific condition receives one immutable experiment identity. `E000_CLIPBaseline` is reserved for the frozen-CLIP reference; trained or derived conditions use sequential positive IDs such as `E001_SemanticSelection` and `E002_StudentLatent`. A derived experiment records the exact source experiment, stage, artifact fingerprint, and changed factor rather than copying or relabeling its upstream evidence. Part 1 reconstruction-only results provide historical evidence. A separately registered reconstruction-only Part 2 experiment is required only if the project needs a matched causal estimate of semantic distillation under the exact E001 protocol.

Optional reconstruction ablations, sampling comparisons, temporal objectives, alternate architectures, and VAE variants must each receive a new experiment identity when retained independently.

## Interpretation Boundaries

- NExT-QA annotations are the only ground-truth labels currently used by the project.
- CLIP teacher targets are supervisory signals, not independent truth.
- Reconstruction quality measures retained visual detail.
- Teacher cosine similarity measures imitation of the frozen teacher.
- Mean temporal pooling does not explicitly represent frame order.
- Semantic-recognition and VideoQA results must be reported separately.
- A learned QA head is supervised task adaptation and must be distinguished from parameter-free shared-space evaluation.

## Relationship to Part 1

Part 1 remains a completed and unchanged historical project. Part 2 carries forward selected dataset access, configuration, representation, and evaluation patterns while introducing a new research question, student model, teacher-guided objective, artifact pipeline, and controlled experimental program.

Part 1 results may be cited as historical evidence so Part 2 does not repeat completed experiments unnecessarily. They are not automatically matched controls: differences in data scope, sampling, representations, training, and evaluation must be stated, and causal Part 2 claims require matched Part 2 evidence.

[View the completed Part 1 repository](https://github.com/pgailinas/video-question-answering)

## Working Conventions

- Keep source code, notebooks, lightweight metadata, diagrams, and documentation in Git.
- Keep videos, models, checkpoints, shards, and generated representations outside Git.
- Preserve exact frame identities and split provenance across teacher and student stages.
- Record configuration, seeds, metrics, fingerprints, artifact locations, sizes, and checksums.
- Validate local artifacts before promotion.
- Never allow development artifacts to replace promoted full-dataset outputs.
- Treat unsuccessful or limited results as valid research outcomes.

## Attribution

This project uses NExT-QA and pretrained CLIP components subject to their respective licenses and terms. The Part 2 framework was developed from lessons and reusable patterns established during the completed ECE 551 Part 1 project.

## License

This project is intended for academic and research use. Add or retain an explicit repository license before redistribution.
