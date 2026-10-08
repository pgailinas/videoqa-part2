# ============================================================
# VideoQA Part 2 Configuration
# ============================================================
#
# This file centralizes shared configuration for the VideoQA
# Part 2 project, including repository paths, dataset locations,
# representation settings, model parameters, training settings,
# and experiment helper functions.
#
# Table of Contents
#
#  1. Project Roots
#  2. Dataset Configuration
#  3. Shared CLIP Representation Paths
#  4. Common Development Settings
#  5. Representation-Based VideoQA Settings
#  6. Video Segmentation Settings
#  7. Baseline VideoQA Model Settings
#  8. Autoencoder Training Settings
#  9. CLIP Text Representation Settings
# 10. CLIP Video Representation Settings
# 11. Training Metadata Schema
# 12. Experiment Directory Helpers
# 13. Experiment-Specific Path Helpers
# 14. Teacher-Student Representation Configuration
# 15. Semantic Recognition Evaluation Configuration
#
# Directory Philosophy
#
#   1. Repository files live under BASE_DIR.
#   2. Runtime dataset files live under BASE_DIR / "datasets".
#   3. Temporary outputs live under BASE_DIR / "outputs".
#   4. Persistent Part 2 artifacts live exclusively under
#      VIDEOQA_PART2_DRIVE_ROOT.
#   5. Versioned shared artifacts live under
#      VIDEOQA_PART2_DRIVE_ROOT / "shared".
#   6. Experiment-specific artifacts live under
#      VIDEOQA_PART2_DRIVE_ROOT / "experiments" / EXPERIMENT_ID_LABEL.
#   7. Part 2 configuration does not reference Part 1 Google Drive data.
#
# Shared CLIP text and video representations are intentionally
# stored outside individual experiment folders. Prediction and
# evaluation artifacts remain experiment-specific.
#
# ============================================================

from pathlib import Path


# ============================================================
# 1. Project Roots
# ============================================================

# Repository root, resolved from this source file so the framework works from
# any clone location (local, Colab, or another managed runtime).
BASE_DIR = Path(__file__).resolve().parents[1]

# Temporary outputs generated inside the cloned repository.
OUTPUTS_DIR = BASE_DIR / "outputs"

# Persistent Google Drive root used exclusively for Part 2 artifacts.
VIDEOQA_PART2_DRIVE_ROOT = Path(
    "/content/drive/MyDrive/VideoQA_Part2"
)


def validate_part2_drive_path(path: str | Path) -> Path:
    """Return a validated path inside the persistent Part 2 Drive root."""
    output_root = VIDEOQA_PART2_DRIVE_ROOT.resolve()
    output_path = Path(path).expanduser().resolve()

    try:
        output_path.relative_to(output_root)
    except ValueError as exc:
        raise ValueError(
            "Persistent write blocked outside the Part 2 Google Drive root: "
            f"{output_path}"
        ) from exc

    return output_path


# Persistent Part 2 experiment root.
EXPERIMENTS_DRIVE_DIR = (
    validate_part2_drive_path(
        VIDEOQA_PART2_DRIVE_ROOT / "experiments"
    )
)

# Persistent versioned shared-artifact root for Notebooks 21-23.
SHARED_ARTIFACTS_DRIVE_DIR = (
    validate_part2_drive_path(
        VIDEOQA_PART2_DRIVE_ROOT / "shared"
    )
)

# Registry of canonical shared artifact sets.
SHARED_ARTIFACT_REGISTRY_PATH = validate_part2_drive_path(
    SHARED_ARTIFACTS_DRIVE_DIR / "shared_artifact_registry.json"
)

# Registry of canonical end-to-end experiments.
EXPERIMENT_REGISTRY_PATH = validate_part2_drive_path(
    EXPERIMENTS_DRIVE_DIR / "experiment_registry.json"
)

# Persistent non-experiment development artifacts.
DEVELOPMENT_DRIVE_DIR = (
    validate_part2_drive_path(
        VIDEOQA_PART2_DRIVE_ROOT / "development"
    )
)

# Persistent cross-experiment Notebook 28 analysis root.
ANALYSIS_DRIVE_DIR = validate_part2_drive_path(
    VIDEOQA_PART2_DRIVE_ROOT / "analysis" / "notebook_28"
)

# Backward-compatible name retained for imports. New code should use
# SHARED_ARTIFACTS_DRIVE_DIR and an explicit artifact-set helper.
SHARED_REPRESENTATIONS_DRIVE_DIR = SHARED_ARTIFACTS_DRIVE_DIR

# Backward-compatible evaluation root. Notebook 26 outputs are now stored
# inside each experiment rather than under a global evaluation directory.
EVALUATION_DRIVE_DIR = VIDEOQA_PART2_DRIVE_ROOT / "evaluation"

# Public project artifact archive filename.
PROJECT_ARTIFACTS_ARCHIVE_NAME = (
    "VideoQA_Project_Artifacts.zip"
)

# Temporary local copy of the project artifacts archive.
PROJECT_ARTIFACTS_LOCAL_ARCHIVE = (
    Path("/content")
    / PROJECT_ARTIFACTS_ARCHIVE_NAME
)

# Source archive filenames.
NEXTQA_COMBINED_ARCHIVE_NAME = (
    "NExTVideo_combined.zip"
)

# ============================================================
# Public Tutorial Archive Sources
# ============================================================

# Public Hugging Face dataset repository containing the
# tutorial archives required by the notebooks.
HUGGINGFACE_DATASET_ROOT = (
    "https://huggingface.co/datasets/"
    "PhilGaUNM/VideoQA/resolve/main"
)

# Direct download URLs for the public tutorial archives.
PROJECT_ARTIFACTS_ARCHIVE_DOWNLOAD_URL = (
    f"{HUGGINGFACE_DATASET_ROOT}/"
    f"{PROJECT_ARTIFACTS_ARCHIVE_NAME}"
)

NEXTQA_VIDEO_ARCHIVE_DOWNLOAD_URL = (
    f"{HUGGINGFACE_DATASET_ROOT}/"
    f"{NEXTQA_COMBINED_ARCHIVE_NAME}"
)


# ============================================================
# 2. Dataset Configuration
# ============================================================

# Dataset support files and the runtime video cache live inside the cloned
# GitHub repository.
DATASETS_DIR = BASE_DIR / "datasets"

DATASET_NAME = "NExT-QA"
EXPECTED_VIDEO_COUNT = 5440

DATASET_CONFIG = {
    "NExT-QA": {
        "dataset_dir": DATASETS_DIR / "NExT-QA",
        "videos_dir": DATASETS_DIR / "NExT-QA" / "videos",
        "questions_dir": DATASETS_DIR / "NExT-QA" / "questions",
        "metadata_dir": DATASETS_DIR / "NExT-QA" / "metadata",
        "archives_dir": DATASETS_DIR / "NExT-QA" / "archives",
    },
}

DATASET_DIR = DATASET_CONFIG[DATASET_NAME]["dataset_dir"]
VIDEOS_DIR = DATASET_CONFIG[DATASET_NAME]["videos_dir"]
QUESTIONS_DIR = DATASET_CONFIG[DATASET_NAME]["questions_dir"]
METADATA_DIR = DATASET_CONFIG[DATASET_NAME]["metadata_dir"]
DATASET_ARCHIVES_DIR = DATASET_CONFIG[DATASET_NAME]["archives_dir"]

NEXTQA_COMBINED_LOCAL_ARCHIVE = (
    DATASET_ARCHIVES_DIR
    / NEXTQA_COMBINED_ARCHIVE_NAME
)

# ============================================================
# 3. Shared CLIP Representation Paths
# ============================================================

DEFAULT_CLIP_TEXT_ARTIFACT_SET_ID = "set_001"
DEFAULT_SEGMENT_ARTIFACT_SET_ID = "set_001"
DEFAULT_CLIP_VIDEO_ARTIFACT_SET_ID = "set_001"

SHARED_ARTIFACT_SET_MANIFEST_FILENAME = (
    "shared_artifact_manifest.json"
)


def validate_artifact_set_id(artifact_set_id: str) -> str:
    """Return a normalized sequential shared artifact-set identifier."""
    artifact_set_id = str(artifact_set_id).strip()
    if (
        len(artifact_set_id) != 7
        or not artifact_set_id.startswith("set_")
        or not artifact_set_id[4:].isdigit()
    ):
        raise ValueError(
            "Shared artifact-set IDs must use the form 'set_001'."
        )
    return artifact_set_id


def get_shared_artifact_set_dir(
    producer_directory: str,
    artifact_set_id: str,
) -> Path:
    """Return a validated persistent directory for one shared artifact set."""
    validated_set_id = validate_artifact_set_id(artifact_set_id)
    return validate_part2_drive_path(
        SHARED_ARTIFACTS_DRIVE_DIR
        / producer_directory
        / validated_set_id
    )


def get_clip_text_artifact_set_paths(
    artifact_set_id: str = DEFAULT_CLIP_TEXT_ARTIFACT_SET_ID,
) -> dict:
    """Return Notebook 21 shared text-artifact paths."""
    artifact_set_dir = get_shared_artifact_set_dir(
        "notebook_21_clip_text",
        artifact_set_id,
    )
    representations_dir = artifact_set_dir / "representations"
    return {
        "artifact_set_id": validate_artifact_set_id(artifact_set_id),
        "artifact_set_dir": artifact_set_dir,
        "representations_dir": representations_dir,
        "manifest_path": (
            artifact_set_dir
            / SHARED_ARTIFACT_SET_MANIFEST_FILENAME
        ),
        "representations_csv": (
            representations_dir / "clip_text_representations.csv"
        ),
        "summary_csv": (
            representations_dir / "clip_text_representation_summary.csv"
        ),
    }


def get_segment_artifact_set_paths(
    artifact_set_id: str = DEFAULT_SEGMENT_ARTIFACT_SET_ID,
) -> dict:
    """Return Notebook 22 shared segment-metadata paths."""
    artifact_set_dir = get_shared_artifact_set_dir(
        "notebook_22_segments",
        artifact_set_id,
    )
    metadata_dir = artifact_set_dir / "metadata"
    reports_dir = artifact_set_dir / "reports"
    return {
        "artifact_set_id": validate_artifact_set_id(artifact_set_id),
        "artifact_set_dir": artifact_set_dir,
        "metadata_dir": metadata_dir,
        "reports_dir": reports_dir,
        "manifest_path": (
            artifact_set_dir
            / SHARED_ARTIFACT_SET_MANIFEST_FILENAME
        ),
        "training_metadata_csv": (
            metadata_dir / "training_metadata.csv"
        ),
        "training_summary_csv": (
            reports_dir / "training_data_summary.csv"
        ),
        "validation_csv": (
            reports_dir / "training_metadata_validation.csv"
        ),
    }


def get_clip_video_artifact_set_paths(
    artifact_set_id: str = DEFAULT_CLIP_VIDEO_ARTIFACT_SET_ID,
) -> dict:
    """Return Notebook 23 shared video-teacher artifact paths."""
    artifact_set_dir = get_shared_artifact_set_dir(
        "notebook_23_clip_video",
        artifact_set_id,
    )
    representations_dir = artifact_set_dir / "representations"
    checkpoints_dir = artifact_set_dir / "checkpoints"
    return {
        "artifact_set_id": validate_artifact_set_id(artifact_set_id),
        "artifact_set_dir": artifact_set_dir,
        "representations_dir": representations_dir,
        "checkpoints_dir": checkpoints_dir,
        "manifest_path": (
            artifact_set_dir
            / SHARED_ARTIFACT_SET_MANIFEST_FILENAME
        ),
        "video_representations_csv": (
            representations_dir / "clip_video_representations.csv"
        ),
        "segment_representations_csv": (
            representations_dir
            / "clip_video_segment_representations.csv"
        ),
        "summary_csv": (
            representations_dir
            / "clip_video_representation_summary.csv"
        ),
        "validation_csv": (
            representations_dir
            / "clip_video_representation_validation.csv"
        ),
    }


CLIP_TEXT_ARTIFACT_SET_PATHS = get_clip_text_artifact_set_paths()
SEGMENT_ARTIFACT_SET_PATHS = get_segment_artifact_set_paths()
CLIP_VIDEO_ARTIFACT_SET_PATHS = get_clip_video_artifact_set_paths()

CLIP_SHARED_REPRESENTATIONS_DRIVE_DIR = SHARED_ARTIFACTS_DRIVE_DIR

CLIP_TEXT_REPRESENTATIONS_DRIVE_DIR = (
    CLIP_TEXT_ARTIFACT_SET_PATHS["representations_dir"]
)
CLIP_VIDEO_REPRESENTATIONS_DRIVE_DIR = (
    CLIP_VIDEO_ARTIFACT_SET_PATHS["representations_dir"]
)

CLIP_TEXT_REPRESENTATIONS_DRIVE_CSV = (
    CLIP_TEXT_REPRESENTATIONS_DRIVE_DIR / "clip_text_representations.csv"
)
CLIP_TEXT_SUMMARY_DRIVE_CSV = (
    CLIP_TEXT_REPRESENTATIONS_DRIVE_DIR / "clip_text_representation_summary.csv"
)

CLIP_VIDEO_REPRESENTATIONS_DRIVE_CSV = (
    CLIP_VIDEO_REPRESENTATIONS_DRIVE_DIR / "clip_video_representations.csv"
)
CLIP_VIDEO_SUMMARY_DRIVE_CSV = (
    CLIP_VIDEO_ARTIFACT_SET_PATHS["summary_csv"]
)

SEGMENT_METADATA_DRIVE_CSV = (
    SEGMENT_ARTIFACT_SET_PATHS["training_metadata_csv"]
)
SEGMENT_SUMMARY_DRIVE_CSV = (
    SEGMENT_ARTIFACT_SET_PATHS["training_summary_csv"]
)

# Local temporary shared CLIP outputs.
CLIP_TEXT_LOCAL_OUTPUT_DIR = OUTPUTS_DIR / "representations" / "clip" / "text"
CLIP_VIDEO_LOCAL_OUTPUT_DIR = OUTPUTS_DIR / "representations" / "clip" / "video"

CLIP_TEXT_REPRESENTATIONS_LOCAL_CSV = (
    CLIP_TEXT_LOCAL_OUTPUT_DIR / "clip_text_representations.csv"
)
CLIP_TEXT_SUMMARY_LOCAL_CSV = (
    CLIP_TEXT_LOCAL_OUTPUT_DIR / "clip_text_representation_summary.csv"
)

CLIP_VIDEO_REPRESENTATIONS_LOCAL_CSV = (
    CLIP_VIDEO_LOCAL_OUTPUT_DIR / "clip_video_representations.csv"
)
CLIP_VIDEO_SUMMARY_LOCAL_CSV = (
    CLIP_VIDEO_LOCAL_OUTPUT_DIR / "clip_video_representation_summary.csv"
)

# Local temporary Notebook 22 segment-metadata outputs. Notebook 22 produces
# shared inputs and therefore does not write through an experiment directory.
SEGMENT_LOCAL_OUTPUT_DIR = (
    OUTPUTS_DIR / "shared" / "notebook_22_segments"
)
SEGMENT_METADATA_LOCAL_DIR = SEGMENT_LOCAL_OUTPUT_DIR / "metadata"
SEGMENT_REPORTS_LOCAL_DIR = SEGMENT_LOCAL_OUTPUT_DIR / "reports"
SEGMENT_METADATA_LOCAL_CSV = (
    SEGMENT_METADATA_LOCAL_DIR / "training_metadata.csv"
)
SEGMENT_SUMMARY_LOCAL_CSV = (
    SEGMENT_REPORTS_LOCAL_DIR / "training_data_summary.csv"
)
SEGMENT_VALIDATION_LOCAL_CSV = (
    SEGMENT_REPORTS_LOCAL_DIR / "training_metadata_validation.csv"
)

# Backward-compatible local aliases.
REPRESENTATIONS_DIR = OUTPUTS_DIR / "representations"
CLIP_REPRESENTATIONS_DIR = REPRESENTATIONS_DIR / "clip"
CLIP_TEXT_REPRESENTATIONS_DIR = CLIP_REPRESENTATIONS_DIR / "text"
CLIP_VIDEO_REPRESENTATIONS_DIR = CLIP_REPRESENTATIONS_DIR / "video"

CLIP_TEXT_REPRESENTATIONS_CSV = CLIP_TEXT_REPRESENTATIONS_LOCAL_CSV
CLIP_VIDEO_REPRESENTATIONS_CSV = CLIP_VIDEO_REPRESENTATIONS_LOCAL_CSV


# ============================================================
# 4. Common Development Settings
# ============================================================

EVALUATION_SPLIT = "val"
RANDOM_SEED = 42

ANSWER_MODE = "multiple_choice"
CHOICE_COLUMNS = ["a0", "a1", "a2", "a3", "a4"]
GROUND_TRUTH_ANSWER_COLUMN = "answer"
QUESTION_COLUMN = "question"
VIDEO_ID_COLUMN = "video"


# ============================================================
# 5. Representation-Based VideoQA Settings
# ============================================================

# -----------------------------------------------------------------
# Representation Sources
# -----------------------------------------------------------------
CLIP_VIDEO_REPRESENTATION_SOURCE = "clip_video"
AUTOENCODER_VIDEO_REPRESENTATION_SOURCE = "autoencoder_video"
HYBRID_VIDEO_REPRESENTATION_SOURCE = "hybrid_clip_autoencoder"

SUPPORTED_VIDEO_REPRESENTATION_SOURCES = {
    CLIP_VIDEO_REPRESENTATION_SOURCE,
    AUTOENCODER_VIDEO_REPRESENTATION_SOURCE,
    HYBRID_VIDEO_REPRESENTATION_SOURCE,
}

DEFAULT_VIDEO_REPRESENTATION_SOURCE = CLIP_VIDEO_REPRESENTATION_SOURCE
DEFAULT_TEXT_REPRESENTATION_SOURCE = "clip_text"

# -----------------------------------------------------------------
# Hybrid CLIP + Autoencoder Representation
# -----------------------------------------------------------------

# Each source is normalized independently before concatenation.
HYBRID_NORMALIZE_CLIP_VIDEO = True
HYBRID_NORMALIZE_AUTOENCODER_VIDEO = True

# Concatenate normalized CLIP and autoencoder video embeddings.
HYBRID_VIDEO_COMBINATION_METHOD = "concatenate"

SUPPORTED_HYBRID_VIDEO_COMBINATION_METHODS = {
    "concatenate",
}

# -----------------------------------------------------------------
# Representation-Based VideoQA Prediction Methods
# -----------------------------------------------------------------
#
# Supported methods:
#
#   cosine_similarity
#       CLIP zero-shot cosine-similarity baseline.
#
#   fusion_mlp_classifier
#       Learned Fusion MLP classifier using projected video and
#       question-answer embeddings.
#
#   interaction_fusion_classifier
#       Learned fusion classifier using explicit video-text
#       interaction features.
#
#   gated_fusion_classifier
#       Learned fusion classifier using adaptive modality gates.
#
#   bilinear_fusion_classifier
#       Learned fusion classifier using multiplicative bilinear
#       video-text interactions.
#

SUPPORTED_REPRESENTATION_VIDEOQA_METHODS = {
    "cosine_similarity",
    "fusion_mlp_classifier",
    "interaction_fusion_classifier",
    "gated_fusion_classifier",
    "bilinear_fusion_classifier",
}

REPRESENTATION_VIDEOQA_METHOD_LABELS = {
    "cosine_similarity": "Cosine Similarity",
    "fusion_mlp_classifier": "Fusion MLP",
    "interaction_fusion_classifier": "Interaction Fusion",
    "gated_fusion_classifier": "Gated Fusion",
    "bilinear_fusion_classifier": "Bilinear Fusion",
}

REPRESENTATION_VIDEOQA_METHOD_EXPERIMENT_TOKENS = {
    "cosine_similarity": "similarity",
    "fusion_mlp_classifier": "mlp",
    "interaction_fusion_classifier": "interaction",
    "gated_fusion_classifier": "gated",
    "bilinear_fusion_classifier": "bilinear",
}

VIDEO_REPRESENTATION_SOURCE_SUPPORTED_METHODS = {
    CLIP_VIDEO_REPRESENTATION_SOURCE: {
        "cosine_similarity",
        "fusion_mlp_classifier",
        "interaction_fusion_classifier",
        "gated_fusion_classifier",
        "bilinear_fusion_classifier",
    },
    AUTOENCODER_VIDEO_REPRESENTATION_SOURCE: {
        "fusion_mlp_classifier",
        "interaction_fusion_classifier",
        "gated_fusion_classifier",
        "bilinear_fusion_classifier",
    },
    HYBRID_VIDEO_REPRESENTATION_SOURCE: {
        "fusion_mlp_classifier",
        "interaction_fusion_classifier",
        "gated_fusion_classifier",
        "bilinear_fusion_classifier",
    },
}

if (
    set(VIDEO_REPRESENTATION_SOURCE_SUPPORTED_METHODS)
    != SUPPORTED_VIDEO_REPRESENTATION_SOURCES
):
    raise ValueError(
        "VIDEO_REPRESENTATION_SOURCE_SUPPORTED_METHODS must "
        "define exactly the supported video representation sources."
    )

invalid_source_methods = {
    source: methods - SUPPORTED_REPRESENTATION_VIDEOQA_METHODS
    for source, methods
    in VIDEO_REPRESENTATION_SOURCE_SUPPORTED_METHODS.items()
    if methods - SUPPORTED_REPRESENTATION_VIDEOQA_METHODS
}

if invalid_source_methods:
    raise ValueError(
        "Video representation sources contain unsupported "
        f"prediction methods: {invalid_source_methods}"
    )

# -----------------------------------------------------------------
# Prediction Method Configuration Validation
# -----------------------------------------------------------------

if (
    set(REPRESENTATION_VIDEOQA_METHOD_LABELS)
    != SUPPORTED_REPRESENTATION_VIDEOQA_METHODS
):
    raise ValueError(
        "REPRESENTATION_VIDEOQA_METHOD_LABELS must define exactly "
        "the supported representation-based VideoQA methods."
    )

if (
    set(REPRESENTATION_VIDEOQA_METHOD_EXPERIMENT_TOKENS)
    != SUPPORTED_REPRESENTATION_VIDEOQA_METHODS
):
    raise ValueError(
        "REPRESENTATION_VIDEOQA_METHOD_EXPERIMENT_TOKENS must define "
        "exactly the supported representation-based VideoQA methods."
    )

method_experiment_tokens = list(
    REPRESENTATION_VIDEOQA_METHOD_EXPERIMENT_TOKENS.values()
)

if len(method_experiment_tokens) != len(
    set(method_experiment_tokens)
):
    raise ValueError(
        "Representation-based VideoQA experiment tokens must be unique."
    )

invalid_method_experiment_tokens = [
    token
    for token in method_experiment_tokens
    if (
        not token
        or token != token.lower()
        or not token.replace("_", "").isalnum()
    )
]

if invalid_method_experiment_tokens:
    raise ValueError(
        "Invalid representation-based VideoQA experiment tokens: "
        + ", ".join(invalid_method_experiment_tokens)
    )

# -----------------------------------------------------------------
# Shared Representation Dimensions
# -----------------------------------------------------------------
CLIP_VIDEO_EMBEDDING_DIM = 512
CLIP_TEXT_EMBEDDING_DIM = 512
AUTOENCODER_VIDEO_EMBEDDING_DIM = 256

HYBRID_VIDEO_EMBEDDING_DIM = (
    CLIP_VIDEO_EMBEDDING_DIM
    + AUTOENCODER_VIDEO_EMBEDDING_DIM
)

# Common latent dimension used by the fusion classifier.
FUSION_EMBEDDING_DIM = 128

VIDEO_REPRESENTATION_SOURCE_DIMENSIONS = {
    CLIP_VIDEO_REPRESENTATION_SOURCE: CLIP_VIDEO_EMBEDDING_DIM,
    AUTOENCODER_VIDEO_REPRESENTATION_SOURCE: (
        AUTOENCODER_VIDEO_EMBEDDING_DIM
    ),
    HYBRID_VIDEO_REPRESENTATION_SOURCE: (
        HYBRID_VIDEO_EMBEDDING_DIM
    ),
}

# -----------------------------------------------------------------
# Classifier Architecture
# -----------------------------------------------------------------
FUSION_MODEL_TYPE = "mlp"

# -----------------------------------------------------------------
# Fusion MLP Architecture
# -----------------------------------------------------------------
FUSION_NUM_INPUT_EMBEDDINGS = 3
FUSION_INPUT_DIM = (
    FUSION_NUM_INPUT_EMBEDDINGS
    * FUSION_EMBEDDING_DIM
)
FUSION_HIDDEN_DIM_1 = 256
FUSION_HIDDEN_DIM_2 = 64
FUSION_OUTPUT_DIM = 1
FUSION_DROPOUT = 0.20

# -----------------------------------------------------------------
# Training Hyperparameters
# -----------------------------------------------------------------
FUSION_BATCH_SIZE = 64
FUSION_LEARNING_RATE = 1e-3
FUSION_WEIGHT_DECAY = 1e-5
FUSION_EPOCHS = 20
FUSION_RANDOM_SEED = RANDOM_SEED

# -----------------------------------------------------------------
# Optimization
# -----------------------------------------------------------------
FUSION_OPTIMIZER = "adam"
FUSION_LOSS = "cross_entropy"

# -----------------------------------------------------------------
# Inference
# -----------------------------------------------------------------
FUSION_SCORE_REDUCTION = "argmax"

# -----------------------------------------------------------------
# Candidate Answers
# -----------------------------------------------------------------
NUM_MULTIPLE_CHOICE_ANSWERS = 5

# -----------------------------------------------------------------
# Projection Layers
# -----------------------------------------------------------------
USE_VIDEO_PROJECTION = True
USE_TEXT_PROJECTION = True
USE_BATCH_NORMALIZATION = False
USE_LAYER_NORMALIZATION = True

# -----------------------------------------------------------------
# Model Checkpoints
# -----------------------------------------------------------------
SAVE_FUSION_MODEL = True
FUSION_MODEL_FILENAME = "fusion_classifier.pt"

# -----------------------------------------------------------------
# Training Data Source
# -----------------------------------------------------------------
FUSION_TRAIN_SPLIT = "train"
FUSION_EVALUATION_SPLIT = "val"


# ============================================================
# 6. Video Segmentation Settings
# ============================================================

DEFAULT_SEGMENT_DURATION_SEC = 6.0
MIN_SEGMENT_DURATION_SEC = 4.0
MAX_SEGMENT_DURATION_SEC = 8.0
DEFAULT_SEGMENT_STRATEGY = "fixed_duration"

ENABLE_HIERARCHICAL_SEGMENTS = False
PARENT_SEGMENT_DURATION_SEC = None
DEFAULT_SEGMENT_LEVEL = 0

ENABLE_MOTION_SCORING = False
ENABLE_SCENE_CHANGE_SCORING = False
DEFAULT_SCENE_CHANGE_SCORE = 0.0

DEFAULT_SEGMENT_STRIDE_SEC = 6.0
DEFAULT_MIN_SEGMENT_DURATION_SEC = 1.0


# ============================================================
# 7. Baseline VideoQA Model Settings
# ============================================================

BASELINE_MODEL_NAME = "Qwen/Qwen2-VL-7B-Instruct"
MAX_SEGMENTS_PER_VIDEO = 5
MAX_FRAMES_PER_QUESTION = 8
MAX_NEW_TOKENS = 64
TEMPERATURE = 0.0
DO_SAMPLE = False


# ============================================================
# 8. Autoencoder Training Settings
# ============================================================

AUTOENCODER_FRAME_SIZE = 128
AUTOENCODER_FRAMES_PER_SEGMENT = 8
AUTOENCODER_BATCH_SIZE = 8
AUTOENCODER_EPOCHS = 3
AUTOENCODER_LATENT_DIM = 256
AUTOENCODER_LEARNING_RATE = 1e-3
AUTOENCODER_RECONSTRUCTION_SAMPLE_COUNT = 10


# ============================================================
# 9. CLIP Text Representation Settings
# ============================================================

CLIP_TEXT_MODEL_NAME = "openai/clip-vit-base-patch32"
CLIP_TEXT_BATCH_SIZE = 32
CLIP_TEXT_REPRESENTATION_SCOPE = "questions_and_answer_choices"

TEXT_INPUT_TYPES = [
    "question_answer",
]


# ============================================================
# 10. CLIP Video Representation Settings
# ============================================================

CLIP_VIDEO_MODEL_NAME = "openai/clip-vit-base-patch32"
CLIP_VIDEO_REPRESENTATION_SCOPE = "referenced_videos"

CLIP_VIDEO_FRAMES_PER_VIDEO = 8
CLIP_VIDEO_FRAME_BATCH_SIZE = 16
CLIP_VIDEO_POOLING_METHOD = "mean"
CLIP_VIDEO_FILE_EXTENSIONS = [".mp4", ".avi", ".mov", ".mkv"]


# ============================================================
# 11. Training Metadata Schema
# ============================================================

TRAINING_SCHEMA = {
    "segment_id": "str",
    "video_id": "str",
    "split": "str",
    "video_path": "str",
    "segment_index": "int",

    "segment_level": "int",
    "parent_segment_id": "str",
    "segment_strategy": "str",

    "start_time_sec": "float",
    "midpoint_time_sec": "float",
    "end_time_sec": "float",

    "segment_duration_sec": "float",

    "start_frame_idx": "int",
    "midpoint_frame_idx": "int",
    "end_frame_idx": "int",

    "representative_frame_index": "int",

    "fps": "float",
    "frame_count": "int",
    "width": "int",
    "height": "int",

    "motion_score": "float",
    "scene_change_score": "float",
}

TRAINING_COLUMNS = list(TRAINING_SCHEMA.keys())

REQUIRED_TRAINING_COLUMNS = [
    "segment_id",
    "video_id",
    "split",
    "video_path",

    "start_time_sec",
    "midpoint_time_sec",
    "end_time_sec",

    "segment_duration_sec",

    "start_frame_idx",
    "midpoint_frame_idx",
    "end_frame_idx",

    "representative_frame_index",
]

UNIQUE_TRAINING_COLUMNS = [
    "segment_id",
]

RETRIEVAL_REFERENCE_COLUMNS = [
    "segment_id",
    "video_id",
    "video_path",

    "start_time_sec",
    "midpoint_time_sec",
    "end_time_sec",

    "start_frame_idx",
    "midpoint_frame_idx",
    "end_frame_idx",

    "representative_frame_index",

    "motion_score",
]


# ============================================================
# 12. Experiment Directory Helpers
# ============================================================

LEGACY_EXPERIMENT_FOLDER_ALIASES = {
    "teacher_guided_student_full": "E001_TotalLossSelection",
    "teacher_guided_student_semantic_selection_full": (
        "E002_SemanticSelection"
    ),
}


def resolve_experiment_folder_name(experiment_name: str) -> str:
    """Resolve a canonical experiment folder during legacy migration."""
    experiment_name = str(experiment_name).strip()
    return LEGACY_EXPERIMENT_FOLDER_ALIASES.get(
        experiment_name,
        experiment_name,
    )


def get_drive_experiment_dir(experiment_name: str) -> Path:
    """Return the validated persistent Part 2 directory for an experiment."""
    experiment_name = resolve_experiment_folder_name(experiment_name)
    if not experiment_name:
        raise ValueError("Experiment folder name cannot be empty.")
    if Path(experiment_name).name != experiment_name:
        raise ValueError(
            "Experiment folder name must not contain path separators."
        )
    return validate_part2_drive_path(
        EXPERIMENTS_DRIVE_DIR / experiment_name
    )


def get_local_experiment_dir(experiment_name: str) -> Path:
    """Return the temporary local runtime output directory for an experiment."""
    return (
        OUTPUTS_DIR
        / "experiments"
        / resolve_experiment_folder_name(experiment_name)
    )


def get_experiment_videoqa_dir(experiment_name: str) -> Path:
    """Return the Notebook 27 artifact directory for an experiment."""
    return (
        get_drive_experiment_dir(experiment_name)
        / "notebook_27_videoqa"
    )


def get_experiment_evaluation_dir(experiment_name: str) -> Path:
    """Return the Notebook 26 evaluation directory for an experiment."""
    return (
        get_drive_experiment_dir(experiment_name)
        / "notebook_26_semantic_evaluation"
    )


def get_experiment_manifest_path(experiment_name: str) -> Path:
    """Return the canonical manifest file for an experiment."""
    return (
        get_drive_experiment_dir(experiment_name)
        / "experiment_manifest.json"
    )


def get_experiment_paths(experiment_name):
    canonical_experiment_name = resolve_experiment_folder_name(
        experiment_name
    )
    experiment_drive_dir = get_drive_experiment_dir(experiment_name)
    experiment_local_dir = get_local_experiment_dir(experiment_name)

    notebook_24_drive_dir = (
        experiment_drive_dir / "notebook_24_training"
    )
    notebook_25_drive_dir = (
        experiment_drive_dir / "notebook_25_representations"
    )
    notebook_26_drive_dir = (
        experiment_drive_dir / "notebook_26_semantic_evaluation"
    )
    notebook_27_drive_dir = (
        experiment_drive_dir / "notebook_27_videoqa"
    )

    notebook_24_local_dir = (
        experiment_local_dir / "notebook_24_training"
    )
    notebook_25_local_dir = (
        experiment_local_dir / "notebook_25_representations"
    )
    notebook_26_local_dir = (
        experiment_local_dir / "notebook_26_semantic_evaluation"
    )
    notebook_27_local_dir = (
        experiment_local_dir / "notebook_27_videoqa"
    )

    return {
        "requested_experiment_name": experiment_name,
        "experiment_name": canonical_experiment_name,
        "experiment_drive_dir": experiment_drive_dir,
        "experiment_local_dir": experiment_local_dir,
        "experiment_manifest_path": (
            experiment_drive_dir / "experiment_manifest.json"
        ),
        "manifest_path": (
            experiment_drive_dir / "experiment_manifest.json"
        ),
        "notebook_24_drive_dir": notebook_24_drive_dir,
        "notebook_25_drive_dir": notebook_25_drive_dir,
        "notebook_26_drive_dir": notebook_26_drive_dir,
        "notebook_27_drive_dir": notebook_27_drive_dir,
        "notebook_24_local_dir": notebook_24_local_dir,
        "notebook_25_local_dir": notebook_25_local_dir,
        "notebook_26_local_dir": notebook_26_local_dir,
        "notebook_27_local_dir": notebook_27_local_dir,
        # Compatibility aliases for older helper functions.
        "videoqa_drive_dir": notebook_27_drive_dir,
        "evaluation_drive_dir": notebook_26_drive_dir,
        "videoqa_local_dir": notebook_27_local_dir,
        "evaluation_local_dir": notebook_26_local_dir,
    }


def get_development_artifact_paths(
    development_name: str = "legacy_dev100",
) -> dict:
    """Return non-experiment development artifact paths."""
    development_name = str(development_name).strip()
    if (
        not development_name
        or Path(development_name).name != development_name
    ):
        raise ValueError(
            "Development artifact name must be one directory name."
        )
    drive_dir = validate_part2_drive_path(
        DEVELOPMENT_DRIVE_DIR / development_name
    )
    local_dir = OUTPUTS_DIR / "development" / development_name
    return {
        "development_name": development_name,
        "drive_dir": drive_dir,
        "local_dir": local_dir,
        "manifest_path": drive_dir / "development_manifest.json",
        "notebook_24_drive_dir": drive_dir / "notebook_24_training",
        "notebook_25_drive_dir": (
            drive_dir / "notebook_25_representations"
        ),
    }


def get_analysis_paths() -> dict:
    """Return global Notebook 28 cross-experiment analysis paths."""
    local_dir = OUTPUTS_DIR / "analysis" / "notebook_28"
    return {
        "drive_dir": ANALYSIS_DRIVE_DIR,
        "drive_reports_dir": ANALYSIS_DRIVE_DIR / "reports",
        "drive_figures_dir": ANALYSIS_DRIVE_DIR / "figures",
        "drive_manifest_path": (
            ANALYSIS_DRIVE_DIR / "analysis_manifest.json"
        ),
        "local_dir": local_dir,
        "local_reports_dir": local_dir / "reports",
        "local_figures_dir": local_dir / "figures",
    }

VIDEOQA_PREDICTIONS_FILENAME = "predictions.csv"
VIDEOQA_VALIDATION_FILENAME = "validation.csv"
VIDEOQA_SUMMARY_FILENAME = "summary.csv"


# ============================================================
# 13. Experiment-Specific Path Helpers
# ============================================================
#
# EXPERIMENT_NAME is intentionally not defined in this file.
# Each notebook should define EXPERIMENT_NAME locally after importing
# this configuration module, then call the helper functions below.
#
# This keeps the configuration import-safe and prevents notebooks from
# requiring edits to this shared file just to run a different experiment.
# ============================================================

BASELINE_PREDICTIONS_FILENAME = "baseline_predictions.csv"
BASELINE_VALIDATION_FILENAME = "baseline_validation.csv"
BASELINE_SUMMARY_FILENAME = "baseline_summary.csv"

REPRESENTATION_VIDEOQA_PREDICTIONS_FILENAME = "representation_videoqa_predictions.csv"
REPRESENTATION_VIDEOQA_VALIDATION_FILENAME = "representation_videoqa_validation.csv"
REPRESENTATION_VIDEOQA_SUMMARY_FILENAME = "representation_videoqa_summary.csv"

EVALUATION_DATASET_FILENAME = "evaluation_dataset.csv"
EVALUATION_METRICS_FILENAME = "evaluation_metrics.csv"
EVALUATION_DETAILS_FILENAME = "evaluation_details.csv"
EVALUATION_REPORT_SUMMARY_FILENAME = "evaluation_summary.csv"


def get_baseline_videoqa_paths(experiment_name: str) -> dict:
    """Return Notebook 01 baseline VideoQA paths for an experiment."""
    paths = get_experiment_paths(experiment_name)
    videoqa_drive_dir = paths["videoqa_drive_dir"]
    videoqa_local_dir = paths["videoqa_local_dir"]

    return {
        **paths,
        "baseline_experiment_dir": paths["experiment_drive_dir"],
        "baseline_videoqa_drive_dir": videoqa_drive_dir,
        "baseline_evaluation_drive_dir": paths["evaluation_drive_dir"],
        "baseline_local_experiment_dir": paths["experiment_local_dir"],
        "baseline_dir": videoqa_local_dir,
        "baseline_predictions_drive_csv": videoqa_drive_dir / BASELINE_PREDICTIONS_FILENAME,
        "baseline_validation_drive_csv": videoqa_drive_dir / BASELINE_VALIDATION_FILENAME,
        "baseline_summary_drive_csv": videoqa_drive_dir / BASELINE_SUMMARY_FILENAME,
        "baseline_predictions_csv": videoqa_local_dir / BASELINE_PREDICTIONS_FILENAME,
        "baseline_validation_csv": videoqa_local_dir / BASELINE_VALIDATION_FILENAME,
        "baseline_summary_csv": videoqa_local_dir / BASELINE_SUMMARY_FILENAME,
    }


def get_representation_videoqa_paths(experiment_name: str) -> dict:
    """Return Notebook 07 representation-based VideoQA paths for an experiment."""
    paths = get_experiment_paths(experiment_name)
    videoqa_drive_dir = paths["videoqa_drive_dir"]
    videoqa_local_dir = paths["videoqa_local_dir"]

    return {
        **paths,
        "representation_videoqa_drive_dir": videoqa_drive_dir,
        "representation_videoqa_local_dir": videoqa_local_dir,
        "representation_videoqa_predictions_drive_csv": (
            videoqa_drive_dir / REPRESENTATION_VIDEOQA_PREDICTIONS_FILENAME
        ),
        "representation_videoqa_validation_drive_csv": (
            videoqa_drive_dir / REPRESENTATION_VIDEOQA_VALIDATION_FILENAME
        ),
        "representation_videoqa_summary_drive_csv": (
            videoqa_drive_dir / REPRESENTATION_VIDEOQA_SUMMARY_FILENAME
        ),
        "representation_videoqa_predictions_csv": (
            videoqa_local_dir / REPRESENTATION_VIDEOQA_PREDICTIONS_FILENAME
        ),
        "representation_videoqa_validation_csv": (
            videoqa_local_dir / REPRESENTATION_VIDEOQA_VALIDATION_FILENAME
        ),
        "representation_videoqa_summary_csv": (
            videoqa_local_dir / REPRESENTATION_VIDEOQA_SUMMARY_FILENAME
        ),
    }


def get_autoencoder_paths(experiment_name: str) -> dict:
    """Return legacy autoencoder paths with migrated segment compatibility.

    Part 2 Notebooks 23-25 historically requested Notebook 22 metadata
    through this Part 1-style helper. The migrated source name is mapped to
    the canonical Notebook 22 shared artifact set until those notebooks use
    get_segment_artifact_set_paths directly.
    """
    paths = get_experiment_paths(experiment_name)

    experiment_drive_dir = paths["experiment_drive_dir"]
    experiment_local_dir = paths["experiment_local_dir"]

    if experiment_name == "ae_seg6s_stride6_mlp_dev100":
        training_dir = SEGMENT_ARTIFACT_SET_PATHS[
            "artifact_set_dir"
        ]
        training_metadata_dir = SEGMENT_ARTIFACT_SET_PATHS[
            "metadata_dir"
        ]
        training_reports_dir = SEGMENT_ARTIFACT_SET_PATHS[
            "reports_dir"
        ]
    else:
        training_dir = experiment_drive_dir / "training"
        training_metadata_dir = training_dir / "metadata"
        training_reports_dir = training_dir / "reports"

    autoencoder_dir = experiment_drive_dir / "autoencoder"
    autoencoder_models_dir = autoencoder_dir / "models"
    autoencoder_reconstructions_dir = autoencoder_dir / "reconstructions"
    autoencoder_reports_dir = autoencoder_dir / "reports"
    autoencoder_representations_drive_dir = autoencoder_dir / "representations"

    local_training_dir = experiment_local_dir / "training"
    local_training_metadata_dir = local_training_dir / "metadata"
    local_training_reports_dir = local_training_dir / "reports"

    autoencoder_local_dir = experiment_local_dir / "autoencoder"
    autoencoder_local_models_dir = autoencoder_local_dir / "models"
    autoencoder_local_reconstructions_dir = autoencoder_local_dir / "reconstructions"
    autoencoder_local_reports_dir = autoencoder_local_dir / "reports"
    autoencoder_local_representations_dir = autoencoder_local_dir / "representations"

    return {
        **paths,
        "autoencoder_experiment_dir": experiment_drive_dir,
        "autoencoder_training_dir": training_dir,
        "autoencoder_training_metadata_dir": training_metadata_dir,
        "autoencoder_training_reports_dir": training_reports_dir,
        "autoencoder_dir": autoencoder_dir,
        "autoencoder_models_dir": autoencoder_models_dir,
        "autoencoder_reconstructions_dir": autoencoder_reconstructions_dir,
        "autoencoder_reports_dir": autoencoder_reports_dir,
        "autoencoder_representations_drive_dir": autoencoder_representations_drive_dir,
        "autoencoder_videoqa_drive_dir": paths["videoqa_drive_dir"],
        "autoencoder_evaluation_drive_dir": paths["evaluation_drive_dir"],
        "autoencoder_training_metadata_csv": (
            training_metadata_dir / "training_metadata.csv"
        ),
        "autoencoder_training_summary_csv": (
            training_reports_dir / "training_data_summary.csv"
        ),
        "autoencoder_training_validation_csv": (
            training_reports_dir / "training_metadata_validation.csv"
        ),
        "autoencoder_model_path": autoencoder_models_dir / "autoencoder.pt",
        "autoencoder_segment_representations_csv": (
            autoencoder_representations_drive_dir
            / "autoencoder_segment_representations.csv"
        ),
        "autoencoder_video_representations_csv": (
            autoencoder_representations_drive_dir
            / "autoencoder_video_representations.csv"
        ),
        "autoencoder_representation_summary_csv": (
            autoencoder_representations_drive_dir
            / "autoencoder_representation_summary.csv"
        ),
        "autoencoder_evaluation_representation_dataset_csv": (
            autoencoder_representations_drive_dir
            / "evaluation_representation_dataset.csv"
        ),
        "autoencoder_videoqa_predictions_drive_csv": (
            paths["videoqa_drive_dir"] / REPRESENTATION_VIDEOQA_PREDICTIONS_FILENAME
        ),
        "autoencoder_videoqa_validation_drive_csv": (
            paths["videoqa_drive_dir"] / REPRESENTATION_VIDEOQA_VALIDATION_FILENAME
        ),
        "autoencoder_videoqa_summary_drive_csv": (
            paths["videoqa_drive_dir"] / REPRESENTATION_VIDEOQA_SUMMARY_FILENAME
        ),
        "local_experiment_dir": experiment_local_dir,
        "training_data_dir": local_training_dir,
        "training_metadata_dir": local_training_metadata_dir,
        "training_reports_dir": local_training_reports_dir,
        "training_metadata_csv": local_training_metadata_dir / "training_metadata.csv",
        "training_validation_csv": (
            local_training_reports_dir / "training_metadata_validation.csv"
        ),
        "training_summary_csv": local_training_reports_dir / "training_data_summary.csv",
        "autoencoder_local_dir": autoencoder_local_dir,
        "autoencoder_local_models_dir": autoencoder_local_models_dir,
        "autoencoder_local_reconstructions_dir": autoencoder_local_reconstructions_dir,
        "autoencoder_local_reports_dir": autoencoder_local_reports_dir,
        "autoencoder_local_representations_dir": autoencoder_local_representations_dir,
        "autoencoder_local_segment_representations_csv": (
            autoencoder_local_representations_dir
            / "autoencoder_segment_representations.csv"
        ),
        "autoencoder_local_video_representations_csv": (
            autoencoder_local_representations_dir
            / "autoencoder_video_representations.csv"
        ),
    }


def get_hybrid_video_representation_paths(
    source_autoencoder_experiment_name: str,
) -> dict:
    """Return CLIP and source autoencoder representation paths used to construct hybrid video embeddings."""
    autoencoder_paths = get_autoencoder_paths(
        source_autoencoder_experiment_name
    )

    return {
        "hybrid_clip_video_representations_csv": (
            CLIP_VIDEO_REPRESENTATIONS_DRIVE_CSV
        ),
        "hybrid_autoencoder_video_representations_csv": (
            autoencoder_paths[
                "autoencoder_video_representations_csv"
            ]
        ),
        "source_autoencoder_experiment_name": (
            source_autoencoder_experiment_name
        ),
    }


def get_videoqa_artifact_filenames(experiment_type: str) -> dict:
    """Return prediction/validation/summary filenames for an experiment type."""
    if experiment_type == "baseline":
        return {
            "predictions": BASELINE_PREDICTIONS_FILENAME,
            "validation": BASELINE_VALIDATION_FILENAME,
            "summary": BASELINE_SUMMARY_FILENAME,
        }

    if experiment_type in {
        "clip",
        "clip_video",
        "autoencoder",
        "ae",
        "hybrid",
        "hybrid_video",
    }:
        return {
            "predictions": REPRESENTATION_VIDEOQA_PREDICTIONS_FILENAME,
            "validation": REPRESENTATION_VIDEOQA_VALIDATION_FILENAME,
            "summary": REPRESENTATION_VIDEOQA_SUMMARY_FILENAME,
        }

    raise ValueError(
        "Unsupported experiment_type. Expected one of: "
        "baseline, clip, clip_video, autoencoder, ae, "
        "hybrid, hybrid_video."
    )


def infer_experiment_type(experiment_name: str) -> str:
    """Infer the experiment type from the notebook-selected experiment name."""
    if experiment_name.startswith("qwen2vl"):
        return "baseline"

    if experiment_name.startswith("hybrid_"):
        return "hybrid_video"

    if experiment_name.startswith("clip"):
        return "clip_video"

    if experiment_name.startswith("ae_"):
        return "autoencoder"

    raise ValueError(
        "Unable to infer experiment type from experiment_name. "
        "Expected prefixes: qwen2vl, hybrid_, clip, or ae_."
    )


def get_evaluation_paths(experiment_name: str, experiment_type: str | None = None) -> dict:
    """Return Notebook 08 evaluation paths for an experiment."""
    if experiment_type is None:
        experiment_type = infer_experiment_type(experiment_name)

    paths = get_experiment_paths(experiment_name)
    artifact_filenames = get_videoqa_artifact_filenames(experiment_type)

    videoqa_drive_dir = paths["videoqa_drive_dir"]
    videoqa_local_dir = paths["videoqa_local_dir"]
    evaluation_drive_dir = paths["evaluation_drive_dir"]
    evaluation_local_dir = paths["evaluation_local_dir"]

    return {
        **paths,
        "experiment_type": experiment_type,
        "evaluation_artifact_filenames": artifact_filenames,
        "evaluation_experiment_dir": paths["experiment_drive_dir"],
        "evaluation_output_drive_dir": evaluation_drive_dir,
        "evaluation_dir": evaluation_local_dir,
        "evaluation_output_dir": evaluation_local_dir,
        "evaluation_predictions_drive_csv": (
            videoqa_drive_dir / artifact_filenames["predictions"]
        ),
        "evaluation_validation_drive_csv": (
            videoqa_drive_dir / artifact_filenames["validation"]
        ),
        "evaluation_summary_drive_csv": (
            videoqa_drive_dir / artifact_filenames["summary"]
        ),
        "evaluation_predictions_csv": (
            videoqa_local_dir / artifact_filenames["predictions"]
        ),
        "evaluation_validation_csv": (
            videoqa_local_dir / artifact_filenames["validation"]
        ),
        "evaluation_summary_csv": (
            videoqa_local_dir / artifact_filenames["summary"]
        ),
        "evaluation_dataset_csv": evaluation_local_dir / EVALUATION_DATASET_FILENAME,
        "evaluation_metrics_csv": evaluation_local_dir / EVALUATION_METRICS_FILENAME,
        "evaluation_details_csv": evaluation_local_dir / EVALUATION_DETAILS_FILENAME,
        "evaluation_report_summary_csv": (
            evaluation_local_dir / EVALUATION_REPORT_SUMMARY_FILENAME
        ),
    }





def configure_experiment(
    experiment_name: str,
    experiment_type: str | None = None,
    update_caller_globals: bool = True,
) -> dict:
    """Configure experiment-specific uppercase aliases for notebook compatibility.

    This function intentionally performs the experiment-specific path binding
    after a notebook has selected EXPERIMENT_NAME locally. The configuration
    module remains import-safe because no experiment-specific aliases are
    created during import.

    Typical notebook usage:

        from src.videoqa_part2_config import *

        EXPERIMENT_NAME = "qwen2vl_baseline_dev25"
        configure_experiment(EXPERIMENT_NAME)

    The returned dictionary contains the configured aliases. The same values
    are also written into this module's global namespace and, by default, into
    the calling notebook's global namespace. This allows existing notebook
    code imported with ``from src.videoqa_part2_config import *`` to
    continue using names such as BASELINE_DIR, BASELINE_PREDICTIONS_CSV,
    AUTOENCODER_MODEL_PATH, and EVALUATION_DIR.
    """
    if experiment_type is None:
        experiment_type = infer_experiment_type(experiment_name)

    experiment_paths = get_experiment_paths(experiment_name)
    baseline_paths = get_baseline_videoqa_paths(experiment_name)
    representation_paths = get_representation_videoqa_paths(experiment_name)
    autoencoder_paths = get_autoencoder_paths(experiment_name)
    evaluation_paths = get_evaluation_paths(experiment_name, experiment_type)

    aliases = {
        # Active experiment identity.
        "EXPERIMENT_NAME": experiment_name,
        "EXPERIMENT_TYPE": experiment_type,

        # Generic experiment directories.
        "EXPERIMENT_DRIVE_DIR": experiment_paths["experiment_drive_dir"],
        "EXPERIMENT_LOCAL_DIR": experiment_paths["experiment_local_dir"],
        "EXPERIMENT_VIDEOQA_DRIVE_DIR": experiment_paths["videoqa_drive_dir"],
        "EXPERIMENT_EVALUATION_DRIVE_DIR": experiment_paths["evaluation_drive_dir"],
        "EXPERIMENT_VIDEOQA_LOCAL_DIR": experiment_paths["videoqa_local_dir"],
        "EXPERIMENT_EVALUATION_LOCAL_DIR": experiment_paths["evaluation_local_dir"],
        "EXPERIMENT_MANIFEST_PATH": experiment_paths["manifest_path"],

        # Baseline aliases used by Notebook 01.
        "BASELINE_EXPERIMENT_DIR": baseline_paths["baseline_experiment_dir"],
        "BASELINE_VIDEOQA_DRIVE_DIR": baseline_paths["baseline_videoqa_drive_dir"],
        "BASELINE_EVALUATION_DRIVE_DIR": baseline_paths["baseline_evaluation_drive_dir"],
        "BASELINE_LOCAL_EXPERIMENT_DIR": baseline_paths["baseline_local_experiment_dir"],
        "BASELINE_DIR": baseline_paths["baseline_dir"],
        "BASELINE_PREDICTIONS_DRIVE_CSV": baseline_paths["baseline_predictions_drive_csv"],
        "BASELINE_VALIDATION_DRIVE_CSV": baseline_paths["baseline_validation_drive_csv"],
        "BASELINE_SUMMARY_DRIVE_CSV": baseline_paths["baseline_summary_drive_csv"],
        "BASELINE_PREDICTIONS_CSV": baseline_paths["baseline_predictions_csv"],
        "BASELINE_VALIDATION_CSV": baseline_paths["baseline_validation_csv"],
        "BASELINE_SUMMARY_CSV": baseline_paths["baseline_summary_csv"],

        # CLIP representation VideoQA aliases used by Notebook 07 when running
        # the pretrained representation pipeline.
        "CLIP_VIDEO_EXPERIMENT_DIR": experiment_paths["experiment_drive_dir"],
        "CLIP_VIDEOQA_DRIVE_DIR": experiment_paths["videoqa_drive_dir"],
        "CLIP_VIDEO_EVALUATION_DRIVE_DIR": experiment_paths["evaluation_drive_dir"],
        "CLIP_VIDEO_LOCAL_EXPERIMENT_DIR": experiment_paths["experiment_local_dir"],
        "CLIP_VIDEOQA_DIR": experiment_paths["videoqa_local_dir"],
        "CLIP_VIDEOQA_PREDICTIONS_DRIVE_CSV": representation_paths[
            "representation_videoqa_predictions_drive_csv"
        ],
        "CLIP_VIDEOQA_VALIDATION_DRIVE_CSV": representation_paths[
            "representation_videoqa_validation_drive_csv"
        ],
        "CLIP_VIDEOQA_SUMMARY_DRIVE_CSV": representation_paths[
            "representation_videoqa_summary_drive_csv"
        ],
        "CLIP_VIDEOQA_PREDICTIONS_CSV": representation_paths[
            "representation_videoqa_predictions_csv"
        ],
        "CLIP_VIDEOQA_VALIDATION_CSV": representation_paths[
            "representation_videoqa_validation_csv"
        ],
        "CLIP_VIDEOQA_SUMMARY_CSV": representation_paths[
            "representation_videoqa_summary_csv"
        ],

        # Generic representation VideoQA aliases.
        "REPRESENTATION_VIDEOQA_DRIVE_DIR": representation_paths[
            "representation_videoqa_drive_dir"
        ],
        "REPRESENTATION_VIDEOQA_LOCAL_DIR": representation_paths[
            "representation_videoqa_local_dir"
        ],
        "REPRESENTATION_VIDEOQA_PREDICTIONS_DRIVE_CSV": representation_paths[
            "representation_videoqa_predictions_drive_csv"
        ],
        "REPRESENTATION_VIDEOQA_VALIDATION_DRIVE_CSV": representation_paths[
            "representation_videoqa_validation_drive_csv"
        ],
        "REPRESENTATION_VIDEOQA_SUMMARY_DRIVE_CSV": representation_paths[
            "representation_videoqa_summary_drive_csv"
        ],
        "REPRESENTATION_VIDEOQA_PREDICTIONS_CSV": representation_paths[
            "representation_videoqa_predictions_csv"
        ],
        "REPRESENTATION_VIDEOQA_VALIDATION_CSV": representation_paths[
            "representation_videoqa_validation_csv"
        ],
        "REPRESENTATION_VIDEOQA_SUMMARY_CSV": representation_paths[
            "representation_videoqa_summary_csv"
        ],

        "FUSION_MODEL_PATH": (
            representation_paths["representation_videoqa_local_dir"]
            / FUSION_MODEL_FILENAME
        ),

        # Autoencoder aliases used by Notebooks 02-04 and Notebook 07 when
        # running the self-supervised representation pipeline.
        "AUTOENCODER_EXPERIMENT_DIR": autoencoder_paths["autoencoder_experiment_dir"],
        "AUTOENCODER_TRAINING_DIR": autoencoder_paths["autoencoder_training_dir"],
        "AUTOENCODER_TRAINING_METADATA_DIR": autoencoder_paths[
            "autoencoder_training_metadata_dir"
        ],
        "AUTOENCODER_TRAINING_REPORTS_DIR": autoencoder_paths[
            "autoencoder_training_reports_dir"
        ],
        "AUTOENCODER_DIR": autoencoder_paths["autoencoder_dir"],
        "AUTOENCODER_MODELS_DIR": autoencoder_paths["autoencoder_models_dir"],
        "AUTOENCODER_RECONSTRUCTIONS_DIR": autoencoder_paths[
            "autoencoder_reconstructions_dir"
        ],
        "AUTOENCODER_REPORTS_DIR": autoencoder_paths["autoencoder_reports_dir"],
        "AUTOENCODER_REPRESENTATIONS_DRIVE_DIR": autoencoder_paths[
            "autoencoder_representations_drive_dir"
        ],
        "AUTOENCODER_VIDEOQA_DRIVE_DIR": autoencoder_paths[
            "autoencoder_videoqa_drive_dir"
        ],
        "AUTOENCODER_EVALUATION_DRIVE_DIR": autoencoder_paths[
            "autoencoder_evaluation_drive_dir"
        ],
        "AUTOENCODER_TRAINING_METADATA_CSV": autoencoder_paths[
            "autoencoder_training_metadata_csv"
        ],
        "AUTOENCODER_TRAINING_SUMMARY_CSV": autoencoder_paths[
            "autoencoder_training_summary_csv"
        ],
        "AUTOENCODER_TRAINING_VALIDATION_CSV": autoencoder_paths[
            "autoencoder_training_validation_csv"
        ],
        "AUTOENCODER_MODEL_PATH": autoencoder_paths["autoencoder_model_path"],
        "AUTOENCODER_SEGMENT_REPRESENTATIONS_CSV": autoencoder_paths[
            "autoencoder_segment_representations_csv"
        ],
        "AUTOENCODER_VIDEO_REPRESENTATIONS_CSV": autoencoder_paths[
            "autoencoder_video_representations_csv"
        ],
        "AUTOENCODER_REPRESENTATION_SUMMARY_CSV": autoencoder_paths[
            "autoencoder_representation_summary_csv"
        ],
        "AUTOENCODER_EVALUATION_REPRESENTATION_DATASET_CSV": autoencoder_paths[
            "autoencoder_evaluation_representation_dataset_csv"
        ],
        "AUTOENCODER_VIDEOQA_PREDICTIONS_DRIVE_CSV": autoencoder_paths[
            "autoencoder_videoqa_predictions_drive_csv"
        ],
        "AUTOENCODER_VIDEOQA_VALIDATION_DRIVE_CSV": autoencoder_paths[
            "autoencoder_videoqa_validation_drive_csv"
        ],
        "AUTOENCODER_VIDEOQA_SUMMARY_DRIVE_CSV": autoencoder_paths[
            "autoencoder_videoqa_summary_drive_csv"
        ],
        "LOCAL_EXPERIMENT_DIR": autoencoder_paths["local_experiment_dir"],
        "TRAINING_DATA_DIR": autoencoder_paths["training_data_dir"],
        "TRAINING_METADATA_DIR": autoencoder_paths["training_metadata_dir"],
        "TRAINING_REPORTS_DIR": autoencoder_paths["training_reports_dir"],
        "TRAINING_METADATA_CSV": autoencoder_paths["training_metadata_csv"],
        "TRAINING_VALIDATION_CSV": autoencoder_paths["training_validation_csv"],
        "TRAINING_SUMMARY_CSV": autoencoder_paths["training_summary_csv"],
        "AUTOENCODER_LOCAL_DIR": autoencoder_paths["autoencoder_local_dir"],
        "AUTOENCODER_LOCAL_MODELS_DIR": autoencoder_paths[
            "autoencoder_local_models_dir"
        ],
        "AUTOENCODER_LOCAL_RECONSTRUCTIONS_DIR": autoencoder_paths[
            "autoencoder_local_reconstructions_dir"
        ],
        "AUTOENCODER_LOCAL_REPORTS_DIR": autoencoder_paths[
            "autoencoder_local_reports_dir"
        ],
        "AUTOENCODER_LOCAL_REPRESENTATIONS_DIR": autoencoder_paths[
            "autoencoder_local_representations_dir"
        ],
        "AUTOENCODER_LOCAL_SEGMENT_REPRESENTATIONS_CSV": autoencoder_paths[
            "autoencoder_local_segment_representations_csv"
        ],
        "AUTOENCODER_LOCAL_VIDEO_REPRESENTATIONS_CSV": autoencoder_paths[
            "autoencoder_local_video_representations_csv"
        ],

        # Evaluation aliases used by Notebook 08.
        "EVALUATION_EXPERIMENT_DIR": evaluation_paths["evaluation_experiment_dir"],
        "EVALUATION_OUTPUT_DRIVE_DIR": evaluation_paths[
            "evaluation_output_drive_dir"
        ],
        "EVALUATION_ARTIFACT_FILENAMES": evaluation_paths[
            "evaluation_artifact_filenames"
        ],
        "EVALUATION_PREDICTIONS_DRIVE_CSV": evaluation_paths[
            "evaluation_predictions_drive_csv"
        ],
        "EVALUATION_VALIDATION_DRIVE_CSV": evaluation_paths[
            "evaluation_validation_drive_csv"
        ],
        "EVALUATION_SUMMARY_DRIVE_CSV": evaluation_paths[
            "evaluation_summary_drive_csv"
        ],
        "EVALUATION_DIR": evaluation_paths["evaluation_dir"],
        "EVALUATION_OUTPUT_DIR": evaluation_paths["evaluation_output_dir"],
        "EVALUATION_PREDICTIONS_CSV": evaluation_paths[
            "evaluation_predictions_csv"
        ],
        "EVALUATION_VALIDATION_CSV": evaluation_paths["evaluation_validation_csv"],
        "EVALUATION_SUMMARY_CSV": evaluation_paths["evaluation_summary_csv"],
        "EVALUATION_DATASET_CSV": evaluation_paths["evaluation_dataset_csv"],
        "EVALUATION_METRICS_CSV": evaluation_paths["evaluation_metrics_csv"],
        "EVALUATION_DETAILS_CSV": evaluation_paths["evaluation_details_csv"],
        "EVALUATION_REPORT_SUMMARY_CSV": evaluation_paths[
            "evaluation_report_summary_csv"
        ],
    }

    globals().update(aliases)

    if update_caller_globals:
        # Support notebook usage with:
        #     from src.videoqa_part2_config import *
        #     EXPERIMENT_NAME = "..."
        #     configure_experiment(EXPERIMENT_NAME)
        #
        # Without this caller update, aliases created inside this module would
        # not be visible as bare names in the notebook namespace after a
        # star import.
        import inspect

        caller_frame = inspect.currentframe().f_back
        if caller_frame is not None:
            caller_frame.f_globals.update(aliases)

    return aliases


# Backward-compatible local root aliases that do not depend on EXPERIMENT_NAME.
# These roots are legacy locations and should not be used for new outputs.
REPRESENTATION_VIDEOQA_DIR = OUTPUTS_DIR / "representation_videoqa"
AUTOENCODER_REPRESENTATIONS_DIR = REPRESENTATIONS_DIR / "autoencoder"
AUTOENCODER_REPRESENTATIONS_CSV = (
    AUTOENCODER_REPRESENTATIONS_DIR / "autoencoder_representations.csv"
)

# ============================================================
# 14. Teacher-Student Representation Configuration
# ============================================================

# ------------------------------------------------------------
# Notebook 23 Segment-Teacher Artifacts
# ------------------------------------------------------------

CLIP_VIDEO_SEGMENT_REPRESENTATIONS_LOCAL_CSV = (
    CLIP_VIDEO_LOCAL_OUTPUT_DIR
    / "clip_video_segment_representations.csv"
)

CLIP_VIDEO_VALIDATION_LOCAL_CSV = (
    CLIP_VIDEO_LOCAL_OUTPUT_DIR
    / "clip_video_representation_validation.csv"
)

CLIP_VIDEO_SEGMENT_REPRESENTATIONS_DRIVE_CSV = (
    CLIP_VIDEO_ARTIFACT_SET_PATHS[
        "segment_representations_csv"
    ]
)

CLIP_VIDEO_VALIDATION_DRIVE_CSV = (
    CLIP_VIDEO_ARTIFACT_SET_PATHS["validation_csv"]
)

# ------------------------------------------------------------
# Notebook 24 Architecture Interface
# ------------------------------------------------------------

TEACHER_STUDENT_ENCODER_CHANNELS = (
    32,
    64,
    128,
)

TEACHER_STUDENT_TEMPORAL_POOLING = "mean"
TEACHER_STUDENT_NORMALIZE_SEMANTIC_OUTPUT = True

# Notebook 24 checkpoint retention and semantic-selection reports.
TEACHER_STUDENT_EPOCH_CHECKPOINTS_DIRNAME = "epoch_checkpoints"
TEACHER_STUDENT_EPOCH_CHECKPOINT_TEMPLATE = "epoch_{epoch:03d}_model.pt"
TEACHER_STUDENT_EPOCH_CHECKPOINT_INVENTORY_FILENAME = (
    "epoch_checkpoint_inventory.csv"
)
TEACHER_STUDENT_SEMANTIC_SELECTION_FILENAME = (
    "semantic_checkpoint_selection.csv"
)

# ------------------------------------------------------------
# Notebook 25 Representation Generation
# ------------------------------------------------------------

STUDENT_REPRESENTATION_SPLITS = (
    "train",
    "val",
    "test",
)

STUDENT_REPRESENTATION_BATCH_SIZE = 8
STUDENT_REPRESENTATION_NUM_WORKERS = 2
STUDENT_REPRESENTATION_PIN_MEMORY = True
STUDENT_REPRESENTATION_USE_MIXED_PRECISION = True

STUDENT_REPRESENTATION_SHARD_SEGMENT_COUNT = 500
STUDENT_REPRESENTATION_SCHEMA_VERSION = 1

STUDENT_REPRESENTATION_LATENT_AGGREGATION = "mean"
STUDENT_REPRESENTATION_SEMANTIC_AGGREGATION = (
    "mean_then_l2_normalize"
)

STUDENT_REPRESENTATION_NORM_TOLERANCE = 1e-5
STUDENT_REPRESENTATION_AGGREGATION_TOLERANCE = 1e-6

STUDENT_REPRESENTATION_ENABLE_HEALTH_DIAGNOSTICS = True

# Test representations may be generated, but test diagnostics are
# disabled unless explicitly authorized by the notebook run.
STUDENT_TEACHER_AGREEMENT_DEFAULT_SPLITS = (
    "train",
    "val",
)

# ------------------------------------------------------------
# Notebook 24 Artifact Filenames
# ------------------------------------------------------------

TEACHER_STUDENT_SELECTED_MODEL_FILENAME = (
    "selected_student_model.pt"
)

TEACHER_STUDENT_BEST_CHECKPOINT_FILENAME = (
    "best_checkpoint.pt"
)

TEACHER_STUDENT_LATEST_CHECKPOINT_FILENAME = (
    "latest_checkpoint.pt"
)

TEACHER_STUDENT_TRAINING_CONFIGURATION_FILENAME = (
    "training_configuration.json"
)

TEACHER_STUDENT_INPUT_FINGERPRINTS_FILENAME = (
    "input_fingerprints.json"
)

TEACHER_STUDENT_SELECTED_MODEL_VALIDATION_FILENAME = (
    "selected_model_validation.csv"
)

TEACHER_STUDENT_TRAINING_SUMMARY_FILENAME = (
    "teacher_student_training_summary.csv"
)

TEACHER_STUDENT_ARTIFACT_MANIFEST_FILENAME = (
    "artifact_manifest.csv"
)


def get_teacher_student_training_paths(
    experiment_name: str,
) -> dict:
    """Return canonical Notebook 24 model, report, and checkpoint paths."""

    experiment_paths = get_experiment_paths(experiment_name)
    local_stage_dir = experiment_paths["notebook_24_local_dir"]
    drive_stage_dir = experiment_paths["notebook_24_drive_dir"]

    local_run_dir = local_stage_dir / "artifacts"

    local_models_dir = (
        local_run_dir
        / "models"
    )

    local_reports_dir = (
        local_run_dir
        / "reports"
    )

    local_checkpoints_dir = (
        local_stage_dir
        / "checkpoints"
    )

    drive_run_dir = drive_stage_dir / "artifacts"

    drive_models_dir = (
        drive_run_dir
        / "models"
    )

    drive_reports_dir = (
        drive_run_dir
        / "reports"
    )

    drive_checkpoints_dir = drive_stage_dir / "checkpoints"

    local_selected_model_path = (
        local_models_dir
        / TEACHER_STUDENT_SELECTED_MODEL_FILENAME
    )

    drive_selected_model_path = (
        drive_models_dir
        / TEACHER_STUDENT_SELECTED_MODEL_FILENAME
    )

    best_checkpoint_drive_path = (
        drive_checkpoints_dir
        / TEACHER_STUDENT_BEST_CHECKPOINT_FILENAME
    )

    latest_checkpoint_drive_path = (
        drive_checkpoints_dir
        / TEACHER_STUDENT_LATEST_CHECKPOINT_FILENAME
    )

    return {
        "requested_experiment_name": experiment_name,
        "experiment_name": experiment_paths["experiment_name"],
        "experiment_drive_dir": experiment_paths[
            "experiment_drive_dir"
        ],
        "experiment_manifest_path": experiment_paths[
            "experiment_manifest_path"
        ],
        "local_stage_dir": local_stage_dir,
        "drive_stage_dir": drive_stage_dir,
        "local_run_dir": local_run_dir,
        "local_models_dir": local_models_dir,
        "local_reports_dir": local_reports_dir,
        "local_checkpoints_dir": local_checkpoints_dir,
        "drive_run_dir": drive_run_dir,
        "drive_models_dir": drive_models_dir,
        "drive_reports_dir": drive_reports_dir,
        "drive_checkpoints_dir": drive_checkpoints_dir,

        "local_selected_model_path": (
            local_selected_model_path
        ),
        "selected_model_local_path": (
            local_selected_model_path
        ),
        "drive_selected_model_path": (
            drive_selected_model_path
        ),
        "selected_model_drive_path": (
            drive_selected_model_path
        ),

        "best_checkpoint_drive_path": (
            best_checkpoint_drive_path
        ),
        "drive_best_checkpoint_path": (
            best_checkpoint_drive_path
        ),
        "best_checkpoint_path": (
            best_checkpoint_drive_path
        ),
        "latest_checkpoint_drive_path": (
            latest_checkpoint_drive_path
        ),
        "drive_latest_checkpoint_path": (
            latest_checkpoint_drive_path
        ),
        "latest_checkpoint_path": (
            latest_checkpoint_drive_path
        ),

        "local_training_configuration_json": (
            local_reports_dir
            / TEACHER_STUDENT_TRAINING_CONFIGURATION_FILENAME
        ),
        "drive_training_configuration_json": (
            drive_reports_dir
            / TEACHER_STUDENT_TRAINING_CONFIGURATION_FILENAME
        ),
        "local_input_fingerprints_json": (
            local_reports_dir
            / TEACHER_STUDENT_INPUT_FINGERPRINTS_FILENAME
        ),
        "drive_input_fingerprints_json": (
            drive_reports_dir
            / TEACHER_STUDENT_INPUT_FINGERPRINTS_FILENAME
        ),
        "local_selected_model_validation_csv": (
            local_reports_dir
            / TEACHER_STUDENT_SELECTED_MODEL_VALIDATION_FILENAME
        ),
        "drive_selected_model_validation_csv": (
            drive_reports_dir
            / TEACHER_STUDENT_SELECTED_MODEL_VALIDATION_FILENAME
        ),
        "local_training_summary_csv": (
            local_reports_dir
            / TEACHER_STUDENT_TRAINING_SUMMARY_FILENAME
        ),
        "drive_training_summary_csv": (
            drive_reports_dir
            / TEACHER_STUDENT_TRAINING_SUMMARY_FILENAME
        ),
        "local_artifact_manifest_csv": (
            local_reports_dir
            / TEACHER_STUDENT_ARTIFACT_MANIFEST_FILENAME
        ),
        "drive_artifact_manifest_csv": (
            drive_reports_dir
            / TEACHER_STUDENT_ARTIFACT_MANIFEST_FILENAME
        ),
    }


# ------------------------------------------------------------
# Notebook 25 Artifact Filenames
# ------------------------------------------------------------

STUDENT_FRAME_LATENT_ARCHIVE_FILENAME = (
    "student_frame_latent_representations.pt"
)

STUDENT_SEGMENT_LATENT_FILENAME = (
    "student_segment_latent_representations.csv"
)

STUDENT_VIDEO_LATENT_FILENAME = (
    "student_video_latent_representations.csv"
)

STUDENT_SEGMENT_SEMANTIC_FILENAME = (
    "student_segment_semantic_representations.csv"
)

STUDENT_VIDEO_SEMANTIC_FILENAME = (
    "student_video_semantic_representations.csv"
)

STUDENT_REPRESENTATION_VALIDATION_FILENAME = (
    "student_representation_validation.csv"
)

STUDENT_REPRESENTATION_SUMMARY_FILENAME = (
    "student_representation_summary.csv"
)

STUDENT_REPRESENTATION_MANIFEST_FILENAME = (
    "student_representation_manifest.csv"
)

STUDENT_REPRESENTATION_CONFIGURATION_FILENAME = (
    "student_representation_configuration.json"
)

STUDENT_REPRESENTATION_FINGERPRINTS_FILENAME = (
    "student_representation_fingerprints.json"
)

STUDENT_REPRESENTATION_SCHEMA_FILENAME = (
    "student_representation_schema.json"
)

STUDENT_SEGMENT_INFERENCE_METRICS_FILENAME = (
    "student_segment_inference_metrics.csv"
)

STUDENT_EMBEDDING_HEALTH_DIAGNOSTICS_FILENAME = (
    "student_embedding_health_diagnostics.csv"
)

STUDENT_SEGMENT_TEACHER_AGREEMENT_FILENAME = (
    "student_segment_teacher_agreement.csv"
)

STUDENT_VIDEO_TEACHER_AGREEMENT_FILENAME = (
    "student_video_teacher_agreement.csv"
)

STUDENT_TEACHER_AGREEMENT_SUMMARY_FILENAME = (
    "student_teacher_agreement_summary.csv"
)

STUDENT_RECONSTRUCTION_DIAGNOSTICS_SUMMARY_FILENAME = (
    "student_reconstruction_diagnostics_summary.csv"
)

STUDENT_REPRESENTATION_SHARD_MANIFEST_FILENAME = (
    "student_representation_shard_manifest.csv"
)


def get_student_representation_paths(
    source_training_run_name: str,
    representation_scope_name: str | None = None,
) -> dict:
    """Return canonical Notebook 25 local and persistent artifact paths.

    representation_scope_name is retained as metadata compatibility for
    existing notebook calls. The experiment folder itself provides the
    persistent scope boundary, so it is not added to the Drive path.
    """

    experiment_paths = get_experiment_paths(source_training_run_name)
    local_run_dir = experiment_paths["notebook_25_local_dir"]

    local_representations_dir = (
        local_run_dir
        / "representations"
    )

    local_reports_dir = (
        local_run_dir
        / "reports"
    )

    local_shards_dir = (
        local_run_dir
        / "shards"
    )

    drive_run_dir = experiment_paths["notebook_25_drive_dir"]

    drive_representations_dir = (
        drive_run_dir
        / "representations"
    )

    drive_reports_dir = (
        drive_run_dir
        / "reports"
    )

    drive_shards_dir = (
        drive_run_dir
        / "shards"
    )

    return {
        "requested_experiment_name": source_training_run_name,
        "experiment_name": experiment_paths["experiment_name"],
        "representation_scope_name": representation_scope_name,
        "experiment_drive_dir": experiment_paths[
            "experiment_drive_dir"
        ],
        "experiment_manifest_path": experiment_paths[
            "experiment_manifest_path"
        ],
        "local_run_dir": local_run_dir,
        "local_representations_dir": (
            local_representations_dir
        ),
        "local_reports_dir": local_reports_dir,
        "local_shards_dir": local_shards_dir,

        "drive_run_dir": drive_run_dir,
        "google_drive_run_dir": drive_run_dir,
        "drive_representations_dir": (
            drive_representations_dir
        ),
        "drive_reports_dir": drive_reports_dir,
        "drive_shards_dir": drive_shards_dir,

        "local_segment_latent_csv": (
            local_representations_dir
            / STUDENT_SEGMENT_LATENT_FILENAME
        ),
        "local_video_latent_csv": (
            local_representations_dir
            / STUDENT_VIDEO_LATENT_FILENAME
        ),
        "local_segment_semantic_csv": (
            local_representations_dir
            / STUDENT_SEGMENT_SEMANTIC_FILENAME
        ),
        "local_video_semantic_csv": (
            local_representations_dir
            / STUDENT_VIDEO_SEMANTIC_FILENAME
        ),
        "local_frame_latent_archive": (
            local_representations_dir
            / STUDENT_FRAME_LATENT_ARCHIVE_FILENAME
        ),

        "local_validation_csv": (
            local_reports_dir
            / STUDENT_REPRESENTATION_VALIDATION_FILENAME
        ),
        "local_summary_csv": (
            local_reports_dir
            / STUDENT_REPRESENTATION_SUMMARY_FILENAME
        ),
        "local_manifest_csv": (
            local_reports_dir
            / STUDENT_REPRESENTATION_MANIFEST_FILENAME
        ),
        "local_configuration_json": (
            local_reports_dir
            / STUDENT_REPRESENTATION_CONFIGURATION_FILENAME
        ),
        "local_fingerprints_json": (
            local_reports_dir
            / STUDENT_REPRESENTATION_FINGERPRINTS_FILENAME
        ),
        "local_schema_json": (
            local_reports_dir
            / STUDENT_REPRESENTATION_SCHEMA_FILENAME
        ),
        "local_segment_metrics_csv": (
            local_reports_dir
            / STUDENT_SEGMENT_INFERENCE_METRICS_FILENAME
        ),
        "local_embedding_health_csv": (
            local_reports_dir
            / STUDENT_EMBEDDING_HEALTH_DIAGNOSTICS_FILENAME
        ),
        "local_segment_teacher_agreement_csv": (
            local_reports_dir
            / STUDENT_SEGMENT_TEACHER_AGREEMENT_FILENAME
        ),
        "local_video_teacher_agreement_csv": (
            local_reports_dir
            / STUDENT_VIDEO_TEACHER_AGREEMENT_FILENAME
        ),
        "local_teacher_agreement_summary_csv": (
            local_reports_dir
            / STUDENT_TEACHER_AGREEMENT_SUMMARY_FILENAME
        ),
        "local_reconstruction_summary_csv": (
            local_reports_dir
            / STUDENT_RECONSTRUCTION_DIAGNOSTICS_SUMMARY_FILENAME
        ),
        "local_shard_manifest_csv": (
            local_reports_dir
            / STUDENT_REPRESENTATION_SHARD_MANIFEST_FILENAME
        ),

        "drive_segment_latent_csv": (
            drive_representations_dir
            / STUDENT_SEGMENT_LATENT_FILENAME
        ),
        "drive_video_latent_csv": (
            drive_representations_dir
            / STUDENT_VIDEO_LATENT_FILENAME
        ),
        "drive_segment_semantic_csv": (
            drive_representations_dir
            / STUDENT_SEGMENT_SEMANTIC_FILENAME
        ),
        "drive_video_semantic_csv": (
            drive_representations_dir
            / STUDENT_VIDEO_SEMANTIC_FILENAME
        ),
        "drive_frame_latent_archive": (
            drive_representations_dir
            / STUDENT_FRAME_LATENT_ARCHIVE_FILENAME
        ),

        "drive_validation_csv": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_VALIDATION_FILENAME
        ),
        "drive_summary_csv": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_SUMMARY_FILENAME
        ),
        "drive_manifest_csv": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_MANIFEST_FILENAME
        ),
        "drive_configuration_json": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_CONFIGURATION_FILENAME
        ),
        "drive_fingerprints_json": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_FINGERPRINTS_FILENAME
        ),
        "drive_schema_json": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_SCHEMA_FILENAME
        ),
        "drive_segment_metrics_csv": (
            drive_reports_dir
            / STUDENT_SEGMENT_INFERENCE_METRICS_FILENAME
        ),
        "drive_embedding_health_csv": (
            drive_reports_dir
            / STUDENT_EMBEDDING_HEALTH_DIAGNOSTICS_FILENAME
        ),
        "drive_segment_teacher_agreement_csv": (
            drive_reports_dir
            / STUDENT_SEGMENT_TEACHER_AGREEMENT_FILENAME
        ),
        "drive_video_teacher_agreement_csv": (
            drive_reports_dir
            / STUDENT_VIDEO_TEACHER_AGREEMENT_FILENAME
        ),
        "drive_teacher_agreement_summary_csv": (
            drive_reports_dir
            / STUDENT_TEACHER_AGREEMENT_SUMMARY_FILENAME
        ),
        "drive_reconstruction_summary_csv": (
            drive_reports_dir
            / STUDENT_RECONSTRUCTION_DIAGNOSTICS_SUMMARY_FILENAME
        ),
        "drive_shard_manifest_csv": (
            drive_reports_dir
            / STUDENT_REPRESENTATION_SHARD_MANIFEST_FILENAME
        ),
    }


# ============================================================
# 15. Semantic Recognition Evaluation Configuration
# ============================================================

# Notebook 26 evaluates representation quality on validation data only.
# Formal test-set VideoQA evaluation remains the responsibility of
# Notebook 27.
SEMANTIC_EVALUATION_SPLIT = "val"
SEMANTIC_EVALUATION_SCHEMA_VERSION = 1

# The reference and student semantic representations occupy the same
# normalized CLIP-compatible space. The student's internal 256-D latent
# representation is intentionally not compared directly with CLIP cosine
# similarity in Notebook 26.
SEMANTIC_CLIP_BENCHMARK_CONDITION = "clip_video_benchmark"
SEMANTIC_EXPERIMENT_CONDITION = "experiment_student_semantic"
SEMANTIC_EVALUATION_DIMENSION = CLIP_VIDEO_EMBEDDING_DIM

# Stable evaluation-method settings. Run-specific controls such as the
# development/full scope and bootstrap replicate count remain in Step 0.
SEMANTIC_EVALUATION_GEOMETRY_NEIGHBOR_COUNTS = (
    5,
    10,
)

SEMANTIC_EVALUATION_RETRIEVAL_NEIGHBOR_COUNTS = (
    1,
    5,
    10,
)

SEMANTIC_EVALUATION_TEXT_CHUNK_SIZE = 2000
SEMANTIC_EVALUATION_QUERY_BATCH_SIZE = 256
SEMANTIC_EVALUATION_EXPECTED_CHOICES = 5
SEMANTIC_EVALUATION_NORM_TOLERANCE = 1e-5
SEMANTIC_EVALUATION_ZERO_VARIANCE_TOLERANCE = 1e-8
SEMANTIC_EVALUATION_BOOTSTRAP_CONFIDENCE_LEVEL = 0.95

# ------------------------------------------------------------
# Notebook 26 Artifact Filenames
# ------------------------------------------------------------

SEMANTIC_INPUT_VALIDATION_FILENAME = (
    "semantic_input_validation.csv"
)

SEMANTIC_EMBEDDING_HEALTH_FILENAME = (
    "semantic_embedding_health.csv"
)

SEMANTIC_ALIGNMENT_SUMMARY_FILENAME = (
    "teacher_student_alignment_summary.csv"
)

SEMANTIC_GEOMETRY_DIAGNOSTICS_FILENAME = (
    "semantic_geometry_diagnostics.csv"
)

SEMANTIC_CANDIDATE_DISCRIMINATION_FILENAME = (
    "semantic_candidate_discrimination.csv"
)

SEMANTIC_CANDIDATE_SUMMARY_FILENAME = (
    "semantic_candidate_summary.csv"
)

SEMANTIC_RETRIEVAL_RESULTS_FILENAME = (
    "semantic_retrieval_results.csv"
)

SEMANTIC_RETRIEVAL_SUMMARY_FILENAME = (
    "semantic_retrieval_summary.csv"
)

SEMANTIC_COMPARISON_SUMMARY_FILENAME = (
    "semantic_comparison_summary.csv"
)

SEMANTIC_EVALUATION_VALIDATION_FILENAME = (
    "semantic_evaluation_validation.csv"
)

SEMANTIC_EVALUATION_SUMMARY_FILENAME = (
    "semantic_evaluation_summary.csv"
)

SEMANTIC_EVALUATION_CONFIGURATION_FILENAME = (
    "semantic_evaluation_configuration.json"
)

SEMANTIC_EVALUATION_MANIFEST_FILENAME = (
    "semantic_evaluation_manifest.csv"
)

SEMANTIC_EVALUATION_ARTIFACT_FILENAMES = (
    SEMANTIC_INPUT_VALIDATION_FILENAME,
    SEMANTIC_EMBEDDING_HEALTH_FILENAME,
    SEMANTIC_ALIGNMENT_SUMMARY_FILENAME,
    SEMANTIC_GEOMETRY_DIAGNOSTICS_FILENAME,
    SEMANTIC_CANDIDATE_DISCRIMINATION_FILENAME,
    SEMANTIC_CANDIDATE_SUMMARY_FILENAME,
    SEMANTIC_RETRIEVAL_RESULTS_FILENAME,
    SEMANTIC_RETRIEVAL_SUMMARY_FILENAME,
    SEMANTIC_COMPARISON_SUMMARY_FILENAME,
    SEMANTIC_EVALUATION_VALIDATION_FILENAME,
    SEMANTIC_EVALUATION_SUMMARY_FILENAME,
    SEMANTIC_EVALUATION_CONFIGURATION_FILENAME,
    SEMANTIC_EVALUATION_MANIFEST_FILENAME,
)


def get_semantic_evaluation_paths(
    experiment_name: str,
) -> dict:
    """Return canonical Notebook 26 local and persistent artifact paths."""

    experiment_paths = get_experiment_paths(experiment_name)
    local_run_dir = experiment_paths["notebook_26_local_dir"]

    local_reports_dir = (
        local_run_dir
        / "reports"
    )

    drive_run_dir = experiment_paths["notebook_26_drive_dir"]

    drive_reports_dir = (
        drive_run_dir
        / "reports"
    )

    local_artifact_paths = {
        artifact_name: (
            local_reports_dir
            / artifact_name
        )
        for artifact_name
        in SEMANTIC_EVALUATION_ARTIFACT_FILENAMES
    }

    drive_artifact_paths = {
        artifact_name: (
            drive_reports_dir
            / artifact_name
        )
        for artifact_name
        in SEMANTIC_EVALUATION_ARTIFACT_FILENAMES
    }

    return {
        "requested_experiment_name": experiment_name,
        "experiment_name": experiment_paths["experiment_name"],
        "experiment_drive_dir": experiment_paths[
            "experiment_drive_dir"
        ],
        "experiment_manifest_path": experiment_paths[
            "experiment_manifest_path"
        ],
        "local_run_dir": local_run_dir,
        "local_reports_dir": local_reports_dir,
        "drive_run_dir": drive_run_dir,
        "drive_reports_dir": drive_reports_dir,
        "local_artifact_paths": local_artifact_paths,
        "drive_artifact_paths": drive_artifact_paths,
    }
    
    
