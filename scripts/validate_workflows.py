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
        for problem in duplicate_keys(path):
            failures.append(f"{path}: {problem}")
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
            # assertion steps must not precede a step they police
            def index_of(predicate, default=-1):
                return next((k for k, s in enumerate(steps) if predicate(s)), default)

            resolve_step = index_of(
                lambda s: "Resolve standardRef pointers" in str(s.get("name"))
            )
            capability_step = index_of(
                lambda s: "Capability to Callable one-to-one rule against a supplied" in str(s.get("name"))
            )
            assertion_steps = [
                k
                for k, s in enumerate(steps)
                if str(s.get("name", "")).startswith("Assert the")
            ]
            for assertion in assertion_steps:
                for label, provisioned in (
                    ("standardRef resolution", resolve_step),
                    ("Capability/Callable", capability_step),
                ):
                    if provisioned == -1:
                        continue
                    assertion_text = str(steps[assertion].get("run", ""))
                    relevant = (
                        "RESOLUTION" in assertion_text
                        if label == "standardRef resolution"
                        else "CAPABILITY_CALLABLE" in assertion_text
                    )
                    if relevant and assertion < provisioned:
                        failures.append(
                            f"{path}: {job_name}[{assertion}] {steps[assertion].get('name')!r} runs "
                            f"before the provisioned {label} step [{provisioned}], so it can never "
                            "observe that step's log lines"
                        )
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print(f"OK: {len(argv)} workflow file(s) structurally valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
