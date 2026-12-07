from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from check_task_slots import validate

SHA = "a" * 40
TREE = "b" * 40
RUNS = "47096590590 / 144219080147 / SUCCESS"
ALLOWED = "MODIFY app/lib/screens/control_screen.dart; MODIFY app/test/widget_test.dart; MODIFY app/android/app/build.gradle"


def status(code: str = "NONE — Child Code Full dispatch is disabled during Parent reset.",
           build: str = "NONE — no Child Build App task.") -> str:
    if build != "NONE" and " — " in build:
        state, value = build.split(" — ", 1)
        match = re.match(r"^([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)(.*)$", value)
        if match:
            value = chr(96) + match.group(1) + chr(96) + match.group(2)
            build = f"{state} — {value}"
    return (
        f"| CODE_WORK_PACKAGE | {code} |\n"
        f"| BUILD_APP_TASK | {build} |\n"
    )

def none_packets(include_code: bool = True, include_build: bool = True) -> str:
    packets = ["<!-- ACTIVE_CHECKPOINT_START -->"]
    if include_code:
        packets.extend(["### CODE_WORK_PACKAGE — NONE", "- Status: `NONE`"])
    if include_build:
        packets.extend(["### BUILD_APP_TASK — NONE", "- Status: `NONE`"])
    packets.append("<!-- ACTIVE_CHECKPOINT_END -->")
    return "\n".join(packets)


def build_packet(
    task_id: str = "JE-APP-DEBUG-BUILD-001",
    write_objective: str = "Repair the observed App compile failure only.",
    write_scope: str = ALLOWED,
    cycles: str = "3",
    retry: str = "NO",
    failing_step: str = "NONE",
    state: str = "DRAFT",
    marker: str = "JE-APP-DEBUG-BUILD-001-REPAIR",
    build_mode: str = "",
    repair_mode: str = "",
    owner_authorization: str = "",
    cycles_used: str = "",
) -> str:
    extra = ""
    if build_mode:
        extra += f"- Build mode: {build_mode}\n"
    if repair_mode:
        extra += f"- Repair mode: {repair_mode}\n"
    if owner_authorization:
        extra += f"- Owner authorization: {owner_authorization}\n"
    if cycles_used != "":
        extra += f"- REPAIR_CYCLES_USED: {cycles_used}\n"
    return f"""<!-- ACTIVE_CHECKPOINT_START -->
### CODE_WORK_PACKAGE — NONE
- Status: {chr(96)}NONE{chr(96)}
### BUILD_APP_TASK — {task_id}
- Status: {state}
- Exact source SHA: {SHA}
- Exact recursive source tree SHA: {TREE}
- Source Validation run/job/result: {RUNS}
- Source Validation exact SHA: {SHA}
- REPAIR_BASE_SHA: {SHA}
{extra}- WRITE_OBJECTIVE: {write_objective}
- WRITE_SCOPE: {write_scope}
- MAX_REPAIR_CYCLES: {cycles}
- REPAIR_RETRY_ENABLED: {retry}
- REPAIR_COMMIT_MARKER: {marker}
- Failing step record: {failing_step}
<!-- ACTIVE_CHECKPOINT_END -->
"""

STARTERS = """## 1. Diskusi!
~~~text
Diskusi!
## 2. Eksekusi Code Full!
~~~text
Eksekusi Code Full!
## 3. Eksekusi Build App!
~~~text
Eksekusi Build App!
"""


class TaskSlotContractTests(unittest.TestCase):
    def test_none_slots_require_explicit_placeholders(self):
        self.assertEqual(validate(status(), none_packets(), STARTERS), [])

    def test_missing_none_placeholder_is_rejected(self):
        errors = validate(status(), none_packets(include_build=False), STARTERS)
        self.assertTrue(any("BUILD_APP_TASK: NONE requires exactly one" in error for error in errors))

    def test_duplicate_none_placeholder_is_rejected(self):
        checkpoint = none_packets() .replace("<!-- ACTIVE_CHECKPOINT_END -->", "### BUILD_APP_TASK — NONE\n- Status: `NONE`\n<!-- ACTIVE_CHECKPOINT_END -->")
        errors = validate(status(), checkpoint, STARTERS)
        self.assertTrue(any("exactly one" in error for error in errors))

    def test_all_three_pointer_only_starters_are_accepted(self):
        self.assertEqual(validate(status(), none_packets(), STARTERS), [])

    def test_starter_with_added_prefix_is_rejected(self):
        starters = STARTERS.replace("Eksekusi Build App!\n", "@Thinking Eksekusi Build App!\n")
        errors = validate(status(), none_packets(), starters)
        self.assertTrue(any("exact bare command" in error for error in errors))

    def test_draft_task_requires_exact_provenance_and_write_scope(self):
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), build_packet(), STARTERS)
        self.assertEqual(errors, [])

    def test_missing_write_scope_is_rejected(self):
        packet = build_packet().replace(f"- WRITE_SCOPE: {ALLOWED}\n", "")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("missing WRITE_SCOPE:" in error for error in errors))

    def test_legacy_repair_allowlist_is_rejected(self):
        packet = build_packet().replace(
            "- WRITE_SCOPE: " + ALLOWED,
            "- WRITE_SCOPE: " + ALLOWED + "\n- REPAIR_ALLOWLIST: MODIFY app/lib/old.dart",
        )
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("legacy REPAIR_ALLOWLIST is retired" in error for error in errors))

    def test_firmware_repair_path_is_rejected(self):
        packet = build_packet(write_scope="MODIFY firmware/sketches/main.ino")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("prohibited high-impact or dependency path" in error for error in errors))

    def test_exact_task_scope_is_not_restricted_to_fixed_folders(self):
        packet = build_packet(write_scope="MODIFY docs/validation/APP_BUILD_NOTES.md")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertEqual(errors, [])

    def test_build_workflow_self_write_is_rejected(self):
        packet = build_packet(write_scope="MODIFY .github/workflows/jexfyz-app-debug-build.yml")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("prohibited high-impact or dependency path" in error for error in errors))

    def test_repair_marker_must_identify_the_active_task(self):
        packet = build_packet(marker="OTHER-TASK-001-REPAIR")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("must contain the exact active task ID" in error for error in errors))

    def test_dependency_and_lockfile_repairs_are_rejected(self):
        packet = build_packet(write_scope="MODIFY app/pubspec.lock")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("prohibited high-impact or dependency path" in error for error in errors))

    def test_run_only_task_requires_no_write_objective_scope_or_retries(self):
        packet = build_packet(
            write_objective="NONE", write_scope="NONE", cycles="0",
            marker="NONE", retry="NO", failing_step="NONE",
        )
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertEqual(errors, [])

    def test_run_only_task_with_repair_cycles_is_rejected(self):
        packet = build_packet(write_objective="NONE", write_scope="NONE", cycles="3", marker="NONE")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("MAX_REPAIR_CYCLES=0" in error for error in errors))

    def test_repair_retry_requires_in_progress_failing_step_and_marker(self):
        packet = build_packet(retry="YES", failing_step="run 12345678 / job 23456789 / step Analyze failed", state="IN_PROGRESS")
        errors = validate(status(build="IN_PROGRESS — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertEqual(errors, [])

    def test_ready_task_cannot_enable_retry(self):
        packet = build_packet(retry="YES", failing_step="step failed", state="READY_FOR_BUILD_COMMAND")
        errors = validate(status(build="READY_FOR_BUILD_COMMAND — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("retries require IN_PROGRESS" in error for error in errors))

    def test_source_validation_must_match_exact_source_sha(self):
        packet = build_packet().replace(f"Source Validation exact SHA: {SHA}", "Source Validation exact SHA: " + "c" * 40)
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("must equal Exact source SHA" in error for error in errors))

    def test_retired_alias_is_not_an_active_slot(self):
        bad = status() + "| APP_EXECUTION_TASK | READY_FOR_EXECUTION — stale |\n"
        errors = validate(bad, none_packets(), STARTERS)
        self.assertTrue(any("Retired task alias" in error for error in errors))


    def test_active_status_row_state_must_match_packet_state(self):
        errors = validate(
            status(build="READY_FOR_BUILD_COMMAND — JE-APP-DEBUG-BUILD-001"),
            build_packet(state="IN_PROGRESS"),
            STARTERS,
        )
        self.assertTrue(any("does not match packet state" in error for error in errors))

    def test_dec_brain_024_signed_release_accepts_explicit_unbounded_repair(self):
        packet = build_packet(
            task_id="JE-APP-REPAIR-TO-RELEASE-001",
            cycles="UNBOUNDED",
            state="READY_FOR_BUILD_COMMAND",
            marker="JE-APP-REPAIR-TO-RELEASE-001-REPAIR",
            build_mode="SIGNED_GITHUB_RELEASE",
            repair_mode="CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
            owner_authorization="DEC-BRAIN-024",
            cycles_used="0",
        )
        errors = validate(
            status(build="READY_FOR_BUILD_COMMAND — JE-APP-REPAIR-TO-RELEASE-001"),
            packet,
            STARTERS,
        )
        self.assertEqual(errors, [])

    def test_unbounded_debug_task_is_rejected(self):
        packet = build_packet(cycles="UNBOUNDED")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("UNBOUNDED repair requires" in error for error in errors))

    def test_unbounded_requires_dec_brain_024_authorization(self):
        packet = build_packet(
            task_id="JE-APP-REPAIR-TO-RELEASE-001",
            cycles="UNBOUNDED",
            state="READY_FOR_BUILD_COMMAND",
            marker="JE-APP-REPAIR-TO-RELEASE-001-REPAIR",
            build_mode="SIGNED_GITHUB_RELEASE",
            repair_mode="CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
            owner_authorization="DEC-BRAIN-023",
            cycles_used="0",
        )
        errors = validate(
            status(build="READY_FOR_BUILD_COMMAND — JE-APP-REPAIR-TO-RELEASE-001"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("UNBOUNDED repair requires" in error for error in errors))

    def test_run_only_task_rejects_unbounded_cycles(self):
        packet = build_packet(
            write_objective="NONE", write_scope="NONE", cycles="UNBOUNDED",
            marker="NONE", retry="NO", failing_step="NONE",
        )
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("UNBOUNDED repair requires" in error for error in errors))
        self.assertTrue(any("MAX_REPAIR_CYCLES=0" in error for error in errors))

    def test_continuous_repair_counter_must_be_non_negative(self):
        packet = build_packet(
            task_id="JE-APP-REPAIR-TO-RELEASE-001",
            cycles="UNBOUNDED",
            state="READY_FOR_BUILD_COMMAND",
            marker="JE-APP-REPAIR-TO-RELEASE-001-REPAIR",
            build_mode="SIGNED_GITHUB_RELEASE",
            repair_mode="CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
            owner_authorization="DEC-BRAIN-024",
            cycles_used="-1",
        )
        errors = validate(
            status(build="READY_FOR_BUILD_COMMAND — JE-APP-REPAIR-TO-RELEASE-001"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("non-negative integer" in error for error in errors))

    def test_continuous_repair_retry_requires_positive_counter(self):
        packet = build_packet(
            task_id="JE-APP-REPAIR-TO-RELEASE-001",
            cycles="UNBOUNDED",
            retry="YES",
            failing_step="47700000000 / 146000000000 / Build latest release APK",
            state="IN_PROGRESS",
            marker="JE-APP-REPAIR-TO-RELEASE-001-REPAIR",
            build_mode="SIGNED_GITHUB_RELEASE",
            repair_mode="CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
            owner_authorization="DEC-BRAIN-024",
            cycles_used="0",
        )
        errors = validate(
            status(build="IN_PROGRESS — JE-APP-REPAIR-TO-RELEASE-001"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("greater than zero" in error for error in errors))

    def test_unbounded_signed_release_requires_non_empty_scope(self):
        packet = build_packet(
            task_id="JE-APP-REPAIR-TO-RELEASE-001",
            write_objective="REPAIR_APP_BUILD_OR_QC_FAILURES",
            write_scope="NONE",
            cycles="UNBOUNDED",
            state="READY_FOR_BUILD_COMMAND",
            marker="JE-APP-REPAIR-TO-RELEASE-001-REPAIR",
            build_mode="SIGNED_GITHUB_RELEASE",
            repair_mode="CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
            owner_authorization="DEC-BRAIN-024",
            cycles_used="0",
        )
        errors = validate(
            status(build="READY_FOR_BUILD_COMMAND — JE-APP-REPAIR-TO-RELEASE-001"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("non-empty WRITE_SCOPE" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
