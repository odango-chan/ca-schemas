#!/usr/bin/env python3
"""Derive the deterministic nas-codec verification subset from the committed schema.

The subset keeps `PduSessionModificationRequest` and the information-element
message closure reachable from it, plus the rules reachable from 0xC9; the 5GMM
files and every other `(nas_message)` are dropped. With `--filter-unsupported`
it additionally drops the rules whose kind/readiness the pinned nas-codec build
declares unsupported, and the field references to them.

The output is a local probe input only. It must be written outside the
repository and is never the schema of record.
"""
from __future__ import annotations

import argparse
import importlib.util
import sys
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
DROP_FILES = {"nas_5gmm.proto", "nas_5gmm_ies.proto", "nas_5gmm_common.proto"}
KEEP_5GSM_MESSAGES = {
    "PduSessionModificationRequest",
    "UnknownInformationElement",
    "UnknownInformationElements",
}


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
    for rid in reachable:
        rule = registry.get(rid)
        kind = options.NasRuleKind.Name(rule.kind)
        readiness = options.NasRuleReadiness.Name(rule.readiness)
        if filter_unsupported:
            if kind not in SUPPORTED:
                continue
            if readiness == "NAS_RULE_READINESS_INCOMPLETE":
                continue
            if kind == "NAS_RULE_KIND_DELEGATED_STRUCTURE" and not rule.delegated.boundary_known:
                continue
        keep.add(rid)

    new_rules = [r for r in meta.rules if r.id in keep]
    del meta.rules[:]
    meta.rules.extend(new_rules)

    reachable_messages = set(validator.walk_reachable_messages(index, validator.MESSAGE_NAME))
    for f in list(ds.file):
        if f.name in DROP_FILES:
            ds.file.remove(f)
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
        "messages_retained": sum(len(f.message_type) for f in ds.file),
        "rules_reachable_from_0xc9": len(reachable),
        "rules_kept": len(keep),
        "rules_dropped": sorted(reachable - keep),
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
    data, info = build(args.filter_unsupported)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print(f"wrote {out} ({len(data)} bytes)")
    print(f"retained messages: {info['messages_retained']}; rules reachable from 0xC9: "
          f"{info['rules_reachable_from_0xc9']}; kept: {info['rules_kept']}; "
          f"dropped: {info['rules_dropped']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
