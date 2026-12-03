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
| Method | imported Studio's **own** `compiler-request.mjs` / `compiler-development-request.mjs` and read its exported constants, then compared them to the package's declared contract. Nothing was inferred from an issue title. |

**A provenance correction, kept visible.** My first attempt measured a stale local clone
(`79bd2c3`, 2026-11-26) while Studio `main` was already `9505e9f`. That result was discarded and the
measurement redone against a fresh clone of `main`, because citing an out-of-date checkout is the same
class of error as an unverified figure. The verdict is identical at both revisions, so nothing turned on
it — but the record should not hide that the first attempt cited the wrong commit.

Studio's module imported successfully and exported its real constants, so this is a live comparison
against the shipped code, not a re-statement of #308.

## Measured result

| Field | Studio requires | Package declares | Match |
| --- | --- | --- | --- |
| Interface package `apiVersion` | `connectionagent.io/interface-package/v1alpha1` | `connectionagent.io/interface-package/2` | **no** |
| `languageTarget` | `connectionagent.io/v1alpha5` | `connectionagent.io/v1.6.0` | **no** |
| Compiler build request `apiVersion` | `connectionagent.io/compiler-build-request/v1alpha5` | *(not carried by a package; Studio produces it)* | **no** |

**Verdict: `BLOCKED_VERSION_MISMATCH`.** Studio at this revision cannot accept a `/2` package at all:
three independent contract identities disagree, and each is a hard equality check in Studio's code
(`compiler-request.mjs` throws when `languageTarget !== COMPILER_LANGUAGE_TARGET`).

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

The script resolves Studio's constants from `<clone>/experiments/ide-host/vscode/src/compiler-request.mjs`
and `compiler-development-request.mjs`, so re-running it after Studio migrates will show the mismatch
disappear rather than needing this page to be trusted.

The script reads Studio's constants from its own source, reads the package manifest, prints the three
comparisons, and sets `verdict` from whether any comparison fails. It writes into neither repository.
