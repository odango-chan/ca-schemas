# R-05 — historical exposure inventory, and the part of it that is fixed

Defect **R-05** in `docs/release-matrix.md` warned that the public history, PR refs, forks, caches
and historical CI artifacts may still expose the OpenAPI, overlay and private MAS files removed from
the tree. This page replaces the warning with measurements, records the remediation executed, and
states plainly what is still exposed.

Every figure was produced by querying the GitHub API from this repository. Correction log, because
measuring has now overruled this page twice:

1. An earlier draft asserted the CI artifacts were clean, inferred from artifact **names**. Downloading
   them disproved it (section 3).
2. An earlier draft measured only the 3GPP and overlay files, because those live at `a082b18`. The
   **private MAS Owner contract lives on different commits** and was left out of the exposure report —
   the most sensitive category, unmeasured. It is measured now (section 2).

## 1. The 3GPP originals and the CA overlay are still served

`main`'s own history never contained them: across the 24 commits reachable from `origin/main`,
**zero** touch a payload path. They were added and removed on a side branch. That chain remains
reachable **by commit SHA**, and the files are still downloadable from the public API. At commit
**`a082b18`**:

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

`12` files. The overlay differs from the original in exactly one place: at byte 59477 of
`TS29571_CommonData.yaml` the overlay has an extra newline before `- type: string` inside the
`RatType` / `HSPA_EVOLUTION` enum block, which is the RATTYPE revision — 248 011 bytes against
248 010. The other three overlay files are the same Git blobs as the originals.

## 2. The private MAS Owner contract is also still served — the gap in the previous draft

This is the category with the most restrictive provenance, and it is **not** at `a082b18`. At commit
**`ac08c83`** — also still resolvable by SHA — the tree carries **59** blobs under
`packages/openamsm/mas/v1_6_0/` totalling **123,998 bytes**, and they download:

| Path | Bytes | SHA-256 |
| --- | --- | --- |
| `packages/openamsm/mas/v1_6_0/capability-contracts.yaml` | 5,552 | `41c5d085a4983670d07ee90f…` |
| `packages/openamsm/mas/v1_6_0/deployment-binding.schema.json` | 1,808 | `b3c808240f195c00d3b51688…` |
| `packages/openamsm/mas/v1_6_0/deployment-binding.yaml` | 1,214 | `ec80f3e95dc0d13a7ed9d527…` |
| `packages/openamsm/mas/v1_6_0/evidence-guarantees.yaml` | 18,637 | `a8c98616a6ef8edf409a1f98…` |
| `packages/openamsm/mas/v1_6_0/manifest.json` | 19,569 | `8fa47d2b9b0e8ac67540ff7c…` |
| `packages/openamsm/mas/v1_6_0/proof.schema.json` | 494 | `60bf46c63b569bbc5d96bf18…` |
| `packages/openamsm/mas/v1_6_0/publication/capability-contracts.schema.json` | 2,699 | `b23d3515175054e1ed74dc0d…` |
| `packages/openamsm/mas/v1_6_0/publication/evidence-guarantees.schema.json` | 1,722 | `040e6d510fdc43b2d4e0625b…` |

| … | | 51 further files not individually listed |

Sample fetch verified: `packages/openamsm/mas/v1_6_0/capability-contracts.yaml` returns HTTP 200 at
5 552 bytes. So the private Owner contract is retrievable from this public repository by anyone who
knows the commit SHA — the same mechanism as section 1, and the reason the previous draft's
"12 files" understated the open set.

## 3. CI artifacts **did** carry the payloads — now deleted

Downloading, rather than trusting names, changed the picture. At the time of the measurement there
were **five** artifact kinds and **97** artifacts in total. Three kinds remain (below); the other two
are the payload-bearing ones described after the table and are now deleted.

| Artifact (remaining) | Count | Largest | Expires |
| --- | --- | --- | --- |
| `ca-inventory-candidates` | 71 | 10,581 B | 2026-12-17
| `github-pages` | 3 | 4,772 B | 2026-12-04
| `registry-validation-log` | 14 | 441 B | 2026-12-17

The two kinds that carried the payloads inside nested archives — now deleted:

- `ca-schema-package-candidates` (10 artifacts, ~215–223 KB each) contained
  `ca-package-3gpp-5gc-sm-lifecycle-r19-v0.1.0.zip` and
  `ca-package-ca-3gpp-5gc-sm-lifecycle-r19-v0.1.0.zip` — each holding the four
  `standard/TS29*.yaml` originals/overlay — **and** `ca-package-openamsm-mas-owner-contracts-v1.6.0.zip`
  with **60 entries** of the private Owner contract.
- `ca-r19-source-bundle-candidate` (1 artifact, 90 457 B) contained the same `standard/TS29*.yaml` set.

**Remediation executed** — all 11 deleted through the API, by id:

`15485625370` · `15466717696` · `15465870971` · `15465077686` · `15464410781` · `15464327055` ·
`15463550405` · `15462959293` · `15450775255` · `15449637335` · `15448515309`

Verified afterwards: **0 payload-bearing artifacts remain**. The arithmetic is explicit because it
otherwise looks wrong: **97 − 11 deleted + 2 created by one further validate run = 88**. As of this writing the total is
**88**, of which `ca-inventory-candidates` 71,
`registry-validation-log` 14 and `github-pages`
3. That number grows by one inventory archive and one log on
**every** validate run, so treat it as a snapshot of the moment this page was written, not a fixed
count; the meaningful statement is that the two payload-bearing kinds are absent.

`ca-inventory-candidates` was downloaded and inspected during this work: it contains only the three
CA capability inventories and their locks.

## 4. What is still exposed

| Exposure | Status | Who can fix it |
| --- | --- | --- |
| 3GPP originals + CA overlay at `a082b18` (12 files) | **open** — HTTP 200 | GitHub Support must purge the unreachable objects |
| **Private MAS Owner contract at `ac08c83` (59 files, 123,998 B)** | **open** — HTTP 200 | GitHub Support; and the OpenAMSM owner should be told |
| Payload-bearing CI artifacts | **fixed** — 11 deleted, 0 remain | done |
| Forks and clones already taken | cannot be recalled | nobody; the matrix already says so |
| Is SHA-reachable history acceptable, per family? | **owner decision** | repository owner, per rights holder |

The MAS row is the one the previous draft omitted, and it is the one with the strictest provenance.

**PR refs, which the defect statement names, were measured too — and they are not closed.** Across the
26 pull requests, **no PR head tree contains a payload file**: the closest, PR #2's head `bfb47ac`, is
the very commit that removed them and its tree has **0**. But `refs/pull/2/head` **still exists** and
still points at `bfb47ac`, whose ancestry is the payload chain from section 5. So the PR-ref vector
keeps that chain reachable, and a purge has to account for it rather than assume closing the PR was
enough. Of the 30 current repository refs, none points at a payload-bearing commit.

## 5. The purge target is the whole branch chain, not one commit per family

Sections 1 and 2 cite one representative commit per family, which is enough to prove the files are
served but **badly understates what a purge request has to name**. Walking the deleted branch from
its tip (`bfb47ac`) along first parents, **72 of the 74 commits inspected still contain
`packages/3gpp/5gc/r19/sm-lifecycle/`**, and the MAS files appear across an overlapping run of
commits as the Owner contract was copied in parts (`589d2d8`, `2451ef0`, `424b3e5`, `3f073da`,
`5aaba6e`, `ac08c83` and their descendants).

So the target set for GitHub Support is a **commit range**, not a handful of SHAs: essentially the
entire deleted branch history between its first payload commit and `bfb47ac`, which removed the
payloads at the tip. A purge request naming only `a082b18` and `ac08c83` would leave most of the
exposure in place.

Two things this page does **not** claim:

- That the walk above is exhaustive. It followed first parents from `bfb47ac` for 74 commits and
  stopped at `c1ec45f`; side branches and merge parents were not walked.
- That a cached blob is out of scope. GitHub also caches objects, which the commit walk cannot see.

## 6. What does not help

- Deleting branches alone — measured: the objects survive and are still served.
- Deleting CI artifacts alone — they were one of two vectors.
- Rewriting `main`'s history — it never contained the payloads.
- Release gates — they stop future publication, not historical retrieval.

## 7. How this was measured

```
GET /repos/odango-chan/ca-schemas/git/trees/a082b18?recursive=1   # 12 payload blobs
GET /repos/odango-chan/ca-schemas/git/trees/ac08c83?recursive=1      # 59 MAS blobs
GET /repos/odango-chan/ca-schemas/contents/<path>?ref=<sha>         # served, HTTP 200
GET /repos/odango-chan/ca-schemas/actions/artifacts?per_page=100    # kinds and sizes
GET .../actions/artifacts/<id>/zip                                  # signed redirect, no auth header
DELETE .../actions/artifacts/<id>                                   # 11 deleted, ids listed in section 3
```
