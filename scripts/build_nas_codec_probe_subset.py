#!/usr/bin/env python3
"""Derive the deterministic nas-codec verification subset from the committed schema.

The subset keeps `PduSessionModificationRequest` and the information-element
message closure reachable from it, plus the rules reachable from 0xC9; the 5GMM
files and every other `(nas_message)` are dropped as roots. With
`--filter-unsupported` it additionally drops the rules whose kind/readiness the
pinned nas-codec build declares unsupported, and the field references to them.

The retained files are then closed over `FileDescriptorProto.dependency`,
including `public_dependency` and `weak_dependency` entries. A file that is
imported by a retained file is kept even when it contains no NAS rule or target
message, so the output is always a self-contained proto registry input.

The output is a local probe input only. It must be written outside the
repository and is never the schema of record.
"""
from __future__ import annotations

import argparse
import importlib.util
import sys
from collections.abc import Iterable, Sequence
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PKG = ROOT / "packages/ca/protocol/nas/v1"
GENERATED = PKG / "generated/python"
DESCRIPTOR = PKG / "evidence/nas_schema.descriptor.pb"

sys.dont_write_bytecode = True
if str(GENERATED) not in sys.path:
    sys.path.insert(0, str(GENERATED))
from nascodec.v1 import nas_options_pb2 as options  # noqa: E402


def load_validator():
    path = ROOT / "scripts/validate_nas_rules.py"
    spec = importlib.util.spec_from_file_location("validate_nas_rules", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SUPPORTED = {
    "NAS_RULE_KIND_CONDITIONAL",
    "NAS_RULE_KIND_ELEMENT_LAYOUT",
    "NAS_RULE_KIND_COUNT",
    "NAS_RULE_KIND_LENGTH_DERIVATION",
    "NAS_RULE_KIND_DELEGATED_STRUCTURE",
}
# Files that are not selected as roots of the subset. They are not deleted
# unconditionally: a file still imported by a retained file is pulled back in
# by dependency_closure() below.
DROP_FILES = {"nas_5gmm.proto", "nas_5gmm_ies.proto", "nas_5gmm_common.proto"}
KEEP_5GSM_MESSAGES = {
    "PduSessionModificationRequest",
    "UnknownInformationElement",
    "UnknownInformationElements",
}


class SubsetBuildError(RuntimeError):
    """Raised when a self-contained, deterministic subset cannot be derived."""


def _validate_dependency_indices(file_proto: descriptor_pb2.FileDescriptorProto) -> None:
    dependency_count = len(file_proto.dependency)
    for attribute in ("public_dependency", "weak_dependency"):
        for index in getattr(file_proto, attribute):
            if index < 0 or index >= dependency_count:
                raise SubsetBuildError(
                    f"{file_proto.name}: {attribute} index {index} is outside the "
                    f"dependency list (length {dependency_count})"
                )


def dependency_closure(
    files: Sequence[descriptor_pb2.FileDescriptorProto],
    roots: Iterable[str],
) -> list[descriptor_pb2.FileDescriptorProto]:
    """Return roots plus all direct and transitive dependencies, dependencies first.

    ``FileDescriptorProto.dependency`` lists normal, public and weak imports;
    ``public_dependency`` and ``weak_dependency`` are indexes into that list. The
    index metadata is validated and left untouched so it remains meaningful in
    the emitted subset.

    A dependency-only file is retained in full, including its package, messages,
    enums and options. The order is deterministic: roots and dependencies are
    visited in their declared order and a file is emitted after all of its
    dependencies. Every file is emitted at most once, even when it is named by
    several roots or dependency entries. Missing dependencies, duplicate file
    names, invalid dependency indexes and cycles raise SubsetBuildError instead
    of silently producing an unloadable descriptor set.
    """
    by_name: dict[str, descriptor_pb2.FileDescriptorProto] = {}
    for file_proto in files:
        if not file_proto.name:
            raise SubsetBuildError("descriptor set contains a file with an empty name")
        if file_proto.name in by_name:
            raise SubsetBuildError(f"duplicate descriptor file {file_proto.name!r}")
        by_name[file_proto.name] = file_proto

    root_names = list(dict.fromkeys(roots))
    for name in root_names:
        if name not in by_name:
            raise SubsetBuildError(
                f"root descriptor file {name!r} is not present in the descriptor set"
            )

    state: dict[str, str] = {}
    ordered: list[descriptor_pb2.FileDescriptorProto] = []

    def visit(name: str, trail: list[str]) -> None:
        status = state.get(name)
        if status == "done":
            return
        if status == "visiting":
            cycle = trail[trail.index(name):] + [name]
            raise SubsetBuildError("dependency cycle: " + " -> ".join(cycle))
        file_proto = by_name.get(name)
        if file_proto is None:
            parent = trail[-1] if trail else "<root>"
            raise SubsetBuildError(
                f"missing dependency {name!r} required by {parent!r}"
            )
        _validate_dependency_indices(file_proto)
        state[name] = "visiting"
        for dependency in file_proto.dependency:
            visit(dependency, [*trail, name])
        state[name] = "done"
        ordered.append(file_proto)

    for name in root_names:
        visit(name, [])
    return ordered


def build(filter_unsupported: bool) -> tuple[bytes, dict]:
    validator = load_validator()
    ds = descriptor_pb2.FileDescriptorSet()
    ds.ParseFromString(DESCRIPTOR.read_bytes())
    index = validator.SchemaIndex(ds)
    rules_file = next(f for f in ds.file if f.name == "nas_rules.proto")
    meta = rules_file.options.Extensions[options.nas_file]
    registry = validator.Registry(meta, index)

    reachable = set()
    for msg in validator.walk_reachable_messages(index, validator.MESSAGE_NAME):
        for rule_id, _opt, _path in validator.collect_message_rule_references(index, msg):
            reachable.add(rule_id)
    reachable = validator.expand_rule_closure(registry, reachable)

    keep = set()
    dropped: list[dict] = []
    for rid in sorted(reachable):
        rule = registry.get(rid)
        if rule is None:
            raise SubsetBuildError(
                f"rule {rid!r} is reachable from 0xC9 but absent from the rule registry"
            )
        kind = options.NasRuleKind.Name(rule.kind)
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        reasons: list[str] = []
        if filter_unsupported:
            if kind not in SUPPORTED:
                reasons.append(
                    f"rule kind {kind} is not supported by the pinned nas-codec build"
                )
            if readiness == "NAS_RULE_READINESS_INCOMPLETE":
                reasons.append(
                    "rule readiness is NAS_RULE_READINESS_INCOMPLETE"
                )
            if kind == "NAS_RULE_KIND_DELEGATED_STRUCTURE" and not rule.delegated.boundary_known:
                reasons.append("delegated rule boundary is not known")
        if reasons:
            dropped.append({
                "id": rid,
                "kind": kind,
                "readiness": readiness,
                "reasons": reasons,
                **(
                    {"delegated_boundary_known": bool(rule.delegated.boundary_known)}
                    if kind == "NAS_RULE_KIND_DELEGATED_STRUCTURE"
                    else {}
                ),
            })
            continue
        keep.add(rid)

    new_rules = [r for r in meta.rules if r.id in keep]
    del meta.rules[:]
    meta.rules.extend(new_rules)

    reachable_messages = set(validator.walk_reachable_messages(index, validator.MESSAGE_NAME))
    for f in list(ds.file):
        if f.name in DROP_FILES:
            continue
        if f.name == "nas_5gsm.proto":
            for m in list(f.message_type):
                if m.name not in KEEP_5GSM_MESSAGES:
                    f.message_type.remove(m)
            continue
        if f.name in ("nas_5gsm_ies.proto", "nas_common_ies.proto"):
            for m in list(f.message_type):
                if (f.package + "." + m.name) not in reachable_messages:
                    f.message_type.remove(m)

    root_files = [f for f in ds.file if f.name not in DROP_FILES]
    root_names = [f.name for f in root_files]
    root_name_set = set(root_names)
    support_proto_names = {
        "google/protobuf/descriptor.proto",
        "nascodec/v1/nas_options.proto",
    }
    target_files = [
        f for f in root_files
        if f.name not in support_proto_names and f.name != "nas_rules.proto"
    ]
    target_messages = sum(len(f.message_type) for f in target_files)
    support_type_messages = sum(
        len(f.message_type) for f in root_files if f.name in support_proto_names
    )
    selected_messages = sum(len(f.message_type) for f in root_files)
    kept_files = dependency_closure(ds.file, root_names)
    del ds.file[:]
    ds.file.extend(kept_files)
    dependency_only_files = [
        f.name for f in kept_files if f.name not in root_name_set
    ]
    messages_retained = sum(len(f.message_type) for f in kept_files)
    dependency_only_messages = sum(
        len(f.message_type) for f in kept_files if f.name not in root_name_set
    )

    drop_refs = reachable - keep
    for f in ds.file:
        for m in f.message_type:
            for fld in m.field:
                o = fld.options
                if not o.HasExtension(options.nas):
                    continue
                x = o.Extensions[options.nas]
                for attr in (
                    "condition_rule_id",
                    "element_layout_rule_id",
                    "placement_rule_id",
                    "length_width_rule_id",
                    "count_rule_id",
                    "length_derivation_rule_id",
                    "delegation_rule_id",
                    "consistency_rule_id",
                ):
                    if getattr(x, attr) in drop_refs:
                        setattr(x, attr, "")
                alts = [a for a in x.alternate_iei if a.condition_rule_id in keep or a.condition_rule_id == ""]
                if len(alts) != len(x.alternate_iei):
                    del x.alternate_iei[:]
                    x.alternate_iei.extend(alts)

    info = {
        "target_messages": target_messages,
        "support_type_messages": support_type_messages,
        "selected_messages": selected_messages,
        "reachable_messages_from_0xc9": len(reachable_messages),
        "dependency_only_proto_files": dependency_only_files,
        "dependency_only_proto_count": len(dependency_only_files),
        "dependency_only_proto_messages": dependency_only_messages,
        "descriptor_files": [f.name for f in kept_files],
        "descriptor_file_count": len(kept_files),
        "file_message_counts": {f.name: len(f.message_type) for f in kept_files},
        "messages_retained": messages_retained,
        "rules_reachable_from_0xc9": len(reachable),
        "rules_kept": len(keep),
        "rules_dropped": sorted(reachable - keep),
        "rules_dropped_reasons": sorted(dropped, key=lambda item: item["id"]),
    }
    return ds.SerializeToString(), info


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, help="output descriptor path (must be outside the repository)")
    parser.add_argument("--filter-unsupported", action="store_true",
                        help="drop rules whose kind/readiness the pinned nas-codec build declares unsupported")
    args = parser.parse_args(argv)
    out = Path(args.out).expanduser().resolve()
    try:
        out.relative_to(ROOT.resolve())
    except ValueError:
        pass
    else:
        print("ERROR: the subset output must be outside the repository", file=sys.stderr)
        return 2
    try:
        data, info = build(args.filter_unsupported)
    except SubsetBuildError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print(f"wrote {out} ({len(data)} bytes)")
    print(f"retained messages: {info['messages_retained']}; rules reachable from 0xC9: "
          f"{info['rules_reachable_from_0xc9']}; kept: {info['rules_kept']}; "
          f"dropped: {info['rules_dropped']}")
    print(f"target NAS messages: {info['target_messages']}; support type messages: "
          f"{info['support_type_messages']}; dependency-only proto files: "
          f"{info['dependency_only_proto_count']} "
          f"({', '.join(info['dependency_only_proto_files']) or 'none'}); "
          f"descriptor files: {info['descriptor_file_count']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
