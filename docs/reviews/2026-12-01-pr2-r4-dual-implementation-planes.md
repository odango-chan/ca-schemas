# ca-schemas PR #2 — R4 dual implementation planes (2026-12-01)

## Fixed snapshots

- ca-schemas pre-change Head: `9407ee0fc443b1852669797166da49a0b32e3afa`
- OpenAMSM source: `odango-chan/env-openamsm@989e064cc02d4851d1e334a226bbcfd37524d5a3`
- CA Client Tools source: `odango-chan/ca-client-tools@950067baee55e32ef7f57c92518ee6163bd8f333`
- CA Client Tools Provider Catalog v3: `contracts/provider-bindings/v3/provider-bindings.yaml`, Git blob `49e5884d6cdef10f3b24eae57ee17ba437e1f17f`
- Provider package qualification: `2.0.0-rc.1` remains `TEST_FIXTURE_ONLY`.

## Finding

The previous inventory's single `implementation.status` conflated two independent directions:
1. OpenAMSM's source-side SBI server / outbound callback behavior.
2. CA Client Tools' outbound SBI client binding for a standardized service operation.

The pinned Client Tools snapshot has a shared h2c SBI transport and a generic SBI executor with JSON/binary/multipart machinery. However, the production Provider Catalog v3 contains no production `genericSBI` binding and no typed Callable whose source identity maps to any of these 53 versioned `3gpp:` references. Its three public Callables are custom MAS context read, NF metrics read, and NAS Codec READ. The MAS context query uses OpenAMSM's custom `Nsmf_MasContextQuery.yaml`; it is not a TS 29.502 Standard Operation. The metrics projection and NAS Codec are not SBI service clients.

Therefore, a generic executor is a reusable implementation foundation, **not** proof that any individual 3GPP Operation has a CA client implementation.

## R4 schema/model correction

- Inventory API is now `connectionagent.io/3gpp-capability-inventory/2`.
- `source.operationKind` explicitly distinguishes `service_operation` vs `callback_operation`, based on whether the standardRef JSON Pointer traverses `/callbacks/`. Do not infer this count from `source.direction`: a callback may also be marked `bidirectional` for OpenAMSM behavior.
- `openamsmImplementation` retains the pinned OpenAMSM source classification, role and evidence.
- `caClientToolsImplementation` independently records operation-specific client binding status, mode, verification and Catalog evidence.
- `runtime.agentExposure` remains a third independent dimension. Every record remains `runtimeEligible: false` and `callable: null`.
- Per-operation CA client classification: **40 service operations = 0 implemented / 40 not implemented** in the production Catalog; **13 callback operations = 13 not applicable** to the CA outbound SBI client. This does not assert that a separate Host/Plugin callback receiver exists.
- Shared foundation metadata records the Client Tools source commit, Catalog v3 blob, implemented transport/executor, zero production genericSBI bindings, and `TEST_FIXTURE_ONLY` package qualification.
- OpenAMSM source classification remains 19/34 across all 53: Nsmf 8/8, Nnrf 8/6 (including the R3 FSM-audited DeregisterNFInstance), Namf 3/20. The static audit quality differs by package; do not call all 19 a uniform product PASS.

## Explicit exclusions

No OpenAMSM upstream files, CA Client Tools files, original 3GPP YAML, CA RATTYPE-001 overlay, or MAS Owner 1.6.0 contracts are modified. No operation binding is invented, no Client Tools typed MAS/custom API is relabelled as a 3GPP operation, no 0xD1 Codec is counted as an SBI client, and no Agent exposure is granted. Compiler / Studio / live-NF acceptance remains NOT_RUN.

## Required post-change verification

The exact new ca-schemas Head must pass the full Registry tests, schema validation, Source Lock/blob checks, all six candidate package builds, and Portal build. PR #2 remains Draft; no Release/tag is created.
