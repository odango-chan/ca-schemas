"""Tests that the workflow validator actually catches the defects it claims.

Why this file exists: an earlier revision of `scripts/validate_workflows.py` selected assertion steps
with `startswith("Assert the")` while the shipped step is named "Assert both gate statuses are reported
and honest". The rule therefore matched nothing, and the ordering check — added specifically because
that defect had regressed twice — never ran on the one workflow that mattered.

A checker without a test is a claim about a checker. These tests mutate the real workflow and assert
that each defect class is caught, so the predicate cannot silently stop matching again.
"""

from __future__ import annotations

import copy
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts/validate_workflows.py"
WORKFLOWS = ROOT / ".github/workflows"
# The workflow that carries the gate assertions.
SUBJECT = WORKFLOWS / "validate.yml"


def _body(step: dict) -> str:
    return str(step.get("run", "")) + str(step.get("uses", ""))


def _steps(document: dict) -> list:
    return document["jobs"]["registry"]["steps"]


class WorkflowValidatorTests(unittest.TestCase):
    def setUp(self):
        self.original = yaml.safe_load(SUBJECT.read_text(encoding="utf-8"))
        self._tmp = tempfile.TemporaryDirectory(prefix="wf-validate-")
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    # ---------------------------------------------------------------- helpers
    def _run(self, *paths: Path) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(CHECKER), *(str(p) for p in paths)],
            capture_output=True,
            text=True,
            cwd=str(ROOT),
        )

    def _mutant(self, name: str, mutate) -> Path:
        document = copy.deepcopy(self.original)
        mutate(_steps(document))
        path = self.tmp / name
        path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
        return path

    def _assertion_index(self, steps: list) -> int:
        return next(
            k
            for k, s in enumerate(steps)
            if "validate.log" in _body(s)
            and "::error::" in _body(s)
            and "CAPABILITY_CALLABLE" in _body(s)
        )

    def _provision_index(self, steps: list) -> int:
        return next(k for k, s in enumerate(steps) if "--capability-contracts" in _body(s))

    # ---------------------------------------------------------------- the shipped workflows
    def test_every_shipped_workflow_passes(self):
        result = self._run(*sorted(WORKFLOWS.glob("*.yml")))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("structurally valid", result.stdout)

    # ---------------------------------------------------------------- the three defect classes
    def test_a_step_with_only_a_name_is_caught(self):
        def mutate(steps):
            for step in steps:
                if "name" in step and "run" in step:
                    del step["run"]
                    break

        result = self._run(self._mutant("no_run.yml", mutate))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("neither run nor uses", result.stdout)

    def test_duplicate_keys_are_caught(self):
        # A duplicate key cannot be produced through yaml.safe_dump, so write the text directly.
        path = self.tmp / "duplicate.yml"
        path.write_text(
            "name: x\non:\n  push:\n    branches: [main]\njobs:\n  j:\n    runs-on: ubuntu-latest\n"
            "    steps:\n      - name: a\n        run: echo one\n        run: echo two\n",
            encoding="utf-8",
        )
        result = self._run(path)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate key", result.stdout)

    def test_an_assertion_before_its_provisioning_step_is_caught(self):
        """The exact shape that regressed: the step moves, its name does not."""

        def mutate(steps):
            index = self._assertion_index(steps)
            steps.insert(0, steps.pop(index))

        result = self._run(self._mutant("early.yml", mutate))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("runs before the provisioned", result.stdout)

    def test_the_ordering_check_ignores_the_step_name(self):
        """The regression that motivated this file: the predicate keyed on a name prefix.

        Here the assertion is both moved early AND renamed to something that does not start with
        "Assert", and it must still be caught.
        """

        def mutate(steps):
            index = self._assertion_index(steps)
            step = steps.pop(index)
            step = dict(step)
            step["name"] = "Some entirely unrelated wording"
            steps.insert(0, step)

        result = self._run(self._mutant("early_renamed.yml", mutate))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("runs before the provisioned", result.stdout)

    def test_provisioning_without_any_assertion_is_caught(self):
        def mutate(steps):
            del steps[self._assertion_index(steps)]

        result = self._run(self._mutant("no_assertion.yml", mutate))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("no step that asserts the gate status", result.stdout)

    def test_the_ordering_rule_finds_the_real_provisioning_and_assertion_steps(self):
        """The ordering rule only engages if the provisioning steps are recognised.

        Its predicate is a literal flag token, so a reworded invocation (renamed flag, wrapper script,
        composite action) would quietly disable both ordering checks with exit 0 and no test failing.
        This asserts the positive match instead of trusting it: the shipped workflow must be seen to
        contain at least one provisioning step and at least one assertion step.
        """
        steps = _steps(self.original)
        provisioning = [
            s for s in steps
            if "--require-resolution" in _body(s) or "--capability-contracts" in _body(s)
        ]
        assertions = [
            s
            for s in steps
            if "validate.log" in _body(s)
            and "::error::" in _body(s)
            and any(g in _body(s) for g in ("RESOLUTION", "CAPABILITY_CALLABLE"))
        ]
        self.assertGreaterEqual(
            len(provisioning), 2, "expected both provisioning steps to be recognised by the checker"
        )
        self.assertGreaterEqual(
            len(assertions), 1, "expected the assertion step to be recognised by the checker"
        )

    # ---------------------------------------------------------------- guard against false positives
    def test_the_unmutated_workflow_still_passes(self):
        result = self._run(SUBJECT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
