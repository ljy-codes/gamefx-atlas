#!/usr/bin/env python3
"""Reject files larger than 300 MiB using metadata only."""

from __future__ import annotations

import argparse
import os
import stat
import subprocess
import sys
from pathlib import Path
from typing import Iterable

LIMIT_BYTES = 314_572_800
ROOT = Path(__file__).resolve().parents[1]


def git(*args: str, input_text: str | None = None) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=ROOT,
        input=input_text,
        text=True,
        encoding="utf-8",
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode != 0:
        detail = result.stderr.strip() or f"git {' '.join(args)} failed"
        raise RuntimeError(detail)
    return result.stdout


def report_large(label: str, path: str, size: int, errors: list[str]) -> None:
    if size > LIMIT_BYTES:
        message = f"{label}: {path} ({size:,} bytes) exceeds {LIMIT_BYTES:,} bytes."
        errors.append(message)


def working_tree_files() -> list[str]:
    output = git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
    return [os.fsdecode(item) for item in output.split("\0") if item]


def inspect_working_tree(errors: list[str]) -> None:
    for relative_path in working_tree_files():
        target = ROOT / relative_path
        try:
            metadata = target.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISREG(metadata.st_mode):
            report_large("Working tree", relative_path, metadata.st_size, errors)


def staged_blobs() -> dict[str, str]:
    output = git("ls-files", "--stage", "-z")
    blobs: dict[str, str] = {}
    for record in output.split("\0"):
        if not record:
            continue
        header, relative_path = record.split("\t", 1)
        _mode, oid, _stage = header.split()
        blobs[oid] = os.fsdecode(relative_path)
    return blobs


def object_sizes(object_ids: Iterable[str]) -> list[tuple[str, str, int]]:
    unique_ids = list(dict.fromkeys(object_ids))
    if not unique_ids:
        return []
    output = git(
        "cat-file",
        "--batch-check=%(objectname) %(objecttype) %(objectsize)",
        input_text="".join(f"{oid}\n" for oid in unique_ids),
    )
    rows: list[tuple[str, str, int]] = []
    for line in output.splitlines():
        parts = line.split()
        if len(parts) != 3:
            raise RuntimeError(f"Unexpected git cat-file metadata response: {line}")
        oid, object_type, size_text = parts
        rows.append((oid, object_type, int(size_text)))
    return rows


def inspect_staged(errors: list[str]) -> None:
    paths_by_oid = staged_blobs()
    for oid, object_type, size in object_sizes(paths_by_oid):
        if object_type == "blob":
            report_large("Staged blob", paths_by_oid.get(oid, oid), size, errors)


def pushed_object_paths() -> list[tuple[str, str]]:
    """Read pre-push ref metadata and enumerate reachable object names only."""
    paths: list[tuple[str, str]] = []
    for line in sys.stdin:
        fields = line.split()
        if len(fields) != 4:
            continue
        _local_ref, local_oid, _remote_ref, _remote_oid = fields
        if not local_oid or set(local_oid) == {"0"}:
            continue
        output = git("rev-list", "--objects", local_oid)
        for entry in output.splitlines():
            oid, separator, name = entry.partition(" ")
            if oid:
                paths.append((oid, name if separator else oid))
    return paths


def inspect_push(errors: list[str]) -> None:
    object_paths = pushed_object_paths()
    path_by_oid: dict[str, str] = {}
    for oid, path in object_paths:
        path_by_oid.setdefault(oid, path)
    for oid, object_type, size in object_sizes(path_by_oid):
        if object_type == "blob":
            report_large("Pushed blob", path_by_oid.get(oid, oid), size, errors)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--working-tree", action="store_true")
    parser.add_argument("--staged", action="store_true")
    parser.add_argument("--push", action="store_true", help="read pushed refs from stdin")
    options = parser.parse_args()

    if not (options.working_tree or options.staged or options.push):
        parser.error("select at least one of --working-tree, --staged, or --push")

    errors: list[str] = []
    try:
        if options.working_tree:
            inspect_working_tree(errors)
        if options.staged:
            inspect_staged(errors)
        if options.push:
            inspect_push(errors)
    except (RuntimeError, ValueError) as exc:
        print(f"Large-file guard failed: {exc}", file=sys.stderr)
        return 2

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        print("Large files are blocked. Remove or externally link them before commit/push.", file=sys.stderr)
        return 1

    print("Large-file check passed (metadata only; limit: 300 MiB).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
