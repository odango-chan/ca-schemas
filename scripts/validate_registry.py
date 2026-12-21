#!/usr/bin/env python3
"""Validate CA Schemas Registry metadata and CA Source Bundle v1 payloads."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from openapi_spec_validator import validate as validate_openapi
from rights import rights_clearance

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_SCHEMA = ROOT / "catalog" / "schema-package.schema.yaml"
SOURCE_BUNDLE_LOCK_SCHEMA = ROOT / "contracts" / "source-bundle-lock.schema.yaml"
PACKAGE_ARTIFACT_LOCK_SCHEMA = ROOT / "contracts" / "package-artifact-lock.schema.yaml"
CATALOG = ROOT / "catalog" / "index.yaml"


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as stream:
        return yaml.safe_load(stream)


def fail(message: str) -> None:
    raise SystemExit(f"ERROR: {message}")


def git_blob_sha1(raw: bytes) -> str:
    header = b"blob " + str(len(raw)).encode("ascii") + b"\0"
    return hashlib.sha1(header + raw).hexdigest()


def main(argv: list[str] | None = None) -> int:

    import sys as _sys

    _argv = list(_sys.argv[1:] if argv is None else argv)
    # Unknown options are rejected: a typo such as --require-resoluton would otherwise be
    # ignored and the run would fall back to string-only checking while still exiting 0.
    _known = {
        "--source-root",
        "--require-resolution",
        "--capability-contracts",
        "--allow-historical-contracts",
    }

    # A single-dash typo (`-capability-contracts`) is not a known option and must not be ignored:
    # ignoring it would leave the gate unmeasured while the run went green.
    for _token in _argv:
        if _token.startswith("-") and not _token.startswith("--"):
            fail(f"unknown option {_token!r}: long options use two dashes")
    _unknown = [a for a in _argv if a.startswith("--") and a not in _known]
    if _unknown:
        raise SystemExit(
            "unknown option(s): " + ", ".join(_unknown) + "; known: " + ", ".join(sorted(_known))
        )
    source_root = None
    if "--source-root" in _argv:
        _index = _argv.index("--source-root")
        if _index + 1 >= len(_argv):
            raise SystemExit("--source-root requires a path")
        source_root = _argv[_index + 1]
    require_resolution = "--require-resolution" in _argv
    # A flag named without a value must not degrade to `None`, because `None` means "not supplied"
    # and would leave the gate green on what is really a truncated invocation.
    capability_contracts = None
    capability_contracts_error = None
    allow_historical_contracts = "--allow-historical-contracts" in _argv
    if "--capability-contracts" in _argv:
        _cc_index = _argv.index("--capability-contracts")
        if _cc_index + 1 < len(_argv):
            capability_contracts = _argv[_cc_index + 1]
        else:
            capability_contracts_error = "--capability-contracts was named without a path"
    if require_resolution and source_root is None:
        raise SystemExit(
            "--require-resolution needs --source-root: refusing to report a pass without "
            "resolving standardRef pointers"
        )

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
        manifest_paths = set()
        for item in data["files"]:
            relative = item["path"]
            if "\\" in relative or relative.startswith("/"):
                fail(f"{package_id}: invalid package-relative path: {relative}")
            candidate = (package_root / relative).resolve()
            if package_root not in candidate.parents:
                fail(f"{package_id}: file path escapes package root: {relative}")
            if not candidate.is_file():
                fail(f"{package_id}: declared file does not exist: {relative}")
            if relative in manifest_paths:
                fail(f"{package_id}: duplicate declared file path: {relative}")
            manifest_paths.add(relative)
            raw = candidate.read_bytes()
            if item.get("sha256") and hashlib.sha256(raw).hexdigest() != item["sha256"]:
                fail(f"{package_id}: SHA-256 mismatch for {relative}")
            try:
                document = yaml.safe_load(raw.decode("utf-8"))
            except Exception as exc:
                fail(f"{package_id}: invalid YAML in {relative}: {exc}")
            if item["document_kind"] == "json-data":
                try:
                    json.loads(raw.decode("utf-8"))
                except Exception as exc:
                    fail(f"{package_id}: invalid JSON in {relative}: {exc}")
            if item["document_kind"] == "json-schema":
                try:
                    Draft202012Validator.check_schema(document)
                except Exception as exc:
                    fail(f"{package_id}: invalid JSON Schema in {relative}: {exc}")
            if item["document_kind"] == "openapi":
                version = document.get("openapi") if isinstance(document, dict) else None
                if not isinstance(version, str) or not (
                    version.startswith("3.0.") or version.startswith("3.1.")
                ):
                    fail(f"{package_id}: {relative} does not declare supported OpenAPI 3.0.x or 3.1.x")
                # A Source Bundle retains complete original documents but locks only
                # selected roots. Full-document validation here would eagerly resolve
                # unselected operations' external refs, contrary to SR-031. Its
                # selected-root closure is checked by the package-specific auditor;
                # OAS3 dialect Link/Validate remains a separate acceptance gate.
                if data["contract"]["kind"] != "openapi-bundle":
                    try:
                        validate_openapi(document, base_uri=candidate.as_uri())
                    except Exception as exc:
                        fail(f"{package_id}: OpenAPI {version} validation failed for {relative}: {exc}")

        source_lock = data["source"].get("lock_file")
        if source_lock:
            if "\\" in source_lock or source_lock.startswith("/"):
                fail(f"{package_id}: invalid Source Lock path: {source_lock}")
            lock_path = (package_root / source_lock).resolve()
            if package_root not in lock_path.parents or not lock_path.is_file():
                fail(f"{package_id}: missing or unsafe source lock: {source_lock}")
            lock = load_yaml(lock_path)

            lock_schema_rel = data["source"].get("lock_schema")
            if not lock_schema_rel:
                lock_schema_rel = (
                    "contracts/source-bundle-lock.schema.yaml"
                    if data["contract"]["kind"] == "openapi-bundle"
                    else "contracts/package-artifact-lock.schema.yaml"
                )
            if "\\" in lock_schema_rel or lock_schema_rel.startswith("/"):
                fail(f"{package_id}: invalid Source Lock schema path: {lock_schema_rel}")
            lock_schema_path = (ROOT / lock_schema_rel).resolve()
            if ROOT not in lock_schema_path.parents or not lock_schema_path.is_file():
                fail(f"{package_id}: missing or unsafe Source Lock schema: {lock_schema_rel}")
            lock_schema = load_yaml(lock_schema_path)
            Draft202012Validator.check_schema(lock_schema)
            lock_validator = Draft202012Validator(lock_schema)
            lock_errors = list(lock_validator.iter_errors(lock))
            if lock_errors:
                detail = "; ".join(
                    f"{'/'.join(map(str, error.path)) or '<root>'}: {error.message}"
                    for error in lock_errors
                )
                fail(f"{package_id}: Source Lock schema: {detail}")

            is_openapi_bundle = data["contract"]["kind"] == "openapi-bundle"
            if is_openapi_bundle:
                lock_package = lock.get("bundle", {})
                lock_files = {item["path"]: item for item in lock["files"]}
            else:
                lock_package = lock.get("package", {})
                if lock_package.get("kind") != data["contract"]["kind"]:
                    fail(f"{package_id}: Source Lock package kind mismatch")
                lock_files = {item["path"]: item for item in lock["files"]}

            if lock_package.get("id") != package_id:
                fail(f"{package_id}: Source Lock package ID mismatch")
            if lock_package.get("version") != package["version"]:
                fail(f"{package_id}: Source Lock package version mismatch")
            if set(lock_files) != manifest_paths:
                fail(
                    f"{package_id}: Source Lock / Registry file set mismatch: "
                    f"lock={sorted(lock_files)}, manifest={sorted(manifest_paths)}"
                )
            for relative, item in lock_files.items():
                path = (package_root / relative).resolve()
                raw = path.read_bytes()
                if len(raw) != item["byte_length"]:
                    fail(f"{package_id}: byte length mismatch for {relative}")
                if git_blob_sha1(raw) != item["git_blob_sha1"]:
                    fail(f"{package_id}: Git blob identity mismatch for {relative}")

            if is_openapi_bundle:
                lock_paths = set(lock_files)
                if set(lock["closure"]["files"]) != lock_paths:
                    fail(f"{package_id}: Source Bundle union closure does not match its file set")
                for selection in lock["selections"]:
                    if selection["root"]["file"] not in lock_paths:
                        fail(f"{package_id}: selected root file is not in Source Bundle")
                    if not set(selection["closure"]["files"]).issubset(lock_paths):
                        fail(f"{package_id}: selected closure references an undeclared file")
                if lock["closure"]["file_count"] != len(lock_paths):
                    fail(f"{package_id}: Source Bundle file_count mismatch")

                overlay = lock["overlay"]
                if overlay["kind"] == "none":
                    for relative, item in lock_files.items():
                        if item.get("relation") != "byte-identical-to-pinned-base":
                            fail(f"{package_id}: unmodified source has non-original relation: {relative}")
                        if item.get("base_git_blob_sha1", item["git_blob_sha1"]) != item["git_blob_sha1"]:
                            fail(f"{package_id}: unmodified source differs from pinned base: {relative}")
                    if lock["validation"]["rat_type_profile"] != "not_applicable":
                        fail(f"{package_id}: no-overlay bundle must mark RATTYPE profile not_applicable")
                elif overlay["kind"] == "applied":
                    if lock["validation"]["rat_type_profile"] == "not_applicable":
                        fail(f"{package_id}: derived overlay cannot mark RATTYPE profile not_applicable")

        elif data["contract"]["kind"] in ("openapi-bundle", "owner-contract-bundle", "capability-inventory"):
            fail(f"{package_id}: package kind requires a Source Lock")

        publication = data["publication"]
        for notice in publication.get("notices", []):
            notice_path = (ROOT / notice).resolve()
            if ROOT not in notice_path.parents or not notice_path.is_file():
                fail(f"{package_id}: missing or unsafe notice path: {notice}")

        if publication["release_enabled"]:
            if package["status"] != "released":
                fail(f"{package_id}: release enabled but package status is not released")
            lock_path_for_rights = manifest_path.parent / "source.lock.yaml"
            lock_for_rights = (
                load_yaml(lock_path_for_rights) if lock_path_for_rights.is_file() else None
            )
            cleared, rights_reason = rights_clearance(data, lock_for_rights)
            if not cleared:
                fail(f"{package_id}: release enabled without rights clearance: {rights_reason}")
            if data["validation"]["status"] != "passed":
                fail(f"{package_id}: release enabled without passing validation")
            if data["release"]["status"] != "released":
                fail(f"{package_id}: release enabled but release.status is not released")
            if not publication.get("license"):
                fail(f"{package_id}: release enabled without explicit license / permission metadata")
            if not data["files"]:
                fail(f"{package_id}: release enabled with an empty package")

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
        if entry.get("portal_visible") != manifest["publication"]["portal_visible"]:
            fail(f"{package_id}: catalog portal visibility mismatch")
        if entry.get("public_release_enabled") != manifest["publication"]["release_enabled"]:
            fail(f"{package_id}: catalog release eligibility mismatch")

    if catalog_ids != set(by_id):
        fail(f"catalog/manifest ID mismatch: catalog={sorted(catalog_ids)}, manifests={sorted(by_id)}")

    # Item 6 requires a standard operation to be claimed once, under the document and version
    # its inventory declares. Two failure modes are guarded here: the same operation claimed by
    # two packages (silent double counting), and an inventory filing another document's
    # operations under its own name (silent mislabelling).
    #
    # Packages are identified as inventories by their MANIFEST contract kind, never by payload
    # self-declaration: a payload that renames apiVersion, changes its kind or becomes a list
    # would otherwise drop out of both checks while the PASS line still claimed them.
    import posixpath as _posixpath
    import re as _re

    claimed: dict[str, str] = {}
    inventoried = 0
    inventory_packages = [
        package_id
        for package_id, _entry in by_id.items()
        if str((_entry[1].get("contract") or {}).get("kind") or "") == "capability-inventory"
    ]
    for package_id, (manifest_path, manifest) in sorted(by_id.items()):
        is_inventory_package = package_id in inventory_packages
        payloads_declaring_inventory = 0
        for item in manifest.get("files", []):
            relative = str(item.get("path") or "")
            if not relative:
                continue
            payload = manifest_path.parent / relative
            if not payload.is_file():
                fail(f"{package_id}: declared file is missing: {relative}")
                continue
            try:
                document = load_yaml(payload)
            except Exception:  # noqa: BLE001 - non-YAML payloads are not inventory claims
                continue
            ref_keys = list(standard_ref_keys(document))
            declares_inventory = isinstance(document, dict) and (
                document.get("kind") == "CapabilityInventory"
            )
            if is_inventory_package and declares_inventory:
                payloads_declaring_inventory += 1
            elif ref_keys and is_inventory_package:
                # An inventory package must not ship a payload that carries claims without
                # declaring them: it would be invisible to both checks.
                fail(
                    f"{package_id}: {relative} carries standardRef claims but does not declare "
                    "kind: CapabilityInventory, so both inventory gates would skip it"
                )
            elif ref_keys and not is_inventory_package:
                # Non-inventory packages may name standardRef in a schema definition or a
                # conformance fixture; only an actual claim document would be suspicious.
                if not isinstance(document, dict):
                    continue
                declares_schema = "$schema" in document or "$id" in document
                carries_metadata = isinstance(document.get("metadata"), dict)
                if not declares_schema and carries_metadata:
                    fail(
                        f"{package_id}: {relative} carries standardRef claims outside an "
                        "inventory package"
                    )
            if not declares_inventory:
                continue
            inventoried += 1
            # A renamed claim key would be skipped by the collector above.
            for key in ref_keys:
                if key != "standardRef":
                    fail(
                        f"{package_id}: {relative} uses {key!r} instead of standardRef, "
                        "so the claim would not be collected"
                    )
            standard = (document.get("metadata") or {}).get("standard")
            if not isinstance(standard, dict):
                fail(f"{package_id}: {relative} has no metadata.standard mapping")
                continue
            openapi_file = str(standard.get("openapiFile") or "")
            declared_version = str(standard.get("version") or "")
            if not openapi_file or not declared_version:
                fail(
                    f"{package_id}: {relative} does not declare "
                    "metadata.standard.openapiFile/version"
                )
                continue
            expected_document = _posixpath.basename(openapi_file).rsplit(".", 1)[0]
            expected_version = (
                declared_version[1:] if declared_version[:1] in {"V", "v"} else declared_version
            )
            for ref in iter_standard_refs(document):
                match = _re.match(r"^3gpp:([A-Za-z0-9_]+)@V([0-9]+(?:\.[0-9]+)*)#", ref)
                if match is None:
                    fail(f"{package_id}: standardRef is not a versioned 3GPP identity: {ref}")
                    continue
                if match.group(1) != expected_document:
                    fail(
                        f"{package_id}: standardRef names {match.group(1)} but the inventory "
                        f"declares {expected_document}"
                    )
                if match.group(2) != expected_version:
                    fail(
                        f"{package_id}: standardRef is version V{match.group(2)} but the "
                        f"inventory declares V{expected_version}"
                    )
                key = canonical_standard_ref(ref)
                owner = claimed.get(key)
                if owner is not None and owner != package_id:
                    fail(f"standardRef claimed by two packages: {ref} ({owner} and {package_id})")
                claimed[key] = package_id
        if is_inventory_package and payloads_declaring_inventory == 0:
            fail(
                f"{package_id}: manifest declares a capability inventory but no payload declares "
                "kind: CapabilityInventory, so both inventory gates would be blind"
            )
    if inventoried == 0:
        fail("no capability inventory payloads were found; the uniqueness gate would be blind")

    # A correctly-prefixed but nonexistent operation would pass every string comparison above
    # and be counted, so the pointers are resolved against the pinned source documents when a
    # source root is supplied. Without one this is reported NOT_RUN rather than passed silently.
    resolved = 0
    if source_root is None:
        print(
            "RESOLUTION: NOT_RUN - no --source-root supplied, so standardRef pointers were not "
            "resolved against the source documents"
        )
    else:
        source_root_path = Path(source_root)
        if not source_root_path.is_dir():
            fail(f"--source-root is not a directory: {source_root}")
        for package_id, (manifest_path, manifest) in sorted(by_id.items()):
            for item in manifest.get("files", []):
                relative = str(item.get("path") or "")
                if not relative:
                    continue
                payload = manifest_path.parent / relative
                if not payload.is_file():
                    continue
                try:
                    document = load_yaml(payload)
                except Exception:  # noqa: BLE001
                    continue
                if not isinstance(document, dict) or document.get("kind") != "CapabilityInventory":
                    continue
                standard = (document.get("metadata") or {}).get("standard") or {}
                declared = str(standard.get("openapiFile") or "")
                if not declared:
                    continue
                source_document_path = source_root_path / declared
                if not source_document_path.is_file():
                    fail(f"{package_id}: declared source document is absent: {declared}")
                    continue
                try:
                    source_document = load_yaml(source_document_path)
                except Exception as exc:  # noqa: BLE001
                    fail(f"{package_id}: source document is not parseable: {declared}: {exc}")
                    continue
                for ref in iter_standard_refs(document):
                    ok, reason = resolve_standard_ref(source_document, ref)
                    if not ok:
                        fail(f"{package_id}: standardRef does not resolve: {ref} ({reason})")
                    else:
                        resolved += 1
        print(f"RESOLUTION: PASS - {resolved} standardRef pointer(s) resolved against {source_root}")

    # Third catalog integrity gate: Capability to Callable must be bidirectional one-to-one on the
    # canonical contract view. The check takes a path and never embeds contract bytes, so pointing
    # it at a private contract set does not copy anything into this repository.
    import capability_callable_consistency as capcall

    if capability_contracts_error is not None:
        fail(capability_contracts_error)

    if capability_contracts is None:
        print(
            "CAPABILITY_CALLABLE: NOT_RUN - no --capability-contracts supplied, so the "
            "one-to-one rule was not measured"
        )
    else:
        capcall_report = capcall.check_path(
            capability_contracts, allow_historical=allow_historical_contracts
        )
        print(f"CAPABILITY_CALLABLE: {capcall_report['status']} - {capcall_report['reason']}")
        if capcall_report.get("capabilitiesFanningOut"):
            for cap_id, ids in sorted(capcall_report["capabilitiesFanningOut"].items()):
                print(f"  (not enforced) FAN-OUT {cap_id} -> {', '.join(ids)}")
        if capcall_report.get("capabilityCount") is not None:
            print(
                f"  view={capcall_report['contractView']} "
                f"capabilities={capcall_report['capabilityCount']} "
                f"callables={capcall_report['callableCount']}"
            )
        if capcall_report["status"] == "ERROR":
            # A named-but-unreadable or malformed set is a configuration error, not an
            # unmeasured gate: it must not leave the run green.
            fail(
                "Capability to Callable gate could not be measured: "
                + capcall_report["reason"]
            )

        if capcall_report["status"] == "FAIL":
            for cap_id, ids in sorted(capcall_report["capabilitiesFanningOut"].items()):
                print(f"  FAN-OUT {cap_id} -> {', '.join(ids)}")
            for callable_id, caps in sorted(capcall_report["callablesFanningIn"].items()):
                print(f"  FAN-IN {callable_id} <- {', '.join(caps)}")
            fail(
                "Capability to Callable is not one-to-one on the canonical contract view: "
                + capcall_report["reason"]
            )

    print(
        f"PASS: {len(by_id)} package manifest(s), {inventoried} capability inventory payload(s), "
        "catalog consistency, Source Bundle Locks, "
        "Git blob identities, declared files, cross-package standardRef uniqueness, and "
        "inventory document/version agreement"
    )
    print(
        "  (the Capability/Callable one-to-one gate reports its own status above; "
        "NOT_RUN means it was not measured, not that it passed)"
    )
    print("NOTE: selected-root OAS3 dialect Link/Validate, Compiler/Studio integration, and product acceptance are separate gates.")
    return 0


def iter_standard_refs(node):
    """Yield every ``standardRef`` value found in a parsed inventory document.

    A ``standardRef`` whose value is not a string is rejected rather than skipped: silently
    ignoring it would let a malformed claim pass the uniqueness gate.
    """
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "standardRef":
                if not isinstance(value, str):
                    fail(f"standardRef must be a string, found {type(value).__name__}")
                yield value
            else:
                yield from iter_standard_refs(value)
    elif isinstance(node, list):
        for item in node:
            yield from iter_standard_refs(item)


def resolve_standard_ref(document, ref):
    """Resolve a ``3gpp:<doc>@V<ver>#/json/pointer`` reference inside the source document.

    Returns ``(True, "")`` when the pointer walks to an existing node, else ``(False, reason)``.
    Percent-escapes are decoded, so ``%7B`` may stand for ``{``, and the JSON-pointer escapes
    ``~1`` / ``~0`` are applied per segment.
    """
    from urllib.parse import unquote

    http_methods = {"get", "put", "post", "delete", "patch", "head", "options", "trace"}
    if "#" not in ref:
        return False, "reference has no JSON pointer fragment"
    pointer = ref.split("#", 1)[1]
    if not pointer.startswith("/"):
        return False, "fragment is not a JSON pointer"
    segments = [unquote(raw).replace("~1", "/").replace("~0", "~") for raw in pointer.split("/")[1:]]
    # Landing on *some* existing node is not enough: a dropped method segment would resolve to
    # the path item and be counted as a claimed operation, which is the likeliest copy error.
    if len(segments) < 3 or segments[0] != "paths" or segments[2].lower() not in http_methods:
        return False, (
            "pointer does not address a method-level operation "
            "(expected #/paths/<path>/<method>[/callbacks/...]): " + pointer
        )
    node = document
    walked = []
    for segment in segments:
        walked.append(segment)
        if isinstance(node, dict):
            if segment not in node:
                return False, "missing key " + "/".join(walked)
            node = node[segment]
        elif isinstance(node, list):
            if not segment.isdigit() or int(segment) >= len(node):
                return False, "missing index " + "/".join(walked)
            node = node[int(segment)]
        else:
            return False, "cannot descend through scalar at " + "/".join(walked)
    return True, ""


def standard_ref_keys(node):
    """Yield every key that looks like a standardRef claim, however it is spelled.

    A renamed key (``standard_ref``) or a mistyped ``kind`` would otherwise remove a payload
    from both the uniqueness and agreement checks while the PASS line still claimed them.
    """
    import re as _re

    pattern = _re.compile(r"^standard[_-]?ref$", _re.IGNORECASE)
    if isinstance(node, dict):
        for key, value in node.items():
            if isinstance(key, str) and pattern.match(key):
                yield key
            else:
                yield from standard_ref_keys(value)
    elif isinstance(node, list):
        for item in node:
            yield from standard_ref_keys(item)


def canonical_standard_ref(ref):
    """Percent-decode so two encodings of the same JSON pointer cannot both be claimed."""
    from urllib.parse import unquote

    return unquote(ref)


if __name__ == "__main__":
    sys.exit(main())
