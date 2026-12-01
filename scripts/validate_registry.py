#!/usr/bin/env python3
"""Validate CA Schemas package manifests, catalog consistency, and declared files."""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate as validate_openapi

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_SCHEMA = ROOT / "catalog" / "schema-package.schema.yaml"
CATALOG = ROOT / "catalog" / "index.yaml"


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def main() -> int:
    schema = load_yaml(MANIFEST_SCHEMA)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)

    catalog = load_yaml(CATALOG)
    if not isinstance(catalog, dict) or catalog.get("catalog_version") != 1:
        fail("catalog/index.yaml must declare catalog_version: 1")
    catalog_schema = load_yaml(ROOT / "catalog" / "catalog.schema.yaml")
    Draft202012Validator.check_schema(catalog_schema)
    catalog_errors = list(Draft202012Validator(catalog_schema).iter_errors(catalog))
    if catalog_errors:
        fail("catalog/index.yaml: " + "; ".join(error.message for error in catalog_errors))
    entries = catalog.get("packages", [])
    if not isinstance(entries, list):
        fail("catalog packages must be a list")

    manifests = sorted((ROOT / "packages").rglob("manifest.yaml"))
    by_id = {}
    for manifest_path in manifests:
        data = load_yaml(manifest_path)
        errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
        if errors:
            detail = "; ".join(
                f"{'/'.join(map(str, error.path)) or '<root>'}: {error.message}"
                for error in errors
            )
            fail(f"{manifest_path.relative_to(ROOT)}: {detail}")

        package = data["package"]
        package_id = package["id"]
        if package_id in by_id:
            fail(f"duplicate package id: {package_id}")
        by_id[package_id] = (manifest_path, data)

        if package["status"] in ("draft", "candidate") and data["release"]["status"] == "released":
            fail(f"{package_id}: candidate/draft package cannot have release.status: released")
        if data["contract"]["kind"] in ("openapi", "openapi-bundle") and not data["contract"].get("openapi_versions"):
            fail(f"{package_id}: OpenAPI package must declare contract.openapi_versions")

        package_root = manifest_path.parent.resolve()
        for item in data["files"]:
            candidate = (package_root / item["path"]).resolve()
            if package_root not in candidate.parents:
                fail(f"{package_id}: file path escapes package root: {item['path']}")
            if not candidate.is_file():
                fail(f"{package_id}: declared file does not exist: {item['path']}")
            raw = candidate.read_bytes()
            if item.get("sha256") and hashlib.sha256(raw).hexdigest() != item["sha256"]:
                fail(f"{package_id}: SHA-256 mismatch for {item['path']}")
            try:
                document = yaml.safe_load(raw.decode("utf-8"))
            except Exception as exc:
                fail(f"{package_id}: invalid YAML in {item['path']}: {exc}")
            if item["document_kind"] == "openapi":
                version = document.get("openapi") if isinstance(document, dict) else None
                if not isinstance(version, str) or not (version.startswith("3.0.") or version.startswith("3.1.")):
                    fail(f"{package_id}: {item['path']} does not declare supported OpenAPI 3.0.x or 3.1.x")
                try:
                    validate_openapi(document)
                except Exception as exc:
                    fail(f"{package_id}: OpenAPI {version} validation failed for {item['path']}: {exc}")

        source_lock = data["source"].get("lock_file")
        if source_lock:
            lock_path = (package_root / source_lock).resolve()
            if package_root not in lock_path.parents or not lock_path.is_file():
                fail(f"{package_id}: missing or unsafe source lock: {source_lock}")
            lock = load_yaml(lock_path)
            if lock.get("package", {}).get("id") != package_id:
                fail(f"{package_id}: Source Lock package ID mismatch")
            if lock.get("package", {}).get("version") != package["version"]:
                fail(f"{package_id}: Source Lock package version mismatch")

        publication = data["publication"]
        for notice in publication.get("notices", []):
            notice_path = (ROOT / notice).resolve()
            if ROOT not in notice_path.parents or not notice_path.is_file():
                fail(f"{package_id}: missing or unsafe notice path: {notice}")

        if publication["release_enabled"]:
            if package["status"] != "released":
                fail(f"{package_id}: release enabled but package status is not released")
            if publication["rights_status"] != "approved":
                fail(f"{package_id}: release enabled without approved rights")
            if data["validation"]["status"] != "passed":
                fail(f"{package_id}: release enabled without passing validation")
            if data["release"]["status"] != "released":
                fail(f"{package_id}: release enabled but release.status is not released")
            if not publication.get("license"):
                fail(f"{package_id}: release enabled without explicit license / permission metadata")
            if not data["files"]:
                fail(f"{package_id}: release enabled with an empty package")
            if any(not item.get("sha256") for item in data["files"]):
                fail(f"{package_id}: every released file must declare SHA-256")

    catalog_ids = set()
    for entry in entries:
        package_id = entry.get("id")
        if package_id in catalog_ids:
            fail(f"duplicate catalog entry: {package_id}")
        catalog_ids.add(package_id)
        if package_id not in by_id:
            fail(f"catalog entry has no manifest: {package_id}")
        manifest_path, manifest = by_id[package_id]
        expected_path = str(manifest_path.relative_to(ROOT)).replace("\\", "/")
        if entry.get("manifest") != expected_path:
            fail(f"{package_id}: catalog manifest path mismatch")
        if entry.get("version") != manifest["package"]["version"]:
            fail(f"{package_id}: catalog version mismatch")
        if entry.get("status") != manifest["package"]["status"]:
            fail(f"{package_id}: catalog status mismatch")
        if entry.get("audience") != manifest["publication"]["audience"]:
            fail(f"{package_id}: catalog audience mismatch")
        if entry.get("public_release_enabled") != manifest["publication"]["release_enabled"]:
            fail(f"{package_id}: catalog release eligibility mismatch")

    if catalog_ids != set(by_id):
        fail(f"catalog/manifest ID mismatch: catalog={sorted(catalog_ids)}, manifests={sorted(by_id)}")

    print(f"PASS: {len(by_id)} package manifest(s), catalog consistency, source locks, and declared files")
    print("NOTE: package-specific OpenAPI dialect validation and product acceptance are separate gates.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
