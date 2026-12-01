#!/usr/bin/env python3
"""Build the static CA Schemas Portal and its catalog JSON."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="dist/site")
    args = parser.parse_args()

    output = (ROOT / args.output).resolve()
    if output == ROOT or ROOT not in output.parents:
        raise SystemExit("Output must be a child of the repository root")
    if output.exists():
        shutil.rmtree(output)
    shutil.copytree(ROOT / "portal", output)

    catalog = yaml.safe_load((ROOT / "catalog/index.yaml").read_text(encoding="utf-8"))
    packages = []
    for entry in catalog.get("packages", []):
        manifest_path = ROOT / entry["manifest"]
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        if not manifest["publication"]["portal_visible"]:
            continue
        packages.append({
            "id": manifest["package"]["id"],
            "name": manifest["package"]["name"],
            "summary": manifest["package"]["summary"],
            "version": manifest["package"]["version"],
            "status": manifest["package"]["status"],
            "audience": manifest["publication"]["audience"],
            "releaseEnabled": manifest["publication"]["release_enabled"],
            "rightsStatus": manifest["publication"]["rights_status"],
            "contractKind": manifest["contract"]["kind"],
            "openapiVersions": manifest["contract"].get("openapi_versions", []),
            "specifications": manifest["contract"].get("specifications", []),
            "releaseTag": manifest["release"]["tag"],
        })

    (output / "catalog.json").write_text(
        json.dumps({"name": "CA Schemas", "packages": packages}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Built portal at {output} with {len(packages)} visible package(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
