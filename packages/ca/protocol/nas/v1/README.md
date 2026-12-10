# CA NAS ProtoBuf schema — PDU SESSION MODIFICATION REQUEST (technical validation)

> **Status: technical validation branch, not a released or registered package.**
> This package proves that ProtoBuf can carry the complete structure and the
> 3GPP encoding metadata of one 5GS NAS message. It does **not** implement a NAS
> binary codec, does not replace the Free5GC-based Codec, and does not modify any
> published contract. See [Boundaries and non-claims](#boundaries-and-non-claims).

## Purpose

The CA project needs one authoritative, machine-readable source for NAS protocol
structure that can generate Python today, Go later, and a NAS binary codec after
that, without maintaining a second protocol model. This package tests that
hypothesis on the hardest realistic sample: the 3GPP TS 24.501 V19.6.2
**PDU SESSION MODIFICATION REQUEST** (clause 8.3.7, table 8.3.7.1.1), including
its nested QoS rule, packet filter and QoS flow description structures.

The design rule is: **ProtoBuf describes protocol structure; ProtoBuf custom
options describe 3GPP wire encoding metadata; protoc descriptors are the only
generator input.** There is no separate CA Protocol IR and no second NAS IE
metadata catalogue.

## What is validated

| Requirement | Result | Evidence |
|---|---|---|
| ProtoBuf schema compiles with official protoc | PASS | 4 `.proto` files, protoc 37.0, exit 0 |
| Complete IE inventory of the message | PASS | 21 IEs: 4 mandatory header fields + 17 optional IEs, re-derived from table 8.3.7.1.1; `ie-inventory.json`, `docs/ie-inventory.md` |
| All nested IEs described structurally | PASS, with explicit delegation boundaries | QoS rules, QoS rule, packet filter list variants, all 25 packet filter component types, QoS flow descriptions/parameters, mapped EPS contexts, ePCO, MBS container, Service-level-AA container, Non-3GPP delay budget, URSP reports, Non-3GPP device information |
| proto3 optional presence | PASS | `OptionalPresenceTests` |
| repeated absent / present-empty distinction | PASS for IE presence via optional message wrapper; limitation documented | `RepeatedPresenceTests` |
| oneof mutual exclusion | PASS | `OneofTests` (packet filter components, QoS rule filter list, ePCO containers, Service-level-AA parameters, MBS session IDs, device connection information) |
| Enum wire values and forward compatibility | PASS | `EnumTests`, open enum preserves unknown 5GSM cause |
| Bit-level NAS fields | PASS (descriptor compared with a spec-derived expectation fixture) | `evidence/spec-bit-expectations.json`, `SpecDerivedComparisonTests` |
| Conditional appearance rules (message level and nested) | PASS (declared as stable rule IDs; not executable in ProtoBuf) | 17 message-level `R-MODREQ-*` rules + nested layout/conditional rules in `conditional-rules.json`; `SpecDerivedComparisonTests` |
| Custom options readable from Python descriptors | PASS | `CustomOptionTests`, `IeiCompletenessTests` |
| IEI / format / length / presence / order metadata completeness | PASS | descriptor compared with `evidence/spec-table-8.3.7.1.1.txt`, `ie-inventory.json` and TS 24.501 |
| Unknown IE / extension compatibility | PARTIAL | unknown IEs preserved in `unknown_information_elements`; order across known/unknown IEs needs an explicit `wire_position` (documented) |
| Versioned ABI for field numbers | PASS (policy documented + reserved-range enforcement by protoc) | field numbers independent from IEIs, reserved ranges 22–99/101–199 are permanently retired, new IEs start at 200; reuse is rejected by `protoc` and by `test_reserved_field_numbers_reject_reuse`. No renumbering golden exists yet. |
| Python `_pb2.py` + `.pyi` generation | PASS | committed under `generated/python/` |
| Pyright type checking and IDE-style typed access | PASS (local-only gate) | `evidence/pyright-report.json`, `examples/`; Pyright is not part of repository CI |
| NAS binary encoding / decoding | **NOT IMPLEMENTED** | `evidence/conformance.json`, boundary tests |

## Layout

```text
packages/ca/protocol/nas/v1/
  nas_options.proto         custom options: IE format/category/presence, IEI,
                            length, bit coordinates, conditional rules, delegation
  nas_5gsm_common.proto     shared enums (message type, cause, packet filter
                            component types, operation codes, ...)
  nas_5gsm_ies.proto        information element value-part structures
  nas_5gsm.proto            the message: header + 17 IE occurrences + unknown-IE
                            collection + reserved ABI ranges
  conditional-rules.json    stable conditional/layout rule registry (id, kind,
                            normative reference, description)
  ie-inventory.json         machine-checkable complete IE inventory
  free5gc-mapping.json      Free5GC NAS v1.3.1 implementation mapping
  pyrightconfig.json        Pyright project for the generated stubs + example
  examples/                 typed Python example (field completion / oneof access)
  generated/python/         protoc 37.0 output: *_pb2.py and *_pb2.pyi
  evidence/                 descriptor set, toolchain pin, conformance, pyright
  docs/                     IE inventory, design, Free5GC mapping
```

## Quick start

```sh
# regenerate with the pinned official protoc (never committed by magic)
python scripts/generate_nas_proto.py --protoc /path/to/protoc-37.0/bin/protoc

# run the package gates
python -m unittest tests.test_nas_proto_schema -v

# run the typed example
python packages/ca/protocol/nas/v1/examples/pdu_session_modification_request_example.py

# type check the generated stubs and example
pip install protobuf==7.37.0 pyright
pyright -p packages/ca/protocol/nas/v1 --pythonpath <python-with-protobuf>
```

Pinned toolchain and specification provenance: `evidence/toolchain.json`.
Actual commands and outputs: `evidence/commands.md`.

## Design in one page

- **Structure lives in messages/fields.** One message per information element.
  The message `PduSessionModificationRequest` has exactly one field per IE
  occurrence of table 8.3.7.1.1 (4 header fields + 17 optional IEs).
- **Wire encoding metadata lives in custom options.** `(nas)` on a field carries
  the IEI, IEI width (8 or 4 bits for type 1 IEs), format (V/T/TV/LV/TLV/LV-E/TLV-E),
  TS 24.007 category, presence, canonical encoding order, length-indicator width,
  value min/max octets, bit coordinates, and the normative clause/table.
  `(nas_ie)` on an IE message carries the 3GPP name, specification version,
  clause/table and value length bounds.
- **Conditional semantics are identifiers, not code.** Rules such as
  `R-QOSRULE-PACKET-FILTER-LIST-VARIANT`, `R-PROTOCOL...`, `R-EPCO-CONTAINER-LENGTH-WIDTH`
  or `R-SERVICE-LEVEL-AA-PAYLOAD-PAIRING` are stable IDs declared in
  `conditional-rules.json` with the normative reference. The ProtoBuf schema
  never embeds business logic; a future generator resolves the IDs.
- **ProtoBuf field numbers are a separate ABI namespace.** They are never derived
  from IEIs (`test_field_numbers_are_not_ieis`), never reused, and numbers
  22–99 and 101–199 are permanently retired; a future information element is
  assigned from 200 upward. `protoc` itself rejects any attempt to reuse a
  reserved number. Changing an IEI in a later 3GPP release changes option data
  only, not the ABI. The top-level message field numbers (1–21, 100) are frozen
  for this branch. Nested information-element message field numbers are **not
  frozen before registration**: this branch has no consumer, is not registered
  and is not released, so corrections to nested structure may adjust them; they
  are frozen when a package is registered.
- **Lists preserve protocol order and framing.** Repeated fields model IE content
  lists. Element framing that is not a plain length prefix (QoS rule identifier +
  2-octet length, packet filter direction/identifier + 1-octet length, PCO
  protocol identifier + 1-octet length, ...) is named by an element layout rule.
- **Specification delegations stay explicit.** Where TS 24.501 itself delegates a
  value structure to another specification (TS 24.008 for ePCO contents,
  TS 24.301/24.008 for mapped EPS parameter payloads, TS 24.539 for the port
  management container, TS 23.003 for identifiers, TS 24.526 for URSP connection
  capability identifiers), the field is typed octets with an explicit
  `spec_delegation` option. These are recorded specification boundaries, not
  silent simplifications. Only the packet filter structure — which the task
  explicitly forbids simplifying — is modelled down to every component type and
  value layout inside TS 24.501.

## Complete IE inventory

The full table is in [docs/ie-inventory.md](docs/ie-inventory.md). Summary:

| # | IE | IEI | Format | Total octets | Presence |
|---|---|---|---|---|---|
| 1 | Extended protocol discriminator | — | V | 1 | M |
| 2 | PDU session ID | — | V | 1 | M |
| 3 | PTI | — | V | 1 | M |
| 4 | Message identity | — | V | 1 | M |
| 5 | 5GSM capability | 28 | TLV | 3–15 | O |
| 6 | 5GSM cause | 59 | TV | 2 | O |
| 7 | Maximum number of supported packet filters | 55 | TV | 3 | O |
| 8 | Always-on PDU session requested | B (4-bit IEI) | TV | 1 | O |
| 9 | Integrity protection maximum data rate | 13 | TV | 3 | O |
| 10 | Requested QoS rules | 7A | TLV-E | 7–65538 | O |
| 11 | Requested QoS flow descriptions | 79 | TLV-E | 6–65538 | O |
| 12 | Mapped EPS bearer contexts | 75 | TLV-E | 7–65538 | O |
| 13 | Extended protocol configuration options | 7B | TLV-E | 4–65538 | O |
| 14 | Port management information container | 74 | TLV-E | 4–65538 | O |
| 15 | IP header compression configuration | 66 | TLV | 5–257 | O |
| 16 | Ethernet header compression configuration | 1F | TLV | 3 | O |
| 17 | Requested MBS container | 70 | TLV-E | 8–65538 | O |
| 18 | Service-level-AA container | 72 | TLV-E | 4–65538 | O |
| 19 | Non-3GPP delay budget | 73 | TLV-E | 6–65538 | O |
| 20 | URSP rule enforcement reports | 36 | TLV | 4–257 | O |
| 21 | Non-3GPP device information | 7C | TLV-E | 7–65538 | O |

The count was re-derived from the specification table, not from an existing
implementation. The Free5GC NAS v1.3.1 message struct declares 14 of the 17
optional IEs; the three Rel-19 IEs 73, 36 and 7C are absent there. See
[docs/free5gc-mapping.md](docs/free5gc-mapping.md).

## Specification facts, extraction artefacts and contradictions

Recorded because a schema must encode the specification, not silently repair it.
Values below were re-checked against the Word source (including merged-cell grid
spans), not only against a plain-text conversion:

1. **Non-3GPP device information, PDU session type is three bits.** Table
   9.11.4.41.1 and figure 9.11.4.41.1 give bits 3..1 with spare bits 8..4; the
   values are `001/010/011/101` = IPv4/IPv6/IPv4v6/Ethernet (1/2/3/5), the same
   PDU session type codes as table 9.11.4.11.1. A naive plain-text extraction of
   the table duplicates the merged "bit 2" column and can be misread as a
   four-bit field with values 6/7/9; that reading is wrong and is not used.
2. **ePCO configuration protocol is three bits.** TS 24.008 table 10.5.154
   defines "Configuration protocol (octet 3) bits 3 2 1"; bits 4..7 are spare
   and bit 8 is the extension bit.
3. **Maximum number of supported packet filters is 11 bits.** Table 9.11.4.9.1:
   bit 8 of the first value octet is the MSB and bit 6 of the second value octet
   is the LSB (8 + 3 bits); the range 17..1024 also requires 11 bits.
4. **5GSM capability, SDNAEPC bit.** Figure 9.11.4.1.1 shows an `SDNAEPC` bit in
   octet 4 bit 2, but table 9.11.4.1.1 does not define it in V19.6.2. The bit is
   represented with an explicit "undefined in this release" note.
5. **5GSM capability, reserved ATSSS-ST code points.** Table 9.11.4.1.1 lists
   codes 0..3 and marks the rest reserved; the enum keeps them open (proto3 open
   enum) rather than inventing names.
6. **Mapped EPS bearer contexts legacy IEI.** Table 8.3.7.1.1 note allows IEI
   `7F` from UEs compliant with version 15.2.1 or earlier. The schema models
   IEI `75` and registers the legacy codepoint as rule
   `R-MAPPED-EPS-LEGACY-IEI-7F`.
7. **Non-3GPP delay budget minimum length contradicts itself.** Clause 9.11.4.37
   says "minimum length of 8 octets" while table 8.3.7.1.1 says `6-n`. The
   schema follows the table (value minimum 3) and records the contradiction in
   the IE metadata; a validator may later choose to require the stricter clause.
8. **Ethernet header compression configuration length is not a defect.** The
   table's `TLV` length 3 and clause 9.11.4.28's "length of 3 octets" agree; the
   value part is one octet.

## Rights, provenance and publication status

- This package is **CA-authored, derived from 3GPP TS 24.501 clause references**
  and factual IE tables. It does not reproduce 3GPP specification text; the
  inventory records IE names, IEIs, formats and lengths needed to describe the
  protocol.
- `rights_status` is **review-required**. No license is granted, no
  redistribution or publication is authorized, and the package must not be
  registered, released or tagged until the repository owner records a rights
  decision (see `docs/publication-and-rights.md` and `CONTRIBUTING.md`).
- The source specifications themselves are **external evidence**, not committed
  documents: TS 24.501 V19.6.2 docx, TS 24.007 V19.5.0 and TS 24.008 V19.5.0 are
  identified by version, origin and (where available) hash in
  `evidence/toolchain.json`. The 24.007/24.008 archives are public 3GPP FTP
  downloads without a repository-held hash, so their provenance is
  "external, re-downloadable by version/URL", not "reproducible from this repo".

## Boundaries and non-claims

- ProtoBuf serialization success is **not** NAS binary encoding. There is no NAS
  encoder/decoder here. `evidence/conformance.json` states
  `nas_binary_encoding: NOT_IMPLEMENTED` and the tests enforce that no such
  symbol appears.
- No Free5GC replacement, no `ca-client-tools` Codec change, no Provider v3
  JSON/YAML contract change, no `ca-agent-next` Runtime/Host change, no Owner
  contract change.
- No package release, no tag, no merge. This branch is a Draft PR for review.
- The package is deliberately **not registered** in `catalog/index.yaml` and has
  no `manifest.yaml` or `source.lock.yaml`. This is an **explicit, owner-approved
  exception for a technical validation branch**, not a governance-compliant
  package: `CONTRIBUTING.md` requires every package change to add a manifest,
  lock and catalog entry, and the registry's `contract.kind` /
  `file.document_kind` enums have no protobuf contract kind. Registering it would
  require the registry schema change described in "Known limitations" below. Do
  not describe this branch as a registered or releasable package.
- The directory `packages/ca/protocol/nas/v1/` is a provisional validation
  layout. A future registered package must follow
  `packages/<namespace>/<domain>/<package-name>/` from `docs/package-format.md`
  and the `schema_version` values in this branch are validation metadata, not a
  released contract version.

## Known limitations and open issues

1. **repeated absent vs present-empty cannot be distinguished by ProtoBuf
   itself.** A bare `repeated` field serializes identically when absent and when
   present with zero elements. The IE-level distinction is preserved because the
   IE occurrence is an `optional` message (presence of the wrapper is the IE
   presence). Any future IE whose *value part* legitimately has an empty list but
   no other content would need an explicit presence marker. This is inherent to
   ProtoBuf, not a defect of this schema.
2. **Wire ordering across different IE fields is not representable.** ProtoBuf
   preserves order within one repeated field, not across fields. A byte-exact NAS
   re-encoder must either re-emit a canonical IE order (spec order) or keep
   `wire_position` in the unknown-IE collection. Byte-exact round-trip is
   therefore not claimed. The canonical order is recorded in `encoding_order`;
   the unknown-IE `wire_position` is decoder evidence, not a way for the
   ProtoBuf serializer to interleave known and unknown fields.
3. **Conditional semantics need a generator or validator.** `oneof` expresses
   mutual exclusion, but not "this oneof variant is required *because* a sibling
   enum has value X", nor length-field width selection, nor count/list agreement.
   Message-level inclusion conditions (clause 8.3.7.x), nested layout rules and
   direction-specific prohibitions are declared as stable rule IDs, and the tests
   verify they are registered and referenced; they are not executable logic in
   ProtoBuf.
4. **Delegated value structures remain delegated.** ePCO inner protocol contents
   (PPP/LCP/PAP/CHAP/IPCP), mapped EPS parameter payloads (TS 24.301/24.008),
   the port management container (TS 24.539), TMGI internal coding (TS 23.003),
   URSP connection capability identifier size (TS 24.526) and FQDN coding are
   typed octets with an explicit delegation. Fully modelling them would require
   additional per-specification schema packages, not a NAS IE schema shortcut.
5. **Unknown information elements are preserved with limits.** The collection
   records IEI, IEI width, format, length, value, `value_bit_offset` (for 4-bit
   type 1 IEIs) and `wire_position`. It cannot preserve a half-octet packing
   beyond the modelled offset if a future release changes type 1 IEI placement,
   and untyped ePCO containers keep their length-field width explicitly
   (`UnknownAdditionalParameter.length_field_octets`). An unknown packet filter
   component can only be round-tripped when its value length is known from the
   component type; otherwise decoding of the packet filter contents must stop.
6. **The security-protected NAS wrapper is out of scope.** This round models the
   content of a plain 5GSM message. The security-protected 5GS NAS message
   (EPD + security header type + MAC + sequence number, TS 24.007 clause
   11.2.3.1) is not modelled and is not claimed.
7. **Field numbers are semantic placeholders, not a wire contract.** The schema
   fixes ProtoBuf field numbers, but the authoritative wire identity remains the
   IEI in the custom options; a codec generator must not use field numbers as IEIs.
8. **Registry integration is unresolved.** ca-schemas currently publishes
   OpenAPI Source Bundles, capability inventories, Owner contract bundles, codec
   contracts and schema sets. It has no protobuf package kind, no generated-code
   file kind and no protobuf validation profile. Registering this schema needs a
   reviewed registry schema extension and CI profile (protoc pin, descriptor
   diff gate, generated-code drift gate). It is intentionally left outside the
   release registry in this validation.
9. **protoc / protobuf runtime pinning.** Generated Python is only valid with a
   compatible protobuf runtime; `requirements.txt` pins `protobuf==7.37.0` for
   the test suite. Regeneration must use the pinned official protoc; the
   descriptor set and generated files are committed to make CI independent of a
   local protoc. The repository CI does not install protoc, so the byte-level
   drift gate (`scripts/generate_nas_proto.py --check` and the protoc-dependent
   tests) is a local/maintainer gate until protoc provisioning is added.
10. **Python is the only generated language in this round.** Go generation is not
   performed (no unnecessary Go dependency was introduced). The descriptor set is
   the input a Go generator would consume.

## Next steps (Establishment / Release / 5GMM, Go, codec generator)

The recommended path is in [docs/design.md](docs/design.md#readiness-and-next-steps).
Short version:

1. Build a **generator** that reads `FileDescriptorSet` + `conditional-rules.json`
   and emits (a) a table-driven NAS encoder/decoder for the modelled message and
   (b) a validator that enforces mandatory/conditional rules.
2. Add the **remaining 5GSM lifecycle messages** (Establishment, Release) by
   reusing the IE messages already defined here; the IE structures are the
   expensive part and they are shared.
3. **5GMM** messages need their own IE family but the same option vocabulary and
   generator; do not fold 5GMM IEs into this file.
4. **Go** types can be generated from the same descriptor set with `protoc
   --go_out`; the custom options are language-neutral.
5. Resolve **registry governance** (protobuf package kind, descriptor drift gate)
   before registering or releasing anything.
6. Keep NGAP on ASN.1/APER; only reuse the upper-layer generation/diagnostic
   machinery, never the NAS IE schema.

## Specification provenance

- 3GPP TS 24.501 V19.6.2, `24501-j62-ch8-ch9.docx` (sha256
  `c9529ab7…ebcbcc`, chapters 8 and 9), from the pinned OpenAMSM upstream NAS
  support snapshot.
- 3GPP TS 24.007 V19.5.0 (ETSI/3GPP archive `24007-j50.zip`) for IE formats,
  categories, IEI and length-indicator rules.
- 3GPP TS 24.008 V19.5.0 (3GPP archive `24008-j50.zip`) for PCO/ePCO contents.

Full pin, version and hash: `evidence/toolchain.json`.
