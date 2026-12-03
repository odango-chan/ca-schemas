"""Structurally validate the workflow: every step needs run/uses, no duplicate keys,
and gate assertions must run after the steps they police.

Written because a yaml.safe_load check passed on a workflow GitHub would reject: parseability
is not validity, and duplicate mapping keys are silently last-wins.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml


def duplicate_keys(path: Path) -> list[str]:
    problems: list[str] = []

    class Loader(yaml.SafeLoader):
        pass

    def construct_mapping(loader, node, deep=False):
        seen = set()
        for key_node, _value in node.value:
            key = loader.construct_object(key_node, deep=deep)
            if key in seen:
                problems.append(f"duplicate key {key!r} at line {key_node.start_mark.line + 1}")
            seen.add(key)
        return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)

    Loader.add_constructor(
        yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,
        lambda loader, node: construct_mapping(loader, node, deep=deep_flag[0]),
    )
    # duplicate detection does not need deep construction
    deep_flag = [False]
    yaml.load(path.read_text(encoding="utf-8"), Loader=Loader)
    return problems


def main(argv: list[str]) -> int:
    failures: list[str] = []
    for name in argv:
        path = Path(name)
        if not path.exists():
            failures.append(f"{path}: missing")
            continue
        try:
            for problem in duplicate_keys(path):
                failures.append(f"{path}: {problem}")
        except yaml.YAMLError as exc:
            # A syntax error surfaces here rather than in the safe_load below, because duplicate
            # detection parses first. Report it as a failure instead of a traceback.
            failures.append(f"{path}: does not parse: {exc}")
            continue
        try:
            doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            failures.append(f"{path}: does not parse: {exc}")
            continue
        if not isinstance(doc, dict) or "jobs" not in doc:
            failures.append(f"{path}: no jobs")
            continue
        for job_name, job in (doc.get("jobs") or {}).items():
            steps = (job or {}).get("steps") or []
            for index, step in enumerate(steps):
                if not isinstance(step, dict):
                    failures.append(f"{path}: {job_name}[{index}] is not a mapping")
                    continue
                if "run" not in step and "uses" not in step:
                    failures.append(
                        f"{path}: {job_name}[{index}] {step.get('name')!r} has neither run nor uses, "
                        "which makes the whole workflow invalid"
                    )
            # A gate assertion must not precede the step it polices.
            #
            # Everything here is decided from the step *body*, not its name. An earlier revision matched
            # on `startswith("Assert the")` while the shipped step is named "Assert both gate statuses
            # are reported and honest", so the rule silently matched nothing and the check never ran on
            # the one workflow that mattered. Names are prose; the script is the contract.
            def body(step) -> str:
                return str(step.get("run", "")) + str(step.get("uses", ""))

            def index_of(predicate, default=-1):
                return next((k for k, s in enumerate(steps) if predicate(s)), default)

            resolve_step = index_of(lambda s: "--require-resolution" in body(s))
            capability_step = index_of(lambda s: "--capability-contracts" in body(s))

            assertion_steps = [
                k
                for k, s in enumerate(steps)
                if "validate.log" in body(s)
                and any(gate in body(s) for gate in ("RESOLUTION", "CAPABILITY_CALLABLE"))
                and "::error::" in body(s)
            ]
            if resolve_step != -1 or capability_step != -1:
                if not assertion_steps:
                    failures.append(
                        f"{path}: {job_name} provisions a gate but has no step that asserts the gate "
                        "status, so nothing checks what the provisioning produced"
                    )
            for assertion in assertion_steps:
                for label, provisioned in (
                    ("standardRef resolution", resolve_step),
                    ("Capability/Callable", capability_step),
                ):
                    if provisioned == -1:
                        continue
                    assertion_text = body(steps[assertion])
                    relevant = (
                        "RESOLUTION" in assertion_text
                        if label == "standardRef resolution"
                        else "CAPABILITY_CALLABLE" in assertion_text
                    )
                    if relevant and assertion < provisioned:
                        failures.append(
                            f"{path}: {job_name}[{assertion}] assertion runs before the provisioned "
                            f"{label} step [{provisioned}], so it can never observe that step's log lines"
                        )
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print(f"OK: {len(argv)} workflow file(s) structurally valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
