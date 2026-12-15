#!/usr/bin/env python3
"""Build the full-schema coverage projection (evidence/coverage-full.json).

Everything is recomputed from the committed FileDescriptorSet; the file is a
review projection, not a second protocol model. It is byte-checked by
--check (like conditional-rules.json) so the committed numbers cannot drift.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from google.protobuf import descriptor_pb2

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "packages/ca/protocol/nas/v1"
GENERATED = PACKAGE / "generated/python"
DESCRIPTOR = PACKAGE / "evidence/nas_schema.descriptor.pb"
OUTPUT = PACKAGE / "evidence/coverage-full.json"
RULE_REGISTRY_PROTO = "nas_rules.proto"

sys.dont_write_bytecode = True
if str(GENERATED) not in sys.path:
    sys.path.insert(0, str(GENERATED))

from nascodec.v1 import nas_options_pb2 as options  # noqa: E402

FORMAT = options.NasIeFormat
PRESENCE = options.NasIePresence


def load_descriptor() -> descriptor_pb2.FileDescriptorSet:
    ds = descriptor_pb2.FileDescriptorSet()
    ds.ParseFromString(DESCRIPTOR.read_bytes())
    return ds


def build() -> dict:
    ds = load_descriptor()
    messages = []
    ies = []
    for f in ds.file:
        if not f.name.startswith("nas_"):
            continue
        for m in f.message_type:
            if m.options.HasExtension(options.nas_message):
                meta = m.options.Extensions[options.nas_message]
                occ = {
                    "mandatory": 0,
                    "optional": 0,
                    "conditional": 0,
                    "header": 0,
                    "ie": 0,
                    "spare": 0,
                }
                formats = {}
                decoder_only = 0
                for fld in m.field:
                    o = fld.options
                    if not o.HasExtension(options.nas):
                        continue
                    x = o.Extensions[options.nas]
                    if x.decoder_only:
                        decoder_only += 1
                        continue
                    pres = PRESENCE.Name(x.presence)
                    if pres == "NAS_IE_PRESENCE_MANDATORY":
                        occ["mandatory"] += 1
                    elif pres == "NAS_IE_PRESENCE_OPTIONAL":
                        occ["optional"] += 1
                    elif pres == "NAS_IE_PRESENCE_CONDITIONAL":
                        occ["conditional"] += 1
                    if x.HasField("iei"):
                        occ["ie"] += 1
                    elif fld.name.startswith("spare_half_octet"):
                        occ["spare"] += 1
                    else:
                        occ["header"] += 1
                    fmt = FORMAT.Name(x.format)
                    formats[fmt] = formats.get(fmt, 0) + 1
                messages.append(
                    {
                        "message": m.name,
                        "file": f.name,
                        "clause": meta.clause,
                        "table": meta.table,
                        "message_type_code": meta.message_type_code,
                        "direction": meta.direction,
                        "significance": meta.significance,
                        "family": "5GMM" if meta.extended_protocol_discriminator == 0x7E else "5GSM",
                        "fields": len(
                            [
                                x
                                for x in m.field
                                if x.options.HasExtension(options.nas)
                                and not x.options.Extensions[options.nas].decoder_only
                            ]
                        ),
                        "decoder_only_fields": decoder_only,
                        "occurrences": occ,
                        "formats": formats,
                    }
                )
            if m.options.HasExtension(options.nas_ie):
                meta = m.options.Extensions[options.nas_ie]
                field_names = [fld.name for fld in m.field]
                delegated = False
                for fld in m.field:
                    o = fld.options
                    if o.HasExtension(options.nas):
                        x = o.Extensions[options.nas]
                        if x.value_source == "delegated":
                            delegated = True
                if "raw_value" in field_names:
                    status = "partial"
                elif delegated:
                    status = "delegated"
                else:
                    status = "complete"
                ies.append(
                    {
                        "clause": meta.clause,
                        "name": meta.name,
                        "message": m.name,
                        "file": f.name,
                        "status": status,
                        "value_min_octets": meta.value_min_octets
                        if meta.HasField("value_min_octets")
                        else None,
                        "value_max_octets": meta.value_max_octets
                        if meta.HasField("value_max_octets")
                        else None,
                        "fields": len(field_names),
                    }
                )

    messages.sort(key=lambda x: (x["clause"], x["message"]))
    ies.sort(key=lambda x: (x["clause"], x["message"]))

    def fam(prefix):
        return [x for x in messages if x["clause"].startswith(prefix)]

    gmm = fam("8.2.")
    gsm = fam("8.3.")
    wrapper = [x for x in gmm if x["message_type_code"] == 0]
    gmm_types = [x for x in gmm if x["message_type_code"] != 0]
    by_status = {"complete": 0, "delegated": 0, "partial": 0}
    for x in ies:
        by_status[x["status"]] += 1
    return {
        "coverage_version": 1,
        "schema_version": json.loads(
            (PACKAGE / "evidence/nas_schema.descriptor.identity.json").read_text(encoding="utf-8")
        )["schema"]["schema_version"],
        "specification": "3GPP TS 24.501 V19.6.2",
        "source": "recomputed from evidence/nas_schema.descriptor.pb",
        "counts": {
            "messages_total": len(messages),
            "messages_5gmm": len(gmm_types),
            "messages_5gsm": len(gsm),
            "security_protected_wrappers": len(wrapper),
            "message_field_occurrences": sum(x["fields"] for x in messages),
            "message_occurrences_mandatory": sum(x["occurrences"]["mandatory"] for x in messages),
            "message_occurrences_optional": sum(x["occurrences"]["optional"] for x in messages),
            "message_occurrences_conditional": sum(x["occurrences"]["conditional"] for x in messages),
            "message_occurrences_with_iei": sum(x["occurrences"]["ie"] for x in messages),
            "ie_definitions_total": len(ies),
            "ie_definitions_complete": by_status["complete"],
            "ie_definitions_delegated": by_status["delegated"],
            "ie_definitions_partial": by_status["partial"],
        },
        "messages": messages,
        "information_elements": ies,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify instead of write")
    args = parser.parse_args(argv)
    data = build()
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=False) + "\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8").replace("\r\n", "\n") != text:
            print(f"DRIFT: {OUTPUT} does not match the descriptor; run with --write")
            return 1
        print("OK: coverage-full.json matches the descriptor")
        return 0
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    c = data["counts"]
    print(
        f"wrote {OUTPUT}: {c['messages_total']} messages ({c['messages_5gmm']} 5GMM + "
        f"{c['messages_5gsm']} 5GSM + {c['security_protected_wrappers']} wrapper), "
        f"{c['message_field_occurrences']} fields, {c['ie_definitions_total']} IEs "
        f"({c['ie_definitions_complete']} complete / {c['ie_definitions_delegated']} delegated / "
        f"{c['ie_definitions_partial']} partial)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
