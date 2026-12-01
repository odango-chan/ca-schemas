# CA Schemas

The canonical YAML-first Schema registry and publisher for ConnectionAgent.

CA Schemas manages CA-internal and externally consumable contracts across OpenAPI 3, JSON Schema, Codec result contracts, and other YAML-based Schema assets. It provides versioned source packages, provenance locks, validation profiles, immutable consumer artifacts, GitHub Actions automation, and a standalone catalog portal.

## Important: two different consumer artifacts

- **OpenAPI Source Bundle v1 (SR-031):** original OpenAPI YAML plus a Source Lock. Used as a pinned, read-only source dependency by Compiler and Skill Studio. It does not export Capability or Callable and is not an Interface Package.
- **Schema-only Interface Package (SR-030):** a Compiler 3.0.0 / API `/2` package with explicit Schema exports and zero Capability / Callable exports. It can only be built from the formal Compiler Package Schema and Golden; that publisher remains blocked until the Compiler Owner publishes them.

The repository `manifest.yaml` is Registry metadata only and is not included in consumer ZIPs. See [Consumer Contracts](docs/consumer-contracts.md).

## First candidate

`3gpp.5gc.sm-lifecycle.r19@0.1.0` is a CA-maintained derived OpenAPI Source Bundle candidate for SM Context Create, Modify, and Release. It pins the source commit/blob identities and the RATTYPE-001 overlay based on 3GPP CR-0722 Rev.1. It is not claimed to be an official OpenAMSM V19.7/V19.8 export.

The source files are committed in this public repository and are publicly readable. The downloadable Release remains disabled pending the redistribution-rights decision. OAS3 dialect Link/Validate, Compiler consumption, Studio import/reload, and product acceptance are independent gates.

## Repository map

- `catalog/` — Registry catalog and Registry Manifest schemas.
- `contracts/` — consumer-facing machine contracts, including Source Bundle Lock v1.
- `packages/` — versioned YAML Schema source packages.
- `scripts/` — validation, candidate packaging, release packaging, and portal build.
- `portal/` — standalone searchable registry website.
- `docs/` — architecture, consumer contracts, validation, provenance, and publication rules.

## Local checks

```sh
python -m unittest discover -s tests -v
python scripts/validate_registry.py
python scripts/build_source_bundle.py --package-id 3gpp.5gc.sm-lifecycle.r19
python scripts/build_portal.py --output dist/site
```

A successful Registry/Source Bundle CI run does not claim Compiler, Studio, Runtime, or product acceptance.
