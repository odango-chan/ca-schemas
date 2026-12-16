# Third-party notices

3GPP Organizational Partners hold rights in 3GPP specifications and associated OpenAPI documents. The CA inventories reference pinned specifications and Git blob identities. The public registry no longer includes the original or overlaid OpenAPI files or the MAS Owner contract files. See [Publication and rights](docs/publication-and-rights.md) for the candidate scope, historic exposure and permission gates.

## Vendored public contract

contracts/nascodec/v1/nas_options.proto is a byte-identical copy of
contracts/nascodec/v1/nas_options.proto from odango-chan/nas-codec at commit
1ad5f90dc810967974d31d6bc311c827703bc6be, licensed under **0BSD** (nas-codec
LICENSE). It defines only custom options/vocabulary and contains no NAS schema
and no rules. The pin (commit, sha256 f4a6ba89…79c9, 46,256 bytes, license) is
recorded in packages/ca/protocol/nas/v1/evidence/toolchain.json and checked by
the generator and tests before the schema is compiled. The NAS schema and the
(nascodec.v1.nas_file).rules registry are CA-authored and remain
`rights_status: review-required`.
