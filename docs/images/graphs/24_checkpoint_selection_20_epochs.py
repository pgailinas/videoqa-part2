from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# ------------------------------------------------------------
# Retained Notebook 24 checkpoint-selection results
# ------------------------------------------------------------

epochs = np.arange(1, 21)

candidate_top1 = np.array([
    0.236789, 0.249199, 0.260008, 0.255805, 0.260408,
    0.260208, 0.265212, 0.262610, 0.266613, 0.267614,
    0.263811, 0.263411, 0.265212, 0.266213, 0.266213,
    0.267214, 0.266613, 0.266013, 0.266413, 0.266013,
])

candidate_mrr = np.array([
    0.488901, 0.498179, 0.505898, 0.504343, 0.506719,
    0.505865, 0.508624, 0.507906, 0.510338, 0.511246,
    0.509398, 0.509514, 0.509778, 0.509788, 0.510572,
    0.511116, 0.510435, 0.510181, 0.510318, 0.509951,
])

video_teacher_cosine = np.array([
    0.822771, 0.828697, 0.828142, 0.829347, 0.828514,
    0.826620, 0.826101, 0.824507, 0.823625, 0.822440,
    0.821640, 0.821292, 0.820264, 0.819923, 0.819424,
    0.818554, 0.818540, 0.818465, 0.818246, 0.818146,
])

loss_monitor_epoch = 2
semantic_selection_epoch = 10

# Convert epoch numbers to zero-based array positions.
loss_index = loss_monitor_epoch - 1
semantic_index = semantic_selection_epoch - 1

# ------------------------------------------------------------
# Output settings
# ------------------------------------------------------------

png_path = "24_checkpoint_selection_20_epochs.png"

# Accessible, high-contrast colors.
top1_color = "#2563EB"
mrr_color = "#059669"
cosine_color = "#D97706"
loss_marker_color = "#6B7280"
semantic_marker_color = "#DC2626"

# ------------------------------------------------------------
# Create figure
# ------------------------------------------------------------

fig, (selection_axis, cosine_axis) = plt.subplots(
    nrows=2,
    ncols=1,
    figsize=(11, 8),
    sharex=True,
    constrained_layout=True,
)

fig.suptitle(
    "Validation Behavior Across 20 Retained Checkpoints",
    fontsize=16,
    fontweight="bold",
)

# ------------------------------------------------------------
# Panel 1: Candidate-answer selection metrics
# ------------------------------------------------------------

top1_axis = selection_axis
mrr_axis = selection_axis.twinx()

top1_line = top1_axis.plot(
    epochs,
    candidate_top1,
    color=top1_color,
    marker="o",
    markersize=4.5,
    linewidth=2,
    label="Candidate top-1 accuracy",
)

mrr_line = mrr_axis.plot(
    epochs,
    candidate_mrr,
    color=mrr_color,
    marker="s",
    markersize=4,
    linewidth=2,
    label="Candidate MRR",
)

top1_axis.set_title(
    "A. Validation Candidate-Answer Performance",
    loc="left",
    fontsize=12,
    fontweight="bold",
)

top1_axis.set_ylabel(
    "Top-1 accuracy",
    color=top1_color,
    fontweight="bold",
)
mrr_axis.set_ylabel(
    "Mean reciprocal rank",
    color=mrr_color,
    fontweight="bold",
)

top1_axis.tick_params(axis="y", colors=top1_color)
mrr_axis.tick_params(axis="y", colors=mrr_color)

top1_axis.set_ylim(0.232, 0.272)
mrr_axis.set_ylim(0.486, 0.514)

top1_axis.grid(
    axis="both",
    linestyle=":",
    linewidth=0.8,
    alpha=0.55,
)

# Highlight the two selection decisions.
for axis in (top1_axis, mrr_axis):
    axis.axvline(
        loss_monitor_epoch,
        color=loss_marker_color,
        linestyle=":",
        linewidth=1.8,
    )
    axis.axvline(
        semantic_selection_epoch,
        color=semantic_marker_color,
        linestyle="--",
        linewidth=1.8,
    )

top1_axis.scatter(
    loss_monitor_epoch,
    candidate_top1[loss_index],
    color=loss_marker_color,
    edgecolor="white",
    linewidth=1,
    s=85,
    zorder=5,
)

top1_axis.scatter(
    semantic_selection_epoch,
    candidate_top1[semantic_index],
    color=semantic_marker_color,
    edgecolor="white",
    linewidth=1,
    s=95,
    zorder=5,
)

top1_axis.annotate(
    "Loss-monitor selection\nEpoch 2",
    xy=(
        loss_monitor_epoch,
        candidate_top1[loss_index],
    ),
    xytext=(3.2, 0.241),
    arrowprops={
        "arrowstyle": "->",
        "color": loss_marker_color,
    },
    fontsize=9,
    color=loss_marker_color,
)

top1_axis.annotate(
    "Semantic selection\nEpoch 10",
    xy=(
        semantic_selection_epoch,
        candidate_top1[semantic_index],
    ),
    xytext=(11.2, 0.2695),
    arrowprops={
        "arrowstyle": "->",
        "color": semantic_marker_color,
    },
    fontsize=9,
    color=semantic_marker_color,
)

# Combine legends from the two y-axes.
selection_lines = top1_line + mrr_line
selection_labels = [
    line.get_label()
    for line in selection_lines
]

top1_axis.legend(
    selection_lines,
    selection_labels,
    loc="lower right",
    frameon=True,
)

# ------------------------------------------------------------
# Panel 2: Frozen-CLIP teacher agreement
# ------------------------------------------------------------

cosine_axis.plot(
    epochs,
    video_teacher_cosine,
    color=cosine_color,
    marker="o",
    markersize=4.5,
    linewidth=2,
    label="Video teacher cosine",
)

cosine_axis.set_title(
    "B. Validation Video-Level Teacher Agreement",
    loc="left",
    fontsize=12,
    fontweight="bold",
)

cosine_axis.set_xlabel("Retained checkpoint epoch")
cosine_axis.set_ylabel("Mean teacher cosine")
cosine_axis.set_ylim(0.8165, 0.8310)

cosine_axis.grid(
    axis="both",
    linestyle=":",
    linewidth=0.8,
    alpha=0.55,
)

cosine_axis.axvline(
    loss_monitor_epoch,
    color=loss_marker_color,
    linestyle=":",
    linewidth=1.8,
    label="Loss-monitor epoch",
)

cosine_axis.axvline(
    semantic_selection_epoch,
    color=semantic_marker_color,
    linestyle="--",
    linewidth=1.8,
    label="Semantic-selection epoch",
)

cosine_axis.scatter(
    loss_monitor_epoch,
    video_teacher_cosine[loss_index],
    color=loss_marker_color,
    edgecolor="white",
    linewidth=1,
    s=85,
    zorder=5,
)

cosine_axis.scatter(
    semantic_selection_epoch,
    video_teacher_cosine[semantic_index],
    color=semantic_marker_color,
    edgecolor="white",
    linewidth=1,
    s=95,
    zorder=5,
)

cosine_axis.annotate(
    f"Epoch 2: {video_teacher_cosine[loss_index]:.6f}",
    xy=(
        loss_monitor_epoch,
        video_teacher_cosine[loss_index],
    ),
    xytext=(3.3, 0.8298),
    arrowprops={
        "arrowstyle": "->",
        "color": loss_marker_color,
    },
    fontsize=9,
    color=loss_marker_color,
)

cosine_axis.annotate(
    f"Epoch 10: {video_teacher_cosine[semantic_index]:.6f}",
    xy=(
        semantic_selection_epoch,
        video_teacher_cosine[semantic_index],
    ),
    xytext=(11.2, 0.8248),
    arrowprops={
        "arrowstyle": "->",
        "color": semantic_marker_color,
    },
    fontsize=9,
    color=semantic_marker_color,
)

cosine_axis.set_xticks(epochs)
cosine_axis.legend(
    loc="upper right",
    frameon=True,
)

fig.text(
    0.5,
    -0.015,
    (
        "Validation-only checkpoint comparison. "
        "Test annotations were excluded from model selection."
    ),
    ha="center",
    fontsize=9,
    color="#4B5563",
)

# ------------------------------------------------------------
# Save publication and web versions
# ------------------------------------------------------------

fig.savefig(
    png_path,
    dpi=300,
    bbox_inches="tight",
    facecolor="white",
)

plt.show()

print(f"PNG saved to: {png_path.resolve()}")

