# Consumer Contracts and Release Artifacts

## One Registry, three distinct consumer artifact types

ca-schemas is the canonical registry and source owner. Its repository-side `manifest.yaml` is **Registry metadata only**. It is validated by `catalog/schema-package.schema.yaml`, is used by the portal and release automation, and is never embedded in a consumer ZIP.

The public registry currently builds Standard Operation Inventory archives. Source Bundles and Schema-only Interface Packages have separate consumer contracts and controlled inputs.

### 1. OpenAPI Source Bundle v1 — SR-031

Use this for pinned OpenAPI 3.0 source trees, including the CA-maintained 3GPP R19 SM lifecycle bundle.

The ZIP root is:

```text
source.lock.yaml
standard/
  <original OpenAPI YAML files and relative references>
```

Rules:

- The original 3GPP package preserves OpenAPI file names, relative paths, YAML bytes, and relative `$ref` values. The separate CA-derived package preserves the same layout and references while applying only the explicitly recorded RATTYPE-001 CommonData overlay.
- The Source Lock is outside the `standard/` source tree.
- The Source Lock uses `contracts/source-bundle-lock.schema.yaml` and carries a stable bundle ID, SemVer, immutable snapshot ID, source commit/blob identities, selected operation/requestBody/Schema roots, and selected reference closures.
- Source file identity uses Git-native commit/blob identities and byte-for-byte comparison. No extra per-file SHA-256, package digest, signature, or trust registry is introduced.
- The ZIP excludes the Registry `manifest.yaml`; it is not a Compiler Interface Package manifest.
- A source bundle exports no Capability, Callable, Tool, or runtime binding.

The original and overlay payloads are excluded from this public registry. For authorized local use, acquire the pinned source and follow the [ca-skills SR-031 publisher workflow](https://github.com/odango-chan/ca-skills/blob/e9a5bf9d8fac78f1b14c68a6893b8135233add11/docs/releases/sr-031-openapi-source-bundle.md).

### 2. 3GPP Standard Operation Inventory v2 — SR-038

Use this for a non-executable, versioned catalog of 3GPP API Operations and their independent implementation planes.

- `standardRef` is the versioned identity of the exact operation in the pinned OpenAPI source.
- `openamsmImplementation` records OpenAMSM's source-side implementation status, role (server endpoint / outbound SBI client / callback / bidirectional) and pinned evidence.
- `caClientToolsImplementation` records whether CA Client Tools has an operation-specific outbound SBI client binding. A shared h2c transport or Generic SBI Executor is only a reusable foundation; it is not a production operation binding.
- `source.operationKind` is derived from the standardRef JSON Pointer (`/callbacks/` means callback operation). Do not infer callback counts from `source.direction`.
- Callback operations are not ordinary outbound Skill actions; the CA Client Tools outbound client dimension is `not_applicable` for them. A callback receiver, if needed, belongs to a separately owned Host/Ingress component.
- Runtime exposure is a third independent dimension. Inventory records remain non-executable and cannot create a Callable or Agent permission.

Current fixed snapshot: 55 operations = 40 service operations + 15 callbacks; OpenAMSM source-side static classification is 19 implemented / 34 not implemented / 2 not verified. The two not-verified entries are callbacks the 3GPP YAML declares without an `operationId`; they are catalogued under their callback key so the operation set is complete, and no audit claim is made about them. CA Client Tools has **0/40** operation-specific production bindings in Provider Catalog v3; its shared transport and generic executor are implemented. Product acceptance remains NOT_RUN.

### 3. Schema-only Interface Package — SR-030

Use this for packages such as Host Context Schema exports that participate in the CA-SL 1.6.0 Interface Package dependency graph.

This ZIP must contain the exact Compiler 3.0.0 / API `/2` root Manifest and the declared original Schema files. It must pass the Compiler Owner's formally published Package Schema and Manifest Golden. It must permit zero Capability exports and zero Callable exports.

Compiler's `contracts/2` candidate is available for local verification. Use the ca-skills interim bridge for an authorized SR-031 snapshot. Its root `package.json` declares `connectionagent.io/interface-package/2`, `connectionagent.io/v1.6.0`, one OpenAPI Schema export with its exact pointer, and the original files by path. This registry does not synthesize /2 packages from inventories or MAS Owner snapshots.

## Skill Studio and Compiler consumption boundary

- The proposed Studio Source Bundle integration would record the exact bundle identity, selected roots and installed snapshot in the project lock. Studio main currently imports v1alpha1/v1alpha5 Interface Packages. /2 import, pinning and reload require the [Studio migration](https://github.com/odango-chan/ca-skill-studio-demo/issues/308) and frozen Compiler inputs.
- Compiler consumes only an explicitly pinned Source Bundle dependency snapshot. It resolves the exact OAS 3.0 Schema Component pointers and reachable files offline; it never fetches a floating branch, URL, or `latest`.
- The Compiler BuildRequest / DependencyInspection wire fields remain owned by the Compiler 3.0.0 contract. This repository publishes the source artifact and Source Lock; it does not invent Compiler DTO fields.
- Local G.4 Schema roots and external OAS 3.0 Schema Objects retain their distinct dialects. No projection, Adapter, or YAML rewrite is performed.
- Registry validation, Source Bundle static validation, Compiler Link/Build/Verify, Studio import/reload, and product E2E are independent acceptance gates.

## Current R19 status

`3gpp.5gc.sm-lifecycle.r19@0.1.0` is the **source-preserving original** Source Bundle candidate: its four YAML files retain the pinned bytes and known CommonData RATTYPE-001 defect, without CA repair.

`ca.3gpp.5gc.sm-lifecycle.r19@0.1.0` is a **separate CA-maintained derived** Source Bundle candidate: three API YAML files remain byte-identical to the pinned source, while CommonData carries the explicit RATTYPE-001 overlay based on 3GPP CR-0722 Rev.1 and ETSI TS 29.571 V19.7.0/V19.8.0 Annex A.2. Neither package claims to be an official OpenAMSM V19.7/V19.8 export.

See [Publication and rights](publication-and-rights.md) for current distribution scope and historical exposure.
