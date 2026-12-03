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

Run it as `python scripts/validate_workflows.py .github/workflows/*.yml`.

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
