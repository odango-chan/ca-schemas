# Package Format

## Layout
A package is stored under `packages/<namespace>/<domain>/<package-name>/`:

```text
manifest.yaml       Required package identity and lifecycle metadata
source.lock.yaml    Required when the package depends on external/derived sources
schemas/            YAML Schema documents and referenced files
tests/              Package-specific validation fixtures (optional)
notices/            Package-specific third-party notices (when needed)
```

A package version is immutable after release. A correction creates a new package version.

## Manifest
Every package has a `manifest.yaml` validated by `catalog/schema-package.schema.yaml`. Required concepts:
- `package.id`: stable identifier, e.g. `3gpp.5gc.sm-lifecycle.r19`.
- `package.version`: CA package version (SemVer), independent of standards and OpenAPI versions.
- `package.status`: `draft`, `candidate`, or `released`.
- `contract.kind`: `openapi`, `openapi-bundle`, `json-schema`, `codec-contract`, or `schema-set`.
- `contract.openapi_versions`: explicit OpenAPI versions, when applicable.
- `files`: package-relative YAML files and their document kinds.
- `source`: provenance state and source lock path.
- `publication`: intended audience, portal visibility, rights state, and release eligibility.
- `validation`: validation state and required profiles.
- `release`: immutable release tag and release state.

## References
- Keep local `$ref` targets inside the package unless an external dependency is explicitly declared and pinned.
- A package's distributable unit must include the complete required reference closure or a documented immutable dependency.
- Do not rewrite upstream `$ref` values merely to make a partial export appear self-contained.
- Record remote dependencies, exact source identity, and resolver policy in the source lock.

## YAML and OpenAPI
OpenAPI documents remain YAML. A bundle may contain multiple OAS documents that reference one another by relative file paths. Each document's `openapi` field determines its dialect version. Reusable Schema Objects are not automatically promoted into standalone OpenAPI documents.
