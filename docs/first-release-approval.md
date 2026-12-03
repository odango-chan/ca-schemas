# First public release approval — three capability inventory packages

**One decision, three archives.** This page is the single thing to sign for the first public
release in this registry. Nothing on it is executed until it is signed: the packages still carry
`package.status: candidate` and `publication.release_enabled: false`.

Approval here is recorded as **`publication.rights_status: approved`** on each package, which is the
existing gate. It is deliberately separate from `source.status: ca-authored`, which only records
who authored the YAML. Setting `approved` is the act of signing off on a rights position; that is
why [draft PR #26](https://github.com/odango-chan/ca-schemas/pull/26) stays a draft and is not a
prerequisite for this release.

- **Base commit:** `eeef5454af52fbbcba067106f46580978774d9e4`
- **Packages:** 3, all version `0.1.0`, all tagged but not yet released
- **Payload:** one YAML file per package plus its Source Lock. **No 3GPP original YAML, no overlay,
  no MAS, no codec, no Host Context bytes are included** (see "Out of scope" below)
- **Size check at generation time:** all three payloads match the byte length recorded in their own Source Lock

## 1. What goes into each archive

Each release asset contains the package's declared consumer files plus its own Source Lock — nothing
else. The digests below were computed from the working tree at the base commit above.

| Package | Version | File | Bytes | Git blob SHA-1 | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `ca.3gpp.nsmf-pdusession.capabilities.r19` | `0.1.0` | `capability-inventory.yaml` | 33,056 | `d2b9ccdba90103cecaa14ea82f9c4b09552b5e14` | `62009e0175b4b48d6049d8f10fcb408e4121dea550b534effa7321248e28ba80` |
| `ca.3gpp.nnrf-nfmanagement.capabilities.r19` | `0.1.0` | `capability-inventory.yaml` | 28,091 | `364de1c77f4ae8dc463c52392ab7dcd9ec3d877b` | `199993ed1064a47e9a49934addfbc7f205cb6276bea5234e5cb82119d57e6cd4` |
| `ca.3gpp.namf-communication.capabilities.r19` | `0.1.0` | `capability-inventory.yaml` | 40,724 | `87932730a34040b89a0ee43bad11feb881f529c0` | `6f3db0150ed27f54c3f32529eb27dcfa0cb73135b5425c454ca3aff3ae4acf2e` |

Tags that will be created only after approval:

- `schema-ca-3gpp-nsmf-pdusession-capabilities-r19-v0.1.0`
- `schema-ca-3gpp-nnrf-nfmanagement-capabilities-r19-v0.1.0`
- `schema-ca-3gpp-namf-communication-capabilities-r19-v0.1.0`

## 2. What these packages actually contain

Capability inventories: CA-authored metadata enumerating standard operations, not schema bytes.

| Package | Operations | OpenAMSM implemented | not implemented | not verified |
| --- | --- | --- | --- | --- |
| `ca.3gpp.nsmf-pdusession.capabilities.r19` | 17 | 8 | 8 | 1 |
| `ca.3gpp.nnrf-nfmanagement.capabilities.r19` | 15 | 8 | 6 | 1 |
| `ca.3gpp.namf-communication.capabilities.r19` | 23 | 3 | 20 | 0 |

Total **55 operations = 40 service + 15 callback** across the three documents.

## 3. Evidence the metadata is sound

| Claim | How it was established |
| --- | --- |
| Original bytes untouched | Each file's length and Git blob SHA-1 match its Source Lock; the lock is rebuilt and compared by `validate_registry.py` |
| Operation identities are real, not phantom | All **55** `standardRef` pointers resolve to an existing **method-level operation** in the pinned snapshot `env-openamsm` `989e064c…` (`r19-20260402-openapitools-7.20.0`): `RESOLUTION: PASS - 55 standardRef pointer(s) resolved` |
| No operation is claimed twice | Cross-package `standardRef` uniqueness gate |
| Each inventory describes the document it declares | Inventory document/version agreement gate |
| Nothing third-party is packaged | The three payloads are metadata YAML; the 3GPP source documents are referenced by pointer and are **not** included |

Gate status at the base commit: `validate_registry.py` PASS; 50 tests OK; CI green.

## 4. What approval must also decide: the license

`publication.license` is **currently empty on all three packages**, and the release builder refuses
a package without it. So the license is part of this approval, not an afterthought:

- 
ca.3gpp.nsmf-pdusession.capabilities.r19- ca.3gpp.nnrf-nfmanagement.capabilities.r19- ca.3gpp.namf-communication.capabilities.r19

Proposed: **Apache-2.0** for these three metadata packages. Confirm, replace, or supply different
terms — the builder only checks that the field is non-empty and records it in the manifest.

## 5. Exact changes a signature authorises

Per package, in `manifest.yaml`:

| Field | From | To |
| --- | --- | --- |
| `publication.rights_status` | `not-applicable` | `approved` |
| `publication.license` | *(empty)* | the license chosen in section 4 |
| `publication.release_enabled` | `false` | `true` |
| `package.status` | `candidate` | `released` |
| `release.status` | `not-released` | `released` |

Plus the matching two fields in `catalog/index.yaml` per package (`status: released`,
`public_release_enabled: true`) — the validator enforces catalog/manifest parity.

`validation.status` is already `passed` and is not changed.

## 6. What happens after the signature

1. The five fields above are applied on a branch and merged after review.
2. `scripts/package_release.py --tag <tag>` builds one ZIP per package; the archive contains the
   Source Lock plus the declared file, and the builder re-checks every gate condition.
3. The release workflow publishes the ZIP as an immutable asset and records its SHA-256.
4. The asset is **downloaded again** and its digest compared to the recorded value; only then does
   the matrix move that package from "not published" to "published".
5. A CI artifact and the asset digest are recorded in the matrix and on #1.

## 7. Out of scope — this approval does not cover

- **3GPP original OpenAPI** and the **CA RATTYPE overlay** — separate redistribution permission.
- **`openamsm.mas.owner-contracts` 1.6.0** — already delivered through the private Owner channel;
  a public re-publication needs the OpenAMSM owner.
- **`ca.codec.nas-5gsm.release-request-read`** and **`ca.shared.artifact-slots`** — both remain
  `rights_status: review-required`.
- **Host Context `/2`**, **NGAP**, **Studio import**.

## 8. Signature

Signing means: the three payloads listed in section 1 may be published publicly with the license in
section 4, and the metadata and evidence references in section 3 may be published with them.

- **Decision:** approve as written / approve with changes (state them) / decline
- **License to record:** {{ Apache-2.0 | other }}
- **Decided by:** ______________________  **Date:** ____________
