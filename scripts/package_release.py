#!/usr/bin/env python3
"""Build a versioned ZIP for one explicitly eligible package release tag."""

from __future__ import annotations

import argparse
import hashlib
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--tag", required=True)
    parser.add_argument("--output", default="dist")
    args = parser.parse_args()

    matches = []
    for manifest_path in (ROOT / "packages").rglob("manifest.yaml"):
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        if manifest["release"]["tag"] == args.tag:
            matches.append((manifest_path, manifest))

    if len(matches) != 1:
        raise SystemExit(f"Expected exactly one package for tag {args.tag}; found {len(matches)}")

    manifest_path, manifest = matches[0]
    package = manifest["package"]
    publication = manifest["publication"]
    if package["status"] != "released":
        raise SystemExit("Refusing release: package.status is not released")
    if not publication["release_enabled"] or publication["rights_status"] != "approved":
        raise SystemExit("Refusing release: public release is disabled or rights are not approved")
    if manifest["validation"]["status"] != "passed" or manifest["release"]["status"] != "released":
        raise SystemExit("Refusing release: validation or release status is not passed/released")
    if not publication.get("license"):
        raise SystemExit("Refusing release: explicit license / redistribution permission is missing")
    if not manifest["files"]:
        raise SystemExit("Refusing release: package has no schema files")

    package_root = manifest_path.parent
    output = (ROOT / args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    safe_id = package["id"].replace(".", "-")
    archive = output / f"{safe_id}-v{package['version']}.zip"

    include_paths = [
        (manifest_path, "manifest.yaml"),
        (package_root / manifest["source"]["lock_file"], "source.lock.yaml"),
    ]
    for notice in publication.get("notices", []):
        notice_path = (ROOT / notice).resolve()
        if ROOT not in notice_path.parents or not notice_path.is_file():
            raise SystemExit(f"Missing or unsafe required notice: {notice}")
        include_paths.append((notice_path, f"notices/{notice_path.name}"))
    for item in manifest["files"]:
        path = (package_root / item["path"]).resolve()
        if package_root.resolve() not in path.parents or not path.is_file():
            raise SystemExit(f"Invalid package file path: {item['path']}")
        if item.get("sha256") and hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
            raise SystemExit(f"SHA-256 mismatch: {item['path']}")
        include_paths.append((path, item["path"]))

    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path, archive_name in include_paths:
            zf.write(path, archive_name)

    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum = output / f"{archive.name}.sha256"
    checksum.write_text(f"{digest}  {archive.name}\n", encoding="utf-8")
    print(f"Created {archive}")
    print(f"SHA-256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
