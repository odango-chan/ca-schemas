# Host Context under Compiler `/2` — a real run, and the approach that works

Tracker: [#7](https://github.com/odango-chan/ca-schemas/issues/7). Matrix section **H.1**.

This page records a real Compiler run that **built** CA's Host Context as a **schema-only `/2`
package** and pinned the subject Schema's identity. It is evidence, not an acceptance record: nothing
here registers a package or publishes bytes.

## 1. Correction, stated first

An earlier revision of this page concluded that a schema-only Host Context package **could not** be
carried by `/2`, because `requestSchema` roots are limited to a local `g4` sourceRef or an external
`openapi-3.0` dependency root. That conclusion was **wrong**, and independent review caught it.

The `requestSchema` root is not the only way `/2` references a Schema. The author surface has a
separate `contexts:` field, whose bindings admit `dialect: g4` **and carry the export's full identity**
into `dependencyClosure`. A schema-only package therefore works. This page now records the run that
proves it.

The mistake is worth naming: I generalised a real finding about one field (`requestSchema`) into a
verdict about the whole contract, and I dismissed `contextBindings` on a Capability/Procedure
requirement that the validation code does not impose. The measurement that would have refuted it took
four attempts against the real CLI.

## 2. Measured facts

| Item | Value |
| --- | --- |
| Compiler | `ca-skill-compiler` at `15935d3`, the `skillc2` CLI |
| Go | `go1.26.1 windows/amd64` |
| Contract | `connectionagent.io/compiler-build-request/2`, `languageTarget connectionagent.io/v1.6.0` |
| Package | `urn:connectionagent:ca:host-context` `1.0.0`, publisher `{id: urn:connectionagent:owner:ca-context, kind: host-context}` |
| Subject Schema | `urn:connectionagent:ca:context:subject:v1`, **274 bytes** |
| Schema source | `odango-chan/ca-agent-demo` `57e277ff9094dad93543df46910a12a1dbbaf560`, `tests/fixtures/compiler/mas-v1alpha5-scheme-c/trusted/snapshots/ca-context/subject.schema.json` |
| Schema identity | git blob **`4faee66642b8bc5eb2e45c131be4688b982037d8`** — matches the value [#7](https://github.com/odango-chan/ca-schemas/issues/7) cites |

## 3. The run

| Phase | Exit | Result |
| --- | --- | --- |
| `check` | **0** | `success: true`, `diagnostics: []` |
| `build` | **0** | `success: true`, non-empty `dependencyClosure` |
| `verify` | **0** | `success: true`, deterministic rebuild matches |

The emitted artifact manifest carries the pin:

```json
"dependencyClosure": [{
  "dependencyId": "ca-context",
  "stablePackageId": "urn:connectionagent:ca:host-context",
  "version": "1.0.0",
  "publisher": {"id": "urn:connectionagent:owner:ca-context", "kind": "host-context"},
  "callableExports": [],
  "schemaExports": [{"id": "urn:connectionagent:ca:context:subject:v1", "dialect": "g4"}]
}],
"skills": [{
  "name": "hostctx",
  "capabilityBindings": [],
  "contextBindings": [{
    "name": "subject",
    "dependencyId": "ca-context",
    "stablePackageId": "urn:connectionagent:ca:host-context",
    "schemaId": "urn:connectionagent:ca:context:subject:v1",
    "dialect": "g4",
    "schemaPath": "schemas/ca-context/subject.schema.json"
  }]
}]
```

**`capabilityBindings: []` and `callableExports: []`** — this is a schema-only package, and the
Compiler both accepted it and recorded the Schema's identity. That is what a pinned `/2` package has
to demonstrate.

## 4. The author-surface rules, as measured

Each of these was a rejection first, and each now carries the `file:line` of the check that emitted
it, so the table can be audited rather than taken on trust. All paths are relative to the
`ca-skill-compiler` tree at `15935d3`. My first draft of this section named `codec.go` for every rule;
that was wrong for two of them, and the anchors below are the corrected ones.

| Attempt | Diagnostic | The rule | Anchor |
| --- | --- | --- | --- |
| `publisher.kind: ca-context` | `DEPENDENCY_IDENTITY_INVALID` · "publisher id/kind is invalid" | kinds are `owner`, `provider`, **`host-context`**, `3gpp-common` | `internal/api2/codec.go:352` |
| an explicit `targets` entry | `TARGET_MISSING` · "selected no Assurance Skill" | `targets` selects Assurance Skills, not build outputs; omit it | `internal/sl16/build.go:55` |
| `export.dialect: json-schema-2020-12` | `EXPORT_INVALID` · "schema dialect is invalid" | dialects are exactly **`g4`** and **`openapi-3.0`** | `internal/api2/codec.go:520` |
| `requestSchema` → external dependency export | `SCHEMA_INVALID` · "must target an openapi-3.0 Schema export" | an external root must be `openapi-3.0` with `#/components/schemas/…`; a `g4` root must be local | `internal/sl16/external_schema.go:136`; local-`g4` rule at `codec.go:921-935` |
| `contextBindings:` as a contract key | `UNKNOWN_FIELD` · "Unsupported CA-SL 1.6.0 Contract field" | the key is **`contexts`**; the allowed set is `when`, `precondition`, `requestSchema`, `contexts`, `dependencies`, `capabilities`, `limits` | `internal/sl16/contract.go:243` (message) + the `contractKeys` map above it |
| `contexts: {subject: {…}}` mapping | `CONTEXT_SCHEMA_UNDECLARED` · "Context must reference `<alias>::<schemaId>`" | the value is a string `<alias>::<schemaId>` | `internal/sl16/contract.go:298` |
| export id `…:subject:v1:root` | `CONTEXT_SCHEMA_MISMATCH` · "does not match the selected Schema root `$id`" | the export id must **equal the Schema's `$id`** | `internal/sl16/contexts.go:102` (`annotation(root, "$id") != context.SchemaID`) |

So the working shape is: one `schema` export whose `id` is the document's `$id` and whose `dialect` is
`g4`, plus `contexts:` naming `<alias>::<schemaId>`; the Skill's own `requestSchema` stays local.

Two of those anchors are corrections: the export-id/`$id` equality lives in `contexts.go`, not
`codec.go`, and `CONTEXT_SCHEMA_UNDECLARED` is emitted from `sl16/contract.go`. Independent review
caught that the first draft cited one file for all seven rules.

## 5. Status

| Item | Status |
| --- | --- |
| Compiler Check → Build → Verify on a `/2` Host Context package | **PASS** (this page) |
| Subject Schema identity pinned in `dependencyClosure` | **PASS**, `capabilityBindings: []` |
| Package registered in `ca-schemas` | **NOT_RUN** — needs the rights decision below |
| Owner decision on publishing the subject Schema bytes | **outstanding** — the bytes are private, so §2's path is not a `ca-schemas` source |
| Studio import of the `/2` package | **NOT_RUN** — blocked on `ca-skill-studio-demo#308` |

**H.1 stays `inventoried only`.** The `/2` contract gap is **not** what blocks registration; the
blocker is the owner decision on publishing bytes that currently live only in the private demo repo.
That is a narrower and more honest position than the one this page originally took.

## 6. Reproduce

```
set GOWORK=off
go run ./cmd/skillc2 check  --request request.json
go run ./cmd/skillc2 build  --request request.json --out artifact
go run ./cmd/skillc2 verify --request request.json --artifact artifact
```

The package is a `manifest.json` declaring one `schema` export (`dialect: g4`, `id` equal to the
Schema's `$id`, path `schemas/ca-context/subject.schema.json`) with that file at its pinned bytes; the
request carries the Skill's three source files (including a `contexts:` binding) and one
`interface-package` dependency snapshot with base64-encoded bytes.
