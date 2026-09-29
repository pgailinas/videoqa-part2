# ECE 551 Part 2: VideoQA Research Framework

This repository is the starting point for ECE 551 Part 2. It carries forward
the reusable Video Question Answering (VideoQA) framework from Part 1 while
leaving the Part 2 research question, experiment design, and results open for
the next phase of work.

## Status

Part 2 is in the project-definition stage. The immediate next steps are to:

1. define the Part 2 research question and success criteria;
2. select the baseline and new experimental approaches;
3. identify any additional datasets or generated artifacts;
4. add focused experiment entry points and tests; and
5. document results as they are produced.

## Reusable framework

The repository retains the components that are useful for new VideoQA
experiments:

- NExT-QA question splits and video-ID metadata;
- dataset metadata and video-cache utilities;
- video segmentation and training-data validation helpers;
- the convolutional autoencoder model from Part 1;
- representation-fusion training utilities; and
- centralized experiment and path configuration.

Part 1 notebooks, published GitHub Pages content, final results, paper, and
generated diagrams are intentionally excluded. The Part 1 repository remains
the ground truth for the completed first phase.

## Repository layout

```text
.
├── datasets/
│   └── NExT-QA/
│       ├── metadata/       # Video-ID mapping and dataset notes
│       ├── questions/      # Official train/validation/test question splits
│       └── videos/         # Local video cache placeholder; videos are not tracked
├── src/                    # Reusable models, configuration, and data utilities
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting started

Create a Python environment and install the core dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The NExT-QA videos and generated training artifacts are intentionally not
stored in Git. Configure or restore those assets before running a full
experiment. Shared paths and experiment defaults live in
`src/videoqa_representation_config.py`.

## Working conventions

- Keep source code and lightweight metadata in Git.
- Keep downloaded videos, model weights, representations, checkpoints, and
  other generated artifacts outside version control.
- Add new experiments as reproducible scripts or small, focused workflows.
- Record configuration, random seeds, metrics, and artifact locations for each
  experiment.
- Update this README once the Part 2 objective and execution workflow are set.

## Attribution

This starter framework was derived from the completed ECE 551 Part 1 VideoQA
project. NExT-QA and any pretrained models remain subject to their respective
licenses and terms of use.

## License

This project is intended for academic and research use. Add an explicit
license before redistributing the framework or derived artifacts.
