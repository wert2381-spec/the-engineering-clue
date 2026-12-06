"""Automated tests for TEC Production Validation Toolkit."""

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

from pathlib import Path

from tools.validate_video import (
    calculate_sha256,
    validate_video,
)


ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "tools" / "validate_video.py"


class TestFileIntegrity(unittest.TestCase):

    def test_known_sha256(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"
            path.write_bytes(b"abc")

            expected = (
                "ba7816bf8f01cfea414140de5dae2223"
                "b00361a396177a9cb410ff61f20015ad"
            )

            self.assertEqual(
                calculate_sha256(path),
                expected,
            )

    def test_modified_file_changes_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.txt"

            path.write_bytes(b"original")
            original_hash = calculate_sha256(path)

            path.write_bytes(b"modified")
            modified_hash = calculate_sha256(path)

            self.assertNotEqual(
                original_hash,
                modified_hash,
            )

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.mp4"

            with self.assertRaises(FileNotFoundError):
                calculate_sha256(path)


class TestVideoValidation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        for dependency in ("ffmpeg", "ffprobe"):
            if not shutil.which(dependency):
                raise RuntimeError(
                    f"Required dependency missing: {dependency}"
                )

        cls.directory = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.directory.cleanup)

        cls.root = Path(cls.directory.name)
        cls.video = cls.root / "test_video.mp4"
        cls.invalid_video = cls.root / "invalid_video.mp4"

        cls.create_video(
            cls.video,
            resolution="1080x1920",
            fps=30,
        )

        cls.create_video(
            cls.invalid_video,
            resolution="720x1280",
            fps=24,
        )

        cls.sha256 = hashlib.sha256(
            cls.video.read_bytes()
        ).hexdigest()

        cls.size = cls.video.stat().st_size

    @staticmethod
    def create_video(path, resolution, fps):
        command = [
            "ffmpeg",
            "-nostdin",
            "-y",
            "-v", "error",
            "-f", "lavfi",
            "-i", f"color=c=black:s={resolution}:r={fps}",
            "-f", "lavfi",
            "-i", "sine=frequency=440:sample_rate=48000",
            "-t", "1",
            "-c:v", "libx264",
            "-preset", "ultrafast",
            "-threads", "2",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac",
            "-ar", "48000",
            "-movflags", "+faststart",
            str(path),
        ]

        subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
        )

    def test_valid_video(self):
        report = validate_video(
            self.video,
            self.sha256,
            self.size,
        )

        self.assertEqual(
            report["technical_status"],
            "PASS",
        )

        self.assertTrue(
            all(report["checks"].values())
        )

    def test_incorrect_sha256(self):
        report = validate_video(
            self.video,
            "0" * 64,
            self.size,
        )

        self.assertEqual(
            report["technical_status"],
            "FAIL",
        )

        self.assertFalse(
            report["checks"]["file_integrity"]
        )

    def test_incorrect_file_size(self):
        report = validate_video(
            self.video,
            self.sha256,
            self.size + 1,
        )

        self.assertEqual(
            report["technical_status"],
            "FAIL",
        )

        self.assertFalse(
            report["checks"]["file_size"]
        )

    def test_invalid_resolution_and_fps(self):
        report = validate_video(
            self.invalid_video,
            calculate_sha256(self.invalid_video),
            self.invalid_video.stat().st_size,
        )

        self.assertEqual(
            report["technical_status"],
            "FAIL",
        )

        self.assertFalse(
            report["checks"]["resolution"]
        )

        self.assertFalse(
            report["checks"]["frame_rate"]
        )

    def test_duration_warning(self):
        report = validate_video(
            self.video,
            self.sha256,
            self.size,
        )

        self.assertTrue(report["warnings"])

        self.assertEqual(
            report["technical_status"],
            "PASS",
        )

    def test_human_approval_boundary(self):
        report = validate_video(
            self.video,
            self.sha256,
            self.size,
        )

        self.assertTrue(
            report["human_quality_review_required"]
        )

        self.assertFalse(
            report["publishing_authorization_granted"]
        )

    def test_cli_json_report(self):
        with tempfile.TemporaryDirectory() as directory:
            report_path = Path(directory) / "report.json"

            result = subprocess.run(
                [
                    sys.executable,
                    str(VALIDATOR),
                    str(self.video),
                    "--sha256", self.sha256,
                    "--size", str(self.size),
                    "--report", str(report_path),
                ],
                capture_output=True,
                text=True,
            )

            self.assertEqual(
                result.returncode,
                0,
                result.stderr,
            )

            self.assertTrue(report_path.is_file())

            report = json.loads(
                report_path.read_text(encoding="utf-8")
            )

            self.assertEqual(
                report["technical_status"],
                "PASS",
            )

    def test_cli_invalid_hash_exit_code(self):
        result = subprocess.run(
            [
                sys.executable,
                str(VALIDATOR),
                str(self.video),
                "--sha256", "0" * 64,
                "--size", str(self.size),
            ],
            capture_output=True,
            text=True,
        )

        self.assertEqual(result.returncode, 1)

    def test_report_overwrite_protection(self):
        with tempfile.TemporaryDirectory() as directory:
            report_path = Path(directory) / "report.json"
            report_path.write_text(
                "original",
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    sys.executable,
                    str(VALIDATOR),
                    str(self.video),
                    "--sha256", self.sha256,
                    "--size", str(self.size),
                    "--report", str(report_path),
                ],
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 2)

            self.assertEqual(
                report_path.read_text(encoding="utf-8"),
                "original",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
