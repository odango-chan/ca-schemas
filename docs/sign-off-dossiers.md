# Sign-off dossiers for the rights-blocked packages

Three registered packages cannot be published from this repository because a redistribution decision
is missing. Each dossier below states exactly what must be decided, by whom, what evidence already
exists, and what remains. The goal is that the owner's decision is a review rather than an
investigation.

Scope: this document grants nothing. No package changes state because of it, and `release_enabled`
stays `false` for all three until the decisions below are recorded and the release gate re-run.

---

## 1. `3gpp.5gc.sm-lifecycle.r19` (3GPP original R19 SM lifecycle)

**What is being decided.** Whether this public repository may redistribute the byte-exact 3GPP OpenAPI
YAML for TS 29.502 V19.5.0, TS 29.571 V19.6.0, TS 29.510 V19.6.0 and TS 29.518 V19.6.0, together
with their 3GPP copyright notices.

**Why it is blocked.** 3GPP documents carry an all-rights-reserved notice; no permission to
redistribute the YAML has been recorded. This is a rights question, not a technical one: the payload is
already fully verified.

**Evidence already in hand (no re-work needed).**

| Check | Result |
| --- | --- |
| Byte identity | 4/4 files match declared `byte_length` and `git_blob_sha1` |
| `$ref` closure | Opens: 4 files, 119 components; per selection create 102 / modify 97 / release 49 |
| Request roots | `PostSmContexts` -> `SmContextCreateData`, `UpdateSmContext` -> `SmContextUpdateData`, `ReleaseSmContext` -> `SmContextReleaseData` |
| Source pin | `env-openamsm` `989e064c…`, directory `…/r19-20260402-openapitools-7.20.0/standard`; byte-identical to `dc83ccb…` |
| Downstream proof | SR-031 Source Bundle and Schema-only `/2` package built from these bytes passed the real Compiler |

**Decision requested.** One of: (a) redistribution approved, with the licence and notice text to embed;
(b) redistribution denied, and the package stays a metadata-only registry entry; (c) approved only for
a specific channel (for example, internal-only distribution outside this repository).

**Remaining work after approval.** Re-add `standard/` bytes and the lock, re-run
`scripts/validate_registry.py`, set `publication.rights_status: approved` plus `license`, move
`package.status` and `release.status` to `released`, then tag and verify the release assets.

---

## 2. `ca.3gpp.5gc.sm-lifecycle.r19` (CA-maintained RATTYPE overlay)

**What is being decided.** The same question as dossier 1 for the three byte-identical 3GPP files, plus
a separate question for the CA-authored overlay itself.

**Overlay-specific facts.** The overlay `RATTYPE-001` is CA-owned and changes exactly one file:
`TS29571_CommonData.yaml`, 248 010 -> 248 011 bytes, adding a newline that separates a malformed merged
enum scalar into the `HSPA_EVOLUTION` enum item and an enum-free open string branch. It cites approved
CR-0722 rev 1 (C4-262281 / CP-261046, introduced in V19.7.0).

**Two separable decisions.**

| Component | Decision |
| --- | --- |
| Overlay patch content (CA-authored) | Can be published independently of the base as a patch artifact |
| Base 3GPP files bundled with it | Needs the same approval as dossier 1 |

**Remaining work.** If only the overlay is approved, publish it as its own package identity (a patch
artifact) and keep the derived bundle metadata-only. If both are approved, follow the same steps as
dossier 1 and additionally record the base-vs-overlay relation in the lock.

---

## 3. `openamsm.mas.owner-contracts` 1.6.0 (MAS Owner contract)

**What is being decided.** Whether this repository may re-publish the MAS Owner contract package that
the OpenAMSM owner already published in its own authorized channel.

**Important distinction.** This artefact is **already published and consumable** there, so the question
is only about a second publication location, not about whether the content may exist publicly.

**Evidence already in hand.**

| Check | Result |
| --- | --- |
| Published channel | `env-openamsm` release `owner-mas-1.6.0`, assets `openamsm-mas-owner-1.6.0.zip` + `SHA256SUMS` |
| Download verification | sha256 `a4d5272b…` equals both `SHA256SUMS` and the API asset digest |
| Content identity | The archive's 59 entries are exactly the 59 registered files, all byte-identical, zero extras |
| Identity fields | Release `buildIdentity sha256:5837a9a0…` and `publicationDigest sha256:630e8206…` equal the registered lock |
| Surfaces | 22 public Capability/Callable pairs, 1 runtime-internal-only Callable, 7 legacy operations not published, 24 operation Schemas, 4 publication Schemas |

**Decision requested.** Whether the owner authorises re-publication here. If the answer is "consume
from the owner channel only", the registry entry stays as identity metadata pointing at that channel,
which is already what the matrix records.

**Remaining work after approval.** Set `rights_status: approved` with the owner's licence terms, then
follow the same release steps. No re-derivation is needed: identity and content are already preserved
and verified.

---

## What the registry keeps doing in the meantime

Every one of these packages keeps `release_enabled: false`, keeps its verified metadata and lock
identity, and stays visible in the portal as a candidate. Nothing in this document moves a package to
`published`, and the release workflow continues to refuse ineligible packages by construction.
