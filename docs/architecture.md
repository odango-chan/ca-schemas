# CA Schemas Architecture

## Mission
CA Schemas is the single registry for CA-managed Schema packages. It manages both CA-internal contracts and externally consumable packages. The registry is not limited to 3GPP.

## Core capabilities
1. **Authoritative package source** — YAML files, package manifests, and source locks live in version control.
2. **Catalog** — `catalog/index.yaml` is the machine-readable index of packages and versions.
3. **Validation** — generic registry checks are separated from dialect- and domain-specific validation profiles.
4. **Distribution** — GitHub Releases provide immutable versioned ZIP bundles and checksums.
5. **Portal** — a standalone website provides discovery, package metadata, version information, and downloads.
6. **Automation** — GitHub Actions validate pull requests, build the portal, and publish only eligible release tags.

## Authority boundaries
- **ca-schemas:** Schema source, package identity, versions, source locks, provenance, validation profile results, and release lifecycle.
- **ca-agent-next:** compiler/runtime/Studio consumption contracts and CA-SL governance. It references exact ca-schemas package versions; it does not maintain a duplicate Schema source.
- **ca-docs:** broader CA documentation and user guidance. It may link to or embed the published portal; it is not a second Schema registry.
- **consumer repositories:** pin package IDs and exact versions/commit or release checksums. They must not depend on floating branches.

## Formats and dialects
- YAML is the canonical authoring and storage format.
- OpenAPI 3 is the primary API contract format. A package must state whether it uses OAS 3.0.x or 3.1.x.
- Standalone JSON Schema documents may be used where appropriate and must declare their dialect.
- NAS, NGAP, and other binary protocol contracts describe decoded/normalized data, not raw protocol bytes falsely represented as JSON Schema.
- Package metadata is YAML and is validated against the registry's manifest schema.

The registry does not silently translate between OAS 3.0, OAS 3.1, and JSON Schema dialects.

## Public repository semantics
The GitHub repository is public. An `audience: internal` package is still publicly readable and must contain no confidential material. Audience metadata describes intended consumers, not access control.

Public releases are a separate allowlisted operation. A package can be visible in the repository and portal while its downloadable release remains disabled because rights, validation, or qualification gates are pending.
