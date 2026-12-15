#!/usr/bin/env python3
"""Derive a deterministic verification subset from the authoritative descriptor.

The subset keeps the 0xC9 message family (PduSessionModificationRequest and the
information elements it reaches) and only the rules the pinned nas-codec engine
declares it can execute (CONDITIONAL, ELEMENT_LAYOUT, COUNT, LENGTH_DERIVATION,
DELEGATED with a known boundary). Rules of other kinds and their field
references are removed. The subset is a probe input only; it is never the
schema of record and never claimed as full-descriptor verification.
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

from google.protobuf import descriptor_pb2

REPO = Path(r"C:\Users\z00587616\Documents\ConnectionAgent\ca-schemas-nas-proto-20261210")
PKG = REPO / "packages/ca/protocol/nas/v1"
GEN = PKG / "generated/python"
OUT = Path(r"C:\Users\z00587616\Documents\ConnectionAgent\_nas-proto-work\codec-subset")
OUT.mkdir(parents=True, exist_ok=True)

sys.dont_write_bytecode = True
sys.path.insert(0, str(GEN))
from nascodec.v1 import nas_options_pb2 as options  # noqa: E402

spec = importlib.util.spec_from_file_location("validate_nas_rules", REPO / "scripts/validate_nas_rules.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

ds = descriptor_pb2.FileDescriptorSet()
ds.ParseFromString((PKG / "evidence/nas_schema.descriptor.pb").read_bytes())

index = validator.SchemaIndex(ds)
file_by_name = {f.name: f for f in ds.file}
rules_file = file_by_name["nas_rules.proto"]
meta = rules_file.options.Extensions[options.nas_file]
registry = validator.Registry(meta, index)

# reachable rules from 0xC9
reachable = set()
for msg in validator.walk_reachable_messages(index, validator.MESSAGE_NAME):
    for rule_id, _opt, _path in validator.collect_message_rule_references(index, msg):
        reachable.add(rule_id)
reachable = validator.expand_rule_closure(registry, reachable)
print("0xC9 reachable rules:", len(reachable))

SUPPORTED = {"NAS_RULE_KIND_CONDITIONAL", "NAS_RULE_KIND_ELEMENT_LAYOUT", "NAS_RULE_KIND_COUNT",
             "NAS_RULE_KIND_LENGTH_DERIVATION", "NAS_RULE_KIND_DELEGATED_STRUCTURE"}
keep = set()
for rid in reachable:
    rule = registry.get(rid)
    kind = options.NasRuleKind.Name(rule.kind)
    readiness = options.NasRuleReadiness.Name(rule.readiness)
    if kind not in SUPPORTED and os.environ.get('SUBSET_ALL_RULES') != '1':
        continue
    if readiness == "NAS_RULE_READINESS_INCOMPLETE" and os.environ.get('SUBSET_ALL_RULES') != '1':
        continue
    if kind == "NAS_RULE_KIND_DELEGATED_STRUCTURE" and not rule.delegated.boundary_known and os.environ.get('SUBSET_ALL_RULES') != '1':
        continue
    keep.add(rid)
print("kept rules:", len(keep), "dropped:", sorted(reachable - keep))

# rewrite the rule registry
new_rules = [r for r in meta.rules if r.id in keep]
del meta.rules[:]
meta.rules.extend(new_rules)

# drop 5GMM files and the non-0xC9 messages
reachable_messages = set(validator.walk_reachable_messages(index, validator.MESSAGE_NAME))
print("reachable messages:", len(reachable_messages))
DROP_FILES = {"nas_5gmm.proto", "nas_5gmm_ies.proto", "nas_5gmm_common.proto"}
KEEP_5GSM_MESSAGES = {"PduSessionModificationRequest", "UnknownInformationElement", "UnknownInformationElements"}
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
            full = f.package + "." + m.name
            if full not in reachable_messages:
                f.message_type.remove(m)

# strip field option references to dropped rules
drop_refs = reachable - keep
for f in ds.file:
    for m in f.message_type:
        for fld in m.field:
            o = fld.options
            if not o.HasExtension(options.nas):
                continue
            x = o.Extensions[options.nas]
            for attr in ("condition_rule_id", "element_layout_rule_id", "placement_rule_id",
                         "length_width_rule_id", "count_rule_id", "length_derivation_rule_id",
                         "delegation_rule_id", "consistency_rule_id"):
                if getattr(x, attr) in drop_refs:
                    setattr(x, attr, "")
            alts = [a for a in x.alternate_iei if a.condition_rule_id in keep or a.condition_rule_id == ""]
            if len(alts) != len(x.alternate_iei):
                del x.alternate_iei[:]
                x.alternate_iei.extend(alts)

out_path = OUT / ("nas_0xc9_all_rules.descriptor.pb" if os.environ.get("SUBSET_ALL_RULES") == "1" else "nas_0xc9_subset.descriptor.pb")
out_path.write_bytes(ds.SerializeToString())
print("wrote", out_path, out_path.stat().st_size, "bytes")
