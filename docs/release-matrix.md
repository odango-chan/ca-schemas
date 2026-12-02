# CA Schemas Release Matrix

Tracking: [#1](https://github.com/odango-chan/ca-schemas/issues/1) foundation registry.
This document is the single status surface for every CA-used Schema family. It records what is
registered, what can be built, what has been verified, what is published, and what is consumed by
another repository or product.

`Issues #1 / PR #2` remain the historical record. This matrix is maintained by the public candidate
branch `feat/public-registry-successor-20261202`, which is a clean successor of `main` and does not
import the historical payload commits.

## Status vocabulary

These five words are used with a fixed meaning. A package may be at several of them at once, but a
later word is never implied by an earlier one.

| State | Meaning |
| --- | --- |
| **registered** | Identity, version, provenance and a lock file exist in a repository tree. |
| **buildable** | A deterministic artifact can be produced from the registered inputs by a checked-in tool. |
| **verified** | The specific acceptance checks for that artifact were executed and recorded with evidence. |
| **published** | An immutable release (tag + assets) exists in an authorized channel. |
| **consumed** | A downstream repository or product depends on that exact published identity. |

Two more markers are used where an acceptance was deliberately not executed: `NOT_RUN`, and
`BLOCKED` when an external decision or right is missing. "Pending" is never used for either.

## Fixed snapshot pins

| Pin | Value |
| --- | --- |
| 3GPP R19 OpenAPI snapshot | `env-openamsm` `989e064cc02d4851d1e334a226bbcfd37524d5a3` |
| 3GPP source directory | `upstream/openamsm/lib/sbi/support/r19-20260402-openapitools-7.20.0/standard` |
| OpenAMSM product version | `2.8.0` |
| 3GPP TS 29.502 | `V19.5.0`, OpenAPI `info.version 1.4.0` |
| 3GPP TS 29.571 | `V19.6.0` (base) |
| 3GPP TS 29.510 | `V19.6.0` |
| 3GPP TS 29.518 | `V19.6.0` |
| CA-SL / Compiler contract | CA-SL `1.6.0`, Compiler API `/2` |
| MAS Owner contract | `openamsm.mas.owner-contracts` `1.6.0`, `connectionagent.io/v1.6.0` |

## Release channel

The only authorized channel is a `schema-*` annotated tag in this repository, consumed by
`.github/workflows/release.yml`. It publishes only packages where **all** of the following hold:
`publication.release_enabled: true`, `package.status: released`, `publication.rights_status: approved`,
`validation.status: passed`, `release.status: released`, non-empty `publication.license`, and
non-empty `files`. The rule is enforced in `scripts/validate_registry.py`, re-enforced in
`scripts/package_release.py`, and regression-tested by `tests/test_release_guard.py`.

As of this revision **no tag and no release exists** in `odango-chan/ca-schemas`; every package below
has `release_enabled: false`. Nothing in this matrix is published.

---

## A. 3GPP original OpenAPI — 5GC SM lifecycle R19

| Field | Value |
| --- | --- |
| Package ID | `3gpp.5gc.sm-lifecycle.r19` |
| Package version | `0.1.0` |
| Source version / locked snapshot | TS 29.502 V19.5.0, TS 29.571 V19.6.0, TS 29.510 V19.6.0, TS 29.518 V19.6.0; snapshot `3gpp-r19-sm-lifecycle-original-20261201` over the fixed pin above |
| Producer | `odango-chan/env-openamsm` (byte source) → `odango-chan/ca-schemas` (identity and lock) |
| Channel | none — `release_enabled: false` |
| Rights | **blocked**: no documented right to redistribute the 3GPP YAML or its copyright notices |
| Consumers | `ca-skills` SR-031 source bundle; Compiler `/2` through the SR-031 publisher bridge |
| Verification | byte identity 4/4 files, `$ref` closure 4 files / 119 components, per-selection 102 / 97 / 49 |
| State | registered (historical tree only, not in the public candidate), buildable, **verified**, not published, not consumed publicly |
| Blocker / next step | Rights decision and sign-off by the repository owner, recorded in `docs/publication-and-rights.md`; only then re-add `standard/` bytes and re-run `scripts/validate_registry.py` |

Selection roots (all `POST`, JSON part `jsonData`):

| Selection | Operation | Path | Request root | Closure |
| --- | --- | --- | --- | --- |
| create | `PostSmContexts` | `/sm-contexts` | `SmContextCreateData` | 4 files / 102 components |
| modify | `UpdateSmContext` | `/sm-contexts/{smContextRef}/modify` | `SmContextUpdateData` | 3 files / 97 components |
| release | `ReleaseSmContext` | `/sm-contexts/{smContextRef}/release` | `SmContextReleaseData` | 2 files / 49 components |

## B. OpenAMSM used Schema view — patched / modified codegen

| Field | Value |
| --- | --- |
| Package ID | `openamsm.codegen.modified.r19` (**proposed**, not registered) |
| Package version | none |
| Source version / locked snapshot | Same R19 snapshot, `.../patched` and `.../modified` directories |
| Producer | `odango-chan/env-openamsm` |
| Channel | none |
| Rights | **blocked**, same 3GPP basis as family A |
| Consumers | none established — the codegen view has no declared consumer yet |
| Verification | `patched` is byte-identical to `standard` for TS 29.502 (no diff); `modified` differs (+579 / −546 lines) and its request closure still closes: 6 files / 750 271 bytes / 0 unresolved |
| State | not registered, buildable from the pin, **partially verified** (`$ref` closure only), not published, not consumed |
| Blocker / next step | Confirm whether any consumer needs the `modified` codegen view. If yes, register it as its own identity with `kind: ca-maintained-derived` and prove the patched/modified delta line by line; if no, record the family as intentionally unpublished |

`patched` is not given its own identity while it is byte-identical to `standard`; two identities over
the same bytes would violate the one-identity-per-content rule.

## C. CA-maintained derived Schema — RATTYPE overlay

| Field | Value |
| --- | --- |
| Package ID | `ca.3gpp.5gc.sm-lifecycle.r19` |
| Package version | `0.1.0` |
| Source version / locked snapshot | Base TS 29.571 V19.6.0 + CR-0722 rev 1 “RAT Type”, C4-262281 / CP-261046, approved, introduced in V19.7.0 |
| Overlay | `RATTYPE-001` on `/components/schemas/RatType` in `standard/TS29571_CommonData.yaml` |
| Producer | `odango-chan/ca-schemas` |
| Channel | none — `release_enabled: false` |
| Rights | **blocked** for the derived bundle (contains the base 3GPP file); the CA overlay text alone is CA-owned |
| Consumers | none established |
| Verification | overlay shape: `anyOf` has exactly 2 members, the enum branch contains `HSPA_EVOLUTION` and is all strings, the open branch is an enum-free string; base relation: only `TS29571_CommonData.yaml` changes, 248 010 → 248 011 bytes, the other 3 files stay byte-identical; `$ref` closure 4 files / 119 components |
| State | registered (historical tree only), buildable, **verified**, not published, not consumed |
| Blocker / next step | Family A rights decision first. The overlay itself can be published independently as a patch artifact if a consumer needs it before the base is publishable |

## D. MAS Owner contract 1.6.0

| Field | Value |
| --- | --- |
| Package ID | `openamsm.mas.owner-contracts` |
| Package version | `1.6.0` |
| Owner identity | `urn:openamsm:mas:tool-contracts`, `connectionagent.io/v1.6.0` |
| Source version / locked snapshot | `env-openamsm` `989e064c…`, product 2.8.0, snapshot `openamsm-mas-owner-contract-v1.6.0-20261201`, upstream archive `c27e1761…` |
| Producer | OpenAMSM owner (`openamsm.smf.mas`) via `contracts/mas/publish_v1_6_0.py`; registered in `odango-chan/ca-schemas` |
| Channel | none — `release_enabled: false`, `rights_status: review-required` |
| Rights | **blocked**: owner publication authorization for redistribution not recorded |
| Consumers | none established |
| Verification | 59/59 files match declared `byte_length` and `git_blob_sha1`; contract surfaces present: Capability, Callable, Evidence, Receipt, Proof, Deployment Binding, Reconcile, Schema set |
| State | registered (historical tree only), buildable, **verified** (file identity + surface inventory), not published, not consumed |
| Blocker / next step | Owner authorization for public redistribution; until then the content stays in the controlled build area with identity preserved |

Surface inventory as declared by the owner package:

| Surface | Count / path |
| --- | --- |
| Public Capability / Callable pairs | 22 |
| Runtime internal-only Callables | 1 (`mas.exact-original-reconcile`) |
| Legacy operations explicitly not published | 7 |
| Operations declared in owner source | 23 |
| Capability contracts | `capability-contracts.yaml` |
| Evidence guarantees | `evidence-guarantees.yaml`, 23 guarantees |
| Receipt / Proof | `receipt.schema.json`, `proof.schema.json`, `reconcile-decision.schema.json` |
| Tool catalog | `tool-catalog.yaml` |
| Operation input/output Schemas | `schemas/*.json`, 24 files |
| Publication Schemas | `publication/*.schema.json`, 4 files |

## E. NAS / NGAP — Provider trusted decode result

| Field | Value |
| --- | --- |
| Package ID | not assigned |
| Source version / locked snapshot | not pinned |
| Producer | expected `odango-chan/ca-client-tools` (Provider /2) and/or the 5GC Provider |
| Channel | none |
| Rights | not assessed |
| Consumers | CA Runtime / Agent codec path |
| Verification | `NOT_RUN` |
| State | **not registered**, not buildable, not verified, not published, not consumed |
| Blocker / next step | Establish the Provider trusted-decode-result contract as the pinned source of truth, then register NAS and NGAP as separate packages with their own coverage and gap lists. See the campaign notes for the 0xD1 READ candidate status |

NAS and NGAP are never inferred from binary request parts of an OpenAPI document; they are a separate
Provider/Codec publication (see `docs/package-format.md`).

## F. 3GPP Operation / Capability catalog

| Field | Value |
| --- | --- |
| Package IDs | `ca.3gpp.nsmf-pdusession.capabilities.r19` (16), `ca.3gpp.nnrf-nfmanagement.capabilities.r19` (14), `ca.3gpp.namf-communication.capabilities.r19` (23) |
| Package version | `0.1.0` each |
| Source version / locked snapshot | TS 29.502 V19.5.0, TS 29.510 V19.6.0, TS 29.518 V19.6.0 over the fixed pin |
| Producer | `odango-chan/ca-schemas` |
| Channel | candidate ZIPs via `.github/workflows/validate.yml` only; **not** release channel |
| Rights | `not-applicable` (CA-authored metadata, no 3GPP bytes) |
| Consumers | none established |
| Verification | 53 capabilities = 40 service + 13 callbacks; every `standardRef` resolves in the pinned document, claimed TS version equals the document's own version, `operationId` matches, callback classification derived from the pointer matches, `runtime.callable` is null and `runtimeEligible` false for all 53 |
| State | registered, buildable (deterministic ZIPs), **verified**, not published, not consumed |
| Blocker / next step | CA owner approval of publication scope, evidence references and an explicit license. Discovery metadata only: it confers no Runtime exposure and no Interface Package Schema or Callable export |

Per-family split:

| Family | Capabilities | Service ops | Callbacks | OpenAMSM implemented | Not implemented |
| --- | --- | --- | --- | --- | --- |
| Nsmf PDUSession | 16 | 10 | 6 | 8 | 8 |
| Nnrf NFManagement | 14 | 14 | 0 | 8 | 6 |
| Namf Communication | 23 | 16 | 7 | 3 | 20 |
| **Total** | **53** | **40** | **13** | **19** | **34** |

Standard definition, OpenAMSM implementation and Agent-callable status are three separate fields and
must not be collapsed: a standard operation existing in the catalog says nothing about whether
OpenAMSM implements it or whether an Agent may call it.

## G. Compiler and Studio consumption

| Gate | State | Detail |
| --- | --- | --- |
| Compiler `/2` Check → Build → Verify | `PASS` | Real Compiler (`ca-skill-compiler` `15935d3`, Go 1.26.1) over the SR-031-produced Schema-only package: `TestRealSR031SchemaOnlyPackage` PASS in 0.18 s. Immutable identity reported by the Compiler: `urn:connectionagent:openamsm:openapi-3gpp:dc83ccbf5be54dcc7112dd43ba95ea6fa5975550:postsmcontexts-requestbody-jsondata@0.1.0-proposed`, owner `urn:3gpp:ts:29.502`, root `openapi-source/standard/TS29502_Nsmf_PDUSession.yaml#/components/schemas/SmContextCreateData`, 4 files |
| Schema-only export shape | `PASS` | One `schema` export rooted at `SmContextCreateData`; `capability` = 0, `callable` = 0 exactly as the Schema-only contract requires |
| Studio import / reload | `BLOCKED` (NOT_RUN for acceptance) | Studio is pinned to the legacy v1alpha5 / Compiler 2.0.2 admission gate; migration tracked by [ca-skill-studio-demo#308](https://github.com/odango-chan/ca-skill-studio-demo/issues/308), which waits on a formal Compiler `/2` release, not a merged candidate |
| SR-031 publisher release readiness | `BLOCKED` | Lock status is hard-coded `PROPOSED_PENDING_SOURCE_SIGN_OFF`; no code path writes `SIGNED_OFF`/`RELEASE_READY`; release also needs the source sign-off, the token and the repository variable. Known defect: signing the committed lock makes the audited gate report `LOCK_DRIFT`, so the release job cannot go green after sign-off without a publisher fix |

## Known defects and risks

| ID | Sev | Item |
| --- | --- | --- |
| R-01 | P1 | Window: a Windows checkout with `core.autocrlf=true` materializes the payload with CRLF, so packaged bytes no longer match the lock's `byte_length` (e.g. 209 141 vs 203 425). Byte-identity evidence must be produced with line-ending conversion disabled. CI runs on Linux and is unaffected |
| R-02 | P1 | SR-031 `LOCK_DRIFT` contradiction blocks the release path even after an external sign-off |
| R-03 | P2 | The `modified` OpenAMSM codegen view has no declared consumer, so its package identity is proposed but not registered |
| R-04 | P2 | Capability `direction` is not a reliable discriminator for callbacks; classification must be derived from the JSON pointer |
| R-05 | P2 | Historical PR #2 commits and Actions artifacts may still expose previously removed OpenAPI, overlay and private MAS files; the public candidate avoids them but their removal needs a repository-owner decision |
| R-06 | P1 | Commit aliasing: the SR-031 bundle binds `dc83ccb…` (fetched source HEAD) while the registry locks pin `989e064c…`. All four packaged files and the whole snapshot directory are byte-identical across both commits, so no content is in dispute, but two identities over one content set must be reconciled to a single declared commit before any release |

## Evidence index

All evidence was produced on the fixed pins above and is reproducible with the commands listed in
`docs/reviews/2026-12-02-public-successor.md`. Digest values are recorded there as well.
