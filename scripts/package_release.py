#!/usr/bin/env python3
"""Build one explicitly eligible immutable CA OpenAPI Source Bundle release."""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

from source_bundle import build_source_bundle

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
        raise SystemExit(
            f"Expected exactly one package for tag {args.tag}; found {len(matches)}"
        )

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
        raise SystemExit("Refusing release: explicit license / permission metadata is missing")
    if not manifest["files"]:
        raise SystemExit("Refusing release: package has no schema files")
    if manifest["contract"]["kind"] != "openapi-bundle":
        raise SystemExit(
            "Refusing release: no consumer packaging contract is registered for this package kind"
        )

    output_dir = (ROOT / args.output).resolve()
    if ROOT not in output_dir.parents:
        raise SystemExit("Output must be a child of the repository root")
    name = package["id"].replace(".", "-")
    archive = output_dir / f"source-bundle-{name}-v{package['version']}.zip"
    build_source_bundle(manifest_path.parent, manifest, archive)
    print(f"Created {archive}")
    print("The archive contains source.lock.yaml and original source files only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
