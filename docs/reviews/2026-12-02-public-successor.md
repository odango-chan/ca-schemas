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

## A. Operation / Capability catalog (53 items)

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
| `ca.3gpp.nsmf-pdusession.capabilities.r19` | 3 264 B | `f8134aae157b3ec167336bad2f04f2704a4d97f510f79dd0681ec84895485519` |
| `ca.3gpp.nnrf-nfmanagement.capabilities.r19` | 2 893 B | `c2b0aa91c0adaf14e1f0a8379c1dd4f4…` |
| `ca.3gpp.namf-communication.capabilities.r19` | 3 294 B | `5cab9a22fa47fcf72793eee9c6b38e4d…` |

   Rebuilding the Nsmf package into a second output directory produced the identical SHA-256, so the
   artifact is deterministic.
5. `python scripts/build_portal.py --output dist/site` → `Built portal … with 3 visible package(s)`.

An independent cross-check (not part of the repository) parsed all 53 `standardRef` values, resolved
each JSON pointer in the pinned document, compared the document's own declared TS version with the
claimed version, compared `operationId`, re-derived callback classification from the pointer, and
asserted the non-executable runtime fields: **53 entries, 40 service operations, 13 callbacks, 0
errors**. Per family: Nsmf 16 (10 service / 6 callbacks), Nnrf 14 (14 / 0), Namf 23 (16 / 7).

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

Recovered `openamsm.mas.owner-contracts` `1.6.0` and verified the published identity is preserved:
59/59 declared files match `byte_length` and `git_blob_sha1`; the owner surfaces present are
Capability, Callable, Evidence, Receipt, Proof, Deployment Binding, Reconcile and the operation
Schema set; declared counts are 22 public Capability/Callable pairs, 1 runtime-internal-only
Callable, 7 legacy operations explicitly not published, 23 operations in the owner source.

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
| Studio import / reload | `NOT_RUN` | `ca-skill-studio-demo#308` is open: Studio still implements the legacy v1alpha5 / Compiler 2.0.2 admission gate and waits for a formal Compiler `/2` release |
| Release (`schema-*` tag + assets) | `NOT_RUN` | No package in this revision has `release_enabled: true`; three rights decisions are outstanding |
| SR-031 signed release | `BLOCKED` | Publisher hard-codes `PROPOSED_PENDING_SOURCE_SIGN_OFF`; external sign-off, token and repository variable missing; `LOCK_DRIFT` defect prevents a green post-sign-off run |
| OAS3 dialect Link/Validate on the selected root | `NOT_RUN` | Not part of this revision's executed gate set |

## F. Defects raised in this round

R-01 Windows line-ending hazard, R-02 SR-031 `LOCK_DRIFT`, R-03 undeclared `modified` consumer,
R-04 unreliable `direction` discriminator, R-05 historical artifact exposure, R-06 commit aliasing
between the SR-031 bundle (`dc83ccb…`) and the registry locks (`989e064c…`) over byte-identical
content. Details and severity are in `docs/release-matrix.md`.

## Independent review

The revision is sent to an independent reviewer with the base SHA, head SHA, artifact digests and the
verification logs above. The reviewer's verdict is recorded as a separate review comment; this
document is not the verdict.
