from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from check_task_slots import validate

SHA = "a" * 40
TREE = "b" * 40
RUNS = "47096590590 / 144219080147 / SUCCESS"
ALLOWED = "MODIFY app/lib/screens/control_screen.dart; MODIFY app/test/widget_test.dart; MODIFY app/android/app/build.gradle"


def status(build: str = "NONE — no current Build App objective.") -> str:
    return (
        "| CODE_WORK_PACKAGE | COMPLETED — JE-SOURCE-VALIDATION-LOG-APPEND-RECOVERY-001 |\n"
        f"| BUILD_APP_TASK | {build} |\n"
    )


def packet(task_id: str = "JE-APP-DEBUG-BUILD-001", allowlist: str = ALLOWED, cycles: str = "3") -> str:
    return f"""<!-- ACTIVE_CHECKPOINT_START -->
### BUILD_APP_TASK — {task_id} — non-publishing Debug APK
- Status: DRAFT — contract validation pending.
- Exact source SHA: {SHA}
- Exact recursive source tree SHA: {TREE}
- Source Validation run/job/result: {RUNS}
- REPAIR_ALLOWLIST: {allowlist}
- MAX_REPAIR_CYCLES: {cycles}
### Other active record
<!-- ACTIVE_CHECKPOINT_END -->
"""


STARTERS = """## 3. Eksekusi Build App!
~~~text
Eksekusi Build App!
"""


class TaskSlotContractTests(unittest.TestCase):
    def test_none_build_slot_is_valid_without_inventing_work(self):
        self.assertEqual(validate(status(), "<!-- ACTIVE_CHECKPOINT_START --><!-- ACTIVE_CHECKPOINT_END -->", STARTERS), [])

    def test_draft_task_requires_exact_provenance_and_repair_fields(self):
        errors = validate(status("DRAFT — JE-APP-DEBUG-BUILD-001"), packet(), STARTERS)
        self.assertEqual(errors, [])

    def test_missing_repair_allowlist_is_rejected(self):
        errors = validate(status("DRAFT — JE-APP-DEBUG-BUILD-001"), packet().replace("- REPAIR_ALLOWLIST: " + ALLOWED, ""), STARTERS)
        self.assertTrue(any("REPAIR_ALLOWLIST" in error for error in errors))

    def test_repair_path_outside_app_boundary_is_rejected(self):
        errors = validate(status("DRAFT — JE-APP-DEBUG-BUILD-001"), packet(allowlist="MODIFY firmware/sketches/main.ino"), STARTERS)
        self.assertTrue(any("outside the App/build repair boundary" in error for error in errors))

    def test_dependency_and_lockfile_repairs_are_rejected(self):
        errors = validate(status("DRAFT — JE-APP-DEBUG-BUILD-001"), packet(allowlist="MODIFY app/pubspec.lock"), STARTERS)
        self.assertTrue(any("forbidden repair path" in error for error in errors))

    def test_repair_cycle_cap_cannot_exceed_three(self):
        errors = validate(status("DRAFT — JE-APP-DEBUG-BUILD-001"), packet(cycles="4"), STARTERS)
        self.assertTrue(any("MAX_REPAIR_CYCLES" in error for error in errors))

    def test_ready_task_requires_successful_exact_source_validation(self):
        invalid = packet().replace(RUNS, "47096590590 / 144219080147 / FAILURE")
        errors = validate(status("READY_FOR_BUILD_COMMAND — JE-APP-DEBUG-BUILD-001"), invalid, STARTERS)
        self.assertTrue(any("Source Validation" in error for error in errors))

    def test_retired_alias_is_not_an_active_slot(self):
        bad = status() + "| APP_EXECUTION_TASK | READY_FOR_EXECUTION — stale |\n"
        errors = validate(bad, "<!-- ACTIVE_CHECKPOINT_START --><!-- ACTIVE_CHECKPOINT_END -->", STARTERS)
        self.assertTrue(any("Retired task alias" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
