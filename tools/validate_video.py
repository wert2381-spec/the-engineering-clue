#!/usr/bin/env python3
"""TEC Production Validation Toolkit v0.1."""

import argparse
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys

from fractions import Fraction
from pathlib import Path


VERSION = "0.1.0"

SPECIFICATIONS = {
    "width": 1080,
    "height": 1920,
    "fps": 30,
    "video_codec": "h264",
    "pixel_format": "yuv420p",
    "audio_codec": "aac",
    "sample_rate": 48000,
    "recommended_duration_min": 35,
    "recommended_duration_max": 40,
}


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def inspect_video(file_path):
    command = [
        "ffprobe",
        "-v", "error",
        "-show_format",
        "-show_streams",
        "-of", "json",
        str(file_path),
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True,
    )

    return json.loads(result.stdout)


def decode_video(file_path):
    command = [
        "ffmpeg",
        "-nostdin",
        "-v", "error",
        "-xerror",
        "-i", str(file_path),
        "-map", "0:v:0",
        "-map", "0:a:0",
        "-f", "null",
        "-",
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
    )

    return {
        "passed": (
            result.returncode == 0
            and not result.stderr.strip()
        ),
        "errors": result.stderr.strip(),
    }


def validate_video(file_path, expected_hash, expected_size):
    file_path = Path(file_path).resolve()

    if not file_path.is_file():
        raise FileNotFoundError(file_path)

    actual_hash = calculate_sha256(file_path)
    actual_size = file_path.stat().st_size

    metadata = inspect_video(file_path)

    video = next(
        (
            stream for stream in metadata["streams"]
            if stream.get("codec_type") == "video"
        ),
        {},
    )

    audio = next(
        (
            stream for stream in metadata["streams"]
            if stream.get("codec_type") == "audio"
        ),
        {},
    )

    try:
        fps = float(
            Fraction(video.get("avg_frame_rate", "0"))
        )
    except (ValueError, ZeroDivisionError):
        fps = 0.0

    duration = float(
        metadata["format"].get("duration", 0)
    )

    actual = {
        "filename": file_path.name,
        "size_bytes": actual_size,
        "sha256": actual_hash,
        "width": video.get("width"),
        "height": video.get("height"),
        "fps": fps,
        "video_codec": video.get("codec_name"),
        "pixel_format": video.get("pix_fmt"),
        "audio_codec": audio.get("codec_name"),
        "sample_rate": int(
            audio.get("sample_rate", 0)
        ),
        "duration_seconds": duration,
    }

    decode_result = decode_video(file_path)

    checks = {
        "file_integrity": (
            actual_hash.lower()
            == expected_hash.lower()
        ),
        "file_size": actual_size == expected_size,
        "mp4_extension": (
            file_path.suffix.lower() == ".mp4"
        ),
        "mp4_container": (
            "mp4" in metadata["format"]
            .get("format_name", "").split(",")
        ),
        "resolution": (
            actual["width"] == SPECIFICATIONS["width"]
            and actual["height"] == SPECIFICATIONS["height"]
        ),
        "frame_rate": math.isclose(
            fps,
            SPECIFICATIONS["fps"],
            rel_tol=0,
            abs_tol=0.001,
        ),
        "video_codec": (
            actual["video_codec"]
            == SPECIFICATIONS["video_codec"]
        ),
        "pixel_format": (
            actual["pixel_format"]
            == SPECIFICATIONS["pixel_format"]
        ),
        "audio_codec": (
            actual["audio_codec"]
            == SPECIFICATIONS["audio_codec"]
        ),
        "sample_rate": (
            actual["sample_rate"]
            == SPECIFICATIONS["sample_rate"]
        ),
        "valid_duration": (
            math.isfinite(duration) and duration > 0
        ),
        "decoding": decode_result["passed"],
    }

    warnings = []

    if not (
        SPECIFICATIONS["recommended_duration_min"]
        <= duration
        <= SPECIFICATIONS["recommended_duration_max"]
    ):
        warnings.append(
            "Duration is outside the recommended "
            "35-40 second range."
        )

    passed = all(checks.values())

    return {
        "tool": "TEC Production Validation Toolkit",
        "version": VERSION,
        "technical_status": "PASS" if passed else "FAIL",
        "passed_checks": sum(checks.values()),
        "total_checks": len(checks),
        "expected": {
            "sha256": expected_hash,
            "size_bytes": expected_size,
        },
        "actual": actual,
        "checks": checks,
        "warnings": warnings,
        "decoding_errors": decode_result["errors"],
        "human_quality_review_required": True,
        "publishing_authorization_granted": False,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Validate TEC production video files."
    )

    parser.add_argument(
        "video",
        help="Path to the final MP4 file",
    )

    parser.add_argument(
        "--sha256",
        required=True,
        help="Approved SHA-256 checksum",
    )

    parser.add_argument(
        "--size",
        type=int,
        required=True,
        help="Approved file size in bytes",
    )

    parser.add_argument(
        "--report",
        help="Optional JSON report output path",
    )

    args = parser.parse_args()

    if not re.fullmatch(r"[0-9a-fA-F]{64}", args.sha256):
        parser.error("SHA-256 must contain 64 hexadecimal characters.")

    if args.size <= 0:
        parser.error("File size must be positive.")

    for dependency in ("ffmpeg", "ffprobe"):
        if not shutil.which(dependency):
            parser.error(f"{dependency} was not found in PATH.")

    try:
        if args.report:
            report_path = Path(args.report).resolve()

            if report_path.exists():
                raise FileExistsError(
                    "Report already exists. "
                    "Choose a new output filename."
                )

        report = validate_video(
            args.video,
            args.sha256,
            args.size,
        )

        output = json.dumps(
            report,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        )

        if args.report:
            with open(report_path, "x", encoding="utf-8") as file:
                file.write(output + "\n")

        print(output)

        return (
            0 if report["technical_status"] == "PASS"
            else 1
        )

    except (
        OSError,
        ValueError,
        KeyError,
        subprocess.SubprocessError,
    ) as error:
        print(
            json.dumps({
                "technical_status": "ERROR",
                "error": str(error),
            }),
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    sys.exit(main())
