# ============================================================
# VideoQA Project Restoration Utilities
# ============================================================

import shutil
import zipfile
from pathlib import Path
from urllib.request import urlretrieve

from src.nextqa_video_cache import extract_nextqa_video_archive
from src.videoqa_part2_config import (
    NEXTQA_VIDEO_ARCHIVE_DOWNLOAD_URL,
    PROJECT_ARTIFACTS_ARCHIVE_DOWNLOAD_URL,
)


def download_public_archive(
    download_url: str,
    destination_path: Path,
    verbose: bool = True,
) -> None:
    """Download a public tutorial archive."""

    destination_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if verbose:
        print("Downloading public tutorial archive...")

    last_reported_percent = -1
    last_reported_bytes = 0

    def report_progress(
        block_count: int,
        block_size: int,
        total_size: int,
    ) -> None:
        nonlocal last_reported_percent
        nonlocal last_reported_bytes

        if not verbose:
            return

        downloaded_size = block_count * block_size

        if total_size > 0:
            percent_complete = min(
                100,
                int(downloaded_size * 100 / total_size),
            )

            if percent_complete == last_reported_percent:
                return

            last_reported_percent = percent_complete

            print(
                f"\rDownloaded "
                f"{downloaded_size / 1024**3:.2f} GB of "
                f"{total_size / 1024**3:.2f} GB "
                f"({percent_complete}%)",
                end="",
                flush=True,
            )

        elif downloaded_size - last_reported_bytes >= 256 * 1024**2:
            last_reported_bytes = downloaded_size

            print(
                f"\rDownloaded "
                f"{downloaded_size / 1024**3:.2f} GB",
                end="",
                flush=True,
            )

    try:
        urlretrieve(
            download_url,
            destination_path,
            reporthook=report_progress,
        )
    except Exception as exc:
        raise RuntimeError(
            "Failed to download public tutorial archive:\n"
            f"{download_url}"
        ) from exc

    if verbose:
        print()

    if not destination_path.exists():
        raise FileNotFoundError(
            "Downloaded archive was not found locally:\n"
            f"{destination_path}"
        )


def restore_project_artifacts(
    drive_archive_path: Path,
    local_archive_path: Path,
    project_dir: Path,
    required_paths: list[Path],
    verbose: bool = True,
) -> None:
    """Restore the local VideoQA project artifact mirror."""

    missing_paths = [
        path
        for path in required_paths
        if not path.exists()
    ]

    if not missing_paths:
        if verbose:
            print("Local project artifacts already available.")
        return

    if verbose:
        print("Local project artifacts missing or incomplete.")
        print("Restoring project artifacts...")

    local_archive_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if drive_archive_path.exists():
        if verbose:
            print("Copying project artifacts archive...")

        shutil.copy2(
            drive_archive_path,
            local_archive_path,
        )

    else:
        download_public_archive(
            download_url=PROJECT_ARTIFACTS_ARCHIVE_DOWNLOAD_URL,
            destination_path=local_archive_path,
            verbose=verbose,
        )

    if not local_archive_path.exists():
        raise FileNotFoundError(
            "Failed to obtain project artifacts archive locally:\n"
            f"{local_archive_path}"
        )

    if verbose:
        print("Extracting project artifacts archive...")

    try:
        with zipfile.ZipFile(
            local_archive_path,
            mode="r",
        ) as archive:
            archive.extractall(
                project_dir.parent
            )

    finally:
        if local_archive_path.exists():
            local_archive_path.unlink()

    missing_paths = [
        path
        for path in required_paths
        if not path.exists()
    ]

    if missing_paths:
        for path in missing_paths:
            print(f"Missing restored artifact path: {path}")

        raise FileNotFoundError(
            "One or more project artifact directories "
            "were not restored."
        )

    if verbose:
        print("Project artifacts restored.")
        print(f"Local project mirror ready: {project_dir}")


def restore_nextqa_videos(
    drive_archive_path: Path,
    local_archive_path: Path,
    videos_dir: Path,
    expected_video_count: int,
    verbose: bool = True,
) -> None:
    """Restore and verify the local NExT-QA video cache."""

    existing_video_files = sorted(
        videos_dir.rglob("*.mp4")
    )

    if len(existing_video_files) == expected_video_count:
        if verbose:
            print("Local video cache already available.")
            print(f"Videos found: {len(existing_video_files):,}")
        return

    if verbose:
        print("Local video cache missing or incomplete.")
        print(f"Videos found locally: {len(existing_video_files):,}")
        print("Restoring videos...")

    local_archive_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    if drive_archive_path.exists():
        if verbose:
            print("Copying locally available dataset archive...")

        shutil.copy2(
            drive_archive_path,
            local_archive_path,
        )

    else:
        download_public_archive(
            download_url=NEXTQA_VIDEO_ARCHIVE_DOWNLOAD_URL,
            destination_path=local_archive_path,
            verbose=verbose,
        )

    if not local_archive_path.exists():
        raise FileNotFoundError(
            "Failed to obtain NExT-QA archive locally:\n"
            f"{local_archive_path}"
        )

    if verbose:
        print("Extracting or verifying video archive...")

    try:
        extract_nextqa_video_archive(
            combined_archive_path=local_archive_path,
            local_videos_dir=videos_dir,
            force_extract=True,
            verbose=verbose,
        )

    finally:
        if local_archive_path.exists():
            local_archive_path.unlink()

    restored_video_files = sorted(
        videos_dir.rglob("*.mp4")
    )

    if len(restored_video_files) != expected_video_count:
        raise ValueError(
            "NExT-QA video cache verification failed. "
            f"Expected {expected_video_count:,} videos, "
            f"found {len(restored_video_files):,}."
        )

    if verbose:
        print("Video cache restored.")
        print(f"Videos found: {len(restored_video_files):,}")
