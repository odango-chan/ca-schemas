# Versioning and Provenance

These version dimensions are independent and must not be conflated.

| Dimension | Meaning | Example |
|---|---|---|
| Standard version | External specification version | 3GPP TS 29.571 V19.7.0 |
| OpenAPI version | OAS dialect | 3.0.0 |
| API `info.version` | Version declared by the API document | 1.6.1 |
| CA package version | Version of the curated distributable package | 0.1.0 |
| Registry/catalog version | Metadata format version | 1 |
| Source revision | Immutable upstream commit/archive | Git commit SHA |

## Package versioning
- Use SemVer for CA package versions.
- Never mutate the bytes of an already released package version.
- Breaking Schema changes require a major package version unless a domain-specific policy says otherwise.
- Additive compatible changes normally increment the minor version.
- Corrections that do not break consumers normally increment the patch version.
- A changed upstream standard version is recorded separately even when the CA package version increments only once.

## Source Lock
A source lock records repository or official archive identity; immutable commit/tag and source directory; file paths, byte lengths, Git blob identities where applicable, and SHA-256; normative basis and explicitly documented overlays; redistribution-rights status and notices; validation evidence and qualification state.

A hash proves byte identity, not authorship, provenance, correctness, or permission to redistribute.

## Derived packages
Derived content must never be labelled as an official upstream export. Every overlay records its target file and JSON Pointer, rationale, normative source, expected result, and reproducible validation. The unmodified base remains identifiable.
