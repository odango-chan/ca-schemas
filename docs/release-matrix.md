# CA Schemas Release Matrix

Tracking: [#1](https://github.com/odango-chan/ca-schemas/issues/1) foundation registry.
This document is the single status surface for every CA-used Schema family. It records what is
registered, what can be built, what has been verified, what is published, and what is consumed by
another repository or product. It lives on `main`, landed by squash merge `65a007f` from PR #3 after
independent review returned `APPROVE_FOR_READY`.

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
has `release_enabled: false`. Nothing in this matrix is published from this repository.

## Channel verification (executed this revision)

The gates were executed, not assumed:

| Check | Command | Result |
| --- | --- | --- |
| Release refuses an ineligible package | `python scripts/package_release.py --tag schema-ca-3gpp-nsmf-pdusession-capabilities-r19-v0.1.0 --output dist/release-attempt` | `Refusing release: package.status is not released`, exit 1, **zero** files written |
| Release-guard regression | `python -m unittest tests.test_release_guard` | PASS — non-zero exit and zero ZIP for all six candidate/excluded tags |
| Release **success** path (controlled probe) | copied the repository to a scratch tree and set one manifest to `released` / `release_enabled: true` / rights `approved` / `license: Apache-2.0` / `release.status: released` (its `validation.status` was already `passed`, so that field was preserved, not changed), plus the matching catalog entry, then ran `validate_registry.py` and `package_release.py --tag schema-ca-shared-artifact-slots-v0.1.0` | both exit 0: validator PASS on the eligible input (so the gate does not reject a legitimate package), and the release builder emitted `ca-package-ca-shared-artifact-slots-v0.1.0.zip` (2 694 B, sha256 `a31e947c…`) containing `source.lock.yaml` plus both declared files byte-identical. **Scratch tree only**: no tag, no Release asset, no repository state changed |
| Merged `main` CI | `.github/workflows/validate.yml` on `main` `65a007f` (run `46896815676`) | `success` |
| CI artifact matches a local build | downloaded artifact `ca-inventory-candidates` (10 573 B) from run `46893557399` and compared | all three inventory ZIPs byte-identical to the local builds (`b23ea61e…`, `ad7464ec…`, `5cab9a22…`), so the CI build is reproducible and the artifact is really downloadable |
| Owner-channel release | downloaded `env-openamsm` release asset `owner-mas-1.6.0` and compared with `SHA256SUMS` | sha256 `a4d5272b…` matches; see family D |
| Portal deployment (GitHub Pages) | `deploy.yml` on `main` `65a007f` (run `46896815771`) | **FAILED — external configuration blocker**: validate and build succeeded, `actions/configure-pages@v5` fails because GitHub Pages is not enabled for the repository (Pages API 404). Entry point: repository Settings → Pages → Source = GitHub Actions. The portal itself builds locally (`4 visible package(s)` **at the intermediate state `8ef61fb`, before the shared-Schema package was added - `65a007f` itself had 3 manifests and `main` now has 5, so the figure is a snapshot of neither endpoint**) |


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
| Consumers | **no consumer found outside the producer's own tree.** `git grep -E '(patched|modified)/'` in the pinned `env-openamsm` checkout (`dc83ccb…`) returns **6 tracked files / ~106 lines** — all of them the producer's own in-tree `lib/sbi/support/*/generator.sh` and one `README.md` that build the C from those YAML views, i.e. self-references; excluding `lib/sbi/support` yields **zero** hits, and no `patched/` directory exists at that commit. Boundary: absence of a reference is not proof that no out-of-tree consumer exists |
| Verification | `patched` is byte-identical to `standard` for TS 29.502 (no diff); `modified` differs (+579 / −546 lines) and its request closure still closes: 6 files / 750 271 bytes / 0 unresolved |
| State | not registered, buildable from the pin, **partially verified** (`$ref` closure only), not published, not consumed |
| Blocker / next step | Rights are blocked as for family A. The identity question is **evidenced rather than assumed**: the only references to the `patched`/`modified` views are the producer's own in-tree generator scripts, so **no separate package identity is created and the family is recorded as intentionally unpublished** pending a real consumer. Re-open if one appears: the `modified` view is known to differ from `standard` (+579 / -546 lines on TS 29.502) and closes with 6 files / 750 271 bytes / 0 unresolved refs, so registration would need no re-derivation |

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
| Channel | **published** in the owner's authorized private channel: `env-openamsm` release `owner-mas-1.6.0` (published 2026-11-30) with assets `openamsm-mas-owner-1.6.0.zip` and `SHA256SUMS` |
| Rights | the owner publication exists; **re-publication in this public repository is pending owner authorization**, so only the public re-publication is blocked |
| Consumers | authorized consumers of the owner channel; nothing is registered as consuming the `ca-schemas` identity yet |
| Verification | published asset downloaded and checksum-verified: 35 872 B, sha256 `a4d5272b8a71ca673293eb837834d588465cb5b6a7e8279da5f4f2a68a99d027`, equal to both the release `SHA256SUMS` and the API asset digest; the archive holds exactly the 59 registered files, all 59 byte-identical by `byte_length` + `git_blob_sha1`, zero extra files; `buildIdentity sha256:5837a9a0…` and `publicationDigest sha256:630e8206…` equal the registered lock metadata |
| State | **published** (owner channel), registered, buildable, **verified**; not published in this repository; not consumed here |
| Blocker / next step | Owner authorization for public re-publication. Identity and content are already preserved and verified, so no re-derivation is needed |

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

## E. NAS / NGAP — Provider typed Codec READ contracts

The family is defined by a Provider decode **contract**, not by an inferred OpenAPI Schema. NAS is
registered; NGAP has nothing to register yet.

### E.1 NAS 5GSM PDU Session Release Request Codec READ

| Field | Value |
| --- | --- |
| Package ID | `ca.codec.nas-5gsm.release-request-read` |
| Package version | `0.1.0` |
| Contract identity | `urn:wtlab:ca-client-tools:openamsm:codec-nas-pdu-session-release-request-output:v1` |
| Source version / locked snapshot | `ca-client-tools` main `99541d9c987ca867f289b98b6ba009eafe3c23af`, snapshot `ca-codec-nas-5gsm-release-request-read-20261202`; schema 24 692 B sha256 `3ae22658…`, conformance 34 991 B sha256 `17a243ee…` |
| Producer | `odango-chan/ca-client-tools` (Provider `/2`); normative origin `ca-agent-next` |
| Channel | candidate only; `release_enabled: false` |
| Rights | `review-required`; the schema is CA-authored, already public in `ca-client-tools`, and uses CA's private projection namespace `urn:wtlab:` |
| Consumers | CA Provider codec path (`invokeNASCodecRead`), CA Runtime; Provider candidate status `TEST_FIXTURE_ONLY` |
| Verification | schema valid Draft 2020-12; both files exported verbatim (declared sha256 **and** lock byte-length/blob identity); **32/32 conformance cases** agree with the schema; coverage bounded to exactly 1 qualified message type (`0xD1`, code 209), enforced by `allOf` (`SUCCESS` requires `PDU_SESSION_RELEASE_REQUEST` and `messageTypeCode == 209`) |
| State | **registered**, buildable (the portal renders it), **verified** for the executed profiles, not published, not consumed from this registry |
| Blocker / next step | Invariant-level conformance is `NOT_RUN`: the schema records 25 invariants in `x-ca-normative-invariants` while the fixture set declares a shorter, differently worded 12, so no mapping is published. IEI-level coverage is upstream-declared only. Rights stay `review-required` |

Declared coverage and gap:

| Surface | Status |
| --- | --- |
| NAS qualified message types | **1** — `0xD1` PDU Session Release Request (code 209) |
| NAS IE projection | none by contract: the Observation never returns raw N1 bytes (they stay in the Host ArtifactStore) and `message` is empty, so no IE is projected into structured fields. IEI-level coverage is upstream-declared and not evidenced by the packaged bytes |
| NAS conformance fixtures | 32, schema-level expectations executed |
| NAS invariant-level conformance | `NOT_RUN` (declaration wording differs; no published mapping) |
| NAS other message types (`0xC9` Modify, `0xCB`, `0xCC`, `0xD3`) | codec functions exist, **no Codec READ contract**; `0xC9` is design only (ca-agent-next #191 / PR #192) |
| NGAP qualified PDUs | **0** — no contract to pin; see E.2 for the measured basis |

### E.2 NGAP gap (not registrable yet)

NGAP cannot be registered because there is **no contract to pin**, and that is measured rather than
assumed:

| Check | Result | How it was measured |
| --- | --- | --- |
| `ngap` paths on `ca-client-tools` main | **0** | GitHub contents API tree listing at `99541d9c987ca867f289b98b6ba009eafe3c23af` (main's tip on 2026-12-01): 466 entries / **402 blobs**, `truncated: false`. Every path filtered for `ngap` case-insensitively: **0**, and also 0 case-sensitively and 0 including tree entries |
| `nas` paths in the same tree | **26** total, of which **17** are source / doc / CI files | same listing, path contains `nas` case-insensitively. The 26 includes 6 under `testdata/nas5gsm/` and 3 under `tools/nas5gsm-oracle/`; the 17 counts `protocol/nas5gsm/{decode,encode,classify}.go` and the two exported contract files. The count is stated with its scope because the bare number is only true under that exclusion |
| CA-qualified NGAP PDUs | **0** | unmerged PR #39 (`open`, head `eb1169fe1d0e2e691d101908aad08ee8801da754`) describes 20 NAS / 120 NGAP PDUs with none CA-qualified; its only CA-exercised NGAP entry is `NGReset` |

So the family's NAS coverage is one qualified message type (E.1) and its NGAP coverage is **zero for a
stated reason** — no contract exists to pin — rather than zero because the family was skipped.

**Re-evaluation trigger:** any `ngap` path appearing on `ca-client-tools` main, or PR #39 (or a successor)
merging with at least one **CA-qualified** NGAP PDU. At that point the check above is re-run at the new
pinned commit and the slice is registered as its own `codec-contract` package with its own coverage table;
until then NGAP stays `not registrable` and no NGAP package or coverage claim exists.

**How long this holds:** the counts above describe one measurement at one commit. `main` moves, so the
`0` is a measurement dated **2026-12-01 at `99541d9c`**, not a standing property of the repository.


## F. 3GPP Operation / Capability catalog

| Field | Value |
| --- | --- |
| Package IDs | `ca.3gpp.nsmf-pdusession.capabilities.r19` (17), `ca.3gpp.nnrf-nfmanagement.capabilities.r19` (15), `ca.3gpp.namf-communication.capabilities.r19` (23) |
| Package version | `0.1.0` each |
| Source version / locked snapshot | TS 29.502 V19.5.0, TS 29.510 V19.6.0, TS 29.518 V19.6.0 over the fixed pin |
| Producer | `odango-chan/ca-schemas` |
| Channel | candidate ZIPs via `.github/workflows/validate.yml` only; **not** release channel |
| Rights | `not-applicable` (CA-authored metadata, no 3GPP bytes) |
| Consumers | none established |
| Verification | **55 capabilities = 40 service + 15 callbacks**, equal to the operation set of the three pinned documents (17 / 15 / 23). Every `standardRef` resolves; the claimed TS version equals the document's own version; the document `operationId` matches where one exists; callback classification derived from the pointer matches; `runtime.callable` is null and `runtimeEligible` false for all 55. The two callbacks the 3GPP YAML declares **without** an `operationId` are catalogued under their callback key and carry `openamsmImplementation.status: not_verified` with `verificationStatus: not_run`, so no audit claim is made about them |
| State | registered, buildable (deterministic ZIPs), **verified and complete against the pinned source (55/55)**, not published, not consumed |
| Blocker / next step | CA owner approval of publication scope, evidence references and an explicit license. Discovery metadata only: it confers no Runtime exposure and no Interface Package Schema or Callable export |

Per-family split:

| Family | Capabilities | Service ops | Callbacks | OpenAMSM implemented | Not implemented | Not verified |
| --- | --- | --- | --- | --- | --- | --- |
| Nsmf PDUSession | 17 | 10 | 7 | 8 | 8 | 1 |
| Nnrf NFManagement | 15 | 14 | 1 | 8 | 6 | 1 |
| Namf Communication | 23 | 16 | 7 | 3 | 20 | 0 |
| **Total** | **55** | **40** | **15** | **19** | **34** | **2** |

The two `not_verified` entries are the unnamed callbacks (`smContextStatusNotification` under
`POST /sm-contexts`, `onNFStatusEvent` under `POST /subscriptions`). They are catalogued so the
operation count is complete, but no implementation claim is made: an `operationId`-keyed source audit
cannot reach an operation that has no `operationId`, so their status stays `not_verified`/`not_run`
until a source-level audit covers unnamed callbacks.

Standard definition, OpenAMSM implementation and Agent-callable status are three separate fields and
must not be collapsed: a standard operation existing in the catalog says nothing about whether
OpenAMSM implements it or whether an Agent may call it.

Skill → standard identity: the versioned standard identity lives in the inventory itself
(`standardRef`, plus `metadata.standard.sourcePackageId: 3gpp.5gc.sm-lifecycle.r19`). Skills do **not**
embed a 3GPP reference; they reference capabilities by CA namespace (for example
`ca.pdu_session.context.create` in the `establish-pdu-session-mas` assurance contract), so the binding
from Skill to standard is indirect and goes Skill → CA Capability → catalog entry → `standardRef`.

Capability ↔ Callable is **not** structurally one-to-one in the older contract view: the `v1alpha4`
capability-contracts carry 24 capabilities for 25 callables, with one capability
(`mas.se.events.emit`) mapping to two callables. The one-to-one rule is a property of the 1.6.0 owner
publication (22 public pairs + 1 runtime-internal-only Reconcile + 7 unpublished legacy operations).
The two counts must never be mixed in one figure. Whether a synonymous `openamsm.*` Capability ID may
duplicate a versioned 3GPP standard reference is still open design work (`ca-agent-next` PR #184,
unmerged).

MAS extension namespace: the `mas.` prefix under owner `openamsm.smf.mas`, package
`urn:openamsm:mas:tool-contracts`, language target `connectionagent.io/v1.6.0`. The owner publication
must never emit `fixture-*`, `urn:example:` or `urn:wtlab:` identities; `urn:wtlab:` is CA's private
projection space and stays disjoint from `urn:openamsm:`.

## G. Compiler and Studio consumption

| Gate | State | Detail |
| --- | --- | --- |
| Compiler `/2` Check → Build → Verify | `PASS` (scoped) | Real Compiler (`ca-skill-compiler` `15935d3`, Go 1.26.1) over the SR-031-produced Schema-only package: `TestRealSR031SchemaOnlyPackage` PASS in 0.18 s. **Scope:** the test runs Check → Build → Verify on the same artifact but proves library-level admissibility of a Schema-only `/2` package only — not an end-to-end Compiler service run, not 3GPP authority, not SR-031 sign-off, and nothing about Studio. It also skips unless `SR031_INTERFACE_PACKAGE` is set, so a green default CI run does not exercise it. Immutable identity reported by the Compiler: `urn:connectionagent:openamsm:openapi-3gpp:dc83ccbf5be54dcc7112dd43ba95ea6fa5975550:postsmcontexts-requestbody-jsondata@0.1.0-proposed`, owner `urn:3gpp:ts:29.502`, root `openapi-source/standard/TS29502_Nsmf_PDUSession.yaml#/components/schemas/SmContextCreateData`, 4 files |
| Schema-only export shape | `PASS` | One `schema` export rooted at `SmContextCreateData`; `capability` = 0, `callable` = 0 exactly as the Schema-only contract requires |
| Studio import / reload | **`BLOCKED` — measured, not assumed** | Attempted against Studio `main` `9505e9f` with the same `/2` package the Compiler accepted. Studio's own exported constants require `interface-package/v1alpha1`, `languageTarget connectionagent.io/v1alpha5` and `compiler-build-request/v1alpha5`; the package declares `interface-package/2` and `connectionagent.io/v1.6.0`. **Two** of those are hard equality guards that reject the package and the third is Studio's own emitted output identity, which is a downstream mismatch rather than a rejection. Either way the package cannot be admitted far enough to attempt import, reload or Schema visibility — verdict `BLOCKED_VERSION_MISMATCH`. Which refusal fires first is **inferred, not observed**: Studio's guard reads `package.json` and this artefact carries `manifest.json`. Studio's own `compiler-request` suite passes 8/8 at that revision, so this is Studio's current design, not a broken clone. Evidence: [`docs/studio-acceptance-evidence.md`](studio-acceptance-evidence.md). Unblocks when [#308](https://github.com/odango-chan/ca-skill-studio-demo/issues/308) lands **and** the `/2` contract is frozen/released rather than a candidate, since Studio cannot pin to an unfrozen contract |
| SR-031 publisher release readiness | `BLOCKED` | Lock status is hard-coded `PROPOSED_PENDING_SOURCE_SIGN_OFF`; no code path writes `SIGNED_OFF`/`RELEASE_READY`; release also needs the source sign-off, the token and the repository variable. Known defect: signing the committed lock makes the audited gate report `LOCK_DRIFT`, so the release job cannot go green after sign-off without a publisher fix |

## H. CA-owned Host Context and shared Schema

Item 3 also requires inventorying CA's own Host Context and shared Schema under CA-SL 1.6.0 /
Compiler `/2`. This section is the inventory; it does **not** register a package for Host Context,
because the artefact that exists is on the legacy contract and lives in a private repository.

### H.1 Host Context subject Schema

| Field | Value |
| --- | --- |
| Owner package identity | `urn:connectionagent:ca:host-context` `1.0.0` |
| Subject Schema identity | `urn:connectionagent:ca:context:subject:v1` |
| Source | `odango-chan/ca-agent-demo` (private) revision `57e277ff9094dad93543df46910a12a1dbbaf560`, path `tests/fixtures/compiler/mas-v1alpha5-scheme-c/trusted/snapshots/ca-context/subject.schema.json`, git blob `4faee66642b8bc5eb2e45c131be4688b982037d8` |
| Publisher | `urn:connectionagent:owner:ca-context`, `scripts/publish_host_context_interface_package.py`, deterministic two-entry ZIP |
| Declared package contract | `connectionagent.io/interface-package/v1alpha1`, `languageTarget connectionagent.io/v1alpha5`, Compiler v2.1.0 Interface Package Schema (blob `f4cd831d…`) |
| Consumers | none established in the registry; the ZIP is a local publication |
| Verification | `NOT_RUN` as a registry package |
| Compiler `/2` measurement | **Check → Build → Verify PASS** on a schema-only `/2` package built from the pinned subject Schema (blob `4faee666…`, 274 B) with the real `skillc2` CLI at `15935d3`. The artifact's `dependencyClosure` pins `schemaExports: [{id: urn:connectionagent:ca:context:subject:v1, dialect: g4}]` and the skill's `capabilityBindings` is empty — see [`docs/host-context-compiler2-evidence.md`](host-context-compiler2-evidence.md) |
| State | **inventoried only** — not registered, not buildable from this repository, not verified, not published, not consumed |
| Tracker | [#7 [TRACK][item 3] Re-publish Host Context against CA-SL 1.6.0 / Compiler /2](https://github.com/odango-chan/ca-schemas/issues/7) owns this gap and is assigned to the repository owner: re-publish against `/2`, record the owner rights decision, register with a Source Lock, then run the real Compiler Check-Build-Verify before H.1 may move past `inventoried only`. The rights decision is the critical path and is pending that owner |
| Blocker / next step | **One blocker, and it is not a contract one.** The two gaps this row used to list are resolved or reclassified. (1) *Contract level* — **resolved**: a schema-only `/2` package carries the subject Schema, measured Check → Build → Verify PASS (see the row above). What remains is the work item to produce that package from a `ca-schemas`-owned source rather than the private demo tree. (2) *Rights* — **open**: the Schema bytes live in the private `odango-chan/ca-agent-demo` revision `57e277ff…`, so public registration needs an explicit owner decision. Owner: repository owner. Until then H.1 stays `inventoried only` |

### H.2 CA-owned shared Schema

| Artefact | Identity | Bytes | State |
| --- | --- | --- | --- |
| Provider Backend Binding Catalog v3 `artifactSlots` | `urn:wtlab:ca-client-tools:provider:artifact-slots:v1`, Draft 2020-12 | 2 006 B, sha256 `532611e2a06c7974…`, git blob `ff78e05725f2e6b5…`, plus 15 conformance cases (7 378 B, sha256 `4d82b21d965c8a1c…`) | **registered** as `ca.shared.artifact-slots` `0.1.0` (`contract.kind: schema-set`) from the public `ca-agent-next` main `e8c8dcbe…`; 15/15 conformance cases executed, invariant-level conformance `NOT_RUN` (the schema and fixture invariant lists cover the same four topics with different wording, so no invariant evaluator can be attached yet) |
| NAS 5GSM Codec READ output | `urn:wtlab:ca-client-tools:openamsm:codec-nas-pdu-session-release-request-output:v1` | see family E | **registered + verified** (`ca.codec.nas-5gsm.release-request-read`) |
| Echo example Schemas | `examples/echo/plugin/schemas/echo-{request,response}.json` | 271 B / 273 B | out of scope: example fixtures, not a shared contract |
| Host Context subject Schema | `urn:connectionagent:ca:context:subject:v1` | see H.1 | inventoried; private source and legacy contract |

The shared-Schema surface is **incomplete, though not because anything is unregistered**. `artifactSlots` **is** registered as `ca.shared.artifact-slots` `0.1.0` (row above) and is a `main`-reachable package; what it lacks is a consumer. The Host Context family is the one that stays unregistered, and the reason is narrower than "cannot be migrated": a schema-only `/2` package carrying the subject Schema was built and passed real Compiler Check → Build → Verify with `capabilityBindings: []`, pinning `schemaExports: [{id: urn:connectionagent:ca:context:subject:v1, dialect: g4}]` - see [`docs/host-context-compiler2-evidence.md`](host-context-compiler2-evidence.md). What blocks it is the owner decision on publishing bytes that live only in the private `ca-agent-demo` repository, not the contract. Neither package is a release candidate.


### Standard-reference resolution, measured across the three document views

The resolution gate was previously reported as `NOT_RUN` in this repository because no pinned source
root is provisioned here, and CI skips its resolution step for the same reason. That left an
acceptance item asserted rather than exercised. It has now been run against the pinned snapshot
(`env-openamsm` `dc83ccbf5be54dcc7112dd43ba95ea6fa5975550`,
`r19-20260402-openapitools-7.20.0`), separately for each view:

| Documents used | Result | Meaning |
| --- | --- | --- |
| `standard/` (3GPP originals) | **`RESOLUTION: PASS - 55 standardRef pointer(s)`**, exit 0 | every catalog `standardRef` resolves against the **standard definition** |
| `patched/` (OpenAMSM codegen input) | **55/55**, exit 0 | the same pointers resolve against the **OpenAMSM patched implementation view** |
| `modified/` (OpenAMSM modified view) | **55/55**, exit 0 | and against the **modified view** |

So the catalog's `standardRef` values are **view-independent at pointer granularity**: they name
`#/paths/<path>/<method>` nodes that exist in all three document views. The resolver walks the document
content for those nodes and binds the ref's document name and version to the inventory's declared
`openapiFile` / `version`, so a pass evidences that the operation exists in that view — **not** that the
operation *definitions* inside those nodes are byte- or schema-identical across views. That distinction
matters: the RATTYPE overlay alone changes bytes between the original and the CA view.
Recorded because it is the distinction item 6 asks for — standard definition, OpenAMSM implementation,
and Agent-callable status kept separate — and only the first two are now measured at the same 55
pointers; the third is not measured by this gate at all.

Two properties of the gate were also exercised, not assumed:

- `--require-resolution` **without** `--source-root` exits 1 with *"refusing to report a pass without
  resolving standardRef pointers"*, so the gate cannot report a pass it did not earn.
- The gate resolves against `<source-root>/standard/`. Passing a view directory as the root does not
  work (it looks for `patched/standard/`), so the per-view runs above were done by laying each view's
  documents out under a `standard/` directory. That is a usage detail worth knowing before someone
  concludes the patched view fails.

Reproduce: `python scripts/validate_registry.py --source-root <dir containing standard/>`.

**This is evidence closure, not enforcement closure.** The measurement was run from outside the
repository against a local pinned snapshot; CI still skips its resolution step because no source root is
provisioned there. Nothing guards this going forward, so the figure will go stale silently if a catalog
`standardRef` changes and no one re-runs the gate — which is the same weakness the matrix records for the
Capability/Callable gate.

### Release readiness — the mechanism, not the release

No release has been executed (0 tags, 0 releases), so the release acceptance criterion is `NOT_RUN`.
What *can* be verified without authorization is whether the mechanism would work, and it was:

| Component | Verified |
| --- | --- |
| `scripts/package_release.py` gate | **fail-closed**, five explicit refusals: `package.status` not released; `release_enabled` false or `rights_status` not approved; `validation`/`release` status not passed/released; **no `license`**; no consumer `files`. Tag→package resolution maps a real `schema-*` tag to exactly one candidate and the gate then refuses on status; it reaches *"found 0"* only for a tag that appears in no manifest |
| Tag→package resolution | for a real `schema-*` tag it resolves to **exactly one** candidate and refuses with *"Refusing release: package.status is not released"* (exit 1, no files written); the *"found 0"* message is reachable only for a tag that appears in no manifest, which an earlier draft of this row mistakenly reported after trying a malformed tag name |
| Publish workflow | publishes `dist/*.zip` **and** `dist/SHA256SUMS` |
| Post-publish verification | a second job re-downloads the published assets with `gh release download` and compares them byte-for-byte with the built ones, plus `sha256sum -c` against the published checksums |

The post-publish comparison is new. Previously the workflow published assets and stopped, which meant
*"checksums and the actual download result"* had no mechanism behind it — the release would have been
recorded as verified on the strength of having uploaded something. The comparison was executed as the **shipped shell**, against real `.zip` archives. An earlier draft
of this section claimed it could not be, because *"neither `sha256sum` nor a POSIX shell is
available on the Windows host"* — **that was false**: Git Bash (`C:\Program Files\Git\bin\bash.exe`,
bash 5.2.37) provides `sha256sum`, `cmp` and `sha256sum -c`, and the block runs there. The claim was
made after a failed attempt that had actually failed on a missing `zip` utility, and I generalised
from it. The results below come from executing the workflow's own lines, not a mirror of them:

| Case | Result |
| --- | --- |
| published bytes identical to built | pass |
| published bytes differ (tampered) | **fail** |
| published release missing an asset | **fail** |
| `SHA256SUMS` missing | **fail** |
| identical bytes but **stale `SHA256SUMS`** | **fail** — the case the previous harness could not fail |

**One blind spot, stated rather than left implicit.** The loop enumerates `built/*.zip`, so it proves
every built asset was published unchanged — it does **not** enumerate assets that exist in the release
but not in `built/`. An asset added to the release *after* publication would go unnoticed. Nothing in
this workflow can create one, so it is a limit of the check rather than a live hole.

An earlier revision of this section called the harness *"unmodified workflow text"*. That was not
accurate in a way that mattered: the harness ran without `set -e` and never folded a `sha256sum -c`
failure into its accumulator, so **identical zips with a stale `SHA256SUMS`** passed the harness while
the shipped step fails. The checksum half of the acceptance criterion was therefore not demonstrated.
The harness now keeps the shipped `set -euo pipefail` and runs the block in a subshell, capturing its
real exit status. The trap that caused the suppression is worth recording: bash disables `set -e`
for a command that is part of an `&&`/`||` list, so `( shipped_step ... ) && status=0` silently
suppressed the abort the harness existed to reproduce.

## Catalog integrity gates

Three invariants are now enforced by `scripts/validate_registry.py`, so item 6's catalog cannot drift silently. The first two were added in earlier revisions; the third is new this revision. None of them existed before the registry enforced them:

| Gate | Fails when | Added in |
| --- | --- | --- |
| Cross-package `standardRef` uniqueness | two packages claim the same standard operation, which would double-count the catalog while every per-package count still looked right | #17 |
| Inventory document/version agreement | a `standardRef` names a document or version other than the inventory's own `metadata.standard.openapiFile` / `metadata.standard.version`, which would file one document's operations under another's name | #19 |
| Capability ↔ Callable one-to-one | the canonical contract view maps one capability to several callables, one callable to several capabilities, leaves a capability with no callable, or repeats a capability id. Takes `--capability-contracts <path>`; reports **NOT_RUN** when no set is supplied, so partial blindness is visible instead of assumed absent | this revision (#11) |

**Two of these three gates are `NOT_RUN` in CI** because their inputs are not in the repository. Both
are wired so that **one repository variable turns each on**, and both keep reporting `NOT_RUN`
honestly while off — including an assertion that fails the job if the gate status is missing from the
log, so silence cannot pass. See [`docs/ci-gate-provisioning.md`](ci-gate-provisioning.md) for the two
variable names and what each enables.

The first two gates identify inventory packages from the **manifest** `contract.kind: capability-inventory`,
not from payload self-declaration. That distinction was forced by review on #17 and #19: while the gates
trusted the payload, deleting `apiVersion`, renaming it, changing `kind`, or making the root a list put a
payload out of reach of those checks while the validator still reported them as run. The PASS line now
reports how many inventory payloads were actually checked (currently `3`), so partial blindness is
visible rather than assumed absent.

Evidence: 16 tests in the inventory gates' module and **55** in the capability-callable module, **99 tests overall** (93 pass, 6 skip in a checkout with no pinned 3GPP source). The counts are the measured `unittest discover` totals, not an estimate, and the per-module sum is exact (55 + 16 + 10 + 8 + 5 + 4 + 1 = 99). This figure has gone stale three times, most recently because the workflow-validator tests were added without updating it, so it is re-derived from the tree rather than edited by hand.

The two skip groups differ: the 3 `test_capability_inventory` skips gate on **`CA_R19_STANDARD_DIR`**, while the resolution tests gate on **`CA_OPENAMSM_SOURCE_ROOT`**. Supplying only `CA_OPENAMSM_SOURCE_ROOT` gives `FAILED (failures=6, skipped=3)`, but those are six failure **records** from **3** tests - four are `subTest` cases of `test_pointers_that_exist_but_are_not_operations_are_rejected` - not six separate tests, and they fail with "declared source document is absent" because the pinned 3GPP documents are missing, not because a gate is wrong. A run with no `--source-root` reports `RESOLUTION: NOT_RUN` rather than passing silently, and unknown options are rejected so a misspelled flag cannot silently downgrade the check.

### The Capability to Callable rule, and its alignment with SR-038

The agreed rule, stated once so it is not re-derived:

- **1.6.0 is bidirectional one-to-one.** Every capability maps to exactly one callable and every
  callable back to exactly one capability. That figure (22 public pairs) comes from the **MAS Owner
  1.6.0 publication**, not from a measurement in this repository — no 1.6.0 contract set is present
  in this checkout, so running the gate against one is **NOT_RUN** here until a path is supplied. `scripts/capability_callable_consistency.py` enforces this
  and reports the exact violating pairings.
- **Older mappings are historical record only.** The `v1alpha4` view is preserved for traceability and
  is never mixed with the 1.6.0 count in one figure. **The exemption belongs to the operator, not to
  the document:** a document declaring itself historical is refused (`ERROR`) unless the caller passes
  `--allow-historical-contracts` / `--allow-historical`, and when allowed it still prints every
  violation it found, marked not-enforced. A self-declared exemption would be unauditable - any
  violating document could write the historical `apiVersion` and go green, which is the unauthorised
  opt-out this gate exists to prevent.
- **An equivalent implementation joins through a separate Binding** when a versioned 3GPP standard
  identity already exists, rather than cloning a second capability for it.
- **MAS extensions keep their own namespace.** `openamsm.*` ids are reported by the checker
  (`synonymNamingOpen`) but **not decided** here; that question is the tracker's, not the gate's.

**Alignment.** The rule is aligned with **SR-038** in `ca-agent-next` — extraction PR **#188**, tracker
**#177** — which was extracted verbatim from the unmerged #184. **SR-038 remains DRAFT**, so this gate
measures conformance to the agreed rule and does **not** declare SR-038 canonical, and does not treat
either the versioned-3GPP-reference shape or the synonymous `openamsm.*` shape as decided. When SR-038
reaches a decision the check needs no change unless the rule itself changes.

**Why the check lives here and not in prose.** Defect R-07 previously asserted the 24/25 violation by
hand. The checker reproduces it from the contract set itself — measured against
`env-openamsm` `dc83ccbf5be54dcc7112dd43ba95ea6fa5975550`, it prints `24 capabilities / 25 callables`
and `FAN-OUT mas.se.events.emit -> SE.EMIT_EVENTS, SE.EMIT_RELEASE_EVENT_C`, which is the exact pairing
the row claimed.

**It takes a path, never embedded bytes.** That is deliberate: R-05 records real contract bytes
reaching this repository through CI artefacts, so the check accepts `--capability-contracts <path>`,
ships no contract fixture, and its tests use synthetic data only.

**Where resolution is enforced.** `validate_registry.py --source-root <snapshot>` resolves every
`standardRef` pointer, and `--require-resolution` makes a missing source root a hard failure. CI requires
the validator to **report** a `RESOLUTION:` status and refuses a `PASS` that resolved zero pointers, so
resolution can no longer be skipped *silently*; it can still be skipped *visibly*, because without a
pinned source root the job passes while printing `RESOLUTION: NOT_RUN`. CI performs the resolution itself
only when the repository variable `CA_PINNED_SOURCE_ROOT` is provisioned — the pinned OpenAMSM checkout is
private, so no job here can fetch it — and today it therefore records `NOT_RUN`. The resolution evidence
is a run with `--source-root`, which reported `55 standardRef pointer(s) resolved` with no unresolved
pointer and no error.

**What these gates do not prove**, stated so the PASS line is not over-read:

- **Not completeness.** Nothing asserts that every operation of the selected documents is present.
- **Resolution is node-existence plus shape, not semantic operation identity.** With `--source-root` every
  pointer must address `#/paths/<path>/<method>[/callbacks/...]` and walk to an existing node; without it
  the run reports `RESOLUTION: NOT_RUN`. That excludes a dropped method segment, `#/paths` itself, a path
  item, `#/components/...` and `#/info/...`. It still does not prove the node is the operation the
  inventory *meant* — only that an operation exists at that address and shape.
- **Not artefact existence.** `metadata.standard.openapiFile` is compared as a string; it is not proved
  that the file ships with the package.
- **Not a schema guarantee.** Ref-key detection is a spelling check for `standard[_-]?ref` variants.
- **Not a ban on empty inventories.** A legitimately empty inventory is not rejected.
- **Not within-package duplicates.** Uniqueness is enforced across packages only; the same `standardRef`
  appearing twice in one inventory is not rejected, because one path can legitimately carry several
  operations.
- **Not the Capability to Callable rule.** That remains open in #11, as does the `openamsm.*` naming
  convention and the `v1alpha4` one-to-many mapping.

## Consumption evidence

"Consumed" is the strictest state in this document, so it needs a test rather than an impression. This
test governs the five registered packages; other `Consumers` rows elsewhere in this document are
recorded under a looser bar and are not reclassified by it.

A package counts as **consumed** only when a downstream repository pins this package's `id` at this
`version` (or its release-asset digest) and reads the artefact through that pin. Identical bytes
appearing elsewhere is **not** consumption.

| Package | Consumed? | Evidence |
| --- | --- | --- |
| `ca.3gpp.{nsmf-pdusession,nnrf-nfmanagement,namf-communication}.capabilities.r19` | **no** | No downstream reference to these package ids was found in the checkouts named below. Boundary: absence of a reference is not proof that no out-of-tree consumer exists |
| `ca.codec.nas-5gsm.release-request-read` | **no** | The producer exports the same bytes (see the identity block below) but names neither this package id nor its version |
| `ca.shared.artifact-slots` | **no** | Same: identical bytes are exported by the producer, no citation of the package id exists |

### How the near-miss was checked, and what it does not prove

The four packaged files were compared against `ca-client-tools` **`main` `99541d9c987ca867f289b98b6ba009eafe3c23af`** by fetching them through the GitHub contents API at that exact commit and comparing bytes. The comparison is reproducible from the blob identities already recorded in this repository's locks, so it does not require the producer checkout:

| Packaged file | Bytes | Git blob SHA-1 |
| --- | --- | --- |
| `artifact-slots.schema.json` | 2 006 | `ff78e05725f2e6b5…` |
| `artifact-slots.conformance.json` | 7 378 | `0e254a141659a637…` |
| `nas-pdu-session-release-request-output.schema.json` | 24 692 | `049dda975713085f…` |
| `nas-pdu-session-release-request-output.conformance.json` | 34 991 | `9da9f8e78f5935d363…` |

All four were byte-identical at that commit. **What that establishes** is that the registry and the pinned producer agree exactly on the bytes - a provenance and identity result. **What it does not establish** is consumption: `ca-client-tools` is the producer both packages were built from (the locks pin its commit), and searching it finds no citation of either package id or of the registered contract identities (`artifact-slots:v1`, `codec-nas-pdu-session-release-request-output:v1`).

Two bounds on that search, stated so the claim is not read as stronger than it is:

- The local producer checkout available for grepping is at **PR #39 head**, not `99541d9c`; the pinned commit is absent locally and that tree does not contain the `contracts/provider-bindings/` paths. The id/identity searches therefore prove absence **at PR #39 head**, and the byte comparison above is what covers `99541d9c`.
- Its `artifactSlots` references are **15 files / 43 occurrences**, and they are the field name in Go code and docs (including the Host ArtifactStore descriptor), not the registered contract.

### What would move a package to consumed

A downstream commit that names the package id or version - a lock-file entry, a `dependencies` entry, or a release-asset digest - and reads the artefact through it. None exists today, so every package keeps `not consumed`. Family E's `Consumers` row is not an exception: that codec path consumes the contract identity from the producer repository, which this test classifies as provenance, not consumption.

## Known defects and risks

| ID | Sev | Item |
| --- | --- | --- |
| R-01 | P1 | Window: a Windows checkout with `core.autocrlf=true` materializes the payload with CRLF, so packaged bytes no longer match the lock's `byte_length` (e.g. 209 141 vs 203 425). Byte-identity evidence must be produced with line-ending conversion disabled. CI runs on Linux and is unaffected |
| R-02 | P1 | SR-031 release authorisation is unresolved. The `LOCK_DRIFT` mechanism is fixed **only in unmerged [PR #102](https://github.com/odango-chan/ca-skills/pull/102)** — `ca-skills` main is unchanged and the defect is live there. What blocks release is that the publisher cannot verify the sign-off: attempt 1 ([PR #101](https://github.com/odango-chan/ca-skills/pull/101)) let the audited rebuild confirm the lock's own sign-off, and attempt 2 (#102) added an unauthenticated ambient env var that any caller who can invoke the gate can set. Each attempt is characterised by its technical defect; both reviews are recorded as `COMMENT` because the reviewing account is the PR author. Both PRs remain open and unmerged. The committed lock is still `PROPOSED_PENDING_SOURCE_SIGN_OFF`, so `--release` and `--require-release-ready` stay blocked on `main`. Tracker: [ca-skills#100](https://github.com/odango-chan/ca-skills/issues/100). Decision requested: whether release authorisation lives outside the publisher (protected CI environment with owner approval) or becomes verifiable inside it (signed/HMAC authorisation record or an OIDC claim from a protected environment, with sign-off moved out of the mutable lock). Until that is answered, R-02 stays open |
| R-03 | P2 | The `modified` OpenAMSM codegen view has no declared consumer, so its package identity is proposed but not registered |
| R-04 | P2 | Capability `direction` is not a reliable discriminator for callbacks; classification must be derived from the JSON pointer |
| R-05 | **P1** | Historical exposure, measured and partly remediated - see [`docs/r05-exposure-inventory.md`](r05-exposure-inventory.md). **Fixed:** the 11 CI artifacts that carried the payloads inside nested archives (`ca-schema-package-candidates` x10, `ca-r19-source-bundle-candidate` x1 - the four `standard/TS29*.yaml` originals AND overlay, plus a 60-entry MAS Owner contract zip) were deleted by id via the API; 0 payload-bearing artifacts remain. **Still served by SHA:** 12 3GPP/overlay files at `a082b18` AND **59 private MAS Owner contract files (123 998 B) at `ac08c83`** - the MAS set is the most sensitive category and was missing from the first draft of this measurement. Deleting the only ref that reached them removed the convenient path, not the objects; purging needs GitHub Support. **Owner decision:** whether SHA-reachable history is acceptable per family, and the OpenAMSM owner should be told about the MAS set |
| R-06 | P1 | Commit aliasing: the SR-031 bundle binds `dc83ccb…` (fetched source HEAD) while the registry locks pin `989e064c…`. All four packaged files and the whole snapshot directory are byte-identical across both commits, and the MAS owner release independently names `989e064c…` as its source commit, so no content is in dispute; the SR-031 bundle identity is the one that must be re-pointed to the registry pin before any release |
| R-07 | **P1 → enforced** | Capability ↔ Callable is one-to-many in the `v1alpha4` contract view (24 capabilities → 25 callables) while the registry claims one-to-one for 1.6.0. **Now enforced, not inferred:** `scripts/capability_callable_consistency.py` checks bidirectional one-to-one and is wired into `validate_registry.py` as the third catalog gate (`--capability-contracts <path>`), failing closed on a violation and reporting `NOT_RUN` when no set is supplied. Measured against `contracts/mas/v1alpha4/capability-contracts.yaml` at `env-openamsm` `dc83ccbf5be54dcc7112dd43ba95ea6fa5975550`: `24 capabilities / 25 callables`, `FAN-OUT mas.se.events.emit -> SE.EMIT_EVENTS, SE.EMIT_RELEASE_EVENT_C` — the exact pairing this row previously asserted by hand, now reproduced by the checker, which reports that set as `HISTORICAL` (recorded, not enforced, because the older view is history only). The rule is aligned with **SR-038** (`ca-agent-next`, extraction PR #188, tracker #177), which remains **DRAFT**: this gate measures conformance to the agreed rule and does not declare SR-038 canonical. The `openamsm.*` synonymous-id question is reported by the checker as `synonymNamingOpen` and **not decided** here. Tracker: [#11](https://github.com/odango-chan/ca-schemas/issues/11) |
| R-08 | P1 | NGAP has no registry contract and no main-line implementation (only unmerged `ca-client-tools` PR #39, 0 CA-qualified NGAP PDUs); a NGAP package cannot be registered until that slice lands |
| R-09 | P2 | Coverage boundary on family D: the 1.6.0 artifacts were verified file-by-file from the registered bundle, but the generator (`contracts/mas/publish_v1_6_0.py`) and the `^mas.` restriction are absent from the local `env-openamsm` checkout (which carries `v1alpha4`), so the derivation is asserted rather than re-derived |
| R-10 | P2 | Local checkouts used for evidence can be stale relative to `origin/main`; every accepted fact must cite a resolved commit, and stale clones must not be used as evidence |
| R-11 | resolved | GitHub Pages was not enabled, so `Deploy CA Schemas Portal` failed on `main`. Pages was then enabled with `build_type: workflow`, a dispatch of `portal.yml` on `main` `8ef61fb` succeeded, and the live `https://odango-chan.github.io/ca-schemas/catalog.json` returns HTTP 200 with 4 packages. Kept in the table as the record of the blocker and its resolution |
| R-12 | P2 | The NAS codec contract declares its invariants twice with different wording and cardinality (schema `x-ca-normative-invariants`: 25 statements; conformance fixtures `normativeInvariants`: 12; both sets fully unique), so invariant-level conformance cannot be executed and stays `NOT_RUN` |

## Review round 1 — findings and resolution

Two independent reviewers reviewed head `5d661b1` and both returned `NEEDS_REVISION` with the same
blocking item. **P0-1 is fixed in this revision** by the commit that carries the 55-entry catalog;
the gap table below is kept as the record of what was wrong and why the existing gate missed it.
P1-1 is fixed by the same change; P1-2, P2-1 and P2-3 remain documentation-level items and are
handled in the rows above.

### P0-1 — the catalog is not the pinned source's complete operation set

| Source | Operations in the pinned document | In the catalog | Gap |
| --- | --- | --- | --- |
| TS 29.502 Nsmf | 17 (10 service + 7 callbacks) | 16 (10 + 6) | `smContextStatusNotification` under `POST /sm-contexts` |
| TS 29.510 Nnrf | 15 (14 + 1 callback) | 14 (14 + 0) | `onNFStatusEvent` under `POST /subscriptions` |
| TS 29.518 Namf | 23 (16 + 7) | 23 (16 + 7) | none |
| **Total** | **55 (40 + 15)** | **53 (40 + 13)** | **2 callbacks — now catalogued** |

Both missing operations are callbacks that the 3GPP YAML declares **without an `operationId`**. That is why the existing gate cannot see them: the catalogue tests enumerate operations by `operationId`, and the `standardRef` pattern cannot express a callback path key that is a runtime expression containing `#`. The gate is blind by construction, so a green CI run does not prove completeness here.

Remediation applied in this revision:

1. Extend the `standardRef` escaping to encode `#` as `%23` (the convention already allows `~1`, `%7B`, `%7D`, `%24`), so a runtime-expression path key can be addressed.
2. Add both callbacks with `operationKind: callback_operation`, `caClientToolsImplementation.status: not_applicable`, and `runtime.agentExposure: NOT_APPLICABLE`.
3. Re-derive every count: 55 total = 40 service + 15 callbacks; per family 17 / 15 / 23; and the per-family OpenAMSM implemented/not split.
4. Update the manifests' validation profiles, both locks' `metadata` counters **and** their `byte_length` / `git_blob_sha1` (the inventory bytes change), and the test expectations.
5. Re-run the gates with `CA_R19_STANDARD_DIR` set, then re-review.

### P1 / P2 from the same review

| ID | Item |
| --- | --- |
| P1-1 | The per-family callback counts in family F (`0`, `6`) can be read as coverage; the sources have `1` and `7`. Fixed by P0-1's re-derivation |
| P1-2 | `buildable` is over-scoped for families A/C/D: their inputs are not in the public head tree, so they are buildable only from the controlled build area, not from this repository |
| P2-1 | Family E discloses a private-repo design-document path and the `urn:wtlab:` namespace in a public repository; review whether that stays |
| P2-2 | The R-01 line-ending hazard is live on the review host (`core.autocrlf=true` in the system git config); the repository overrides it to `false` |
| P2-3 | Some family B and family D numbers in this document were not reproduced by the reviewer before its budget ran out (see the coverage boundary in the review comment) |

## Evidence index

All evidence was produced on the fixed pins above and is reproducible with the commands listed in
`docs/reviews/2026-12-02-public-successor.md`. Digest values are recorded there as well.
