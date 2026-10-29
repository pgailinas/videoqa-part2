# Experiment Roadmap

This is a working planning document. It does not assign experiment identities or replace the canonical inventory in `Experiment_Naming_Standard.md`. A `P###` proposal receives the next available `E###` identifier only when its condition and controls are finalized.

## Current Reference Results

| Experiment | Status | Held-out test accuracy |
|---|---|---:|
| `E000_CLIPBaseline` | Complete | 46.75% |
| `E001_SemanticSelection` | Complete | 35.45% |
| `E002_StudentLatent` | Complete | 34.28% |
| `E003_TotalLossSelection` | Complete | 37.42% |
| `E004_SemanticOnly` | Complete | 35.54% |

Student targets are 42.1% for 90% CLIP retention, 44.4% for 95% retention, and 46.75% for parity with the matched CLIP reference.

E003 is currently the strongest retained student result at 37.42%, approximately 80.0% of E000's supervised accuracy. It remains below the 90%-retention target.

E004 removed reconstruction loss while retaining semantic teacher supervision and otherwise matching E001. Its 35.54% supervised accuracy was only 0.09 percentage points above E001, and its 24.99% parameter-free accuracy was 0.41 points below E001. Neither difference was significant after video-clustered correction. Reconstruction therefore neither materially helped nor harmed held-out VideoQA under this matched semantic-only ablation.

E002 retains about 96.7% of E001's supervised accuracy but only about 73.3% of E000's. Its 1.17-point deficit to E001 is small but remains significant under the video-clustered prespecified comparison after Holm correction (`p = 0.040592`). Most downstream information is therefore already present in the 256-dimensional latent, while the semantic head provides a modest benefit under the retained validation-selected pipelines.

## Historical Part 1 Evidence

Part 2 is stand-alone, but it does not repeat completed Part 1 experiments without a specific need. The following retained Part 1 results provide historical evidence rather than matched Part 2 controls:

| Part 1 condition | Evaluation scope | Accuracy |
|---|---|---:|
| Autoencoder only, 6-second segments and stride 4, MLP | Development 100 | 23.12% |
| Autoencoder only, 6-second segments and stride 4, MLP | Development 500 | 21.78% |
| Hybrid CLIP plus autoencoder, bilinear | Development 500 | 31.29% |
| Frozen CLIP, bilinear | Full Part 1 evaluation | 46.42% |
| Qwen2-VL baseline | Development 100 | 79.84% |

These results justify prioritizing improvements over repeating an unmatched reconstruction-only run. They may be cited as prior evidence, but differences in evaluation scope, representation construction, and implementation prevent causal comparison with E001.

## Completed Checkpoint-Selection Experiment

`E003_TotalLossSelection` evaluated the retained epoch-2 checkpoint selected by validation total loss. Relative to E001's epoch-10 semantic-selected checkpoint, E003 was 1.05 percentage points worse with parameter-free cosine but 1.97 points better with the validation-selected supervised `interaction` method. Both differences remained significant under video-clustered permutation tests with Holm correction.

The checkpoint-selection result is method-dependent: semantic selection preserves better direct cosine utility, while total-loss selection supports better supervised VideoQA. Optimization experiments can now begin without leaving the planned checkpoint comparison unresolved.

## Completed Loss-Ablation Experiment

`E004_SemanticOnly` removed reconstruction loss while retaining semantic teacher supervision, with the remaining settings matched to E001. It selected epoch 5, completed full representation generation and semantic evaluation, and reached 0.355441 supervised held-out accuracy. The matched E001–E004 comparison found no significant difference under parameter-free cosine or validation-selected supervised VideoQA. This result tests the role of reconstruction regularization; it does not replace a reconstruction-only control for estimating the contribution of semantic teacher supervision.

## Proposed Optimization Sequence

1. **`P009` — Segment and frame sampling**
   - Test shorter segments, overlapping segments, and additional frames as separate one-factor conditions.
   - Any changed frame assignments require new Notebook 22 and 23 shared artifact sets.
2. **`P002` — Loss balance**
   - Test increased semantic-loss weight if a finer tradeoff remains scientifically useful; `P001` semantic-only was completed as E004.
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

