# Host Context under Compiler `/2` 鈥?what the real Compiler accepts, and the contract gap

Tracker: [#7](https://github.com/odango-chan/ca-schemas/issues/7). Matrix section **H.1**.

This page records a real Compiler run against a Host Context Interface Package built on the frozen
`/2` contract, and states the one thing that run proves is **not** currently possible. It is written
as evidence, not as an acceptance record: nothing here registers a package or publishes bytes.

## 1. What was measured

| Item | Value |
| --- | --- |
| Compiler | `ca-skill-compiler` at `15935d3`, the `skillc2` CLI (`check` / `build` / `verify`) |
| Go | `go1.26.1 windows/amd64` |
| Contract | `connectionagent.io/compiler-build-request/2`, `languageTarget connectionagent.io/v1.6.0` |
| Subject Schema | `urn:connectionagent:ca:context:subject:v1`, **274 bytes** |
| Schema source | `odango-chan/ca-agent-demo` `57e277ff9094dad93543df46910a12a1dbbaf560`, `tests/fixtures/compiler/mas-v1alpha5-scheme-c/trusted/snapshots/ca-context/subject.schema.json` |
| Schema identity | git blob **`4faee66642b8bc5eb2e45c131be4688b982037d8`** 鈥?matches the value [#7](https://github.com/odango-chan/ca-schemas/issues/7) cites |
| Package built | `urn:connectionagent:ca:host-context` `1.0.0`, publisher `{id: urn:connectionagent:owner:ca-context, kind: host-context}` |

## 2. The run

Three admissions were rejected before the package could be admitted, each with a real diagnostic 鈥?recorded because they are the contract's actual rules, not paperwork:

| Attempt | Diagnostic | What it taught |
| --- | --- | --- |
| `publisher.kind: ca-context` | `DEPENDENCY_IDENTITY_INVALID: publisher id/kind is invalid` | only `owner`, `provider`, **`host-context`**, `3gpp-common` are admissible |
| an explicit `targets` entry | `TARGET_MISSING: BuildRequest selected no Assurance Skill` | `targets` selects Assurance Skills, not build outputs; omit it |
| `export.dialect: json-schema-2020-12` | `EXPORT_INVALID: schema dialect is invalid` 路 `SCHEMA_INVALID: requestSchema external reference must target an openapi-3.0 Schema export` | dialects are exactly **`g4`** and **`openapi-3.0`** |

Admitted and executed:

| Phase | Exit | Result |
| --- | --- | --- |
| `check` | **0** | `success: true`, `diagnostics: []` |
| `build` | **0** | `success: true`, three output files |
| `verify` | **0** | `success: true`, `diagnostics: []` |

Build outputs: `compiled/ingress-links.json`, `compiled/request-schema/descriptor.json`,
`compiled/request-schema/g4/root.json` (238 B).

So a real Compiler completes Check 鈫?Build 鈫?Verify on a Host Context `/2` package. That much is
established, and it is a genuine advance over the legacy `interface-package/v1alpha1` / CA-SL
`v1alpha5` / Compiler v2.1.0 position that H.1 recorded.

## 3. The gap this run exposes

`dependencyClosure` came back **empty**, and the artifact does **not** contain the subject Schema at
all. That is not a configuration mistake on my part; it follows from the frozen `/2` rules.

`internal/api2/codec.go` admits exactly two `requestSchema` root shapes:

| Shape | Requirement | Consequence |
| --- | --- | --- |
| `g4` | a **local** skill `sourceRef` (`rootDialect: g4`) 鈥?`codec.go:921-935` | compiles to `request-schema/g4/root.json` |
| `openapi-3.0` | an **external dependency** root: `dependencyId` + package-relative `sourceFile` + `#/components/schemas/...` pointer 鈥?`codec.go:937-946` | links through the dependency closure |

There is **no shape for "an external dependency that exports a `g4` / JSON-Schema document to be used
as this Skill's `requestSchema` root"**. The subject Schema is JSON Schema draft 2020-12, so it is
`g4`, not `openapi-3.0`; and a `g4` root must be local. Declaring the export and referencing it is
therefore impossible, and an export that nothing references is dropped from the artifact.

The remaining route would be a `contextBindings[]` entry, but that requires a Capability and a
Procedure 鈥?which contradicts a **schema-only** package, the whole point of the Host Context case.

**Conclusion for #7:** acceptance item 1 ("re-published against CA-SL 1.6.0 / Compiler `/2`, with the
`/2` package manifest and a pinned immutable identity") **cannot be satisfied for a schema-only Host
Context package on the current frozen `/2` surface**. It needs either a `/2` addition (a
dependency-rooted `g4` requestSchema, or a context binding that does not require a Capability) or an
explicit decision that Host Context is carried as a Capability-bearing package. That is a contract
decision for the Compiler line, not something to work around inside `ca-schemas`.

## 4. Status

| Item | Status |
| --- | --- |
| Compiler Check 鈫?Build 鈫?Verify on a `/2` Host Context package | **PASS** (this page) |
| Subject Schema carried in a `/2` artifact | **BLOCKED** 鈥?no admissible root shape |
| Package registered in `ca-schemas` | **NOT_RUN** 鈥?blocked on the above |
| Owner decision on publishing the subject Schema bytes | **outstanding** 鈥?unchanged |
| Studio import of the `/2` package | **NOT_RUN** 鈥?blocked on `ca-skill-studio-demo#308` |

Matrix H.1 stays at `inventoried only`, now with a measured reason instead of an unexamined one.

## 5. Reproduce

```
set GOWORK=off
go run ./cmd/skillc2 check  --request request.json
go run ./cmd/skillc2 build  --request request.json --out artifact
go run ./cmd/skillc2 verify --request request.json --artifact artifact
```

The `request.json` and the package built for this run are regenerable: the package is a `manifest.json`
declaring one `schema` export (`dialect: g4`, path `schemas/ca-context/subject.schema.json`) plus that
file at its pinned bytes, and the request carries the skill's three source files and one
`interface-package` dependency snapshot with base64-encoded bytes.
