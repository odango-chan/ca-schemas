# Package and Artifact Format

## Registry layout

A Registry entry lives under `packages/<namespace>/<domain>/<package-name>/`:

```text
manifest.yaml       Registry-only package identity and lifecycle metadata
source.lock.yaml    Source Bundle v1 provenance and selected dependency roots
standard/           Original OpenAPI documents and relative references
tests/              Package-specific validation fixtures (optional)
```

The Registry `manifest.yaml` is not a Compiler Manifest and is not included in a consumer ZIP. It is validated by `catalog/schema-package.schema.yaml`.

A package version is immutable after release. A correction creates a new package version.

## Consumer artifact kinds

### OpenAPI Source Bundle v1

For `contract.kind: openapi-bundle`, the consumer ZIP contains only:

- `source.lock.yaml`
- the exact package-relative source files listed in Registry `files[]` (for R19, under `standard/`).

The Source Lock is validated by `contracts/source-bundle-lock.schema.yaml`. It records bundle ID/version/snapshot, source commit and Git blob identities, selected operation/requestBody/Schema roots, and their complete selected reference closures. It does not add per-file SHA-256 or package digests.

The source file tree is preserved byte-for-byte. No YAML parse/dump, formatting, normalization, Adapter generation, or `$ref` rewriting occurs during packaging.

### Schema-only Interface Package

A Schema-only Interface Package is a different artifact. It uses the exact Compiler 3.0.0 / API `/2` Package Manifest schema and Golden. It exports Schema only, with zero Capability and zero Callable exports. The publisher remains blocked until the Compiler Owner publishes the formal machine contract and consumable API/Release. The Registry manifest and Source Bundle Lock must never be substituted for that Compiler Manifest.

## Registry manifest

Required concepts include:

- `package.id`: stable package identity.
- `package.version`: CA package SemVer, independent of 3GPP and OpenAPI versions.
- `package.status`: `draft`, `candidate`, or `released`.
- `contract.kind`: Registry classification; `openapi-bundle` maps to Source Bundle v1.
- `contract.openapi_versions`: explicit OpenAPI dialect versions.
- `files`: exact package-relative source files.
- `source.lock_file`: Source Lock path.
- `publication`: audience, portal visibility, rights state, and release eligibility.
- `validation`: Registry and package-specific validation state.
- `release`: immutable release tag and release state.

## References and dialects

- Keep original relative OpenAPI `$ref` targets and their directory structure unchanged.
- The Source Bundle must contain every file reachable from each selected root.
- Do not rewrite upstream `$ref` values to make a partial export appear self-contained.
- OAS 3.0 Schema Objects remain OAS 3.0; they are not silently translated into G.4 or JSON Schema 2020-12.
- NAS/NGAP decoded-result contracts are separate Provider/Codec publications, not OpenAPI schemas inferred from binary request parts.
