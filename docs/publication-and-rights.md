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

The public registry tree and candidate CI publish only three CA-authored, non-executable inventories (Nsmf, Nnrf, and Namf), each with its artifact lock. The minimal proposed public release is those inventory ZIPs. It requires the CA owner to confirm the metadata and evidence references can be published, record the applicable license, and authorize release. The present manifests remain candidates with public Release disabled.

The public PR previously contained both the original 3GPP OpenAPI source and the CA overlay, plus MAS Owner v1.6.0 files from the private env-openamsm repository. Redistribution permission for these payloads has not been established. They are excluded from the current catalog, repository tree and candidate ZIP workflow. The public history, PR refs, forks, caches and historical CI artifacts may still expose the earlier bytes. The repository owner should assess exposure, remove affected historical Actions artifacts, and coordinate any history remediation with GitHub and the rights holders. Treat copies already obtained as outside the registry's control.

Acquire the exact pinned OpenAPI source through an authorized channel and run the ca-skills SR-031 publisher and interim bridge locally for Compiler verification. Do not upload the resulting byte-preserving Bundle or Interface Package to public CI. Acquire MAS Owner artifacts through the private owner channel. A public payload release for either family requires separate, recorded permission.

Public registry checks cover the inventory schema, locks and archives. Set CA_R19_STANDARD_DIR to an independently acquired pinned standard directory to additionally check all 55 operation identifiers and pointers. Those checks do not require publishing the source files.
