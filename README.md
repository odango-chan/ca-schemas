# CA Schemas

**CA's unified Schema registry** — one YAML-first source of truth for API contracts, data schemas, codec contracts, provenance, validation, versioning, and distribution.

CA Schemas is broader than a 3GPP repository. It hosts CA-owned contracts and carefully curated third-party standards. OpenAPI 3 is the primary format for HTTP APIs; other schema forms remain explicit rather than being disguised as HTTP APIs.

## What this repository provides

- **Registry:** package manifests and a machine-readable catalog.
- **Source of truth:** versioned YAML Schema documents and dependency closures.
- **Provenance:** source locks, upstream identities, overlays, notices, and checksums.
- **Validation:** repeatable YAML, package, reference-closure, and profile-specific gates.
- **Distribution:** immutable, allowlisted GitHub Releases and downloadable bundles.
- **Portal:** a standalone searchable CA Schemas website deployed with GitHub Actions.

## Important repository visibility rule

This repository is public. Every committed file, including a package marked `audience: internal`, is publicly readable. “Internal” describes the intended CA consumer audience; it is **not** an access-control boundary. Do not commit secrets, credentials, private customer data, or material that must remain confidential.

GitHub Actions publishes only packages whose manifests explicitly enable public release and whose rights, validation, and release gates pass.

## Repository map

```text
catalog/       Registry index and package manifest schemas
packages/      Versioned Schema packages and source locks
docs/          Registry architecture, package, validation and release rules
scripts/       Deterministic validation, portal and release tooling
portal/        Standalone CA Schemas Portal
.github/       GitHub Actions workflows
```

## First package candidate

The first candidate is **3GPP 5GC R19 SM Lifecycle** (Create / Modify / Release). Its source metadata and provenance are recorded under `packages/3gpp/5gc/r19/sm-lifecycle/`.

The package is not yet a released dependency. The upstream YAML files carry 3GPP copyright notices; public redistribution eligibility must be established before those files or a derivative bundle are committed and released. This does not prevent the registry itself, CA-owned schemas, validation tools, or portal from being developed.

## Quick start

```bash
python -m pip install -r requirements.txt
python scripts/validate_registry.py
python scripts/build_portal.py --output dist/site
```

See [Architecture](docs/architecture.md), [Package Format](docs/package-format.md), [Versioning and Provenance](docs/versioning-and-provenance.md), and [Publication and Rights](docs/publication-and-rights.md).

## Portal

The portal source is in `portal/`. After GitHub Pages is enabled with **GitHub Actions** as its build source, the deployment workflow publishes it at:

`https://odango-chan.github.io/ca-schemas/`

## Status

The registry foundation is being introduced through a reviewed pull request. The R19 candidate is metadata-only until its source and redistribution gates are resolved. No package is currently released.
