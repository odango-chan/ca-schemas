# Turning the two unmeasured gates on in CI

Two registry gates report `NOT_RUN` in every CI run because they need inputs that are not in the
repository:

| Gate | Needs | Why it is absent |
| --- | --- | --- |
| `standardRef` resolution | a pinned 3GPP source tree with `standard/` | the 3GPP documents are not redistributable here (R-05 / R-06) |
| Capability ↔ Callable one-to-one | a capability contract set | the contract bytes live in the private tree; publication is a rights decision |

Both are wired so that **supplying one repository variable turns them on**, and both keep reporting
`NOT_RUN` honestly while they are off. Supplying the variable is all that is needed at run time; the wiring itself is in this change.

## Configuration

Set these as **Actions repository variables** (Settings → Secrets and variables → Actions → Variables),
not secrets — they are paths, not credentials:

| Variable | Value | Turns on |
| --- | --- | --- |
| `CA_PINNED_SOURCE_ROOT` | absolute path, in the runner, to a directory containing `standard/` | the `standardRef` resolution gate, run with `--require-resolution` so it fails closed |
| `CA_CAPABILITY_CONTRACTS` | absolute path to a capability contract set (`.yaml` or `.json`) | the Capability ↔ Callable one-to-one gate |

**A path alone is not enough.** The variables are read by the workflow but the files must exist on the
runner, so a self-hosted runner with the snapshot checked out, or a preceding step that materialises the
snapshot, is part of the setup. The workflow deliberately does not fetch private sources itself: that
would need a credential and a decision about which channel may be read in CI.

## What is guarded, and what is not

The workflow asserts the **honesty** of both gates, not just their result:

| Situation | Job outcome |
| --- | --- |
| variable unset | **passes**, with a `::notice::` saying the gate was not measured |
| variable set, gate passes | passes, reporting the measured figure |
| variable set, gate **reports FAIL** | **fails** |
| variable set, gate cannot measure (`ERROR`) | **fails** |
| variable set, gate still reports `NOT_RUN` | **fails** — the input was supplied but not used |
| validator prints no gate status at all | **fails** |
| `RESOLUTION: PASS - 0` | **fails** |

There is **no equivalent minimum-measurement guard for `CAPABILITY_CALLABLE`**: the assertion does not
fail a `PASS` that measured zero pairs. The checker itself refuses an empty capability list as
`MalformedContract`, so the reachable surface is believed closed, but the guard is absent at the
workflow level and this page says so rather than implying symmetry it does not have.

**The assertion runs after every provisioning step**, in one combined step. That ordering is the point: an
assertion placed before the run it polices can only ever see the base `NOT_RUN` line, which is how a
provisioned gate could go green while measuring nothing. This was a real defect in the first version of
this change and in the pre-existing resolution assertion, and both are fixed by moving the check to the
end.

That last row is the point. A gate that reports success while checking nothing is the defect recorded
in #17/#19, so silence is treated as failure rather than as absence of a problem.

Every assertion path was exercised against the real validator before being committed: unset, clean set,
violating set, unreadable set, and a log with no status at all. The workflow file itself is now checked
for structural validity too — see below.

## The workflow file is validated, not just parsed

The first version of this change produced a workflow that YAML parsed but GitHub Actions would have
rejected: a step with a `name` and neither `run` nor `uses`, plus duplicate `if`/`run` keys from an
insertion that split a step. A `yaml.safe_load` check passes in both cases, so it is not a sufficient
test.

`scripts/validate_workflows.py` now checks what actually matters:

| Check | Why |
| --- | --- |
| every step has `run` or `uses` | a step with only `name` invalidates the whole workflow |
| no duplicate mapping keys | duplicate keys are silently last-wins, so an insertion can destroy a step |
| a gate assertion does not precede the step it polices | otherwise it can only observe the base run |
| provisioning without any assertion step | otherwise nothing checks what the provisioning produced |

Run it as `python scripts/validate_workflows.py .github/workflows/*.yml`.

**Decided from step bodies, not names.** The first version of this checker matched assertion steps with
`startswith("Assert the")` while the shipped step is named *"Assert both gate statuses are reported and
honest"* — so the rule matched nothing and the ordering check **never ran on the one workflow it was
written for**. That is the third time in this work that a check written for a failure class was itself
inert, so the predicate now reads the `run` script and the check has tests:
`tests/test_validate_workflows.py` mutates the real workflow and asserts each defect class is caught,
including the assertion moved early **and renamed** — the exact shape that regressed.

**One limit worth stating.** If `validate.yml` itself is structurally invalid, GitHub rejects the file
and the validating step never executes, so this check cannot protect its own host file. It is effective
for the other workflows and for local runs; for `validate.yml` the protection is only that a local run
catches it before commit.

## Why this is a mechanism rather than a proposal

An earlier revision of the matrix said wiring a contract set into CI was "a separate decision". It is a
decision, but it is **one variable**, and the surrounding honesty machinery can be built now so that the
decision is the only thing left. That is what this change does.

## What this does not do

- It does **not** measure either gate. It makes measuring possible and keeps the unmeasured state
  visible.
- It does **not** decide the rights question. Reading private contract bytes in CI is still a decision
  for the owner, and the workflow does not attempt it.
- It does **not** change what the matrix reports. Both gates still read `NOT_RUN` until a variable is
  set, and the matrix still says so.

## The NAS ProtoBuf schema job (not a switchable gate)

`validate.yml` also carries a hard `nas-proto-schema` job. It is not switchable and not dependent on a
repository variable:

- it installs the **pinned official protoc 37.0** (`protoc-37.0-linux-x86_64.zip`) and verifies its
  sha256 before use, so a different compiler cannot silently produce committed artifacts;
- it runs `python scripts/generate_nas_proto.py --check`, which byte-compares the generated
  Python/`.pyi` modules, the `FileDescriptorSet` and the generated `conditional-rules.json` with the
  `.proto` sources in the same run;
- it runs `python -m unittest tests.test_nas_proto_schema tests.test_nas_spec_fixture -v` with
  `NAS_PROTOC` pointing at the pinned binary, so the compile and reserved-field-number tests
  execute instead of skipping. The two table-backed specification comparisons require the
  external hash-pinned DOCX (`CA_NAS_SPEC_SOURCE_DOCX`) which is deliberately not provisioned
  in CI, so those two tests skip by design and a `::notice::` states that scope explicitly.

**Pyright is deliberately not part of this job.** `evidence/pyright-report.json` is a local authoring
result, not a CI result; the workflow prints a `::notice::` saying so. Adding Pyright to CI is a
separate explicit decision because it needs a pinned Node/pyright installation in the workflow.

**Observed evidence:** GitHub Actions run `48708179689` (commit `4f1c58d`) shows the job green,
including the pinned-protoc install, `generate_nas_proto.py --check` and the NAS schema gates
(90 tests: 88 passed, the two external-DOCX comparisons skipped by design as reported by the
job notice). The registry job in the same run is also green (189 tests, 10 skipped as listed in
`evidence/commands.md` §1a).
