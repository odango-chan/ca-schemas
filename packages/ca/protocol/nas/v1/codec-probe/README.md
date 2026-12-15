# nas-codec auxiliary probe (section G)

This directory holds the CA-authored harness that exercised the committed
`FileDescriptorSet` with the independent **nas-codec** engine at the pinned
commit `1ad5f90dc810967974d31d6bc311c827703bc6be`. It is a verification harness,
not a protocol model, and it is **not** part of CI.

Recorded results: [`../evidence/codec-probe.json`](../evidence/codec-probe.json).

> **Historical evidence.** The recorded probe ran against the pre-round-2
> schema (488 rules, 101-rule 0xC9 family). Round 2 did not change nas-codec
> and did not re-run the probe; the current schema has 833 rules and a
> 108-rule 0xC9 family. See
> [`../docs/codec-capability-gaps.md`](../docs/codec-capability-gaps.md) and
> [`../docs/full-schema-20261215.md`](../docs/full-schema-20261215.md) §8.4.

## What was measured

| Step | Result |
|---|---|
| Full descriptor `Load` with default options | **FAIL** `UNSUPPORTED_REGISTRY_VERSION`: engine build accepts registry version 1, schema registry is version 5 |
| Full descriptor `Load` with `SupportedRegistryVersions:[5]` | **FAIL** `INVALID_DESCRIPTOR`: `PduSessionEstablishmentAccept.authorized_qos_rules has no IEI but format 6` (mandatory imperative IE) |
| 0xC9 verification subset `Load` | **PASS** (93 filtered rules / 101 full 0xC9 rule family; 81 messages retained, 1 `(nas_message)`) |
| `2e0501c9` decode → encode | **PASS**, round-trip equal |
| `2e0501c9591a` (5GSM cause) decode → encode with caller context | **PASS**, round-trip equal |
| `2e0501c9280100` (5GSM capability) decode → encode with caller context | **PASS**, round-trip equal |
| `2e0501c92a0100` (unknown IEI 0x2A) | **FAIL** `UNKNOWN_IEI` (fail closed) |
| `7e00640f` (5GMM STATUS, outside the subset) | **FAIL** `UNKNOWN_EPD` (subset scope, not a schema claim) |
| Python → Go protobuf exchange (13 bytes, 5 populated fields) | **PASS**, engine encoded `2e0501c9591a` |

The full descriptor is **not** loaded by this engine build today. The subset is
derived deterministically from the same authoritative schema and is only an
auxiliary probe; it must never be reported as full-descriptor verification.
The blockers are classified in `evidence/codec-probe.json` as engine capability
gaps / vocabulary mismatches, not schema defects (see also
`docs/codec-capability-gaps.md`).

## Reproducing

Prerequisites: Go toolchain, a checkout of `odango-chan/nas-codec` at commit
`1ad5f90`, a local copy of the module cache for `google.golang.org/protobuf
v1.36.12`.

1. Build the verification subset from the committed schema (local only; the
   output must be outside the repository):

   ```sh
   python scripts/build_nas_codec_probe_subset.py --out /tmp/nas_0xc9_subset.descriptor.pb
   ```

2. Point a `go.mod` at the pinned engine and the committed descriptor set:

   ```
   module codecprobe
   go 1.26.2
   require (
       github.com/odango-chan/nas-codec v0.0.0
       google.golang.org/protobuf v1.36.12
   )
   replace github.com/odango-chan/nas-codec => /path/to/nas-codec-at-1ad5f90
   ```

3. Build and run:

   ```sh
   go build -o codecprobe .
   PROBE_ACCEPT_REGISTRY=5 \
   PROBE_CONTEXT=ue_indicates_5gsm_cause,ue_indicates_5gsm_capability \
   ./codecprobe /tmp/nas_0xc9_subset.descriptor.pb \
     2e0501c9 2e0501c9591a 2e0501c9280100 2e0501c92a0100 7e00640f
   ```

   `PROBE_ACCEPT_REGISTRY` passes `LoadOptions.SupportedRegistryVersions`;
   `PROBE_CONTEXT` supplies the caller decisions the
   `EXECUTABLE_WITH_CONTEXT` condition rules require; `PROBE_PB_FILE` /
   `PROBE_PB_MESSAGE` optionally encode a protobuf binary produced by Python.

## Vectors

The three valid vectors are minimal, spec-conformant 5GSM vectors derived from
TS 24.501 table 8.3.7.1.1 (header only; header + one TV IE; header + one TLV
IE). **No OpenAMSM C-oracle golden vector exists in this repository tree**, so
the vectors are not an independent oracle; they are recorded with their
derivation and are used only to measure engine behaviour on the schema.
