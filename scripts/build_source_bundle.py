#!/usr/bin/env python3
"""Build a local candidate consumer archive without publishing a GitHub Release."""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

from source_bundle import build_source_bundle

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--package-id", required=True)
    parser.add_argument("--output", default="dist/candidates")
    args = parser.parse_args()

    matches = []
    for manifest_path in (ROOT / "packages").rglob("manifest.yaml"):
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        if manifest["package"]["id"] == args.package_id:
            matches.append((manifest_path, manifest))
    if len(matches) != 1:
        raise SystemExit(
            f"Expected exactly one package {args.package_id}; found {len(matches)}"
        )

    manifest_path, manifest = matches[0]
    package = manifest["package"]
    name = package["id"].replace(".", "-")
    output_dir = (ROOT / args.output).resolve()
    if ROOT not in output_dir.parents:
        raise SystemExit("Output must be a child of the repository root")
    output = output_dir / f"ca-package-{name}-v{package['version']}.zip"
    build_source_bundle(manifest_path.parent, manifest, output)
    print(f"Created candidate consumer package: {output}")
    print("This is a local candidate build, not a qualified release or product PASS.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
