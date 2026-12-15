#!/usr/bin/env python3
"""Metadata-only tests: no large file payload is created or read."""

import io
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_large_files as guard


class LargeFileGuardTests(unittest.TestCase):
    def test_limit_boundary(self) -> None:
        errors: list[str] = []
        guard.report_large("test", "at-limit.bin", guard.LIMIT_BYTES, errors)
        self.assertEqual(errors, [])
        guard.report_large("test", "over-limit.bin", guard.LIMIT_BYTES + 1, errors)
        self.assertEqual(len(errors), 1)

    def test_working_tree_uses_stat_not_contents(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "small.txt"
            target.write_text("small", encoding="utf-8")
            errors: list[str] = []
            with patch.object(guard, "ROOT", Path(directory)), patch.object(
                guard, "working_tree_files", return_value=["small.txt", "already-deleted.bin"]
            ):
                guard.inspect_working_tree(errors)
            self.assertEqual(errors, [])

    def test_staged_blob_rejected_by_metadata(self) -> None:
        errors: list[str] = []
        with patch.object(guard, "staged_blobs", return_value={"a" * 40: "大文件.bin"}), patch.object(
            guard, "object_sizes", return_value=[("a" * 40, "blob", guard.LIMIT_BYTES + 1)]
        ):
            guard.inspect_staged(errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("大文件.bin", errors[0])

    def test_push_ref_order_and_deleted_ref(self) -> None:
        oid = "a" * 40
        zeros = "0" * 40
        metadata = (
            f"refs/heads/main {oid} refs/heads/main {zeros}\n"
            f"(delete) {zeros} refs/heads/old {oid}\n"
        )
        with patch("sys.stdin", io.StringIO(metadata)), patch.object(
            guard, "git", return_value=f"{oid} assets/model.bin\n"
        ) as git:
            self.assertEqual(guard.pushed_object_paths(), [(oid, "assets/model.bin")])
            git.assert_called_once_with("rev-list", "--objects", oid)

    def test_push_blocks_large_blob_not_tree(self) -> None:
        errors: list[str] = []
        with patch.object(
            guard, "pushed_object_paths", return_value=[("a", "asset.bin"), ("b", "folder")]
        ), patch.object(
            guard,
            "object_sizes",
            return_value=[("a", "blob", guard.LIMIT_BYTES + 1), ("b", "tree", guard.LIMIT_BYTES + 1)],
        ):
            guard.inspect_push(errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("asset.bin", errors[0])

    def test_batch_check_requests_only_metadata(self) -> None:
        response = subprocess.CompletedProcess(
            args=[], returncode=0, stdout="abc blob 5\n", stderr=""
        )
        with patch("subprocess.run", return_value=response) as run:
            self.assertEqual(guard.object_sizes(["abc", "abc"]), [("abc", "blob", 5)])
            args, kwargs = run.call_args
            self.assertIn("--batch-check=%(objectname) %(objecttype) %(objectsize)", args[0])
            self.assertEqual(kwargs["input"], "abc\n")

    def test_batch_check_raises_on_missing_object(self) -> None:
        response = subprocess.CompletedProcess(
            args=[], returncode=0, stdout="deadbeef missing\n", stderr=""
        )
        with patch("subprocess.run", return_value=response):
            with self.assertRaises(RuntimeError):
                guard.object_sizes(["deadbeef"])


if __name__ == "__main__":
    unittest.main()
