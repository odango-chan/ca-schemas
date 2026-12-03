# Turning the two unmeasured gates on in CI

Two registry gates report `NOT_RUN` in every CI run because they need inputs that are not in the
repository:

| Gate | Needs | Why it is absent |
| --- | --- | --- |
| `standardRef` resolution | a pinned 3GPP source tree with `standard/` | the 3GPP documents are not redistributable here (R-05 / R-06) |
| Capability ↔ Callable one-to-one | a capability contract set | the contract bytes live in the private tree; publication is a rights decision |

Both are wired so that **supplying one repository variable turns them on**, and both keep reporting
`NOT_RUN` honestly while they are off. Nothing needs to change in the code to enable them.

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
| variable set, gate **fails** | **fails** |
| variable set, gate cannot measure (`ERROR`) | **fails** |
| validator prints no gate status at all | **fails** |

That last row is the point. A gate that reports success while checking nothing is the defect recorded
in #17/#19, so silence is treated as failure rather than as absence of a problem.

Both assertion blocks were exercised locally against the real validator, including the simulated
silent-log case, before being committed.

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
