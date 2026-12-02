# Contributing to CA Schemas

## Source changes
- Submit changes through pull requests; do not push directly to `main`.
- Every package change must update its `manifest.yaml`, source lock where applicable, and `catalog/index.yaml`.
- Preserve upstream files byte-for-byte unless a package is explicitly marked as CA-derived and records a reproducible overlay.
- Never silently replace a source version or mutate a released package.

## Required evidence
A package PR must identify:
1. Package ID and package version.
2. Schema dialect and specification versions.
3. Source repository, immutable commit or official archive, and file hashes.
4. All local and external references and the expected dependency closure.
5. License / redistribution rights and required notices.
6. Validation profile and exact test results.
7. Intended consumer audience.

## Releases
Only an explicitly release-enabled manifest can be published. Release PRs must have:
- `package.status: released`
- `publication.release_enabled: true`
- `publication.rights_status: approved`
- `validation.status: passed`
- immutable package version and release tag

A passing YAML parser is not an OpenAPI validation result. A complete reference closure is not product acceptance.
