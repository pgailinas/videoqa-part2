# ECE 551 Part 2: Teacher-Guided Video Representation Learning

This repository contains the second phase of an ECE 551 Video Question Answering research project. Part 2 investigates whether a compact video autoencoder can acquire CLIP-compatible semantic information from unlabeled NExT-QA video while retaining visual information useful for semantic recognition and downstream VideoQA.

## Project Status

The complete full-dataset data and representation pipeline through Notebook 25 is implemented and validated.

| Notebook | Purpose | Status |
|---|---|---|
| **21 — CLIP Text Representations** | Generate reusable CLIP question-answer candidate embeddings. | Full dataset complete |
| **22 — Prepare Video Segments** | Generate deterministic segment metadata and sampling provenance. | Full dataset complete |
| **23 — CLIP Video Representations** | Generate frame-aligned frozen CLIP teacher targets. | Full dataset complete |
| **24 — Train Teacher-Student Autoencoder** | Train and select the teacher-guided student model. | Full dataset complete |
| **25 — Validate Student Representations** | Generate, aggregate, validate, and promote student representations. | Full dataset complete |
| **26 — Semantic Recognition Evaluation** | Compare semantic discrimination, retrieval, agreement, and embedding quality. | Next milestone |
| **27 — Representation VideoQA** | Evaluate frozen representations on NExT-QA. | Pending |
| **28 — Analyze Results** | Consolidate comparisons, uncertainty, limitations, and compute cost. | Pending |

The current results demonstrate successful student training, held-out reconstruction, CLIP-target imitation, and complete representation generation. They do not yet establish independent semantic understanding or improved VideoQA accuracy. Those conclusions require the controlled evaluations in Notebooks 26–28.

## Research Question

Can a spatio-temporal autoencoder acquire CLIP-compatible semantic information from unlabeled video through teacher-guided learning while retaining video information useful for activity recognition and VideoQA?

## Teacher-Student Method

The implemented pipeline uses:

- a frozen CLIP vision encoder as the semantic teacher;
- a compact convolutional frame encoder as the student encoder;
- a reconstruction decoder that reproduces each source frame;
- mean temporal pooling over eight ordered frame latents; and
- a separate normalized semantic head that maps the pooled latent into the 512-dimensional CLIP space.

The teacher-guided objective is:

$$
L
=
\lambda_r L_{\text{reconstruction}}
+
\lambda_s L_{\text{semantic}},
$$

where reconstruction loss is frame-level mean squared error and semantic loss is cosine distance between the student output and the frozen CLIP segment target.

CLIP is not executed or fine-tuned during student training. Notebook 23 generates the immutable teacher targets in advance using exactly the same persisted frame assignments later consumed by the student.

## Current Full-Dataset Results

### Dataset and Teacher Artifacts

| Measure | Verified value |
|---|---:|
| NExT-QA videos | 5,440 |
| NExT-QA annotations | 47,692 |
| CLIP question-answer representations | 238,460 |
| Video segments | 41,231 |
| CLIP segment teacher representations | 41,231 |
| CLIP video representations | 5,440 |

### Selected Teacher-Guided Student

The full student run trained on 30,157 segments from 3,870 training videos. It used 4,196 segments from 570 validation videos for scheduling, early stopping, and checkpoint selection. The test split did not influence training or model selection.

| Metric | Retained result |
|---|---:|
| Selected epoch | 2 |
| Completed epochs | 7 |
| Early stopping | Triggered |
| Validation total loss | 0.215299 |
| Validation reconstruction MSE | 0.017593 |
| Validation reconstruction MAE | 0.094357 |
| Validation reconstruction PSNR | 18.084205 dB |
| Validation student-to-teacher cosine | 0.802294 |

### Student Representation Corpus

Notebook 25 applied the selected model to the complete dataset.

| Representation | Records | Dimension | Normalized |
|---|---:|---:|---:|
| Segment latent | 41,231 | 256 | No |
| Segment semantic | 41,231 | 512 | Yes |
| Video latent | 5,440 | 256 | No |
| Video semantic | 5,440 | 512 | Yes |

All 18 Notebook 25 completion gates passed. Seventeen representation artifacts were saved, reloaded, checksum-verified, and promoted to Google Drive. Test representations were generated, but test diagnostics were intentionally withheld.

Teacher agreement remains an imitation metric rather than independent semantic ground truth. A matched reconstruction-only student and the Notebook 26/27 evaluations remain necessary before attributing downstream capability to CLIP distillation.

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

```text
21 → 22 → 23 → 24 → 25 → 26 → 27 → 28
```

Each notebook is independently runnable and uses explicit validation gates at its artifact boundaries. Long-running training and inference stages support compatible checkpoint or shard resume behavior.

The primary documentation pages are available under [`docs/`](docs/):

- [Project home](docs/index.md)
- [Notebook 21](docs/21_CLIP_Text_Representations.md)
- [Notebook 22](docs/22_Prepare_Video_Segments.md)
- [Notebook 23](docs/23_CLIP_Video_Representations.md)
- [Notebook 24](docs/24_Train_Teacher-Student_Autoencoder.md)
- [Notebook 25](docs/25_Validate_Student_Representations.md)
- [Results and Insights](docs/Results_and_Insights.md)

## Configuration

Shared Part 2 paths, architecture settings, filenames, schemas, validation tolerances, and stable defaults are centralized in:

```text
src/videoqa_part2_config.py
```

Notebook Step 0 cells should contain only run-specific controls that may change between executions, such as:

- development versus full-dataset scope;
- source experiment or training-run identity;
- checkpoint resume authorization;
- optional diagnostic controls; and
- Google Drive promotion authorization.

Changing data, frame assignments, preprocessing, architecture, loss weights, optimizer, seed, or split policy defines a different experimental condition and must produce compatible provenance and fingerprints.

## Colab Execution

The implemented workflow is Google Colab-first and has been validated on an NVIDIA L4 GPU.

Typical initialization performs the following operations:

1. Authenticate to the private repository through the `GITHUB_TOKEN` Colab secret.
2. Clone the Part 2 repository.
3. Load `src/videoqa_part2_config.py`.
4. Mount Google Drive when upstream artifacts, checkpoints, shards, or promotion are required.
5. Restore or verify the complete 5,440-video NExT-QA cache.
6. Validate every upstream artifact and fingerprint before computation begins.

The isolated persistent-storage root is:

```text
/content/drive/MyDrive/VideoQA_Part2
```

Part 2 notebooks must not read from or write to the Part 1 `VideoQA_Project` Google Drive directory.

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

The core comparison is:

- **R0:** frozen CLIP reference;
- **S0:** matched reconstruction-only student; and
- **S1:** teacher-guided student with reconstruction and CLIP semantic losses.

S1 training and representation generation are complete. S0 remains required so the effect of semantic distillation can be isolated. Notebook 26 will perform the semantic comparison, and Notebook 27 will evaluate downstream VideoQA.

Optional reconstruction ablations, sampling comparisons, temporal objectives, alternate architectures, and VAE variants remain secondary to the matched R0/S0/S1 comparison.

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

Part 1 artifacts are not automatically matched controls for Part 2.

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
