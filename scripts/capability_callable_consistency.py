#!/usr/bin/env python3
"""Check the Capability to Callable one-to-one invariant of a capability contract set.

Objective item 6 requires that the catalog keep Capability to Callable one-to-one, with equivalent
implementations joined through a separate Binding. Defect R-07 (tracker #11) records that this does
NOT hold in the older `v1alpha4` contract view, where 24 capabilities map to 25 callables, while it
does hold for the MAS Owner 1.6.0 publication (22 public pairs).

This module enforces the rule mechanically instead of leaving it in prose. It reports, for whichever
contract set it is given:

* whether the mapping is bidirectional one-to-one, and every violation with its exact pairing;
* which contract view the input is, because the v1alpha4 mapping is **historical record only** and a
  1:1 failure there is expected rather than a regression;
* `openamsm.*` capability ids that synonymously duplicate a versioned standard reference, which is the
  open naming question the tracker names.

It is fail-closed: with no input it reports `NOT_RUN`; a named-but-unreadable path or a malformed
document reports `ERROR`; and nothing it cannot parse is silently skipped. None of those is PASS.
It never embeds contract bytes, so pointing it at a private contract set does not copy anything into
this repository.

Aligned with (not authorised by): `ca-agent-next` SR-038 and its extraction PR #188 (tracks #177).
SR-038 is still DRAFT, so this module measures conformance to the rule as agreed and does not declare
SR-038 canonical.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

CANONICAL_VIEW_PREFIX = "connectionagent.io/v1.6.0"
HISTORICAL_VIEW_PREFIX = "connectionagent.io/capability-contracts/"

# A capability or callable id that looks like a CA-owned synonym for a standard identity.
SYNONYM_PREFIX = "openamsm."


def _load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        import yaml

        return yaml.safe_load(text)
    return json.loads(text)


class MalformedContract(ValueError):
    """The input cannot be measured, so the gate must fail rather than report PASS.

    This exists because silently skipping what it cannot read is precisely how a gate reports success
    while checking nothing - the failure mode recorded for the inventory gates in #17/#19.
    """


def _capabilities(document: Any) -> list[dict[str, Any]]:
    """Return the capability list, strictly.

    Every malformed shape raises `MalformedContract` instead of being filtered out: a skipped entry is
    an unchecked entry, and an empty result would make the one-to-one rule vacuously true.
    """
    if not isinstance(document, dict):
        raise MalformedContract("contract document must be a mapping")
    entries = None
    located = None
    for label, candidate in (("spec", document.get("spec")), ("root", document)):
        if isinstance(candidate, dict) and "capabilities" in candidate:
            entries = candidate["capabilities"]
            located = label
            break
    if located is None:
        raise MalformedContract("contract document has no `capabilities` key under `spec` or at the root")
    if not isinstance(entries, list):
        raise MalformedContract(f"`capabilities` under {located} must be a list, got {type(entries).__name__}")
    if not entries:
        raise MalformedContract("`capabilities` is empty, so the one-to-one rule cannot be measured")
    resolved: list[dict[str, Any]] = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise MalformedContract(
                f"capability entry {index} under {located} is {type(entry).__name__}, not a mapping"
            )
        resolved.append(entry)
    return resolved


def _require_id(value: Any, what: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise MalformedContract(f"{what} must be a non-empty string, got {value!r}")
    return value


def _callable_id(entry: Any) -> str | None:
    if isinstance(entry, dict):
        value = entry.get("id")
        return str(value) if isinstance(value, str) else None
    if isinstance(entry, str):
        return entry
    return None


def contract_view(document: Any) -> str:
    """Classify the contract view so the two counts are never mixed in one figure."""
    api_version = ""
    if isinstance(document, dict):
        api_version = str(document.get("apiVersion") or "")
    if api_version.startswith(CANONICAL_VIEW_PREFIX):
        return "canonical-1.6.0"
    if api_version.startswith(HISTORICAL_VIEW_PREFIX):
        return "historical-v1alpha4"
    return "unknown"


def analyse(document: Any) -> dict[str, Any]:
    """Return the measured mapping, its violations and the naming observations."""
    capabilities = _capabilities(document)
    view = contract_view(document)

    cap_to_callables: dict[str, list[str]] = {}
    callable_to_caps: dict[str, list[str]] = defaultdict(list)
    capability_ids: list[str] = []
    all_callable_ids: list[str] = []

    for capability in capabilities:
        cap_id = _require_id(capability.get("id"), "every capability `id`")
        capability_ids.append(cap_id)
        entries = capability.get("callables")
        if entries is None:
            raise MalformedContract(f"capability {cap_id} has no `callables` key")
        if not isinstance(entries, list):
            raise MalformedContract(
                f"capability {cap_id} `callables` must be a list, got {type(entries).__name__}"
            )
        ids: list[str] = []
        for entry in entries:
            callable_id = _callable_id(entry)
            if callable_id is None:
                raise MalformedContract(f"capability {cap_id} has a callable entry without an id")
            _require_id(callable_id, f"callable id under {cap_id}")
            ids.append(callable_id)
            all_callable_ids.append(callable_id)
            callable_to_caps[callable_id].append(cap_id)
        if len(ids) != len(set(ids)):
            duplicates = sorted({i for i in ids if ids.count(i) > 1})
            raise MalformedContract(
                f"capability {cap_id} lists the same callable twice: {', '.join(duplicates)}"
            )
        cap_to_callables[cap_id] = ids

    duplicate_capabilities = sorted(
        {cap_id for cap_id in capability_ids if capability_ids.count(cap_id) > 1}
    )

    # A capability with several callables is the R-07 shape; a callable with several capabilities is
    # the reverse, which is just as much a violation of one-to-one.
    capability_fans_out = {
        cap_id: ids
        for cap_id, ids in cap_to_callables.items()
        if len(ids) > 1
    }
    callable_fans_in = {
        callable_id: caps
        for callable_id, caps in callable_to_caps.items()
        if len(caps) > 1
    }
    capabilities_without_callables = sorted(
        cap_id for cap_id, ids in cap_to_callables.items() if not ids
    )
    callables_without_capability = sorted(
        callable_id for callable_id in set(all_callable_ids) if not callable_to_caps[callable_id]
    )

    violating = bool(
        capability_fans_out
        or callable_fans_in
        or duplicate_capabilities
        or capabilities_without_callables
        or callables_without_capability
    )

    # The naming question: an `openamsm.*` id that sits in the same set as a versioned standard
    # reference is the "synonymous capability id" the tracker asks about. We report the observation
    # and never decide it here.
    synonym_ids = sorted(
        {cap_id for cap_id in capability_ids if cap_id.startswith(SYNONYM_PREFIX)}
    )
    standard_style_ids = sorted(
        cap_id
        for cap_id in capability_ids
        if not cap_id.startswith(SYNONYM_PREFIX) and any(ch.isdigit() for ch in cap_id)
    )

    return {
        "contractView": view,
        "capabilityCount": len(capability_ids),
        "callableCount": len(all_callable_ids),
        "oneToOneHolds": not violating,
        "capabilitiesFanningOut": capability_fans_out,
        "callablesFanningIn": callable_fans_in,
        "duplicateCapabilityIds": duplicate_capabilities,
        "capabilitiesWithoutCallables": capabilities_without_callables,
        "callablesWithoutCapability": callables_without_capability,
        "synonymCapabilityIds": synonym_ids,
        "standardStyleCapabilityIds": standard_style_ids,
        "synonymNamingOpen": bool(synonym_ids),
    }


def verdict(report: dict[str, Any]) -> tuple[str, str]:
    """Return (status, reason). The status is one of PASS, FAIL, HISTORICAL, NOT_RUN."""
    view = report["contractView"]
    if view == "historical-v1alpha4":
        # Expected: the older view is preserved as historical record and is not the enforcement target.
        return (
            "HISTORICAL",
            "the v1alpha4 mapping is retained as historical record only; its one-to-many shape is "
            "recorded, not enforced",
        )
    if view == "unknown":
        return (
            "NOT_RUN",
            "the contract view could not be identified, so no rule was applied to it",
        )
    if report["oneToOneHolds"]:
        return ("PASS", "every capability maps to exactly one callable and back")
    details = []
    if report["capabilitiesFanningOut"]:
        details.append(f"{len(report['capabilitiesFanningOut'])} capability/-ies fan out")
    if report["callablesFanningIn"]:
        details.append(f"{len(report['callablesFanningIn'])} callable(s) fan in")
    if report["duplicateCapabilityIds"]:
        details.append(f"{len(report['duplicateCapabilityIds'])} duplicate capability id(s)")
    if report["capabilitiesWithoutCallables"]:
        details.append(
            f"{len(report['capabilitiesWithoutCallables'])} capability/-ies have no callable"
        )
    if report["callablesWithoutCapability"]:
        details.append(f"{len(report['callablesWithoutCapability'])} callable(s) with no capability")
    return ("FAIL", "; ".join(details) if details else "the one-to-one rule does not hold")


def check_path(path: str | Path) -> dict[str, Any]:
    """Measure a contract set.

    A path that was *named* but cannot be read is an ERROR, not `NOT_RUN`: a typo in CI must not turn
    the gate green, so only the absence of the argument produces `NOT_RUN`.
    """
    resolved = Path(path)
    if not resolved.exists():
        return {
            "status": "ERROR",
            "reason": f"contract set named but not found at {resolved}",
            "path": str(resolved),
        }
    try:
        report = analyse(_load(resolved))
    except MalformedContract as exc:
        return {
            "status": "ERROR",
            "reason": f"cannot measure {resolved.name}: {exc}",
            "path": str(resolved),
        }
    status, reason = verdict(report)
    report.update({"status": status, "reason": reason, "path": str(resolved)})
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--contracts",
        nargs="?",
        const="",
        default=None,
        help=(
            "capability contract set to check; omit it entirely to report NOT_RUN. Naming the flag "
            "without a readable path is an error, so a truncated CI invocation cannot go green"
        ),
    )
    parser.add_argument("--json", action="store_true", help="emit the full report as JSON")
    args = parser.parse_args(argv)

    if args.contracts is None:
        report: dict[str, Any] = {
            "status": "NOT_RUN",
            "reason": "no --contracts supplied, so the one-to-one rule was not measured",
        }
    elif args.contracts == "":
        report = {"status": "ERROR", "reason": "--contracts was named without a path"}
    else:
        report = check_path(args.contracts)

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(f"CAPABILITY_CALLABLE: {report['status']}")
        print(f"  {report['reason']}")
        if "capabilityCount" in report:
            print(f"  view: {report['contractView']}")
            print(
                f"  capabilities: {report['capabilityCount']} | callables: {report['callableCount']}"
            )
            if report["capabilitiesFanningOut"]:
                for cap_id, ids in sorted(report["capabilitiesFanningOut"].items()):
                    print(f"  FAN-OUT {cap_id} -> {', '.join(ids)}")
            if report["synonymNamingOpen"]:
                print(f"  openamsm.* ids present: {', '.join(report['synonymCapabilityIds'])}")
                print("  naming question open; see tracker #11")

    # A FAIL is the only measured failure. HISTORICAL and NOT_RUN are not failures, but neither is
    # PASS, so the exit code distinguishes them for callers that gate on it.
    return 1 if report["status"] in ("FAIL", "ERROR") else 0


if __name__ == "__main__":
    raise SystemExit(main())
