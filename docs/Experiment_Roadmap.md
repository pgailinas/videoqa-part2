# Experiment Roadmap

This is a working planning document. It does not assign experiment identities or replace the canonical inventory in `Experiment_Naming_Standard.md`. A `P###` proposal receives the next available `E###` identifier only when its condition and controls are finalized.

## Current Reference Results

| Experiment | Status | Held-out test accuracy |
|---|---|---:|
| `E000_CLIPBaseline` | Complete | 46.75% |
| `E001_SemanticSelection` | Complete | 35.45% |

Student targets are 42.1% for 90% CLIP retention, 44.4% for 95% retention, and 46.75% for parity with the matched CLIP reference.

## Committed Next Experiments

1. `E002_StudentLatent` — evaluate E001's internal 256-dimensional latent.
2. `E003_TotalLossSelection` — evaluate the retained epoch-2 checkpoint selected by validation total loss.
3. `E004_ReconstructionOnly` — train a matched student without semantic teacher loss.

These experiments complete the principal representation, checkpoint-selection, and teacher-guidance controls before optimization experiments begin.

## Proposed Optimization Sequence

1. **`P009` — Segment and frame sampling**
   - Test shorter segments, overlapping segments, and additional frames as separate one-factor conditions.
   - Any changed frame assignments require new Notebook 22 and 23 shared artifact sets.
2. **`P002` / `P001` — Loss balance**
   - Test increased semantic-loss weight, followed by a semantic-only student if warranted.
3. **`P008` — Temporal pooling**
   - Begin with mean-plus-max or mean-plus-standard-deviation pooling.
   - Then test learned attention pooling at the frame and segment levels.
4. **`P005` — Sequence-aware temporal encoding**
   - Progress from temporal Conv1D to a GRU and then a Conv3D autoencoder.
   - Conv3D is the leading larger architectural change because it learns spatial and temporal features jointly.
5. **`P007` — Increased capacity**
   - Test a wider latent, deeper residual frame encoder, or stronger semantic projection head.
6. **`P003` / `P004` — Discriminative objectives**
   - Test contrastive or ranking loss and hard-negative training after the representation bottlenecks are better understood.

Alternative teachers, cross-dataset evaluation, and compute-efficiency analysis (`P010`–`P012`) remain longer-term work.

## Execution Rules

- Change one intended factor per retained experiment.
- Select configurations and checkpoints using training and validation data only.
- Keep the held-out test split frozen for final evaluation.
- Reuse immutable upstream artifacts when frame assignments are unchanged.
- Register every retained condition independently and record its exact lineage.
- Use Notebook 28 only for read-only comparison of completed eligible experiments.

