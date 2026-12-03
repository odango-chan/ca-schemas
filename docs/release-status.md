# Release status — the per-package close-out report

This is the report §5 of the objective asks for: it opens with what can actually be downloaded and
consumed, then gives each package's state across registration, build, validation, publication,
consumption, and the Compiler/Studio acceptance gates.

Everything below is measured at `main` `7643f1a`. Where something was not executed it says `NOT_RUN`
rather than implying success.

## 1. Downloadable and consumable today

**One package is published and consumable from an authorised channel.** Everything else is reachable but
**not released**.

| What | Where | Verification |
| --- | --- | --- |
| `openamsm.mas.owner-contracts` **1.6.0** | `env-openamsm` release **`owner-mas-1.6.0`**, asset `openamsm-mas-owner-1.6.0.zip`, **35 872 B**, sha256 `a4d5272b8a71ca673293eb837834d588465cb5b6a7e8279da5f4f2a68a99d027` — re-verified against the GitHub release asset digest for this report, not carried forward | 59/59 files identical — **carried forward, not re-checked for this report**; the only **published** consumable |
| `ca.codec.nas-5gsm.release-request-read` 0.1.0 | in `main`; fetched through the live portal | 32/32 conformance cases; **`candidate`, not released** |
| `ca.shared.artifact-slots` 0.1.0 | in `main`; live portal | 15/15 conformance cases; **`candidate`, not released** |
| Live portal | https://odango-chan.github.io/ca-schemas/ | HTTP 200, **5 packages** in `catalog.json`, all `candidate` |
| Capability-inventory candidates | CI artifact only | not a release |

**Precise distinction, because it has been muddled before:** *downloadable* is not *released*. The three
`ca.*` packages can be fetched and are validated, but **none carries a tag or a GitHub Release**, and
**no package is recorded as consumed by a downstream consumer**.

## 2. Per-package state

| Package | Version | Status | Rights | License | Validation | Release | Declared `files` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `ca.3gpp.namf-communication.capabilities.r19` | 0.1.0 | candidate | not-applicable | **no** | passed | not-released | 1 |
| `ca.3gpp.nnrf-nfmanagement.capabilities.r19` | 0.1.0 | candidate | not-applicable | **no** | passed | not-released | 1 |
| `ca.3gpp.nsmf-pdusession.capabilities.r19` | 0.1.0 | candidate | not-applicable | **no** | passed | not-released | 1 |
| `ca.codec.nas-5gsm.release-request-read` | 0.1.0 | candidate | review-required | **no** | passed | not-released | 2 |
| `ca.shared.artifact-slots` | 0.1.0 | candidate | review-required | **no** | passed | not-released | 2 |

*`Declared files` counts the consumer files listed in each manifest's `files[]`. A package directory also carries `manifest.yaml` and `source.lock.yaml`, which are not consumer payload.*

Every package is `candidate` with `release_enabled: false`. **0 tags, 0 releases.** The `license` column
is the immediate blocker: `package_release.py` refuses a release without it, and it is empty on all five.

Reserved release tags, none of which exist:

| Package | Reserved tag | State |
| --- | --- | --- |
| `ca.3gpp.namf-communication.capabilities.r19` | `schema-ca-3gpp-namf-communication-capabilities-r19-v0.1.0` | reserved, not created |
| `ca.3gpp.nnrf-nfmanagement.capabilities.r19` | `schema-ca-3gpp-nnrf-nfmanagement-capabilities-r19-v0.1.0` | reserved, not created |
| `ca.3gpp.nsmf-pdusession.capabilities.r19` | `schema-ca-3gpp-nsmf-pdusession-capabilities-r19-v0.1.0` | reserved, not created |
| `ca.codec.nas-5gsm.release-request-read` | `schema-ca-codec-nas-5gsm-release-request-read-v0.1.0` | reserved, not created |
| `ca.shared.artifact-slots` | `schema-ca-shared-artifact-slots-v0.1.0` | reserved, not created |

## 3. Acceptance criteria, item by item

| Criterion | State | Evidence |
| --- | --- | --- |
| Original bytes identical | **PASS, recomputed** | 4/4 documents byte-identical to the **`standard/`** subdirectory of the pinned snapshot (`env-openamsm` `dc83ccb`, `r19-20260402-openapitools-7.20.0`), re-derived for this report: `patched/` matches on three of the four and differs on `TS29571` by the RATTYPE overlay; `modified/` differs on all four by design. Hashes: `TS29502` 203 425 B `sha256 ee12d9f4…`, `TS29510` 204 917 B `1695d7ae…`, `TS29518` 171 163 B `2e17d99b…`, `TS29571` 248 010 B `8813520e…` |
| `$ref` closure closed | **PASS, recomputed** | the closure is **119 reachable components across 4 documents**, recomputed by walking `$ref` edges from each request root: `SmContextCreateData` **102**, `SmContextUpdateData` **97**, `SmContextReleaseData` **49**, union **119**. The four documents hold **943** components in total, so 119 is the reachable subset, not the corpus — a distinction worth stating because the two figures are easy to confuse. **0 unresolved `$ref` targets among closure-reachable references.** Scoped deliberately: the four documents as a whole carry **53** cross-file references to documents outside this set (for example `TS29512_Npcf_SMPolicyControl.yaml`, `TS29572_Nlmf_Location.yaml`), which cannot resolve here by construction — the closure does not reach them, so this count is not corpus-wide |
| Create / Modify / Release request roots | **PASS** | three roots present in the `/2` package |
| CA-derived base + overlay provenance | **PASS** | `RATTYPE-001`: base 248 010 B → overlay 248 011 B, one newline at byte 59477 in the `RatType`/`HSPA_EVOLUTION` block; CR-0722 rev1, C4-262281 / CP-261046, V19.7.0 |
| Compiler Check → Build → Verify | **PASS** | real `skillc2` at `15935d3`, go1.26.1: check/build/verify all exit 0; `dependencyClosure` pins `schemaExports: [{id: urn:connectionagent:ca:context:subject:v1, dialect: g4}]` |
| Schema-only exports empty | **PASS** | `capabilityBindings: []`, `callableExports: []` |
| Studio import / reload / visibility | **BLOCKED, measured** | Studio `main` `9505e9f` requires `interface-package/v1alpha1` + `v1alpha5`; the `/2` package declares `interface-package/2` + `v1.6.0`. Two hard equality guards reject it. **Which refusal fires first is inferred, not observed** — Studio reads `package.json`, the artefact carries `manifest.json` |
| Catalog operation counts | **PASS** | **55 = 40 service + 15 callback**, per family 17 / 15 / 23; 2 callbacks added to the previous 53 |
| `standardRef` resolution | **PASS, measured outside CI** | 55/55 against each of `standard/`, `patched/`, `modified/` at `env-openamsm` `dc83ccb`. Evidence closure, **not** enforcement closure — no source root is provisioned, so CI reports `NOT_RUN` |
| Capability ↔ Callable one-to-one | **enforced, `NOT_RUN` in CI** | checker + third catalog gate; the `v1alpha4` set measures `FAN-OUT mas.se.events.emit -> SE.EMIT_EVENTS, SE.EMIT_RELEASE_EVENT_C`; no contract set ships here, so CI reports `NOT_RUN` |
| Release: tag, assets, checksums, real download | **`NOT_RUN`** | no tag, no release, no downloaded asset. The **mechanism** is verified: `package_release.py` refuses on five conditions; the publish workflow now emits `SHA256SUMS`; a `verify-release` job re-downloads and `cmp`s bytes, with six cases executed against real archives |

### Re-verification note

Review observed that several acceptance figures in this report originated in earlier sessions and
were carried forward. The MAS 1.6.0 episode (§1) showed what carrying forward costs, so the
load-bearing ones were re-derived from source for this report rather than quoted from the matrix:

- **byte identity** — re-hashed all four documents against the pinned snapshot: **4/4 identical**.
- **`$ref` closure** — re-walked `$ref` edges from the three request roots: **102 / 97 / 49**, union
  **119 across 4 documents**, **0 unresolved** external targets. Both the per-selection figures and
  the union reproduce exactly.
- **request roots** — `SmContextCreateData`, `SmContextUpdateData`, `SmContextReleaseData` all
  present in `TS29502_Nsmf_PDUSession.yaml`.
- **MAS 1.6.0** — size and digest checked against the live release asset (§1).

Still carried forward without re-derivation here, and labelled as such: the RATTYPE byte offset, the
catalog split 55 = 40 + 15 with 17 / 15 / 23 per family, Studio `9505e9f`, and the 59/59 file
identity of the MAS package. The first two were re-verified by review in #37; the last two were not.

## 4. Verification infrastructure

- **Ran 99 tests in 11.647s**, **OK (skipped=6)**, across 7 modules: capability_callable_consistency 55, capability_inventory 10, codec_contract 5, release_guard 1, shared_schema 4, standard_ref_uniqueness 16, validate_workflows 8.
- `scripts/validate_registry.py` → PASS, with `RESOLUTION: NOT_RUN` and `CAPABILITY_CALLABLE: NOT_RUN` reported explicitly rather than silently passed.
- `scripts/validate_workflows.py` → all three workflows structurally valid; it checks every step has `run`/`uses`, no duplicate keys, and that a gate assertion never precedes the step it polices.
- CI green on `main` for this commit.

## 5. What blocks publication, and who owns each

| Blocker | Owner | What it unblocks |
| --- | --- | --- |
| Sign `docs/first-release-approval.md`, including the **license** | repository owner | all five packages; two gates refuse without a license |
| `sr-031-release` environment with required reviewers | repository owner | SR-031 publication; the environment gate is a no-op until it exists |
| SR-031 sign-off trust root (`docs/sign-off-dossiers.md` item 5) | design decision | closes P1-3 of `ca-skills` #103 |
| Host Context byte publication | repository owner | `#7`; the `/2` contract is proven able to carry it |
| Rights ruling on the three `3gpp/*` inventories | repository owner | decides whether PR #26 lands or closes |
| `CA_PINNED_SOURCE_ROOT` and `CA_CAPABILITY_CONTRACTS` | repository owner | turns the two `NOT_RUN` CI gates into measured ones |
| GitHub Support purge of the R-05 commit range | repository owner | private bytes currently served by SHA |
| SR-038 / `ca-agent-next#184` | ca-agent-next | the `openamsm.*` naming question |
| NGAP registration | `ca-client-tools` PR #39 | NGAP coverage is zero until upstream |
| Studio migration to CA-SL 1.6.0 / `/2` | `ca-skill-studio-demo#308` | Studio acceptance, which also needs `/2` frozen |

## 6. What this work did not establish

- **No *ca-schemas* release was executed.** 0 tags, 0 releases, 0 assets downloaded from a real release of this repository. (One package *is* published — MAS 1.6.0 from `env-openamsm` — which is stated in §1 and is the only exception.)
- **No package is consumed.** One is published (MAS 1.6.0) and three are fetchable, but no downstream consumer is recorded pinning any of them.
- **Studio import was never demonstrated**, only a measured refusal.
- **Two CI gates remain unmeasured** because their inputs are not in this repository.
- **The `/2` contract is not frozen**, which blocks Studio independently of this registry.
