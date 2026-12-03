# Host Context under Compiler `/2` — a real run, and the approach that works

Tracker: [#7](https://github.com/odango-chan/ca-schemas/issues/7). Matrix section **H.1**.

This page records a real Compiler run that re-published CA's Host Context as a **schema-only `/2`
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

Each of these was a rejection first; they are recorded because they are the contract's actual rules:

| Attempt | Diagnostic | The rule |
| --- | --- | --- |
| `publisher.kind: ca-context` | `DEPENDENCY_IDENTITY_INVALID` | kinds are `owner`, `provider`, **`host-context`**, `3gpp-common` |
| an explicit `targets` entry | `TARGET_MISSING` | `targets` selects Assurance Skills, not build outputs; omit it |
| `export.dialect: json-schema-2020-12` | `EXPORT_INVALID` | dialects are exactly **`g4`** and **`openapi-3.0`** |
| `requestSchema` → external dependency export | `SCHEMA_INVALID` | an external root must be `openapi-3.0` with `#/components/schemas/…`; a `g4` root must be local |
| `contextBindings:` as a contract key | `UNKNOWN_FIELD` | the key is **`contexts`** (`when`, `precondition`, `requestSchema`, `contexts`, `dependencies`, `capabilities`, `limits`) |
| `contexts: {subject: {…}}` mapping | `CONTEXT_SCHEMA_UNDECLARED` | the value is a string `<alias>::<schemaId>` |
| export id `…:subject:v1:root` | `CONTEXT_SCHEMA_MISMATCH` | the export id must **equal the Schema's `$id`** |

So the working shape is: one `schema` export whose `id` is the document's `$id` and whose `dialect` is
`g4`, plus `contexts:` naming `<alias>::<schemaId>`; the Skill's own `requestSchema` stays local.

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
