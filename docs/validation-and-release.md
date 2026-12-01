# Validation and Release

## Validation layers
The generic registry workflow checks:
1. YAML syntax.
2. Package manifest schema and catalog consistency.
3. Package-relative file existence and declared SHA-256 values.
4. OpenAPI 3.0.x / 3.1.x document validation for every declared OpenAPI file.
5. Release eligibility invariants.

Package-specific profiles must separately cover complete local and cross-file `$ref` closure, domain-specific semantic constraints, compatibility analysis, consumer integration, and product acceptance. The generic OAS validator does not replace package-specific source provenance or semantic-profile gates.

A generic registry PASS does not imply that any package-specific profile or product acceptance has passed.

## Pull request workflow
Every pull request runs `scripts/validate_registry.py`. It does not publish a release.

## Portal workflow
Changes merged to `main` rebuild the static portal and deploy it to GitHub Pages. Enable Pages in repository Settings and select **GitHub Actions** as the deployment source.

## Release workflow
A tag matching `schema-*` starts the release workflow. The packaging script resolves the tag against package manifests and refuses to publish unless the package is released, public release is explicitly enabled, rights status is approved, validation status is passed, and every declared package file exists and matches its hash.

The release contains a versioned ZIP and SHA-256 checksum. A GitHub Release is not created for a candidate or an ineligible package.

## Reproducibility
Release assets are built from the tagged commit, not from a floating branch or a mutable `latest` pointer. Consumers should pin the exact package version and verify checksums.
