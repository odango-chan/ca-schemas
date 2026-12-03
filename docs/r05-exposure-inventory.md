# R-05 — historical exposure inventory, and the part of it that is fixed

Defect **R-05** in `docs/release-matrix.md` warned that the public history, PR refs, forks, caches
and historical CI artifacts may still expose the OpenAPI, overlay and private MAS files removed
from the tree. This page replaces the warning with measurements, records the remediation executed,
and states plainly what is still exposed.

Every figure was produced by querying the GitHub API from this repository.

Two corrections to earlier assumptions in this work, both found by measuring:

1. The branch cleanup does **not** remove the exposure (section 2).
2. The CI artifacts **did** carry the payloads. An earlier draft of this page asserted the
   opposite from artifact names alone; downloading them proved that wrong (section 3).

## 1. The commit history still serves the payloads

`main`'s own history never contained them: across the 24 commits reachable from `origin/main`,
**zero** touch a payload path. They were added and removed on a side branch. That chain remains
reachable **by commit SHA**, and the files are still downloadable from the public API. Verified at
commit **`a082b18`**:

| Path | Bytes | SHA-256 |
| --- | --- | --- |
| `packages/3gpp/5gc/r19/sm-lifecycle/manifest.yaml` | 2,178 | `2b96b5c1715cb7e03bd0cdd3…` |
| `packages/3gpp/5gc/r19/sm-lifecycle/source.lock.yaml` | 5,225 | `7ec4d6e926d40b89bb77aaf9…` |
| `packages/3gpp/5gc/r19/sm-lifecycle/standard/TS29502_Nsmf_PDUSession.yaml` | 203,425 | `ee12d9f4474d5ea346dd4ef9…` |
| `packages/3gpp/5gc/r19/sm-lifecycle/standard/TS29510_Nnrf_NFManagement.yaml` | 204,917 | `1695d7aed83f274f736518f0…` |
| `packages/3gpp/5gc/r19/sm-lifecycle/standard/TS29518_Namf_Communication.yaml` | 171,163 | `2e17d99be053e649d5c88988…` |
| `packages/3gpp/5gc/r19/sm-lifecycle/standard/TS29571_CommonData.yaml` | 248,010 | `8813520ea6940852456ef9ee…` |
| `packages/ca/3gpp/5gc/r19/sm-lifecycle/manifest.yaml` | 2,251 | `f7b813400c9affb92389371e…` |
| `packages/ca/3gpp/5gc/r19/sm-lifecycle/source.lock.yaml` | 5,347 | `09c371be8ee4e84f974bc505…` |
| `packages/ca/3gpp/5gc/r19/sm-lifecycle/standard/TS29502_Nsmf_PDUSession.yaml` | 203,425 | `ee12d9f4474d5ea346dd4ef9…` |
| `packages/ca/3gpp/5gc/r19/sm-lifecycle/standard/TS29510_Nnrf_NFManagement.yaml` | 204,917 | `1695d7aed83f274f736518f0…` |
| `packages/ca/3gpp/5gc/r19/sm-lifecycle/standard/TS29518_Namf_Communication.yaml` | 171,163 | `2e17d99be053e649d5c88988…` |
| `packages/ca/3gpp/5gc/r19/sm-lifecycle/standard/TS29571_CommonData.yaml` | 248,011 | `3874d90d361e465c3654b922…` |

`12` files. Note the overlay's `TS29571_CommonData.yaml` is **248 011** bytes against the
original's **248 010** — the RATTYPE revision, one byte apart, both retrievable.

## 2. What I did, and its measured limit

| Action | Effect |
| --- | --- |
| Deleted the live remote branch `feat/registry-foundation-20261201` (tip `bfb47ac`), the only ref reaching that chain | A `git clone` no longer surfaces the files |
| Re-queried the commits afterwards | **Still reachable by SHA; payload files still return HTTP 200** |

Deleting the ref removed the convenient path, not the exposure. The objects remain in GitHub's
storage and are served by the API. Only GitHub Support can purge them.

## 3. CI artifacts **did** contain the payloads — now deleted

Downloading, rather than trusting names, changed the picture. The retained artifacts were of five
kinds:

| Artifact | Count | Largest | Expires |
| --- | --- | --- | --- |
| `ca-inventory-candidates` | 70 | 10,581 B | 2026-12-17
| `github-pages` | 3 | 4,772 B | 2026-12-04
| `registry-validation-log` | 13 | 441 B | 2026-12-17

Two of those kinds carried the payloads inside nested archives:

- `ca-schema-package-candidates` (10 artifacts, ~215–223 KB each) contained
  `ca-package-3gpp-5gc-sm-lifecycle-r19-v0.1.0.zip` and
  `ca-package-ca-3gpp-5gc-sm-lifecycle-r19-v0.1.0.zip`, each holding the four original/overlay
  `standard/TS29*.yaml` files, **plus** `ca-package-openamsm-mas-owner-contracts-v1.6.0.zip` with
  **60 entries** of the private Owner contract.
- `ca-r19-source-bundle-candidate` (1 artifact, 90 457 B) contained the same `standard/TS29*.yaml`
  set.

**Remediation executed:** all 11 payload-bearing artifacts were deleted through the API. Verified
afterwards: **0 remaining**, artifact total 97 → **86**. The survivors are
`ca-inventory-candidates` (CA-authored inventories only), `registry-validation-log` (441 B logs) and
`github-pages` (the built portal), none of which carries a payload.

The `ca-inventory-candidates` archives were downloaded and inspected during this work and contain
only the three CA capability inventories and their locks — the same content registered on `main`.

## 4. What is still exposed

| Exposure | Status | Who can fix it |
| --- | --- | --- |
| Payload commits reachable by SHA (`a082b18` and the chain around it) | **open** — files return HTTP 200 | GitHub Support must purge the unreachable objects |
| Artifacts | **fixed** — 11 deleted, 0 payload-bearing remaining | done |
| Forks and clones already taken | cannot be recalled | nobody; the matrix states this |
| Residual decision: is the SHA-reachable history acceptable per family? | **owner decision** | repository owner, per rights holder |

## 5. What does not help

- Deleting branches alone (measured above as insufficient).
- Deleting CI artifacts alone (they were one of two vectors; the commit chain is the other).
- Rewriting `main`'s history (it never contained the payloads).
- Release gates (they stop future publication, not historical retrieval).

## 6. How this was measured

```
GET /repos/odango-chan/ca-schemas/git/trees/a082b18?recursive=1   # 12 payload blobs
GET /repos/odango-chan/ca-schemas/contents/<path>?ref=a082b18     # served, HTTP 200
GET /repos/odango-chan/ca-schemas/actions/artifacts?per_page=100   # kinds and sizes
GET .../actions/artifacts/<id>/zip                                 # signed redirect, no auth header
DELETE .../actions/artifacts/<id>                                  # 11 deleted
```
