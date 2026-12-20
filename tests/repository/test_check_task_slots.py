from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from check_task_slots import APP_REPAIR_DOMAIN_V2_TOKEN, app_repair_domain_v2_classify, validate

SHA = "a" * 40
TREE = "b" * 40
RUNS = "47096590590 / 144219080147 / SUCCESS"
DOC_RUNS = RUNS
ALLOWED = (
    "MODIFY app/lib/main.dart; "
    "MODIFY app/test/widget_test.dart; "
    "MODIFY app/android/app/build.gradle"
)
TASK_ID = "JE-APP-REPAIR-TO-RELEASE-001"
TICK = chr(96)


def status(
    code: str = "NONE — no active Code Full task.",
    build: str = "NONE — no Child Build App task.",
) -> str:
    if build != "NONE" and not build.startswith("NONE"):
        state, value = build.split(" — ", 1)
        task_id = value.split(";", 1)[0].strip().strip(TICK)
        build = f"{state} — {TICK}{task_id}{TICK}"
    return f"| CODE_WORK_PACKAGE | {code} |\n| BUILD_APP_TASK | {build} |\n"


def none_packets(include_code: bool = True, include_build: bool = True) -> str:
    packets: list[str] = ["<!-- ACTIVE_CHECKPOINT_START -->"]
    if include_code:
        packets.extend(["### CODE_WORK_PACKAGE — NONE", f"- Status: {TICK}NONE{TICK}"])
    if include_build:
        packets.extend(["### BUILD_APP_TASK — NONE", f"- Status: {TICK}NONE{TICK}"])
    packets.append("<!-- ACTIVE_CHECKPOINT_END -->")
    return "\n".join(packets) + "\n"


def build_packet(
    task_id: str = "JE-APP-DEBUG-BUILD-001",
    write_objective: str = "Repair the observed App compile failure only.",
    write_scope: str = ALLOWED,
    cycles: str = "3",
    retry: str = "NO",
    failing_step: str = "NONE",
    state: str = "DRAFT",
    marker: str | None = None,
    build_mode: str = "",
    repair_mode: str = "",
    owner_authorization: str = "",
    cycles_used: str = "",
    domain_activation_state: str = "",
    source_sha: str = SHA,
    validation_sha: str = SHA,
    validation: str = RUNS,
    doc_validation_sha: str = SHA,
    doc_validation: str = DOC_RUNS,
    repair_base: str = SHA,
) -> str:
    marker = marker or f"{task_id}-REPAIR"
    extra = ""
    if build_mode:
        extra += f"- Build mode: {build_mode}\n"
    if repair_mode:
        extra += f"- Repair mode: {repair_mode}\n"
    if owner_authorization:
        extra += f"- Owner authorization: {owner_authorization}\n"
    if cycles_used != "":
        extra += f"- REPAIR_CYCLES_USED: {cycles_used}\n"
    if domain_activation_state:
        extra += f"- Repair domain activation state: {domain_activation_state}\n"
    return f"""<!-- ACTIVE_CHECKPOINT_START -->
### CODE_WORK_PACKAGE — NONE
- Status: {TICK}NONE{TICK}
### BUILD_APP_TASK — {task_id}
- Status: {state}
- Exact source SHA: {source_sha}
- Exact recursive source tree SHA: {TREE}
- Source Validation run/job/result: {validation}
- Source Validation exact SHA: {validation_sha}
- Documentation Validation run/job/result: {doc_validation}
- Documentation Validation exact SHA: {doc_validation_sha}
- REPAIR_BASE_SHA: {repair_base}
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
~~~
## 2. Eksekusi Code Full!
~~~text
Eksekusi Code Full!
~~~
## 3. Eksekusi Build App!
~~~text
Eksekusi Build App!
~~~
"""


def continuous_packet(**overrides: str) -> str:
    values = {
        "task_id": TASK_ID,
        "write_objective": "Repair observed App build or QC failures only.",
        "write_scope": ALLOWED,
        "cycles": "UNBOUNDED",
        "retry": "NO",
        "failing_step": "NONE",
        "state": "READY_FOR_BUILD_COMMAND",
        "build_mode": "SIGNED_GITHUB_RELEASE",
        "repair_mode": "CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
        "owner_authorization": "DEC-BRAIN-024",
        "cycles_used": "0",
        "domain_activation_state": "ACTIVE",
    }
    values.update(overrides)
    return build_packet(**values)


def insert_before_end(packet: str, addition: str) -> str:
    return packet.replace("<!-- ACTIVE_CHECKPOINT_END -->", addition + "\n<!-- ACTIVE_CHECKPOINT_END -->")


class TaskSlotContractTests(unittest.TestCase):
    def test_none_slots_require_explicit_placeholders(self):
        self.assertEqual(validate(status(), none_packets(), STARTERS), [])

    def test_missing_none_placeholder_is_rejected(self):
        errors = validate(status(), none_packets(include_build=False), STARTERS)
        self.assertTrue(any("BUILD_APP_TASK: NONE requires exactly one" in error for error in errors))

    def test_duplicate_none_placeholder_is_rejected(self):
        checkpoint = insert_before_end(none_packets(), "### BUILD_APP_TASK — NONE\n- Status: " + TICK + "NONE" + TICK)
        errors = validate(status(), checkpoint, STARTERS)
        self.assertTrue(any("exactly one" in error for error in errors))

    def test_missing_code_placeholder_is_rejected(self):
        errors = validate(status(), none_packets(include_code=False), STARTERS)
        self.assertTrue(any("CODE_WORK_PACKAGE: NONE requires exactly one" in error for error in errors))

    def test_three_child_starters_with_retired_validator_token_are_accepted(self):
        for role in ("Diskusi!", "Eksekusi Code Full!", "Eksekusi Build App!"):
            self.assertIn(role, STARTERS)
        self.assertEqual(validate(status(), none_packets(), STARTERS), [])

    def test_starter_with_added_prefix_is_rejected(self):
        starters = STARTERS.replace(
            "~~~text\\nDiskusi!\\n~~~",
            "~~~text\\n@Thinking Diskusi!\\n~~~",
            1,
        )
        errors = validate(status(), none_packets(), starters)
        self.assertTrue(any("exact bare command Diskusi!" in error for error in errors))

    def test_retired_perbaiki_starter_is_rejected(self):
        retired = STARTERS + "## 4. Perbaiki! — RETIRED\n~~~text\nPerbaiki!\n~~~\n"
        errors = validate(status(), none_packets(), retired)
        self.assertTrue(any("Exactly three active role starter blocks" in error for error in errors))
        self.assertTrue(any("Retired Perbaiki!" in error for error in errors))

    def test_draft_task_requires_exact_provenance_and_write_scope(self):
        errors = validate(
            status(build="DRAFT — JE-APP-DEBUG-BUILD-001"),
            build_packet(),
            STARTERS,
        )
        self.assertEqual(errors, [])

    def test_missing_write_scope_is_rejected(self):
        packet = build_packet().replace(f"- WRITE_SCOPE: {ALLOWED}\n", "")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("missing WRITE_SCOPE:" in error for error in errors))

    def test_duplicate_required_field_is_rejected(self):
        packet = insert_before_end(
            build_packet(),
            "- Source Validation exact SHA: " + SHA,
        )
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("expected exactly one Source Validation exact SHA" in error for error in errors))

    def test_malformed_source_validation_provenance_is_rejected(self):
        packet = build_packet(validation="run unknown / job 144219080147 / SUCCESS")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("numeric run ID, job ID and SUCCESS" in error for error in errors))

    def test_documentation_validation_is_bound_to_the_original_repair_base(self):
        packet = build_packet(doc_validation_sha="c" * 40)
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("historical finite-scope Documentation Validation exact SHA must equal REPAIR_BASE_SHA" in error for error in errors))

    def test_continuous_release_uses_one_unified_validation_run_and_source_sha(self):
        packet = continuous_packet(doc_validation="47796264957 / 146550815841 / SUCCESS")
        errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("same unified validation run/job" in error for error in errors))

    def test_continuous_release_documentation_sha_matches_current_source_not_base(self):
        packet = continuous_packet(
            source_sha="c" * 40,
            validation_sha="c" * 40,
            doc_validation_sha=SHA,
        )
        errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("Documentation Validation exact SHA must equal the current Exact source SHA" in error for error in errors))

    def test_legacy_repair_allowlist_is_rejected(self):
        packet = insert_before_end(
            build_packet(),
            "- REPAIR_ALLOWLIST: MODIFY app/lib/old.dart",
        )
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("legacy REPAIR_ALLOWLIST is retired" in error for error in errors))

    def test_firmware_repair_path_is_rejected(self):
        packet = build_packet(write_scope="MODIFY firmware/sketches/main.ino")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("prohibited high-impact or dependency path" in error for error in errors))

    def test_build_app_scope_accepts_only_app_source_tests_and_approved_android_build_files(self):
        allowed_paths = (
            "app/lib/main.dart",
            "app/test/support/source_contract_helpers.dart",
            "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt",
            "app/android/app/src/test/kotlin/com/horizontalzzz/jexfyz/MainActivityTest.kt",
            "app/android/app/build.gradle",
            "app/android/build.gradle",
            "app/android/settings.gradle",
            "app/android/gradle.properties",
            "app/android/app/proguard-rules.pro",
        )
        for path in allowed_paths:
            with self.subTest(path=path):
                packet = build_packet(write_scope=f"MODIFY {path}")
                errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
                self.assertEqual(errors, [])

    def test_build_app_scope_rejects_docs_workflows_repository_tools_and_manifest(self):
        forbidden_paths = (
            "docs/validation/APP_BUILD_NOTES.md",
            ".github/workflows/jexfyz-app-validation.yml",
            "tests/repository/test_je_app_workflow_contract.py",
            "scripts/check_task_slots.py",
            "app/android/app/src/main/AndroidManifest.xml",
        )
        for path in forbidden_paths:
            with self.subTest(path=path):
                packet = build_packet(write_scope=f"MODIFY {path}")
                errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
                self.assertTrue(
                    any("outside the approved App repair envelope" in error for error in errors),
                    errors,
                )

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

    def test_wildcard_parent_traversal_and_duplicate_scope_are_rejected(self):
        for scope in ("MODIFY app/lib/*.dart", "MODIFY ../outside.dart", ALLOWED + "; " + ALLOWED.split(";")[0]):
            with self.subTest(scope=scope):
                packet = build_packet(write_scope=scope)
                errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
                self.assertTrue(errors)

    def test_run_only_task_requires_no_write_objective_scope_or_retries(self):
        packet = build_packet(
            write_objective="NONE",
            write_scope="NONE",
            cycles="0",
            marker="NONE",
            retry="NO",
            failing_step="NONE",
        )
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertEqual(errors, [])

    def test_run_only_task_with_repair_cycles_is_rejected(self):
        packet = build_packet(write_objective="NONE", write_scope="NONE", cycles="3", marker="NONE")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("MAX_REPAIR_CYCLES=0" in error for error in errors))

    def test_run_only_task_rejects_unbounded_cycles(self):
        packet = continuous_packet(write_objective="NONE", write_scope="NONE", marker="NONE")
        errors = validate(status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"), packet, STARTERS)
        self.assertTrue(any("non-empty WRITE_SCOPE" in error for error in errors))
        self.assertTrue(any("UNBOUNDED" in error for error in errors))

    def test_repair_retry_requires_in_progress_run_job_and_step(self):
        packet = build_packet(
            retry="YES",
            failing_step="47700000000 / 146000000000 / Compile App failed",
            state="IN_PROGRESS",
        )
        errors = validate(status(build="IN_PROGRESS — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertEqual(errors, [])

    def test_retry_without_concrete_run_job_step_is_rejected(self):
        packet = build_packet(retry="YES", failing_step="App build failed", state="IN_PROGRESS")
        errors = validate(status(build="IN_PROGRESS — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("concrete numeric run ID, job ID and failing step" in error for error in errors))

    def test_ready_task_cannot_enable_retry(self):
        packet = build_packet(
            retry="YES",
            failing_step="47700000000 / 146000000000 / Analyze",
            state="READY_FOR_BUILD_COMMAND",
        )
        errors = validate(status(build="READY_FOR_BUILD_COMMAND — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("retries require IN_PROGRESS" in error for error in errors))

    def test_source_validation_must_match_exact_source_sha(self):
        packet = build_packet(validation_sha="c" * 40)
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
        errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            continuous_packet(write_scope=APP_REPAIR_DOMAIN_V2_TOKEN),
            STARTERS,
        )
        self.assertEqual(errors, [])

    def test_unbounded_debug_task_is_rejected(self):
        packet = build_packet(cycles="UNBOUNDED")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("UNBOUNDED repair requires" in error for error in errors))

    def test_unbounded_requires_exact_dec_brain_024_authorization(self):
        packet = continuous_packet(owner_authorization="DEC-BRAIN-023")
        errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("unsupported signed Release mode" in error for error in errors))
        self.assertTrue(any("UNBOUNDED repair requires" in error for error in errors))

    def test_partial_signed_release_mode_fields_are_rejected(self):
        packet = continuous_packet().replace("- Owner authorization: DEC-BRAIN-024\n", "")
        errors = validate(status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"), packet, STARTERS)
        self.assertTrue(any("together" in error for error in errors))

    def test_continuous_repair_counter_must_be_non_negative(self):
        packet = continuous_packet(cycles_used="-1")
        errors = validate(status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"), packet, STARTERS)
        self.assertTrue(any("non-negative integer" in error for error in errors))

    def test_continuous_repair_retry_requires_positive_counter(self):
        packet = continuous_packet(
            retry="YES",
            failing_step="47700000000 / 146000000000 / Build latest release APK",
            state="IN_PROGRESS",
            cycles_used="0",
        )
        errors = validate(status(build=f"IN_PROGRESS — {TASK_ID}"), packet, STARTERS)
        self.assertTrue(any("greater than zero" in error for error in errors))

    def test_unbounded_signed_release_requires_non_empty_scope(self):
        packet = continuous_packet(write_scope="NONE")
        errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            packet,
            STARTERS,
        )
        self.assertTrue(any("non-empty WRITE_SCOPE" in error for error in errors))

    def test_continuous_mode_rejects_non_dispatchable_states(self):
        packet = continuous_packet(state="DRAFT")
        errors = validate(status(build=f"DRAFT — {TASK_ID}"), packet, STARTERS)
        self.assertTrue(any("must be READY_FOR_BUILD_COMMAND or IN_PROGRESS" in error for error in errors))

    def test_finite_repair_counter_cannot_exceed_declared_cap(self):
        packet = build_packet(cycles="2", cycles_used="3")
        errors = validate(status(build="DRAFT — JE-APP-DEBUG-BUILD-001"), packet, STARTERS)
        self.assertTrue(any("cannot exceed MAX_REPAIR_CYCLES" in error for error in errors))


    def test_build_app_template_declares_one_implementation_commit_repair_counter(self):
        template_path = Path(__file__).resolve().parents[2] / "docs" / "templates" / "BUILD_APP_TASK_TEMPLATE.md"
        template = template_path.read_text(encoding="utf-8")
        declarations = re.findall(r"(?m)^- .REPAIR_CYCLES_USED.:.*$", template)
        self.assertEqual(1, len(declarations))
        declaration = declarations[0]
        for required in (
            "increment exactly once",
            "implementation repair commits",
            "REPAIR_BASE_SHA..Exact source SHA",
            "Metadata-only task/status commits",
            "failed attempts without an implementation repair commit are excluded",
        ):
            self.assertIn(required, declaration)


    def test_dec_brain_024_signed_release_accepts_app_repair_domain_v2(self):
        packet = continuous_packet(write_scope=APP_REPAIR_DOMAIN_V2_TOKEN)
        errors = validate(status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"), packet, STARTERS)
        self.assertEqual(errors, [])

    def test_signed_release_task_keeps_legacy_scope_only_while_v2_is_pending(self):
        pending = continuous_packet(
            write_scope=ALLOWED,
            domain_activation_state="PENDING",
        )
        pending_errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            pending,
            STARTERS,
        )
        self.assertEqual([], pending_errors)

        missing_state = continuous_packet(write_scope=ALLOWED, domain_activation_state="")
        missing_errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            missing_state,
            STARTERS,
        )
        self.assertTrue(
            any("Repair domain activation state=PENDING" in error for error in missing_errors),
            missing_errors,
        )

        active_legacy = continuous_packet(
            write_scope=ALLOWED,
            domain_activation_state="ACTIVE",
        )
        active_errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            active_legacy,
            STARTERS,
        )
        self.assertTrue(
            any("Repair domain activation state=PENDING" in error for error in active_errors),
            active_errors,
        )

    def test_v2_domain_cannot_be_used_before_explicit_activation(self):
        pending_v2 = continuous_packet(
            write_scope=APP_REPAIR_DOMAIN_V2_TOKEN,
            domain_activation_state="PENDING",
        )
        errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            pending_v2,
            STARTERS,
        )
        self.assertTrue(
            any("requires Repair domain activation state=ACTIVE" in error for error in errors),
            errors,
        )

    def test_app_repair_domain_v2_is_rejected_for_debug_finite_and_run_only_tasks(self):
        debug_packet = build_packet(write_scope=APP_REPAIR_DOMAIN_V2_TOKEN)
        debug_errors = validate(
            status(build="DRAFT — JE-APP-DEBUG-BUILD-001"),
            debug_packet,
            STARTERS,
        )
        self.assertTrue(
            any("APP_REPAIR_DOMAIN_V2 is permitted only" in error for error in debug_errors),
            debug_errors,
        )

        run_only_packet = build_packet(
            task_id=TASK_ID,
            write_objective="NONE",
            write_scope=APP_REPAIR_DOMAIN_V2_TOKEN,
            cycles="0",
            retry="NO",
            failing_step="NONE",
            state="READY_FOR_BUILD_COMMAND",
            marker=f"{TASK_ID}-REPAIR",
        )
        run_only_errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            run_only_packet,
            STARTERS,
        )
        self.assertTrue(
            any("APP_REPAIR_DOMAIN_V2 is permitted only" in error for error in run_only_errors),
            run_only_errors,
        )

        finite_signed_packet = build_packet(
            task_id=TASK_ID,
            write_objective="Repair observed App build failures only.",
            write_scope=APP_REPAIR_DOMAIN_V2_TOKEN,
            cycles="3",
            retry="NO",
            failing_step="NONE",
            state="READY_FOR_BUILD_COMMAND",
            marker=f"{TASK_ID}-REPAIR",
            build_mode="SIGNED_GITHUB_RELEASE",
            repair_mode="CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
            owner_authorization="DEC-BRAIN-024",
            cycles_used="0",
        )
        finite_errors = validate(
            status(build=f"READY_FOR_BUILD_COMMAND — {TASK_ID}"),
            finite_signed_packet,
            STARTERS,
        )
        self.assertTrue(
            any("APP_REPAIR_DOMAIN_V2 is permitted only" in error for error in finite_errors)
            or any("MAX_REPAIR_CYCLES=UNBOUNDED" in error for error in finite_errors),
            finite_errors,
        )

    def test_app_repair_domain_v2_has_fixed_allowed_implementation_and_metadata_classes(self):
        allowed = {
            "app/lib/connection_sheet.dart": ("MODIFY", "implementation"),
            "app/test/app_bootstrap_test.dart": ("ADD", "implementation"),
            "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt": ("MODIFY", "implementation"),
            "app/android/app/src/test/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorServiceTest.kt": ("ADD", "implementation"),
            "app/android/app/build.gradle": ("MODIFY", "implementation"),
            "app/android/gradle/wrapper/gradle-wrapper.properties": ("MODIFY", "implementation"),
            "app/pubspec.yaml": ("MODIFY", "implementation"),
            "app/pubspec.lock": ("MODIFY", "implementation"),
            ".github/workflows/jexfyz-app-build-trigger.yml": ("MODIFY", "implementation"),
            ".github/workflows/jexfyz-app-validation.yml": ("MODIFY", "implementation"),
            "scripts/check_task_slots.py": ("MODIFY", "implementation"),
            "tests/repository/test_je_app_workflow_contract.py": ("MODIFY", "implementation"),
            "docs/templates/BUILD_APP_TASK_TEMPLATE.md": ("MODIFY", "implementation"),
            "docs/validation/APP_BUILD_NOTES.md": ("MODIFY", "implementation"),
            "brain/operations/CHAT_TRANSFER.md": ("MODIFY", "metadata"),
            "brain/operations/00_WORK_STATUS.md": ("MODIFY", "metadata"),
        }
        for path, (operation, expected_class) in allowed.items():
            with self.subTest(path=path, operation=operation):
                self.assertEqual(expected_class, app_repair_domain_v2_classify(path, operation))

    def test_app_repair_domain_v2_rejects_protected_and_unrelated_paths_or_operations(self):
        rejected = (
            ("MODIFY", "README.md"),
            ("MODIFY", "docs/safety/OTA_PROTECTION.md"),
            ("MODIFY", "firmware/sketches/JEXFYZ-V7.2/JEXFYZ-V7.2.ino"),
            ("MODIFY", "hardware/pinout/README.md"),
            ("MODIFY", "app/assets/jexfyzcooler.png"),
            ("MODIFY", "app/android/app/src/main/AndroidManifest.xml"),
            ("MODIFY", "app/android/app/google-services.json"),
            ("MODIFY", "app/lib/main.dart"),
            ("MODIFY", "app/lib/app_security.dart"),
            ("MODIFY", "app/lib/ota_transport.dart"),
            ("MODIFY", "app/lib/firmware_state.dart"),
            ("MODIFY", "app/lib/ble_identity_store.dart"),
            ("MODIFY", "app/lib/ble_session_controller.dart"),
            ("MODIFY", "app/lib/bluetooth_connection_manager.dart"),
            ("MODIFY", "app/lib/permission_gate.dart"),
            ("MODIFY", "app/test/p1_new_contract_test.dart"),
            ("MODIFY", "app/test/ota_transport_test.dart"),
            ("MODIFY", "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/BleIdentityStore.kt"),
            ("MODIFY", "app/lib/p1_command_contract.dart"),
            ("MODIFY", "app/test/p1_command_contract_test.dart"),
            ("MODIFY", "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt"),
            ("MODIFY", ".github/workflows/jexfyz-app-debug-build.yml"),
            ("MODIFY", ".github/workflows/unrelated.yml"),
            ("MODIFY", "app/android/app/src/main/res/drawable/icon.png"),
            ("MODIFY", "app/android/app/signing/release.jks"),
            ("MODIFY", ".env.production"),
            ("MODIFY", "secrets/release.pem"),
            ("DELETE", "app/lib/connection_sheet.dart"),
            ("DELETE", "brain/operations/CHAT_TRANSFER.md"),
            ("MODIFY", "../outside.dart"),
            ("MODIFY", "app/lib/../firmware/main.ino"),
        )
        for operation, path in rejected:
            with self.subTest(operation=operation, path=path):
                self.assertIsNone(app_repair_domain_v2_classify(path, operation))


    def test_live_repository_task_slots_match_the_active_packet_and_scope_contract(self):
        root = Path(__file__).resolve().parents[2]
        errors = validate(
            (root / "brain" / "operations" / "00_WORK_STATUS.md").read_text(encoding="utf-8"),
            (root / "brain" / "operations" / "CHAT_TRANSFER.md").read_text(encoding="utf-8"),
            (root / "brain" / "operations" / "CHAT_TRANSFER_PROMPTS.md").read_text(encoding="utf-8"),
        )
        self.assertEqual([], errors)


if __name__ == "__main__":
    unittest.main()
