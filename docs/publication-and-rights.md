# Publication, Audience, and Rights

## Repository visibility
This repository is public. Every committed file is publicly readable and clonable. The `audience` field is descriptive only:
- `internal`: intended for CA projects and internal integration;
- `external`: intended for external consumers;
- `both`: intended for both.

None of these values provides confidentiality or access control. Do not commit credentials, secrets, private customer data, or content that must not be public.

## Release allowlist
Public repository visibility does not automatically mean that a package is a qualified public release. The release workflow requires explicit per-package approval:
- `publication.release_enabled: true`;
- `publication.rights_status: approved`;
- `package.status: released`;
- `validation.status: passed`.

A candidate may be visible in the repository and portal while its downloadable release remains disabled.

## Third-party material
Each package must identify its copyright owner, license or redistribution permission, required attribution, and source. Preserve upstream notices. Do not assume that a source repository's general software license overrides a third-party copyright notice embedded in a specification-derived file.

3GPP-derived OpenAPI YAML in the initial R19 candidate contains 3GPP Organizational Partners copyright notices stating that all rights are reserved. The public availability of a copy on another GitHub repository is not, by itself, proof that CA has permission to redistribute that material. The R19 source files and derived overlay therefore remain excluded from release until the applicable redistribution basis is documented.

## CA-owned schemas
CA-authored schemas should declare an explicit package license before release. Do not infer a license from the repository's public visibility.
