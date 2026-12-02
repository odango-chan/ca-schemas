# ca-schemas PR #2 — R3 Nnrf DeregisterNFInstance static correction (2026-12-01)

## Source and previous snapshot

- Pre-change `ca-schemas` Head: `f6059d2e4146c39981e737316d47a56378ab4be3`
- Previous R2 report: `docs/reviews/2026-12-01-pr2-r2.md`. R2's Nnrf 7/7 count was provisional and is superseded **for Nnrf** by this R3 evidence.
- Pinned, read-only OpenAMSM source: `odango-chan/env-openamsm@989e064cc02d4851d1e334a226bbcfd37524d5a3`.

## Proven incorrect no-implementation classification

The original Nnrf inventory marked `DeregisterNFInstance` (3GPP TS 29.510 V19.6.0, `DELETE /nf-instances/{nfInstanceID}`) as `not_implemented` because no same-named function was present in `nnrf-handler.c`. This was **incorrect**.

Positive route/FSM evidence at the pinned source:

1. `upstream/openamsm/src/nrf/nrf-sm.c` (Git blob `3cefec969fd8bfc6123f0d3666f1316d4b30813b`): `nrf_state_operational` dispatches requests for an existing `/nf-instances/{id}` to the per-NF FSM, and removes the NF instance after transition to `nrf_nf_state_de_registered`.
2. `upstream/openamsm/src/nrf/nf-sm.c` (Git blob `dab999bb4669648cd9594470a4bdf9b11ef02efd`): `nrf_nf_state_registered` handles `OGS_SBI_HTTP_METHOD_DELETE`, sends HTTP `204 No Content`, then transitions to `nrf_nf_state_de_registered`.

This is positive implementation evidence; no upstream patch is needed. A missing dedicated `nnrf-handler.c` function cannot establish absence when the route is implemented inside an FSM.

## Corrected inventory status

- Nnrf: **14 total, 8 `implemented`, 6 `not_implemented`**.
- `DeregisterNFInstance`: `verificationStatus: static_audit_passed`, `exposure: server_endpoint`, `agentExposure: NOT_EXPOSED`, `runtimeEligible: false`, `callable: null`.
- The **remaining 13** Nnrf operations retain `static_candidate` status, including their existing evidence quality; a complete Nnrf source audit is **not** claimed.
- Nsmf 16 (8/8) and Namf 23 (3/20) were not changed. Across the three inventories, the new source-classification snapshot is **53 total: 19 implemented / 34 not_implemented**. These are not runtime-verified Agent-callable operations.

## Correction mechanics and follow-ups

- Update `capability-inventory.yaml` and its exact Git blob SHA / byte length in `source.lock.yaml`; update metadata counts and regression fixtures.
- Retain the same package version `0.1.0` because this is an unreleased PR **candidate**, not a published immutable release.
- CI must independently validate this Head and rebuild all candidate archives. No tag or GitHub Release is authorized.
- Remaining Nnrf/Namf negative classifications need a route + FSM + builder/callback source audit, not only a search for a matching function name.

## Review status

R3 corrects a **P1 false-negative implementation classification**. This does not clear the rights, OAS3 Link/Validate, Compiler/Studio, or MAS Standard Binding blockers from R2. PR #2 remains Draft.
