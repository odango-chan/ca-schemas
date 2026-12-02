#!/usr/bin/env python3
"""Read-only structural audit of the selected OpenAMSM R19 OAS3 request roots.

This is NOT a Source Bundle Publisher, a provenance certification or consumer
qualification. It never modifies, normalizes or copies source files. New versions
require an independently attested OpenAMSM source snapshot and Source Lock.

Usage:
  python scripts/audit_r19_sbi_source.py \
    --standard-dir upstream/openamsm/lib/sbi/support/r19-20260402-openapitools-7.20.0/standard \
    --commondata-ts-version 19.6.0 --report /tmp/r19-audit.json

Exit status: 0 = structural scan OK; 2 = blocked source; 1 = CLI/IO error.
In all cases product acceptance, Publisher release and source provenance are NOT_RUN.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT_FILE = "TS29502_Nsmf_PDUSession.yaml"
COMMON_FILE = "TS29571_CommonData.yaml"
REQUEST_ROOTS = {
    "create": "SmContextCreateData",
    "modify": "SmContextUpdateData",
    "release": "SmContextReleaseData",
}
COMBINATORS = ("allOf", "anyOf", "oneOf")
OPERATIONS = {
    "create": ("/sm-contexts", "PostSmContexts", True, ("multipart/related",),
               {"binaryDataN1SmMessage": "application/vnd.3gpp.5gnas",
                "binaryDataN2SmInformation": "application/vnd.3gpp.ngap",
                "binaryDataN2SmInformationExt1": "application/vnd.3gpp.ngap"}),
    "modify": ("/sm-contexts/{smContextRef}/modify", "UpdateSmContext", True,
               ("application/json", "multipart/related"),
               {"binaryDataN1SmMessage": "application/vnd.3gpp.5gnas",
                "binaryDataN2SmInformation": "application/vnd.3gpp.ngap",
                "binaryDataN2SmInformationExt1": "application/vnd.3gpp.ngap"}),
    "release": ("/sm-contexts/{smContextRef}/release", "ReleaseSmContext", False,
                ("application/json", "multipart/related"),
                {"binaryDataN2SmInformation": "application/vnd.3gpp.ngap"}),
}


class SourceError(Exception):
    """An unsupported or invalid selected source reference."""


def as_object(value):
    """Fail closed on malformed OAS mapping nodes without raising AttributeError."""
    return value if isinstance(value, dict) else {}


def decode_pointer(fragment: str) -> tuple[str, ...]:
    """Resolve an RFC 6901 URI fragment without silently altering escapes."""
    raw = unquote(fragment)
    if not raw.startswith("/"):
        raise SourceError("JSON pointer must be absolute")
    result = []
    for token in raw[1:].split("/"):
        i = 0
        out = ""
        while i < len(token):
            if token[i] == "~":
                if i + 1 >= len(token) or token[i + 1] not in "01":
                    raise SourceError("invalid RFC6901 escape")
                out += "/" if token[i + 1] == "1" else "~"
                i += 2
            else:
                out += token[i]
                i += 1
        result.append(out)
    return tuple(result)


class SourceAuditor:
    def __init__(self, standard_dir: Path):
        self.standard_dir = standard_dir.resolve(strict=True)
        if self.standard_dir.name != "standard":
            raise SourceError("selected source directory must be named standard")
        self.cache: dict[Path, dict] = {}

    def resolve_ref(self, from_file: Path, ref: str) -> tuple[Path, tuple[str, ...]]:
        parsed = urlsplit(ref)
        if parsed.scheme or parsed.netloc or parsed.query:
            raise SourceError(f"remote or dynamic $ref forbidden: {ref}")
        relative = unquote(parsed.path).replace("\\", "/")
        if "\x00" in relative:
            raise SourceError("NUL byte in $ref")
        target = (from_file.parent / relative).resolve(strict=False) if relative else from_file
        if not target.is_relative_to(self.standard_dir):
            raise SourceError(f"$ref escapes locked standard source: {ref}")
        if target.suffix.lower() not in (".yaml", ".yml"):
            raise SourceError(f"$ref target is not YAML: {ref}")
        if not parsed.fragment:
            raise SourceError(f"$ref missing JSON Pointer: {ref}")
        pointer = decode_pointer(parsed.fragment)
        if len(pointer) < 3 or pointer[:2] != ("components", "schemas"):
            raise SourceError(f"$ref outside selected Schema Components: {ref}")
        return target, pointer

    def load(self, file: Path) -> dict:
        if file not in self.cache:
            if not file.is_file():
                raise SourceError(f"missing source file: {file.name}")
            document = yaml.safe_load(file.read_bytes())
            if not isinstance(document, dict):
                raise SourceError(f"invalid OAS3 document: {file.name}")
            if not str(document.get("openapi", "")).startswith("3.0."):
                raise SourceError(f"expected OpenAPI 3.0 source: {file.name}")
            self.cache[file] = document
        return self.cache[file]

    def pointer_value(self, file: Path, pointer: tuple[str, ...]):
        value = self.load(file)
        for token in pointer:
            if not isinstance(value, dict) or token not in value:
                raise SourceError(f"unresolved pointer: {file.name}#/{'/'.join(pointer)}")
            value = value[token]
        return value

    def check_operations(self) -> dict:
        """Verify selected operation/requestBody identities without scanning responses."""
        doc = self.load(self.standard_dir / ROOT_FILE)
        output = {}
        for lifecycle, (path, op_id, body_required, media_types, slots) in OPERATIONS.items():
            errors = []
            operation = as_object(as_object(as_object(doc.get("paths")).get(path)).get("post"))
            if operation.get("operationId") != op_id:
                errors.append(f"wrong operationId for {path}: expected {op_id}")
            body = as_object(operation.get("requestBody"))
            if body.get("required") is not body_required:
                errors.append(f"wrong requestBody.required for {op_id}")
            content = as_object(body.get("content"))
            if set(content) != set(media_types):
                errors.append(f"wrong media types for {op_id}")
            target = f"#/components/schemas/{REQUEST_ROOTS[lifecycle]}"
            if "application/json" in media_types:
                actual = as_object(as_object(content.get("application/json")).get("schema")).get("$ref")
                if actual != target:
                    errors.append(f"wrong JSON request root for {op_id}")
            multipart = as_object(content.get("multipart/related"))
            multipart_schema = as_object(multipart.get("schema"))
            if multipart_schema.get("type") != "object":
                errors.append(f"wrong multipart wrapper Schema for {op_id}")
            props = as_object(multipart_schema.get("properties"))
            if as_object(props.get("jsonData")).get("$ref") != target:
                errors.append(f"wrong multipart jsonData root for {op_id}")
            if set(props) != {"jsonData", *slots}:
                errors.append(f"wrong multipart binary slots for {op_id}")
            encoding = as_object(multipart.get("encoding"))
            if set(encoding) != {"jsonData", *slots}:
                errors.append(f"wrong multipart encoding slots for {op_id}")
            if as_object(encoding.get("jsonData")).get("contentType") != "application/json":
                errors.append(f"wrong JSON part contentType for {op_id}")
            for slot, content_type in slots.items():
                p = as_object(props.get(slot))
                e = as_object(encoding.get(slot))
                if p.get("type") != "string" or p.get("format") != "binary":
                    errors.append(f"wrong binary Schema for {op_id}/{slot}")
                headers = as_object(e.get("headers"))
                content_id = as_object(headers.get("Content-Id"))
                if (e.get("contentType") != content_type
                        or as_object(content_id.get("schema")).get("type") != "string"):
                    errors.append(f"wrong encoding or Content-Id for {op_id}/{slot}")
            output[lifecycle] = {
                "status": "BLOCKED_OPERATION_MISMATCH" if errors else "STRUCTURE_OK_NOT_QUALIFIED",
                "errors": sorted(errors),
            }
        return output

    def scan(self, root_name: str) -> dict:
        request_file = self.standard_dir / ROOT_FILE
        start = (request_file, ("components", "schemas", root_name))
        visited: set[tuple[Path, tuple[str, ...]]] = set()
        active: set[tuple[Path, tuple[str, ...]]] = set()
        stack: list[tuple[Path, tuple[str, ...]]] = []
        recursive_edges: set[str] = set()
        errors: set[str] = set()

        def walk(node, source_file: Path, location: str):
            """Follow Schema-bearing fields only; examples/enums are instance data."""
            if not isinstance(node, dict):
                errors.add(f"{location}: expected OAS3 Schema Object")
                return
            # OpenAPI 3.0 Reference Objects do not permit meaningful siblings:
            # the source audit follows their target, not metadata lookalikes.
            if "$ref" in node:
                ref = node["$ref"]
                if not isinstance(ref, str):
                    errors.add(f"{location}/$ref: expected string")
                else:
                    try:
                        target_file, pointer = self.resolve_ref(source_file, ref)
                        visit((target_file, pointer))
                    except (SourceError, OSError, yaml.YAMLError) as exc:
                        errors.add(f"{location}/$ref: {exc}")
                return
            for keyword in COMBINATORS:
                if keyword not in node:
                    continue
                branches = node[keyword]
                if not isinstance(branches, list) or not branches:
                    errors.add(f"{location}/{keyword}: expected nonempty Schema Object list")
                else:
                    for ix, branch in enumerate(branches):
                        walk(branch, source_file, f"{location}/{keyword}/{ix}")
            properties = node.get("properties")
            if properties is not None:
                if not isinstance(properties, dict):
                    errors.add(f"{location}/properties: expected Schema Object map")
                else:
                    for name, schema in properties.items():
                        walk(schema, source_file, f"{location}/properties/{name}")
            for keyword in ("items", "not", "additionalProperties"):
                if keyword not in node:
                    continue
                schema = node[keyword]
                if keyword == "additionalProperties" and isinstance(schema, bool):
                    continue
                walk(schema, source_file, f"{location}/{keyword}")

        def visit(identity: tuple[Path, tuple[str, ...]]):
            if identity in active:
                cycle = stack[stack.index(identity):]
                # Recursive object/array schemas are legal. A loop in which
                # every component is merely a $ref alias is not productive.
                if all("$ref" in as_object(self.pointer_value(*node)) for node in cycle):
                    errors.add(
                        "unproductive reference-only Schema $ref cycle: "
                        + " -> ".join(f"{f.name}#/{'/'.join(p)}" for f, p in cycle + [identity])
                    )
                else:
                    recursive_edges.add(f"{identity[0].name}#/{'/'.join(identity[1])}")
                return
            if identity in visited:
                return
            active.add(identity)
            stack.append(identity)
            file, pointer = identity
            try:
                value = self.pointer_value(file, pointer)
                if not isinstance(value, dict):
                    errors.add(f"{file.name}#/{'/'.join(pointer)}: Schema Component must be object")
                else:
                    visited.add(identity)
                    walk(value, file, f"{file.name}#/{'/'.join(pointer)}")
            except (SourceError, OSError, yaml.YAMLError) as exc:
                errors.add(str(exc))
            finally:
                stack.pop()
                active.remove(identity)

        visit(start)
        files = sorted({file.relative_to(self.standard_dir).as_posix() for file, _ in visited})
        per_file_counts = {file: 0 for file in files}
        for file, _ in visited:
            per_file_counts[file.relative_to(self.standard_dir).as_posix()] += 1
        return {
            "status": "BLOCKED_INVALID_OAS3" if errors else "STRUCTURE_OK_NOT_QUALIFIED",
            "component_count": len(visited),
            "closure_complete": not bool(errors),
            "productive_recursive_reference_targets": sorted(recursive_edges),
            "per_file_component_counts": per_file_counts,
            "rat_type_reachable": any(
                pointer[:3] == ("components", "schemas", "RatType")
                for _, pointer in visited
            ),
            "components": sorted(f"{file.relative_to(self.standard_dir).as_posix()}#/{'/'.join(pointer)}" for file, pointer in visited),
            "files": files,
            "errors": sorted(errors),
        }

    def audit(self, commondata_ts_version: str, lifecycle: str = "all") -> dict:
        if lifecycle != "all" and lifecycle not in REQUEST_ROOTS:
            raise SourceError(f"unknown lifecycle: {lifecycle}")
        selected = REQUEST_ROOTS if lifecycle == "all" else {
            lifecycle: REQUEST_ROOTS[lifecycle]
        }
        roots = {key: self.scan(value) for key, value in selected.items()}
        all_operations = self.check_operations()
        operations = {key: all_operations[key] for key in selected}
        union_components = {component for result in roots.values() for component in result["components"]}
        union_files = {file for result in roots.values() for file in result["files"]}
        inventory = []
        for rel in sorted(union_files):
            file = self.standard_dir / rel
            if file.is_file():
                raw = file.read_bytes()
                blob = b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
                inventory.append({
                    "path": rel,
                    "byte_length": len(raw),
                    "git_blob_sha1": hashlib.sha1(blob).hexdigest(),
                    "sha256": hashlib.sha256(raw).hexdigest(),
                })
        # Single-root mode does not inspect an unrelated RatType component.
        # The all-roots report still records the standalone source anomaly.
        rat_reachable = any(root["rat_type_reachable"] for root in roots.values())
        if lifecycle != "all" and not rat_reachable:
            rat_type_semantically_correct = None
        else:
            rat = self.pointer_value(
                self.standard_dir / COMMON_FILE,
                ("components", "schemas", "RatType"),
            )
            branches = rat.get("anyOf") if isinstance(rat, dict) else None
            rat_type_semantically_correct = (
                isinstance(branches, list) and len(branches) == 2
                and all(isinstance(part, dict) for part in branches)
                and branches[0].get("type") == "string"
                and isinstance(branches[0].get("enum"), list)
                and all(isinstance(item, str) for item in branches[0]["enum"])
                and "HSPA_EVOLUTION" in branches[0]["enum"]
                and branches[1].get("type") == "string"
                and "enum" not in branches[1]
            )
        # Determine reachability independently from other structural errors:
        # a root can have both an invalid $ref and the RatType semantic anomaly.
        blocked_roots = [
            name for name, result in roots.items()
            if rat_type_semantically_correct is False and result["rat_type_reachable"]
        ]
        for name in blocked_roots:
            result = roots[name]
            result["errors"].append(
                "RATTYPE-001: RatType enum does not contain independent HSPA_EVOLUTION "
                "and a separate open-string anyOf branch"
            )
            result["errors"].sort()
            if result["status"] == "STRUCTURE_OK_NOT_QUALIFIED":
                result["status"] = "BLOCKED_RATTYPE_001_SEMANTIC_MISMATCH"
        status = (
            "BLOCKED_INVALID_OAS3"
            if any(r["status"] == "BLOCKED_INVALID_OAS3" for r in roots.values())
            else "BLOCKED_RATTYPE_001_SEMANTIC_MISMATCH"
            if blocked_roots
            else "BLOCKED_OPERATION_MISMATCH"
            if any(op["errors"] for op in operations.values())
            else "STRUCTURE_OK_NOT_QUALIFIED"
        )
        return {
            "kind": "OPENAMSM_R19_SELECTED_SOURCE_STATIC_AUDIT",
            "requested_lifecycle": lifecycle,
            "commondata_ts_version_declared_not_verified": commondata_ts_version,
            "selected_directory": "standard/",
            "source_provenance_verified": False,
            "source_lock_admitted": False,
            "product_acceptance": "NOT_RUN",
            "rat_type": (
                "NOT_REACHABLE_IN_SELECTED_LIFECYCLE"
                if rat_type_semantically_correct is None
                else "STRUCTURE_OK_NOT_QUALIFIED"
                if rat_type_semantically_correct
                else "BLOCKED_RATTYPE_001_SEMANTIC_MISMATCH"
            ),
            "rat_type_blocked_roots": blocked_roots,
            "roots": roots,
            "operation_contract": operations,
            "union_component_count": len(union_components),
            "union_file_count": len(union_files),
            "file_inventory": inventory,
            "status": status,
        }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--standard-dir", type=Path, required=True)
    parser.add_argument("--commondata-ts-version", required=True)
    parser.add_argument("--lifecycle", choices=("all", *REQUEST_ROOTS), default="all",
                        help="Selected source-root scan only; not product qualification")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    try:
        report = SourceAuditor(args.standard_dir).audit(
            args.commondata_ts_version, lifecycle=args.lifecycle
        )
    except (SourceError, OSError, yaml.YAMLError) as exc:
        parser.exit(1, f"source audit failed: {exc}\n")
    rendered = json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    if args.report:
        args.report.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 2 if report["status"].startswith("BLOCKED") else 0


if __name__ == "__main__":
    raise SystemExit(main())
