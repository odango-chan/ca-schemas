# Studio import acceptance — attempted, measured, and blocked on a version mismatch

Objective item 3 requires Studio to be exercised with the **same** final `/2` ZIP as the Compiler:
*"用同一份 ZIP 实测导入、重载及 Schema 可见性。若 #308 仍阻塞，保留实测失败或阻塞证据，单独报告 Studio
状态."*

The registry previously reported Studio as `NOT_RUN` **without having tried**. That is an assumption, not
evidence. This page replaces it with an executed attempt and the exact failure.

## What was executed

| Item | Value |
| --- | --- |
| Studio checkout | `ca-skill-studio-demo` at **`9505e9f`** — its `main` at the time of measurement, freshly cloned rather than reused, because a first attempt against a stale local clone (`79bd2c3`) was discarded |
| Node | `v24.16.0` |
| Package tried | the same `/2` package verified in [`docs/host-context-compiler2-evidence.md`](host-context-compiler2-evidence.md): `urn:connectionagent:ca:host-context` `1.0.0`, `interface-package/2`, `languageTarget connectionagent.io/v1.6.0`, 1 schema export, 1 file |
| Method | **parsed the contract constants out of Studio's source** (`compiler-request.mjs`, `compiler-development-request.mjs`), then **cross-checked them by importing the module** and reading its real exports. Nothing was inferred from an issue title. |

**A provenance correction, kept visible.** My first attempt measured a stale local clone
(`79bd2c3`, 2026-11-26) while Studio `main` was already `9505e9f`. That result was discarded and the
measurement redone against a fresh clone of `main`, because citing an out-of-date checkout is the same
class of error as an unverified figure. The verdict is identical at both revisions, so nothing turned on
it — but the record should not hide that the first attempt cited the wrong commit.

Studio's module imported successfully and exported its real constants, so this is a live comparison
against the shipped code, not a re-statement of #308.

## Measured result

| Field | Studio requires | Package declares | Kind | Disagrees |
| --- | --- | --- | --- | --- |
| Interface package `apiVersion` | `connectionagent.io/interface-package/v1alpha1` | `connectionagent.io/interface-package/2` | **hard equality guard** in Studio's code | **yes** |
| `languageTarget` | `connectionagent.io/v1alpha5` | `connectionagent.io/v1.6.0` | **hard equality guard** in Studio's code | **yes** |
| Compiler build request `apiVersion` | `connectionagent.io/compiler-build-request/v1alpha5` | *(not carried by a package; Studio emits it)* | Studio's **own output identity**, not a package check | **yes**, but not a rejection of this package |

**Verdict: `BLOCKED_VERSION_MISMATCH`.** Studio at this revision cannot accept a `/2` package:
**two hard equality guards on the package itself** disagree (`compiler-development-request.mjs`
compares `manifest.apiVersion` and `manifest.languageTarget`; `compiler-request.mjs` throws when
`languageTarget !== COMPILER_LANGUAGE_TARGET`), and separately Studio's **emitted** build-request
identity is `v1alpha5` while a `/2` consumer would expect `…/2`.

Be precise about the third row: it is **not** a guard that rejects this package. An earlier revision of
this page called all three "hard equality checks", which overstated the measurement by one — Studio never
compares its output identity against a package. The count is **two rejections plus one downstream
mismatch**.

## What was NOT measured, stated plainly

The two guards above are the ones that *would* reject the package, but this run did not feed the package
to Studio, so **which refusal fires first is an inference, not an observation**. Studio's development
guard reads **`package.json`** from a locked dependency snapshot; the artefact under test carries only
`manifest.json`, so the first refusal would plausibly be `DEVELOPMENT_BUILD_MANIFEST_MISSING` **before**
either `apiVersion` comparison is reached.

The direction of the verdict is unaffected — a `/2` package is refused either way — but the mechanism is
not measured. Closing that would mean constructing the snapshot Studio expects and driving its real
import path, which is more than this page claims to have done.

## The checkout is functional, so this is not a broken clone

Studio's own suite was run to rule that out:

```
node --test experiments/ide-host/tests/compiler-request.test.mjs
  tests 8   pass 8   fail 0
```

Its test names state the requirement plainly — *"Compiler result guards require the frozen v1alpha5
output identities"*. So the mismatch is Studio's current design, not a defect in this measurement.

## What this changes, and what it does not

**Changes:** Studio's status moves from `NOT_RUN` (an assumption) to **`BLOCKED`, measured**, with the
failing comparisons recorded. That is a stronger and more honest position: a reader now knows *which*
identities disagree, not merely that an issue exists.

**Does not change:** Studio is still **not accepted**. Import, reload and Schema visibility were **not**
demonstrated, because the package cannot be admitted far enough to attempt them. No claim is made that
they would pass once the versions align.

## What would unblock it

Both are outside this repository:

1. **Studio implementing CA-SL 1.6.0 / API `/2`** — [ca-skill-studio-demo#308](https://github.com/odango-chan/ca-skill-studio-demo/issues/308), which is open and records that Studio "still implements the historical v1alpha5 / Compiler v2.0.2 product".
2. **The `/2` contract becoming frozen/released** rather than a candidate — #308 notes Compiler PR #63 merged the candidate but it is *"not yet an official frozen/released Compiler contract"*, so Studio cannot pin to it.

Order matters: freezing first gives Studio a stable target.

## Reproduce

```
git clone --depth 1 https://github.com/odango-chan/ca-skill-studio-demo.git ca-skill-studio-main
node ca-work/studio-acceptance.mjs
```

That script is **machine-bound**: it hardcodes `C:/Users/sanga/Code/ca-skill-studio-main` and the
package path, so it only runs as-is from that parent directory. Editing those two constants is the only
change needed to reuse it elsewhere. It resolves Studio's constants from
`<clone>/experiments/ide-host/vscode/src/compiler-request.mjs` and `compiler-development-request.mjs`, so
re-running it after Studio migrates will show the mismatch disappear rather than requiring this page to
be trusted.

The script reads Studio's constants from its own source, reads the package manifest, prints the three
comparisons, and sets `verdict` from whether any comparison fails. It writes into neither repository.
