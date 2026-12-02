# CA Schemas Architecture

## Mission
CA Schemas is the single registry and publisher for CA-managed Schema sources. It manages CA-internal and externally consumable packages across 3GPP, OpenAPI, JSON Schema, Codec contracts, and other YAML-first contracts. It is not limited to 3GPP.

## Core capabilities
1. **Authoritative source** — YAML source files, Registry metadata, and Source Locks live in version control.
2. **Catalog** — `catalog/index.yaml` is the machine-readable index of package identities and versions.
3. **Validation** — Registry checks are separate from dialect-, domain-, and consumer-specific validation profiles.
4. **Distribution** — GitHub Releases provide immutable consumer artifacts only after explicit release gates pass.
5. **Portal** — a standalone website provides discovery, package metadata, versions, and eligible downloads.
6. **Automation** — GitHub Actions validate pull requests, build the portal, and publish only eligible release tags.

## Authority boundaries
- **ca-schemas:** Schema source, package identity, versions, Source Locks, provenance, publisher schemas, validation profiles, and immutable releases.
- **ca-agent-next:** Compiler/Runtime/Studio consumption contracts and CA-SL governance. It references exact ca-schemas bundle identities; it does not maintain duplicate Schema source.
- **ca-docs:** broader CA documentation and user guidance. It may link to or embed the published portal; it is not a second Schema registry.
- **consumer repositories:** pin exact package/bundle IDs, SemVer, snapshot identity, and source commit/blob; they must not depend on floating branches.

## Two different consumer artifacts
- **OpenAPI Source Bundle v1 (SR-031):** raw OpenAPI 3.0 source files plus `source.lock.yaml`; no Capability/Callable exports; no Compiler Interface Package Manifest.
- **Schema-only Interface Package (SR-030):** Compiler 3.0.0 / API `/2` Package Manifest plus explicitly exported Schema files; zero Capability and zero Callable exports. This publisher remains blocked until the Compiler Owner publishes the formal Package Schema, Golden, API, and Release.

The Registry `manifest.yaml` is management metadata only. It is not embedded in either consumer artifact. Source Bundle and Interface Package archives have separate builders and validation gates.

## Formats and dialects
- YAML is the canonical authoring and storage format.
- OpenAPI 3 is the primary API contract format. A package must state whether it uses OAS 3.0.x or 3.1.x.
- Standalone JSON Schema documents may be used where appropriate and must declare their dialect.
- NAS, NGAP, and other binary protocol contracts describe decoded/normalized data, not raw protocol bytes falsely represented as JSON Schema.
- The registry does not silently translate between OAS 3.0, OAS 3.1, and JSON Schema dialects.

## Public repository semantics
The GitHub repository is public. An `audience: internal` label does not provide confidentiality. Public repository visibility is distinct from downloadable Release eligibility; each Release is independently gated by rights, validation, and explicit release enablement.
