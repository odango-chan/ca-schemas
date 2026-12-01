# Publication, Audience, and Rights

## Repository visibility
This repository is public. Every committed file is publicly readable and clonable. The `audience` field is descriptive only:
- `internal`: intended for CA projects and internal integration;
- `external`: intended for external consumers;
- `both`: intended for both.

None of these values provides confidentiality or access control. Do not commit credentials, secrets, private customer data, or content that must not be public.

## Release allowlist
Public repository visibility does not automatically mean that a package is an approved downloadable Release. The release workflow requires:
- `publication.release_enabled: true`;
- `publication.rights_status: approved`;
- `package.status: released`;
- `validation.status: passed`;
- an explicit license or redistribution permission.

A candidate can be present in this public repository and portal while its downloadable GitHub Release remains disabled. This is a release gate, not repository access control.

## Third-party material
Each package must identify its copyright owner, license or redistribution permission, required attribution, and source. Preserve upstream notices. Do not assume that a source repository's general software license overrides a third-party copyright notice embedded in a specification-derived file.

The R19 candidate's four OpenAPI YAML files are now committed under `packages/3gpp/5gc/r19/sm-lifecycle/standard/` and are therefore publicly readable and clonable from this public repository. The three API documents are byte-identical to the pinned OpenAMSM base; the CommonData file contains the explicitly documented CA-maintained RATTYPE-001 overlay. The package does not claim to be an official OpenAMSM V19.7/V19.8 export.

The downloadable R19 GitHub Release remains disabled while redistribution rights are under review. This does not make the repository contents private. If the source files must not be publicly readable, they must not be stored in this public repository.

## CA-owned schemas
CA-authored schemas should declare an explicit package license before Release. Do not infer a license from the repository's public visibility.
