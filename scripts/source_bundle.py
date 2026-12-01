#!/usr/bin/env python3
"""Build deterministic CA OpenAPI Source Bundle v1 archives."""

from __future__ import annotations

import stat
import zipfile
from pathlib import Path, PurePosixPath

import yaml


def _safe_archive_path(value: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError(f"invalid package-relative path: {value!r}")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError(f"unsafe package-relative path: {value!r}")
    return path.as_posix()


def build_source_bundle(package_root: Path, manifest: dict, output: Path) -> Path:
    """Write a ZIP containing only source.lock.yaml and the original source files.

    The Registry manifest is deliberately not embedded: it is Registry metadata,
    not a Compiler Interface Package manifest or a Source Bundle consumer DTO.
    """
    if manifest.get("contract", {}).get("kind") != "openapi-bundle":
        raise ValueError(
            "no Source Bundle v1 builder is registered for this contract.kind"
        )

    lock_relative = _safe_archive_path(manifest.get("source", {}).get("lock_file", ""))
    lock_path = (package_root / lock_relative).resolve()
    root = package_root.resolve()
    if root not in lock_path.parents or not lock_path.is_file():
        raise ValueError("missing or unsafe Source Lock")

    entries: dict[str, bytes] = {lock_relative: lock_path.read_bytes()}
    for item in manifest.get("files", []):
        relative = _safe_archive_path(item.get("path", ""))
        path = (package_root / relative).resolve()
        if root not in path.parents or not path.is_file():
            raise ValueError(f"missing or unsafe source file: {relative}")
        if relative in entries:
            raise ValueError(f"duplicate Source Bundle entry: {relative}")
        entries[relative] = path.read_bytes()

    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(
        output, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=9
    ) as archive:
        archive.comment = b""
        for name in sorted(entries):
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            info.extra = b""
            info.comment = b""
            info.flag_bits = 0
            archive.writestr(
                info, entries[name], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9
            )
    return output
