# Validation and Release

## Independent validation layers

1. **Registry validation:** Registry Manifest schema, catalog consistency, package-relative paths, Source Lock schema, source Git blob identities, and declared file presence.
2. **Document validation:** YAML syntax and OpenAPI 3.0.x / 3.1.x document validation.
3. **Source Bundle profile:** selected operation/requestBody roots, selected reachable `$ref` closure, source-byte immutability, and domain-specific profiles such as RATTYPE-001.
4. **Compiler acceptance:** explicit Source Bundle dependency Link / Build / Verify using the pinned snapshot and native OAS dialect.
5. **Studio acceptance:** Source Bundle import, read-only Source Explorer, Project Lock persistence, close/reopen, and exact snapshot reload.
6. **Product acceptance:** Runtime and end-to-end behavior.

A PASS at one layer does not imply a PASS at another. In particular, static closure checks are not full OAS3 dialect Link/Validate, and a Source Bundle release is not proof that Compiler or Studio has consumed it successfully.

## Source Bundle v1

For `contract.kind: openapi-bundle`, CI validates `source.lock.yaml` against `contracts/source-bundle-lock.schema.yaml`, checks every declared Git blob identity and byte length, and runs the selected-root static auditor. The candidate builder creates a deterministic ZIP containing only `source.lock.yaml` and the original source tree. It excludes the Registry `manifest.yaml` and does not add per-file SHA-256 or package digests.

The R19 candidate currently keeps OAS3 dialect Link/Validate, Compiler consumption, Studio import/reload, and product acceptance as separate gates.

## Pull request workflow

Every pull request runs unit tests, Registry validation, Source Bundle candidate packaging, and portal build. It does not publish a Release.

## Portal workflow

Changes merged to `main` rebuild the static portal and deploy to GitHub Pages. Enable Pages in repository Settings and select **GitHub Actions** as the deployment source.

## Release workflow

A tag matching `schema-*` starts the release workflow. The packaging script refuses to publish unless the package is released, public release is explicitly enabled, redistribution rights are approved, validation status is passed, and the package has a registered consumer artifact builder.

The GitHub Release contains the consumer ZIP only. Registry metadata remains in the repository; the Release does not contain a substitute Compiler Manifest or an extra checksum sidecar.
