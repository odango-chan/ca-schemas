# Sign-off dossiers for the rights-blocked packages

Three registered packages cannot be published from this repository because a redistribution decision
is missing. Each dossier states what must be decided, **who must decide it**, what evidence already
exists, the decision requested with its options, and every step still required after each answer.

**Scope: this document grants nothing.** No package changes state because of it, `release_enabled`
stays `false` for all three, and the release gate keeps refusing them until an approval is recorded and
the gate re-run.

**Accountable decider:** the **repository owner** (`odango-chan`) for dossiers 1 and 2, and the
**OpenAMSM owner** for dossier 3, with the repository owner recording that outcome - as already recorded
in `docs/release-matrix.md` (family A/C blockers: "Rights decision and sign-off by the repository
owner"; family D blocker: "Owner authorization for public re-publication").

**Completeness caveat.** This document covers only the three packages blocked on *redistribution
rights*. It does not clear the registry for publication: the NAS codec package (`rights_status:
review-required`) and the three capability inventories (family F: the CA owner must confirm publication
scope, evidence references and record a licence) also need owner decisions before they could be
released.

---

## 1. `3gpp.5gc.sm-lifecycle.r19` (3GPP original R19 SM lifecycle)

**Decider:** repository owner. **What is being decided:** whether this public repository may
redistribute the byte-exact 3GPP OpenAPI YAML for TS 29.502 V19.5.0, TS 29.571 V19.6.0, TS 29.510
V19.6.0 and TS 29.518 V19.6.0 together with their 3GPP copyright notices.

**Why it is blocked.** The 3GPP documents carry an all-rights-reserved notice and no permission to
redistribute the YAML has been recorded. The payload itself is fully verified; this is purely a rights
question.

**Evidence already in hand (no re-work needed).**

| Check | Result |
| --- | --- |
| Byte identity | 4/4 files match declared `byte_length` and `git_blob_sha1` |
| `$ref` closure | Union 4 files / 119 components; per selection create 102 / modify 97 / release 49 |
| Request roots | `PostSmContexts` -> `SmContextCreateData`; `UpdateSmContext` -> `SmContextUpdateData`; `ReleaseSmContext` -> `SmContextReleaseData` |
| Source pin | `env-openamsm` `989e064c…`, `…/r19-20260402-openapitools-7.20.0/standard`; content identical to `dc83ccb…` |

**Decision requested - choose one:**

- **(a) Approve redistribution here**, with the licence and notice text to embed in `publication.license`
  and `THIRD_PARTY_NOTICES.md`.
- **(b) Deny redistribution here.** The package remains a metadata-only registry entry; this is a
  terminal answer for the public channel.
- **(c) Approve internal distribution only, outside this repository.** There is no mechanism for this in
  the current gate: the only authorized publication channel is a `schema-*` annotated tag in this
  repository. Choosing (c) therefore means *not* enabling release here, with `rights_status` staying
  `blocked` (which is what the matrix already records for this family; `review-required` is the NAS package's value) and the package remaining candidate-only, plus an explicit note that internal
  distribution is handled elsewhere. This document does not create such a channel.

**Steps after each answer.**

- After **(a)**: re-add `standard/` bytes and `source.lock.yaml` **and the manifest**; update the
  matching `catalog/index.yaml` entry (the validator enforces catalog-to-manifest parity on `status`,
  `audience`, `portal_visible` and `public_release_enabled`, so a stale entry fails the gate); set
  `publication.rights_status:
  approved`, `publication.license`, **`publication.release_enabled: true`**, **`validation.status:
  passed`**, `package.status: released` and `release.status: released`; re-run
  `scripts/validate_registry.py` (it must pass with release enabled); push the `schema-*` tag; then
  verify the release assets by downloading them and checking their digests.
- After **(a)**, also resolve R-06 first: the SR-031 bundle identity binds `dc83ccb…` while the registry
  lock pins `989e064c…`. The bytes are identical, but the bundle identity must be re-pointed to the
  registry pin before any release is claimed.
- After **(b)** or **(c)**: nothing further is required; the matrix already records the package as
  candidate-only and the gate refuses it by construction.

**Compiler evidence, scoped.** The same bytes did pass the real Compiler
(`TestRealSR031SchemaOnlyPackage`), but that result is scoped: it proves library-level admissibility of
a Schema-only `/2` package, not an end-to-end Compiler service run, not 3GPP authority, and not SR-031
sign-off. The test also skips unless `SR031_INTERFACE_PACKAGE` is set.

---

## 2. `ca.3gpp.5gc.sm-lifecycle.r19` (CA-maintained RATTYPE overlay)

**Decider:** repository owner. **What is being decided:** two separable questions, because this bundle
mixes CA-authored and 3GPP-derived content.

**What the bundle contains.**

| File | Nature |
| --- | --- |
| `TS29571_CommonData.yaml` | 3GPP TS 29.571 V19.6.0 base **plus** the CA overlay: 248 010 -> 248 011 bytes |
| `TS29502`, `TS29510`, `TS29518` | Byte-identical 3GPP files, no CA change |

The overlay `RATTYPE-001` is CA-owned. It adds one newline that separates a malformed merged enum
scalar into the `HSPA_EVOLUTION` enum item and an enum-free open-string branch, and cites approved
CR-0722 rev 1 (C4-262281 / CP-261046, introduced in V19.7.0).

**Decision requested - choose one:**

- **(a) Approve publishing the overlay only, as a patch artifact.** The patch text is CA-authored, but
  note it necessarily carries 3GPP context (the surrounding `RatType` definition and notice), so this
  still requires the owner's judgement that the derivative is publishable.
- **(b) Approve both the overlay and the four bundled 3GPP files**, i.e. treat this as equivalent to
  dossier 1 option (a) plus the overlay.
- **(c) Approve neither.** The bundle stays candidate-only and metadata-only.

**Steps after each answer.**

- After **(a)**: a **new package identity** is required for the patch artifact (new manifest, its own
  `source.lock.yaml`, its own version and tag), with `publication.rights_status: approved`,
  `publication.license`, `publication.release_enabled: true`, `validation.status: passed`,
  `package.status: released` and `release.status: released`; then run the gate, tag, and verify the
  downloaded assets. The existing derived bundle stays candidate-only and records that only the patch
  is public.
- After **(b)**: the same steps as dossier 1 option (a), plus recording the base-vs-overlay relation in
  the lock (already implemented as `overlay.kind: applied` with `base_git_blob_sha1`).
- After **(c)**: nothing further; state stays as recorded.

---

## 3. `openamsm.mas.owner-contracts` 1.6.0 (MAS Owner contract)

**Decider:** the OpenAMSM owner, with the repository owner recording the outcome. **What is being
decided:** whether this repository may re-publish the owner's contract package as a second publication
location.

**Important distinction.** The artefact is **already published and consumable** in the owner's own
authorized channel, so this question is only about a second location - not about whether the content
may exist publicly.

**Evidence already in hand.**

| Check | Result |
| --- | --- |
| Published channel | `env-openamsm` release `owner-mas-1.6.0`, assets `openamsm-mas-owner-1.6.0.zip` + `SHA256SUMS` |
| Download verification | sha256 `a4d5272b…` equals both `SHA256SUMS` and the API asset digest |
| Content identity | The archive's 59 entries are exactly the 59 registered files, all byte-identical, zero extras |
| Identity fields | `buildIdentity sha256:5837a9a0…` and `publicationDigest sha256:630e8206…` equal the registered lock |
| Surfaces | 22 public Capability/Callable pairs, 1 runtime-internal-only Callable, 7 legacy operations not published, 24 operation Schemas, 4 publication Schemas |

**Decision requested - choose one:**

- **(a) Authorise re-publication here**, with the owner's licence terms to record.
- **(b) Consume from the owner channel only.** The registry entry stays identity metadata pointing at
  that channel, which is what the matrix already records.

**Steps after each answer.**

- After **(a)**: set `publication.rights_status: approved`, `publication.license`,
  `publication.release_enabled: true`, `validation.status: passed`, `package.status: released` and
  `release.status: released`; re-run the gate; tag; verify downloaded assets. No re-derivation is
  needed - identity and content are already preserved and verified.
- After **(b)**: nothing further; the entry remains candidate-only and points at the owner channel.

---

## 4. Decision needed: `rights_status: not-applicable` cannot satisfy the release gate

This one is a **contract contradiction, not a rights question**, and it blocks the smallest possible first
release without anybody having to weigh a third party's rights.

`publication.rights_status` has four values: `approved`, `review-required`, `blocked`, `not-applicable`
(`catalog/schema-package.schema.yaml`). Both gates require the literal string `approved`:

| Gate | Condition |
| --- | --- |
| `scripts/validate_registry.py` | `if publication["rights_status"] != "approved": fail(...)` |
| `scripts/package_release.py` | `if not publication["release_enabled"] or publication["rights_status"] != "approved": raise` |

The three capability inventories contain **no third-party bytes** and declare only a `ca-authored` rights
class, and they declare `rights_status: not-applicable`. That is the value the schema reserves for content
with no third-party rights position to review, and it is, by construction, unable to pass the gate.
Note what is *not* claimed here: the inventories enumerate normative operation identifiers from 3GPP TS
29.502 / 29.510 / 29.518, so whether that enumeration is itself "specification-derived content" is a rights
question, not a fact this repository can settle. The dossier asks only that the owner's own
`not-applicable` declaration be able to pass the gate the schema says it may.
`docs/publication-and-rights.md` already calls these inventory ZIPs "the minimal proposed public release",
which cannot happen while the gate demands a value the schema reserves for a different situation.

### Options

- **(a) Amend the gates** so `not-applicable` is accepted **only** when no third-party rights class is
  declared. There is no single `rights` vector, so the concrete rule reads the two places the class is
  actually recorded: **`manifest.source.status`** and **`lock.source.kind`**. Measured today:

  | Package | `manifest.source.status` | `lock.source.kind` | `rights_status` |
  | --- | --- | --- | --- |
  | the three inventories | `ca-authored` | `ca-authored` | `not-applicable` |
  | `ca.codec.nas-5gsm.release-request-read` | `provenance-recorded` | `upstream-pinned` | `review-required` |
  | `ca.shared.artifact-slots` | `provenance-recorded` | `ca-authored` | `review-required` |

  The rule would accept `not-applicable` only when **both** readings are `ca-authored`, which is true of the
  three inventories and of nothing else. Note the last row: `ca.shared.artifact-slots` carries
  `provenance-recorded` in its manifest while its lock says `ca-authored`, which is exactly the mismatch a
  single-field rule would wave through - reading both is what makes this mechanical instead of declarative.
- **(b) Have the owner set `approved`** on the three inventories. Smallest code change, but it records a
  rights approval for content whose correct status is "not applicable", which makes the field less
  meaningful and invites the same shortcut on packages where it does matter.
- **(c) Do nothing.** The inventories stay `not-applicable` and remain structurally unreleasable while the
  matrix says a release is only blocked by the three rights dossiers above.

### Recommendation, with a condition attached

(a) removes a contradiction rather than relabelling content, and [draft PR
#26](https://github.com/odango-chan/ca-schemas/pull/26) implements it. But review showed the choice is not
purely mechanical, and an earlier unconditional recommendation here was too strong:

- **The relief opens exactly the three `3gpp/*` inventories.** They are the only packages whose two readings
  are `ca-authored`, and `main` hard-refused all of them. So (a) does not relax a corner case; it relaxes
  the gate precisely where it was load-bearing.
- **Whether those inventories qualify is itself a rights judgement, not a code question.** They contain no
  third-party *bytes*, but they enumerate normative operation identifiers from TS 29.502 / 29.510 / 29.518
  and record OpenAMSM implementation status, and their package ids carry `3gpp`. `ca-authored` describes who
  wrote the YAML, not whether describing a foreign specification creates a rights position. That ruling is
  the real content of this decision. (That the packaged files contain no third-party bytes is checkable from
  the package contents and their locks; it is stated here as an observation about the artefacts, not as a
  finding about rights.)
- **The check is a declaration check, not a proof.** Both fields are hand-written YAML edited by the same
  author in the same commit. PR #26 binds the lock to the manifest (`package.id` and `version`) so a lock
  copied from another package cannot corroborate, and it refuses malformed input with a reason instead of a
  traceback - but it cannot certify that a declaration is true, and it no longer claims to.

So adopt (a) **only if** the owner also rules that the three inventories are `not-applicable` in the rights
sense, not merely `ca-authored` in the authorship sense. If that ruling is uncertain, (b) - the owner sets
`approved` explicitly, accepting that they are signing off on a rights position - records the judgement where
it belongs and lets this gate stay strict.

Either way nothing releases by itself: the three inventories keep `release_enabled: false` and
`package.status: candidate`, so a release still needs the owner to flip those fields and record a license,
which is the same authorization the other dossiers ask for.

### What is needed to close this

Two things are needed, and the first is the substance: a ruling that the three `3gpp/*` inventories are
`not-applicable` **in the rights sense** (not merely `ca-authored` in the authorship sense), and then the
decision to amend the gates under the narrow rule in (a) so that ruling can take effect in code. If that
rights ruling cannot be given confidently, take (b) instead and set `approved` explicitly on those three
inventories - that records the judgement where it belongs and leaves the gate strict.

Until one of those happens, `not-applicable` stays recorded on those packages and is reported as
**structurally unreleasable**, not as an outstanding rights review.

## Registry behaviour in the meantime

All three packages remain candidate-only with verified metadata and lock identity, and stay visible in
the portal as candidates. Their current state is not independently re-verifiable from the merged head
tree, because the payload packages exist only in the historical tree; the manifests actually present in
the repository all carry `release_enabled: false`. Nothing here moves a package to `published`.
