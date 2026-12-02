# Public registry successor — verification record (2026-12-02)

This record accompanies the clean successor branch `feat/public-registry-successor-20261202`
(base `main` `46c9de1`). It states what was executed for the current revision, what passed, what was
deliberately not executed, and the defects found. Acceptance that was not executed is marked
`NOT_RUN`; nothing here is inferred from a merged candidate or a historical PR body.

## Fixed inputs

| Input | Value |
| --- | --- |
| 3GPP R19 snapshot (bytes) | `env-openamsm` `989e064c…` / fetched tree `dc83ccb…`, directory `upstream/openamsm/lib/sbi/support/r19-20260402-openapitools-7.20.0/standard` |
| Publisher | `ca-skills` `8f5679a` (`scripts/verify_sr031_source_bundle.py`, `scripts/sr031_schema_only_package.py`) |
| Compiler | `ca-skill-compiler` `15935d3`, Go 1.26.1 windows/amd64 |
| Validation deps | `PyYAML==6.0.2`, `jsonschema==4.23.0`, `openapi-spec-validator==0.7.2` |

Line-ending conversion was disabled (`core.autocrlf=false`) before every byte-identity check; see
defect R-01 in `docs/release-matrix.md`.

## A. Operation / Capability catalog (55 items)

Executed the repository's own gates exactly as `.github/workflows/validate.yml` does, then re-ran the
catalogue tests with the real pinned source present:

1. `python -m unittest discover -s tests -v` → `Ran 11 tests`, `OK`, 3 skipped (these require
   independently acquired 3GPP files).
2. Same command with `CA_R19_STANDARD_DIR` pointing at the pinned `standard/` directory →
   `Ran 11 tests`, `OK`, **0 skipped**. This executes:
   - `test_standard_refs_resolve_to_the_declared_operations`
   - `test_catalog_matches_each_pinned_document`
   - `test_every_ts29502_operation_has_exactly_one_inventory_entry`
   - `test_implementation_evidence_is_pinned_to_one_openamsm_snapshot`
   - `test_inventory_audit_level_matches_manifest_claims`
   - `test_ca_client_tools_is_a_separate_operation_binding_plane`
3. `python scripts/validate_registry.py` → `PASS: 3 package manifest(s), catalog consistency, Source
   Bundle Locks, Git blob identities, and declared files`.
4. `python scripts/build_source_bundle.py --package-id <id> --output dist/candidates` for all three
   packages → three candidate ZIPs. Each ZIP contains exactly `capability-inventory.yaml` and
   `source.lock.yaml` with a fixed 1980 timestamp:

| Package | ZIP size | SHA-256 |
| --- | --- | --- |
| `ca.3gpp.nsmf-pdusession.capabilities.r19` | 3548 B | `b23ea61ece900850e15dc66d41d9cf24140e0bd7b88b78d6d1438f714daddffa` |
| `ca.3gpp.nnrf-nfmanagement.capabilities.r19` | 3270 B | `ad7464ec51048d485f73339f1022cbb513b86f19676e7c9d7c94c055e74385fd` |
| `ca.3gpp.namf-communication.capabilities.r19` | 3294 B | `5cab9a22fa47fcf72793eee9c6b38e4ddba7934654e2d8b525f6c25c75f8d1d7` |

   Rebuilding the Nsmf package into a second output directory produced the identical SHA-256, so the
   artifact is deterministic.
5. `python scripts/build_portal.py --output dist/site` → `Built portal … with 3 visible package(s)`.

An independent cross-check (not part of the repository) parsed all 55 `standardRef` values, resolved
each JSON pointer in the pinned document, compared the document's own declared TS version with the
claimed version, compared `operationId`, re-derived callback classification from the pointer, and
asserted the non-executable runtime fields: **55 entries, 40 service operations, 15 callbacks, 0
errors**. Per family: Nsmf 17 (10 service / 7 callbacks), Nnrf 15 (14 / 1), Namf 23 (16 / 7).

The two callbacks the pinned documents declare **without** an `operationId`
(`smContextStatusNotification` under `POST /sm-contexts`, `onNFStatusEvent` under `POST /subscriptions`)
are catalogued under their callback key with `openamsmImplementation.status: not_verified` and
`verificationStatus: not_run`. They are in the catalog so the operation set is complete, and the test
helpers were extended so an unnamed callback can no longer be skipped silently — that blindness was
the original defect.

## B. 5GC SM lifecycle payload, Source Bundle and Schema-only package

1. Recovered the two payload packages from the pre-removal tree of PR #2 and extracted them with
   `git archive` under `core.autocrlf=false` so the bytes are the committed bytes.
2. Independent bundle verification against each package's own `source.lock.yaml`:

| Package | Byte identity | Base relation | Closure | Per-selection | Overlay |
| --- | --- | --- | --- | --- | --- |
| `3gpp.5gc.sm-lifecycle.r19` | 4/4 files `byte_length` + `git_blob_sha1` match | all 4 `byte-identical-to-pinned-base` | 4 files / 119 components | 102 / 97 / 49 | `kind: none` |
| `ca.3gpp.5gc.sm-lifecycle.r19` | 4/4 files match | 3 files byte-identical, `TS29571_CommonData.yaml` 248 010 → 248 011 B | 4 files / 119 components | 102 / 97 / 49 | `RATTYPE-001` shape holds |

   Overlay shape check: `anyOf` has exactly 2 members, the enum branch contains `HSPA_EVOLUTION` and
   every item is a string, the open branch is a string with no `enum`.
3. Built the SR-031 Source Bundle from the pinned root:
   `python -B scripts/verify_sr031_source_bundle.py --source-root <PIN> --build --out <OUT> --archive`
   → bundle directory plus `ca-openapi-3gpp-sr031-dc83ccbf5be5.zip`, 101 048 B, SHA-256
   `c7e7de485e7942803097bcb10148f5faa9673b48b5a154f2903443e36425ebd5`.
   Lock: `OpenAPISourceBundleLock`, status `PROPOSED_PENDING_SOURCE_SIGN_OFF`, 4 files with
   `gitBlob`/`byteLength`, closure `componentCount: 102`, `signOff.status: PENDING_EXTERNAL`.
4. Built the Schema-only Interface Package:
   `python -B scripts/sr031_schema_only_package.py --bundle <BUNDLE> --out <OUT> --json`
   → `package.json` (`apiVersion connectionagent.io/interface-package/2`, version `0.1.0-proposed`,
   `languageTarget connectionagent.io/v1.6.0`, publisher `urn:connectionagent:ca-skills:sr-031`,
   kind `3gpp-common`) with exactly one `schema` export and **zero** `capability` / `callable`
   exports, plus the four byte-identical YAML files under `openapi-source/standard/`.
5. Ran the real Compiler: `GOWORK=off SR031_INTERFACE_PACKAGE=<PKG> go test ./tests/provider -run
   TestRealSR031SchemaOnlyPackage -count=1 -v` → **PASS** (0.18 s). The Compiler accepted the package
   as `urn:connectionagent:openamsm:openapi-3gpp:dc83ccb…:postsmcontexts-requestbody-jsondata@0.1.0-proposed`,
   owner `urn:3gpp:ts:29.502`, root `…#/components/schemas/SmContextCreateData`, 4 files.
6. Package file digests (SHA-256 prefix): `TS29502` `ee12d9f4474d5ea3`, `TS29510` `1695d7aed83f274f`,
   `TS29518` `2e17d99be053e649`, `TS29571` `8813520ea6940852`, `package.json` `ab173ad4e8406e41`.
   `TS29502` is byte-identical to the pinned snapshot file, so the publisher did not rewrite bytes.

## C. MAS Owner contract 1.6.0

`openamsm.mas.owner-contracts` `1.6.0` is **published in the owner's authorized private channel**:
`env-openamsm` release `owner-mas-1.6.0`, published 2026-11-30, source commit `989e064c…`.

Verified by download rather than by assertion:

1. Downloaded the release assets through the API: `openamsm-mas-owner-1.6.0.zip` (35 872 B) and
   `SHA256SUMS`.
2. Computed sha256 of the archive: `a4d5272b8a71ca673293eb837834d588465cb5b6a7e8279da5f4f2a68a99d027`,
   equal to the published `SHA256SUMS` line and to the API asset digest.
3. Opened the archive and compared it to the registered package: 59 entries, exactly the 59 registered
   files, all matching `byte_length` + `git_blob_sha1`, **zero** extra entries.
4. Compared identity fields: the release's `buildIdentity` `sha256:5837a9a0…` and `publicationDigest`
   `sha256:630e8206…` equal the values recorded in the registered `source.lock.yaml`.

Declared owner surfaces: 22 public Capability/Callable pairs (strict bidirectional 1:1), 1
runtime-internal-only Callable (`MAS.RECONCILE`), 7 legacy operations not published, 59 files / 58
artifacts, Capability, Callable, Evidence, Receipt, Proof, Deployment Binding, Reconcile and the
operation Schema set. Public re-publication from this repository still needs owner authorization; the
identity and content themselves are preserved and verified.

## D. Additional registered dependency: H-SMF `/pdu-sessions` closure

The PDU Session procedures at the H-SMF surface are a different selection from the SM Context
lifecycle, so they are registered here as a known dependency rather than folded into family A:
`PostPduSessions` → `PduSessionCreateData` (5 files / 149 components), `UpdatePduSession` →
`HsmfUpdateData` (6 files / 159 components), `ReleasePduSession` → `ReleaseData` (2 files / 61
components); union 6 files / 720 085 B / 0 unresolved references. Note that `ModifyPduSession` is a
**callback** operation, not the modify request root, which is `UpdatePduSession`.

## E. Not executed

| Item | State | Reason |
| --- | --- | --- |
| Studio import / reload | `NOT_RUN` | Structural block, not a runtime failure: Studio `main` `9505e9f9…` still projects CA-SL v1alpha5 (`language/core/source.ts` cites `ca-skills@0abfd0e1`, the v1alpha5 release), so a `/2` package cannot be admitted. `ca-skill-studio-demo#308` is open and waits on a formal Compiler `/2` release |
| Release (`schema-*` tag + assets) | `NOT_RUN` | Executed refusal: `scripts/package_release.py --tag schema-ca-3gpp-nsmf-pdusession-capabilities-r19-v0.1.0` → `Refusing release: package.status is not released`, exit 1, zero files. No package has `release_enabled: true` |
| SR-031 signed release | `BLOCKED` | Publisher hard-codes `PROPOSED_PENDING_SOURCE_SIGN_OFF`; external sign-off, token and repository variable missing; `LOCK_DRIFT` defect prevents a green post-sign-off run |
| OAS3 dialect Link/Validate on the selected root | `NOT_RUN` | Not part of this revision's executed gate set |

## G. Channel reproducibility

The CI-built candidate artifacts were downloaded from the PR-head run and compared with local builds:
run `46893557399` on `a1c9e70` succeeded, its artifact `ca-inventory-candidates` (10 573 B) contains the
three ZIPs, and all three are byte-identical to the local deterministic builds
(`b23ea61e…`, `ad7464ec…`, `5cab9a22…`). This closes the "really downloadable" question for the
candidate channel; the release channel stays closed because no package is eligible.

## F. Defects raised in this round

R-01 Windows line-ending hazard, R-02 SR-031 `LOCK_DRIFT`, R-03 undeclared `modified` consumer,
R-04 unreliable `direction` discriminator, R-05 historical artifact exposure, R-06 commit aliasing
between the SR-031 bundle (`dc83ccb…`) and the registry locks (`989e064c…`) over byte-identical
content. Details and severity are in `docs/release-matrix.md`.

## Independent review

The revision is sent to an independent reviewer with the base SHA, head SHA, artifact digests and the
verification logs above. The reviewer's verdict is recorded as a separate review comment; this
document is not the verdict.

## H. NAS codec contract batch

Family E previously had no registered package. This batch registers the one Provider contract that
exists and can be pinned, and records NGAP as a gap instead of pretending it is covered.

### Registered

| Item | Value |
| --- | --- |
| Package | `ca.codec.nas-5gsm.release-request-read` `0.1.0`, `contract.kind: codec-contract` |
| Contract identity | `urn:wtlab:ca-client-tools:openamsm:codec-nas-pdu-session-release-request-output:v1` |
| Pinned source | `ca-client-tools` main `99541d9c987ca867f289b98b6ba009eafe3c23af`, path `contracts/provider-bindings/v3/schemas/codec/` |
| Packaged bytes | schema 24 692 B sha256 `3ae226587514205d1c…`; conformance fixtures 34 991 B sha256 `17a243ee6e513a5f…` |
| Lock | `source.lock.yaml` (package-artifact-lock v1, `kind: codec-contract`), byte length + git blob identity per file |

The lock schema's package-kind enum was extended with `codec-contract` so this family reuses the same
identity mechanism as the capability inventories instead of inventing a parallel one.

### Executed gates

- `python -m unittest discover -s tests` → `Ran 16 tests`, `OK` (the 11 existing plus 5 new codec gates).
- New `tests/test_codec_contract.py` executes:
  - verbatim export: the packaged files match both the manifest `sha256` and the lock byte-length/blob
    identity;
  - `$id` and dialect: the schema declares the expected `$id` and Draft 2020-12, and passes
    `Draft202012Validator.check_schema`;
  - coverage bounds: exactly 1 qualified message type (`0xD1`, code 209) — enforced by `allOf`,
    32 fixtures, 0 NGAP qualified PDUs, non-executable, `product_acceptance: NOT_RUN`,
    `release_enabled: false`;
  - IE projection: the schema's `message` object is empty by contract and raw N1 bytes are retained
    by the Host ArtifactStore and never returned, so no IE is projected. IEI-level coverage is
    upstream-declared only and is **not** claimed as verified here;
  - **32/32 conformance fixtures** agree with the schema's own `expectSchemaValid`.
- `python scripts/validate_registry.py` → `PASS: 4 package manifest(s), …`.
- `python scripts/build_portal.py` → `Built portal at … with 4 visible package(s)`, so the codec
  package is reachable from the catalog and the portal.

### Not run, and why

| Item | State | Reason |
| --- | --- | --- |
| Invariant-level conformance | `NOT_RUN` | The schema declares **25** invariants in `x-ca-normative-invariants`; the fixture set declares a shorter, differently worded **12** (both sets fully unique). They are not string-equal and no mapping is published, so only the schema-level expectations are executed. Recorded as R-12 |
| NGAP package | `NOT_RUN` | There is no NGAP contract to pin: `ca-client-tools` main has no `ngap` path, unmerged PR #39 has 0 CA-qualified NGAP PDUs |
| Provider-side execution of this contract | `NOT_RUN` | The registry records identity and bytes; it does not run the Provider. Provider candidate status is `TEST_FIXTURE_ONLY` |
| Release | `NOT_RUN` | `release_enabled: false`, rights `review-required` |

## I. Host Context and shared Schema inventory

Objective item 3 also asks for an inventory of CA's own Host Context and shared Schema under CA-SL
1.6.0 / Compiler `/2`. Executed as an inventory, not as a package registration, for the reasons below.

- **Host Context**: the artefact that exists is `urn:connectionagent:ca:host-context` `1.0.0` carrying
  `urn:connectionagent:ca:context:subject:v1`, published from the **private** `ca-agent-demo`
  repository at revision `57e277ff…` by `scripts/publish_host_context_interface_package.py`. Its bytes
  are pinned by git blob `4faee666…`. Two independent gaps stop registration: it targets the **legacy**
  `connectionagent.io/interface-package/v1alpha1` / `languageTarget connectionagent.io/v1alpha5` /
  Compiler v2.1.0 contract rather than CA-SL 1.6.0 / Compiler `/2`, and its Schema bytes live in a
  private repository, so publishing them needs an owner decision. Recorded as `NOT_RUN` for package
  acceptance; only the inventory row is public.
- **Shared Schema**: the Provider Backend Binding Catalog v3 `artifactSlots` contract
  (`urn:wtlab:ca-client-tools:provider:artifact-slots:v1`, 2 006 B, sha256 `532611e2…`, blob
  `ff78e057…`, 15 conformance cases) is CA-owned and its source is **public** in `ca-agent-next` main
  `e8c8dcbe…`, so it can be registered in a later batch without a new disclosure. The NAS codec
  contract is already registered (family E). The `examples/echo` Schemas are example fixtures and are
  deliberately out of scope.

Neither the Host Context package nor `artifactSlots` is a release candidate today, and no acceptance
is claimed for either.

## J. Portal deployment unblocked

`Deploy CA Schemas Portal` failed on `main` because GitHub Pages was not enabled (the Pages API
returned 404). GitHub Pages was then enabled with `build_type: workflow`, `portal.yml` was dispatched
on `main` `8ef61fb`, and the deployment **succeeded**. The live catalogue was verified by fetching
`https://odango-chan.github.io/ca-schemas/catalog.json`: HTTP 200, 3 777 bytes, **4 packages**
(`ca.3gpp.{nsmf-pdusession,nnrf-nfmanagement,namf-communication}.capabilities.r19` and
`ca.codec.nas-5gsm.release-request-read`). This is the first public web surface for the registry; it
publishes package metadata only, and still no package is released.
