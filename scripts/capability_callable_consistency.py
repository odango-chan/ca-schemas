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

Exit contract, precisely: no argument at all is `NOT_RUN` (exit 0, explicitly unmeasured). Naming a
path that cannot be read or parsed, naming a flag with no path, an unidentifiable `apiVersion`, an
ambiguous document, or any malformed id is `ERROR` (exit non-zero). A measurable set is `PASS`
(exit 0) or `FAIL` (exit non-zero), and a historical view is `HISTORICAL` (exit 0) by design.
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


class _NoDuplicateSafeLoader:
    """A YAML loader that refuses duplicate mapping keys.

    Without this, a document can carry two `capabilities` keys and the parser keeps the last, so a
    violating list can sit in the file while a clean one wins - the exact "green while violating"
    behaviour this module exists to prevent.
    """


def _strict_yaml_load(text: str) -> Any:
    import yaml

    class Loader(yaml.SafeLoader):
        pass

    def construct_mapping(loader, node, deep=False):
        seen = set()
        for key_node, _value_node in node.value:
            key = loader.construct_object(key_node, deep=deep)
            try:
                duplicate = key in seen
            except TypeError:
                continue
            if duplicate:
                raise MalformedContract(
                    f"duplicate mapping key {key!r} at line {key_node.start_mark.line + 1}: a document "
                    "cannot carry the same key twice"
                )
            seen.add(key)
        return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)

    Loader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        lambda loader, node: construct_mapping(loader, node),
    )
    return yaml.load(text, Loader=Loader)


def _strict_json_load(text: str) -> Any:
    def no_duplicates(pairs):
        seen = set()
        for key, _value in pairs:
            if key in seen:
                raise MalformedContract(f"duplicate JSON object key {key!r}")
            seen.add(key)
        return dict(pairs)

    return json.loads(text, object_pairs_hook=no_duplicates)


def _load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        return _strict_yaml_load(text)
    return _strict_json_load(text)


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
    # Close the class rather than named paths: walk the whole document for any key that means
    # "capabilities" (any casing, singular or plural). More than one such location is ambiguous, and
    # silently reading only one lets a clean list mask a violating one - which is how the earlier
    # spec-vs-root fix left an escape under any renamed key.
    locations: list[str] = []

    def walk(node, path: str) -> None:
        if isinstance(node, dict):
            for key, value in node.items():
                where = f"{path}.{key}" if path else str(key)
                if isinstance(key, str) and key.strip().lower() in (
                    "capabilities",
                    "capability",
                    "capabilitiy",
                    "capabilites",
                ):
                    locations.append(where)
                walk(value, where)
        elif isinstance(node, list):
            for index, value in enumerate(node):
                walk(value, f"{path}[{index}]")

    walk(document, "")
    if len(locations) > 1:
        raise MalformedContract(
            "capability list appears in more than one place ("
            + ", ".join(locations)
            + "); the document is ambiguous, so which list is authoritative cannot be decided"
        )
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


# Zero-width and control characters make two ids that look identical to a reader compare unequal, so
# they would smuggle a duplicate past the duplicate check.
_INVISIBLE = "\u200b\u200c\u200d\u2060\ufeff\u00a0"


def _normalise_id(value: Any, what: str) -> str:
    if not isinstance(value, str):
        raise MalformedContract(f"{what} must be a string, got {type(value).__name__}")
    stripped = value.strip().strip(_INVISIBLE).strip()
    if not stripped:
        raise MalformedContract(f"{what} is empty or invisible: {value!r}")
    if any(character in _INVISIBLE for character in value):
        raise MalformedContract(f"{what} contains an invisible character: {value!r}")
    return stripped


def _callable_id(entry: Any) -> str | None:
    if isinstance(entry, dict):
        value = entry.get("id")
        return str(value) if isinstance(value, str) else None
    if isinstance(entry, str):
        return entry
    return None


def contract_view(document: Any) -> str:
    """Classify the contract view so the two counts are never mixed in one figure.

    Only an exact `v1alpha4` apiVersion is historical. A `v1.6.0` document that happens to use the
    older namespace is *not* historical - treating it as such would let a version-bumped canonical set
    inherit the exemption, which is how the gate could be bypassed by renaming its own apiVersion.
    """
    api_version = ""
    if isinstance(document, dict):
        value = document.get("apiVersion")
        api_version = value if isinstance(value, str) else ""
    api_version = api_version.strip()
    if api_version == "connectionagent.io/v1.6.0":
        return "canonical-1.6.0"
    if api_version == "connectionagent.io/capability-contracts/v1alpha4":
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
        cap_id = _normalise_id(capability.get("id"), "every capability `id`")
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
            callable_id = _normalise_id(callable_id, f"callable id under {cap_id}")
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
    violating = bool(
        capability_fans_out
        or callable_fans_in
        or duplicate_capabilities
        or capabilities_without_callables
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
        "synonymCapabilityIds": synonym_ids,
        "standardStyleCapabilityIds": standard_style_ids,
        "synonymNamingOpen": bool(synonym_ids),
    }


def verdict(report: dict[str, Any], allow_historical: bool = False) -> tuple[str, str]:
    """Return (status, reason).

    Status is one of PASS, FAIL, HISTORICAL, ERROR, NOT_RUN.

    `HISTORICAL` is granted only when the *operator* asks for it with `allow_historical`, never because
    the document says so about itself. A self-declared exemption is unauditable: any violating
    document could write the historical apiVersion and go green.
    """
    view = report["contractView"]
    if view == "historical-v1alpha4":
        if not allow_historical:
            return (
                "ERROR",
                "the document declares the historical v1alpha4 view; comparing it is an operator "
                "decision, so pass --allow-historical if that is intended",
            )
        if report["oneToOneHolds"]:
            return ("HISTORICAL", "historical v1alpha4 view; the mapping happens to be one-to-one")
        return (
            "HISTORICAL",
            "historical v1alpha4 view recorded and NOT enforced: "
            + _violation_summary(report),
        )
    if view == "unknown":
        # A document that was named, read and parsed but whose view cannot be identified must not go
        # green: `apiVersion` would otherwise be an unauthenticated opt-out from the whole rule.
        return (
            "ERROR",
            "the contract view could not be identified, so no rule could be applied; a named contract "
            "set must declare a recognised apiVersion or the run is unmeasured",
        )
    if report["oneToOneHolds"]:
        return ("PASS", "every capability maps to exactly one callable and back")
    return ("FAIL", _violation_summary(report))


def _violation_summary(report: dict[str, Any]) -> str:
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
    return "; ".join(details) if details else "the one-to-one rule does not hold"


def check_path(path: str | Path, allow_historical: bool = False) -> dict[str, Any]:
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
        document = _load(resolved)
    except MalformedContract as exc:
        # A duplicate key or other parse-level malformation is a property of the file, not of this
        # process, so it is a status the gate reports rather than an exception it raises.
        return {
            "status": "ERROR",
            "reason": f"cannot measure {resolved.name}: {exc}",
            "path": str(resolved),
        }
    except Exception as exc:  # noqa: BLE001 - an unreadable or unparseable file must not be skipped
        return {
            "status": "ERROR",
            "reason": f"cannot read {resolved.name} as a contract set: {type(exc).__name__}: {exc}",
            "path": str(resolved),
        }
    try:
        report = analyse(document)
    except MalformedContract as exc:
        return {
            "status": "ERROR",
            "reason": f"cannot measure {resolved.name}: {exc}",
            "path": str(resolved),
        }
    status, reason = verdict(report, allow_historical=allow_historical)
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
    parser.add_argument(
        "--allow-historical",
        action="store_true",
        help=(
            "permit the historical v1alpha4 view to be recorded as HISTORICAL rather than refused; "
            "the exemption is the caller's decision, never the document's"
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
        report = check_path(args.contracts, allow_historical=args.allow_historical)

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
            if report["capabilitiesFanningOut"]:
                for cap_id, ids in sorted(report["capabilitiesFanningOut"].items()):
                    print(f"  (not enforced) FAN-OUT {cap_id} -> {', '.join(ids)}")
            if report["synonymNamingOpen"]:
                print(f"  openamsm.* ids present: {', '.join(report['synonymCapabilityIds'])}")
                print("  naming question open; see tracker #11")

    # A FAIL is the only measured failure. HISTORICAL and NOT_RUN are not failures, but neither is
    # PASS, so the exit code distinguishes them for callers that gate on it.
    return 1 if report["status"] in ("FAIL", "ERROR") else 0


if __name__ == "__main__":
    raise SystemExit(main())
