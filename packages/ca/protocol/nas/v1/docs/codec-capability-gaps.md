# nas-codec capability gaps (section G classification)

Pinned engine: `odango-chan/nas-codec` commit `1ad5f90dc810967974d31d6bc311c827703bc6be`
(`origin/main`), module `github.com/odango-chan/nas-codec`, public contract
`contracts/nascodec/v1/nas_options.proto` (sha256
`f4a6ba8994c59977828deb3460bb8630188a7f47e559306ac357c6ccd0aa79c9`).

Recorded probe output: [`../evidence/codec-probe.json`](../evidence/codec-probe.json).
Harness: [`../codec-probe/`](../codec-probe/README.md).

The engine was **not** modified in this round. The gaps below are recorded, not
implemented.

> **Round-2 status (2026-12-15).** This probe evidence and the 0xC9 subset
> results below were recorded against the pre-round-2 schema (488 rules, a
> 101-rule 0xC9 family). Round 2 did not change nas-codec and did **not**
> re-execute this probe. The current schema has 833 rules and a 108-rule 0xC9
> family; the full-descriptor blockers below still apply. Treat the recorded
> probe as historical until it is re-run; do not cite it as current Codec
> validation. See [full-schema-20261215.md](full-schema-20261215.md) §8.4.

## 1. Full DescriptorSet could not be loaded

| Order | Attempt | Result |
|---|---|---|
| 1 | `Load(descriptor, LoadOptions{})` | `UNSUPPORTED_REGISTRY_VERSION`: rule registry version 5 is not supported (engine accepts `[1]`) |
| 2 | `Load(descriptor, LoadOptions{SupportedRegistryVersions:[5]})` | `INVALID_DESCRIPTOR`: `PduSessionEstablishmentAccept.authorized_qos_rules has no IEI but format 6` |

Attempt 2 is the first blocker after the version gate: a mandatory (imperative)
information element of format `LV-E` without an IEI. The full schema keeps the
TS 24.501 imperative-part model (mandatory IEs with format V/LV/LV-E and no
IEI); the engine's message model only accepts non-IEI fields as fixed-octet
`V` header fields.

## 2. Gap classes (generic, not per message)

| ID | Missing capability | Rule / schema fact | Affected messages / IEs | Evidence | Contract or Engine |
|---|---|---|---|---|---|
| C-REGISTRY-VERSION | Engine accepts only its own rule-registry vocabulary version (`ContractRulesRegistryVersion = 1`) | schema `rules_registry_version: 5` (was 4 before this round) | whole descriptor | attempt 1 error; `schema.go:16-21,327` | Engine build constant / contract versioning (caller can override `SupportedRegistryVersions`) |
| C-IMPERATIVE-IE | Mandatory IEs without IEI in format V/LV/LV-E | TS 24.501 clause 8 tables list M rows with empty IEI and format V/LV/LV-E (e.g. `authorized_qos_rules` LV-E, `abba` LV, `five_gs_mobile_identity` LV-E, `payload_container` LV-E) | every 5GMM message (imperative IEs), all 5GSM messages with a mandatory LV/LV-E IE (e.g. 8.3.1, 8.3.2, 8.3.12) | attempt 2 error; `message.go:83-89` | Engine: IE occurrences are only recognised when `iei` is present |
| C-HALF-OCTET-HEADER | Half-octet mandatory header fields (5GMM octet 2: security header type bits 1..4 + spare half octet bits 5..8) | all 5GMM messages; `(nas).value_bits: 4` | 37 5GMM messages | `message.go:151-158` headerFieldWidth requires a fixed octet width; measured in full load only indirectly (attempt 2 fails earlier) | Engine |
| C-SECURITY-WRAPPER | Security-protected 5GS NAS message (8.2.28) as a dispatchable message | no message type code, no message-type selector field | `SecurityProtected5gsNasMessage` | `message.go:94-108` requires a selector; the wrapper has none | Engine (wrapper is not a message type) |
| C-RULE-KINDS | `ALTERNATE_IEI`, `LENGTH_WIDTH`, `PLACEMENT`, `CONSISTENCY` rules cannot execute | 0xC9 rule family contains LENGTH_WIDTH ×3, PLACEMENT ×1, ALTERNATE_IEI ×1, CONSISTENCY ×1 | 0xC9 and any message family reusing those rules | `message.go:10-20` supportedRuleKinds; `decode.go:94` `ErrUnsupportedRule`; a 0xC9 subset with all 101 probe-time rules still Loads, so the kinds fail closed when executed | Engine |
| C-UNKNOWN-IEI | Unknown IEI is an error rather than preserved in `unknown_information_elements` | decoder-only collection exists in 0xC9 | 0xC9 | vector `2e0501c92a0100` → `UNKNOWN_IEI` | Engine (by design: strict fail-closed) |

## 3. What the engine did execute (0xC9 verification subset)

Deterministic subset derived from the same committed schema (see
`scripts/build_nas_codec_probe_subset.py`): one `(nas_message)`
(`PduSessionModificationRequest`), the information-element closure reachable
from it, and the 101 rules reachable from 0xC9 at probe time (93 kept when the
8 unsupported/incomplete rules are filtered out). The current schema has 108
0xC9-reachable rules; the probe was not re-run.

Successful runs (both the 93-rule filtered subset and the full 101-rule
probe-time subset load and behave identically on these vectors):

- `2e0501c9` → decode 4 fields → encode → `2e0501c9` (byte-identical)
- `2e0501c9591a` (5GSM cause) → decode 5 fields → encode → `2e0501c9591a` (byte-identical)
- `2e0501c9280100` (5GSM capability) → decode 5 fields → encode → `2e0501c9280100` (byte-identical)
- Python-built protobuf (`PduSessionModificationRequest`, 13 bytes, 5 fields) → Go `proto.Unmarshal` → engine encode → `2e0501c9591a` (byte-identical to the hand-derived vector)

The optional-IE encode calls require caller context
(`ue_indicates_5gsm_cause`, `ue_indicates_5gsm_capability`); without it the
engine fails closed with `MISSING_CONTEXT`, as designed.

## 4. Not run / external input gaps

- No 5GMM message or non-0xC9 5GSM message was decoded/encoded through the
  engine (the subset deliberately contains only 0xC9).
- No OpenAMSM C-oracle golden vector is present in this repository tree. The
  vectors used are minimal spec-conformant vectors derived from table
  8.3.7.1.1 and TS 24.007 framing; they are not an independent oracle.
- The engine's `Load` accepts 0xC9 with the full 101-rule probe-time registry;
  execution of the unsupported rule kinds was not attempted.
- The full DescriptorSet remains the schema of record; the subset is not a
  substitute for full-descriptor verification.
