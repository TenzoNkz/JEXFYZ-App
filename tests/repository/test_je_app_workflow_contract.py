from pathlib import Path
import os
import unittest
import re
import subprocess
import tempfile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from check_task_slots import app_repair_domain_v2_classify as python_app_repair_domain_v2_classify

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-build-trigger.yml"
DEBUG_WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-debug-build.yml"
VALIDATION_WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-validation.yml"


class IssueTriggeredBuildWorkflowContractTests(unittest.TestCase):
    def test_signed_release_workflow_has_valid_yaml_syntax(self):
        """Parse the actual workflow file so GitHub's zero-job config failure cannot recur."""
        result = subprocess.run(
            [
                "ruby",
                "-e",
                "require 'yaml'; YAML.parse_file(ARGV.fetch(0)); puts 'YAML syntax parsed'",
                str(WORKFLOW),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, result.returncode, result.stderr + result.stdout)
        self.assertIn("YAML syntax parsed", result.stdout)

    def test_flutter_commands_run_from_app_root(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn(
            "    defaults:\n      run:\n        working-directory: app",
            content,
        )

    def test_android_only_steps_use_app_android(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("working-directory: app/android", content)
        self.assertNotIn("working-directory: android", content)

    def test_release_pipeline_runs_only_after_successful_owner_validation(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("workflow_run:", content)
        self.assertIn("JE X FYZ — Validation Only", content)
        self.assertIn("github.event.workflow_run.actor.login == github.repository_owner", content)
        self.assertIn("github.event.workflow_run.conclusion == 'success'", content)
        self.assertIn("permissions: {}", content)
        self.assertIn("contents: write", content)


    def test_signed_release_uses_workflow_run_and_no_manual_issue(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        trigger_block = content.split("on:" + chr(10), 1)[1].split(chr(10) + "permissions:", 1)[0]
        self.assertIn("workflow_run:", trigger_block)
        self.assertIn("JE X FYZ — Validation Only", trigger_block)
        self.assertIn("      - completed", trigger_block)
        self.assertIn("      - main", trigger_block)
        self.assertNotIn("  issues:", trigger_block)
        self.assertNotIn("  workflow_dispatch:", trigger_block)
        preflight = content.split("  preflight:" + chr(10), 1)[1].split(chr(10) + "  build:" + chr(10), 1)[0]
        for required in (
            "VALIDATION_RUN_ID:",
            "VALIDATION_SHA:",
            "VALIDATION_CONCLUSION:",
            "VALIDATION_ACTOR:",
            'test "$VALIDATION_SHA" = "$expected_sha"',
            'python3 scripts/check_task_slots.py',
            "git diff-tree --no-commit-id --name-only -r",
            "brain/operations/CHAT_TRANSFER.md",
            "brain/operations/00_WORK_STATUS.md",
            "workflow_run_url=",
            "Flutter quality checks (non-publishing)",
        ):
            self.assertIn(required, preflight)
        self.assertNotIn("ISSUE_BODY", preflight)
        self.assertNotIn("EXPECTED_SOURCE_SHA", preflight)
        self.assertNotIn("parse_issue_trigger", preflight)

    def test_release_repair_scope_allows_only_the_active_status_and_checkpoint_records(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        parser_match = re.search(
            r"(?ms)^          is_execution_record_change\(\) \{\n.*?^          \}\n",
            content,
        )
        self.assertIsNotNone(parser_match, "Signed Release preflight must define the exact metadata allowlist.")
        parser_source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in parser_match.group(0).splitlines()
        )
        command = (
            "set -euo pipefail\n"
            + parser_source
            + '\nis_execution_record_change "$1" "$2"'
        )
        for path in ("brain/operations/CHAT_TRANSFER.md", "brain/operations/00_WORK_STATUS.md"):
            result = subprocess.run(
                ["bash", "-c", command, "release-metadata-allowlist-test", "MODIFY", path],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr)
        for operation, path in (
            ("ADD", "brain/operations/CHAT_TRANSFER.md"),
            ("DELETE", "brain/operations/00_WORK_STATUS.md"),
            ("MODIFY", "docs/validation/APP_BUILD_NOTES.md"),
            ("MODIFY", "README.md"),
            ("MODIFY", "brain/operations/OTHER.md"),
            ("MODIFY", "app/lib/main.dart"),
            ("MODIFY", ".github/workflows/jexfyz-app-build-trigger.yml"),
        ):
            result = subprocess.run(
                ["bash", "-c", command, "release-metadata-allowlist-test", operation, path],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(0, result.returncode, path)
        self.assertIn('git diff --name-status "$source_sha" "$expected_sha"', content)
        self.assertIn('if [ "$change" != "M" ] || ! is_execution_record_change "MODIFY" "$path"; then', content)
        self.assertIn(
            'if [ "$matched" -ne 1 ] && is_execution_record_change "$operation" "$path"; then',
            content,
        )


    def _run_signed_release_status_row_parser(self, status: str, expected_task_id: str):
        """Execute the signed workflow's actual Bash status-row parser."""
        workflow = WORKFLOW.read_text(encoding="utf-8")
        match = re.search(
            r"(?ms)^          parse_build_app_task_row\(\) \{\n.*?^          \}\n",
            workflow,
        )
        self.assertIsNotNone(match, "Signed workflow must define the tested status-row parser.")
        source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in match.group(0).splitlines()
        )
        with tempfile.TemporaryDirectory() as directory:
            status_path = Path(directory) / "status.md"
            status_path.write_text(status, encoding="utf-8")
            command = (
                "set -euo pipefail\n"
                + source
                + '\nparse_build_app_task_row "$1" "$2"'
            )
            return subprocess.run(
                ["bash", "-c", command, "signed-status-row-parser-test", str(status_path), expected_task_id],
                capture_output=True,
                text=True,
                check=False,
            )

    def _run_app_repair_domain_v2_workflow_classifier(self, operation: str, path: str):
        """Execute the signed workflow's actual Bash V2 allow/deny classifier."""
        workflow = WORKFLOW.read_text(encoding="utf-8")
        match = re.search(
            r"(?ms)^          app_repair_domain_v2_classify\(\) \{\n.*?^          \}\n",
            workflow,
        )
        self.assertIsNotNone(match, "Signed workflow must define its V2 path classifier.")
        source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in match.group(0).splitlines()
        )
        command = (
            "set -euo pipefail\n"
            + source
            + '\napp_repair_domain_v2_classify "$1" "$2"'
        )
        return subprocess.run(
            ["bash", "-c", command, "v2-domain-classifier-test", operation, path],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_signed_release_status_parser_accepts_ready_and_in_progress_rows_with_exact_backtick_byte(self):
        task_id = "JE-APP-REPAIR-TO-RELEASE-001"
        tick = chr(96)
        workflow = WORKFLOW.read_text(encoding="utf-8")
        match = re.search(
            r"(?ms)^          parse_build_app_task_row\(\) \{\n(.*?)^          \}\n",
            workflow,
        )
        self.assertIsNotNone(match)
        parser_source = match.group(1)
        self.assertIn("printf -v markdown_tick", parser_source)
        self.assertIn("slot_pattern=", parser_source)

        ready = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            + tick + task_id + tick
            + "; signed Release, continuous repair |\n"
        )
        result = self._run_signed_release_status_row_parser(ready, task_id)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(["READY_FOR_BUILD_COMMAND", task_id], result.stdout.splitlines())

        in_progress = (
            "| BUILD_APP_TASK | IN_PROGRESS — "
            + tick + task_id + tick + " |\n"
        )
        result = self._run_signed_release_status_row_parser(in_progress, task_id)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(["IN_PROGRESS", task_id], result.stdout.splitlines())

    def test_signed_release_status_parser_rejects_wrong_and_prefix_colliding_ids(self):
        expected = "JE-APP-REPAIR-TO-RELEASE-001"
        tick = chr(96)
        for supplied in ("JE-APP-REPAIR-TO-RELEASE-002", expected + "-EXTRA"):
            with self.subTest(supplied=supplied):
                row = (
                    "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
                    + tick + supplied + tick + " |\n"
                )
                result = self._run_signed_release_status_row_parser(row, expected)
                self.assertNotEqual(0, result.returncode)
                self.assertIn("task ID mismatch", result.stderr)

    def test_signed_release_status_parser_rejects_missing_duplicate_invalid_and_malformed_rows(self):
        expected = "JE-APP-REPAIR-TO-RELEASE-001"
        tick = chr(96)
        missing = self._run_signed_release_status_row_parser(
            "| CODE_WORK_PACKAGE | NONE |\n", expected
        )
        self.assertNotEqual(0, missing.returncode)
        self.assertIn("found 0", missing.stderr)

        row = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            + tick + expected + tick + " |\n"
        )
        duplicate = self._run_signed_release_status_row_parser(row + row, expected)
        self.assertNotEqual(0, duplicate.returncode)
        self.assertIn("found 2", duplicate.stderr)

        invalid_rows = (
            f"| BUILD_APP_TASK | DRAFT — {tick}{expected}{tick} |\n",
            f"| BUILD_APP_TASK | NONE — {tick}{expected}{tick} |\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {expected} |\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected} |\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected}; missing close |\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected}{tick} ",
        )
        for malformed in invalid_rows:
            with self.subTest(malformed=malformed):
                result = self._run_signed_release_status_row_parser(malformed, expected)
                self.assertNotEqual(0, result.returncode)

    def test_live_signed_release_status_slot_matches_active_task_lifecycle(self):
        root = Path(__file__).resolve().parents[2]
        status_path = root / "brain" / "operations" / "00_WORK_STATUS.md"
        checkpoint_path = root / "brain" / "operations" / "CHAT_TRANSFER.md"
        status_content = status_path.read_text(encoding="utf-8")
        rows = re.findall(
            r"^\|\s*BUILD_APP_TASK\s*\|\s*(.*?)\s*\|$",
            status_content,
            re.MULTILINE,
        )
        self.assertEqual(1, len(rows), "The canonical status must have one Build App row.")
        value = rows[0].strip()
        checkpoint_content = checkpoint_path.read_text(encoding="utf-8")
        active_checkpoint = checkpoint_content.split(
            "<!-- ACTIVE_CHECKPOINT_START -->", 1
        )[-1].split("<!-- ACTIVE_CHECKPOINT_END -->", 1)[0]

        if value == "NONE" or value.startswith("NONE —"):
            placeholders = re.findall(
                r"(?ms)^###\s*BUILD_APP_TASK\s*[—-]\s*NONE\s*\n- Status: \x60NONE\x60\s*$",
                active_checkpoint,
            )
            self.assertEqual(
                1,
                len(placeholders),
                "A completed Release task must leave one explicit NONE placeholder in the active checkpoint.",
            )
            completed_packet_start = checkpoint_content.find(
                "### BUILD_APP_TASK — JE-APP-REPAIR-TO-RELEASE-001"
            )
            self.assertNotEqual(
                -1,
                completed_packet_start,
                "The completed signed Release task must remain in immutable checkpoint history.",
            )
            completed_packet_headings = re.findall(
                r"(?m)^### BUILD_APP_TASK — JE-APP-REPAIR-TO-RELEASE-001(?: — .+)?$",
                checkpoint_content,
            )
            self.assertEqual(
                1,
                len(completed_packet_headings),
                "The completed signed Release packet must remain unique.",
            )
            completed_packet = checkpoint_content[completed_packet_start : completed_packet_start + 8000]
            self.assertRegex(
                completed_packet,
                r"(?m)^- Status: COMPLETED(?:\s+— .+)?$",
                "The historical signed Release task must remain terminally completed.",
            )
            self.assertIn(
                "- Owner authorization: DEC-BRAIN-024",
                completed_packet,
                "The historical Release packet must retain its owner authorization.",
            )
            self.assertIn(
                "- Build mode: SIGNED_GITHUB_RELEASE",
                completed_packet,
                "The completed packet must retain the signed Release mode.",
            )
            self.assertIn(
                "- Repair mode: CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER",
                completed_packet,
                "The historical task must retain its continuous repair mode.",
            )
            self.assertIn(
                "- MAX_REPAIR_CYCLES: UNBOUNDED",
                completed_packet,
                "The historical signed Release packet must preserve its unbounded repair authority.",
            )
            return

        live_row = re.fullmatch(
            r"(READY_FOR_BUILD_COMMAND|IN_PROGRESS)\s+—\s+`([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)`(?:\s*;\s*[^|]+)?",
            value,
        )
        self.assertIsNotNone(live_row, "The live Build App slot must be NONE or a valid active task row.")
        state, task_id = live_row.groups()
        result = self._run_signed_release_status_row_parser(status_content, task_id)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual([state, task_id], result.stdout.splitlines())

    def test_unified_validation_event_api_checks_execute_with_single_shell_continuations(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        lines = content.splitlines()
        start = next(
            (index for index, line in enumerate(lines) if line.strip().startswith("workflow_run_url=")),
            None,
        )
        self.assertIsNotNone(start, "Preflight must build the unified Validation Only workflow-run API URL.")
        end = next(
            (index for index in range(start + 1, len(lines)) if lines[index].strip() == "field() {"),
            None,
        )
        self.assertIsNotNone(end, "Unified workflow-run API checks must finish before task packet parsing.")
        api_lines = lines[start:end]
        continuation_counts = [
            len(line.rstrip()) - len(line.rstrip().rstrip("\\"))
            for line in api_lines
            if line.rstrip().endswith("\\")
        ]
        self.assertGreater(len(continuation_counts), 0)
        self.assertEqual([1] * len(continuation_counts), continuation_counts)

        with tempfile.TemporaryDirectory() as directory:
            temp_root = Path(directory)
            curl_capture = temp_root / "curl-calls.txt"
            jq_capture = temp_root / "jq-calls.txt"
            curl_stub = temp_root / "curl"
            jq_stub = temp_root / "jq"
            curl_stub.write_text(
                "#!/bin/sh\n"
                "printf '%s\\n' CALL \"$@\" >> \"$CURL_CAPTURE\"\n"
                "printf '{}\\n'\n",
                encoding="utf-8",
            )
            jq_stub.write_text(
                "#!/bin/sh\n"
                "printf '%s\\n' CALL >> \"$JQ_CAPTURE\"\n"
                "cat >/dev/null\n",
                encoding="utf-8",
            )
            curl_stub.chmod(0o755)
            jq_stub.chmod(0o755)
            shell_source = "\n".join(
                line[10:] if line.startswith("          ") else line
                for line in api_lines
            )
            script = "\n".join([
                "set -euo pipefail",
                "GITHUB_API_URL=https://api.github.com",
                "GITHUB_REPOSITORY=TenzoNkz/JEXFYZ-App",
                "GITHUB_REPOSITORY_OWNER=TenzoNkz",
                "GH_TOKEN=unit-test-token",
                "VALIDATION_RUN_ID=47868947538",
                "expected_sha=" + ("a" * 40),
                shell_source,
            ])
            result = subprocess.run(
                ["bash", "-c", script],
                capture_output=True,
                text=True,
                check=False,
                env={
                    "PATH": str(temp_root) + ":/usr/bin:/bin",
                    "CURL_CAPTURE": str(curl_capture),
                    "JQ_CAPTURE": str(jq_capture),
                },
            )
            self.assertEqual(0, result.returncode, result.stderr + result.stdout)
            curl_calls = curl_capture.read_text(encoding="utf-8").splitlines()
            jq_calls = jq_capture.read_text(encoding="utf-8").splitlines()
            self.assertEqual(2, curl_calls.count("CALL"))
            self.assertEqual(2, jq_calls.count("CALL"))
            self.assertIn("https://api.github.com/repos/TenzoNkz/JEXFYZ-App/actions/runs/47868947538", curl_calls)
            self.assertIn("https://api.github.com/repos/TenzoNkz/JEXFYZ-App/actions/runs/47868947538/jobs?per_page=100", curl_calls)
            self.assertEqual(2, curl_calls.count("Authorization: Bearer unit-test-token"))
    def test_python_and_signed_workflow_v2_domain_classifiers_have_identical_decisions(self):
        cases = (
            ("MODIFY", "app/lib/connection_sheet.dart"),
            ("ADD", "app/test/new_build_regression_test.dart"),
            ("MODIFY", "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/FloatingMonitorService.kt"),
            ("MODIFY", "app/android/app/build.gradle"),
            ("MODIFY", "app/pubspec.lock"),
            ("MODIFY", ".github/workflows/jexfyz-app-build-trigger.yml"),
            ("MODIFY", ".github/workflows/jexfyz-app-validation.yml"),
            ("MODIFY", "scripts/check_task_slots.py"),
            ("MODIFY", "tests/repository/test_je_app_workflow_contract.py"),
            ("MODIFY", "docs/templates/BUILD_APP_TASK_TEMPLATE.md"),
            ("MODIFY", "docs/validation/APP_BUILD_NOTES.md"),
            ("MODIFY", "brain/operations/CHAT_TRANSFER.md"),
            ("MODIFY", "brain/operations/00_WORK_STATUS.md"),
            ("MODIFY", "README.md"),
            ("MODIFY", "firmware/sketches/main.ino"),
            ("MODIFY", "hardware/pinout/README.md"),
            ("MODIFY", "app/android/app/src/main/AndroidManifest.xml"),
            ("MODIFY", "app/lib/main.dart"),
            ("MODIFY", "app/lib/p1_command_contract.dart"),
            ("MODIFY", "app/assets/jexfyzcooler.png"),
            ("MODIFY", "app/android/app/google-services.json"),
            ("MODIFY", ".github/workflows/jexfyz-app-debug-build.yml"),
            ("MODIFY", "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt"),
            ("MODIFY", "app/lib/ble_session_controller.dart"),
            ("MODIFY", "app/lib/bluetooth_connection_manager.dart"),
            ("MODIFY", "app/lib/permission_gate.dart"),
            ("MODIFY", "app/lib/example.PNG"),
            ("MODIFY", "app/lib/release.pem"),
            ("MODIFY", "app/lib/ota_transport.dart"),
            ("MODIFY", "app/lib/firmware_state.dart"),
            ("MODIFY", "app/lib/ble_identity_store.dart"),
            ("MODIFY", "app/test/p1_new_contract_test.dart"),
            ("MODIFY", "app/test/ota_transport_test.dart"),
            ("MODIFY", "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/BleIdentityStore.kt"),
            ("DELETE", "app/lib/connection_sheet.dart"),
            ("DELETE", "brain/operations/CHAT_TRANSFER.md"),
            ("ADD", "brain/operations/CHAT_TRANSFER.md"),
            ("MODIFY", "app/lib/foo..dart"),
            ("MODIFY", "app/lib/../firmware/main.ino"),
        )
        for operation, path in cases:
            with self.subTest(operation=operation, path=path):
                expected = python_app_repair_domain_v2_classify(path, operation)
                result = self._run_app_repair_domain_v2_workflow_classifier(operation, path)
                if expected is None:
                    self.assertNotEqual(0, result.returncode)
                    self.assertEqual("", result.stdout)
                else:
                    self.assertEqual(0, result.returncode, result.stderr)
                    self.assertEqual([expected], result.stdout.splitlines())

    def test_protected_release_contract_marker_loop_does_not_clobber_task_marker(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        start = workflow.find("verify_protected_release_contract() {")
        self.assertGreaterEqual(start, 0, "Signed workflow must define the protected Release contract verifier.")
        end = workflow.find("\n          }\n", start)
        self.assertGreater(end, start, "Protected Release contract verifier must have a function boundary.")
        function_source = workflow[start:end]
        self.assertRegex(function_source, r"(?m)^            local .*\bmarker\b")
        self.assertIn("for marker in", function_source)
        self.assertIn("APP_RELEASE_PUBLISH_AUTHORITY_V1", function_source)
    def test_v2_domain_is_versioned_frozen_from_repair_base_and_enforced_for_every_repair_commit(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        preflight = workflow.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        self.assertEqual(1, len(re.findall(r"(?m)^jobs:$", workflow)))
        self.assertEqual(1, len(re.findall(r"(?m)^  preflight:$", workflow)))
        self.assertEqual(1, len(re.findall(r"(?m)^  build:$", workflow)))
        self.assertEqual(1, len(re.findall(r"(?m)^  publish:$", workflow)))
        self.assertIn("# APP_REPAIR_DOMAIN_V2_CONTRACT_START", workflow)
        self.assertIn("# APP_REPAIR_DOMAIN_V2_CONTRACT_END", workflow)
        self.assertIn('verify_app_repair_domain_v2_contract "$repair_base"', preflight)
        self.assertIn('verify_protected_release_contract "$repair_base"', preflight)
        self.assertIn("verify_protected_release_contract() {", workflow)
        self.assertIn("extract_protected_yaml_step() {", workflow)
        for protected_marker in (
            "APP_RELEASE_AUTHORITY_V1_START",
            "APP_RELEASE_PREFLIGHT_AUTHORITY_V1_START",
            "APP_RELEASE_BUILD_AUTHORITY_V1_START",
            "APP_RELEASE_PUBLISH_AUTHORITY_V1_START",
        ):
            self.assertIn(protected_marker, workflow)
        for protected_step in (
            "Verify successful unified validation and active task",
            "Prepare production release signing",
            "Build latest release APK",
            "Enforce V1/V2/V3 APK signing",
            "Prepare release APK filename",
            "Verify APK signature",
            "Package corresponding source archive",
            "Publish APK and corresponding source to GitHub Release",
            "Verify downloaded GitHub Release asset",
        ):
            self.assertIn(protected_step, workflow)
        self.assertIn('cmp -s "$base_pins" "$current_pins"', workflow)
        self.assertIn('cmp -s "$base_permissions" "$current_permissions"', workflow)
        self.assertIn('cmp -s "$base_job_names" "$current_job_names"', workflow)
        self.assertIn('cmp -s "$base_step_names" "$current_step_names"', workflow)
        self.assertIn('cmp -s "$base_gradle" "$current_gradle"', workflow)
        self.assertIn('cmp -s "$base_version" "$current_version"', workflow)
        self.assertIn('domain_activation_state="$(field "Repair domain activation state")"', preflight)
        self.assertIn('test "$write_scope" = "APP_REPAIR_DOMAIN_V2"', preflight)
        self.assertIn('test "$domain_activation_state" = "ACTIVE"', preflight)
        self.assertIn('test "$max_cycles" = "UNBOUNDED"', preflight)
        self.assertIn('cmp -s "$base_workflow" "$current_workflow"', preflight)
        self.assertIn('cmp -s "$base_checker" "$current_checker"', preflight)
        self.assertIn('app_repair_domain_v2_classify "$operation" "$path"', preflight)
        self.assertIn('app_repair_domain_v2_classify "$operation" "$changed_path"', preflight)
        self.assertIn("repair_commit_count=$((repair_commit_count + 1))", preflight)
        self.assertIn('test "$repair_commit_count" = "$cycles_used"', preflight)
        self.assertIn('grep -Fxq "$marker" <<< "$commit_message"', preflight)
        self.assertIn('grep -Fxq "JE-BUILD-APP-REPAIR: $task_id" <<< "$commit_message"', preflight)

    def test_protected_release_step_manifest_heredoc_stays_inside_run_block(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        marker = "            done <<'PROTECTED_STEPS'\n"
        self.assertEqual(1, content.count(marker))
        body = content.split(marker, 1)[1]
        end_marker = "\n          PROTECTED_STEPS\n"
        self.assertEqual(1, body.count(end_marker))
        body = body.split(end_marker, 1)[0]
        self.assertTrue(body.splitlines())
        for line in body.splitlines():
            self.assertTrue(
                line.startswith("          "),
                "YAML run-block heredoc content must retain ten spaces of YAML indentation: " + repr(line),
            )

    def test_unified_validation_runs_flutter_repository_and_markdown_checks_in_one_job(self):
        validation = VALIDATION_WORKFLOW.read_text(encoding="utf-8")
        documentation = (Path(__file__).resolve().parents[2] / ".github" / "workflows" / "documentation-validation.yml").read_text(encoding="utf-8")
        self.assertIn("Run repository, task-slot and Markdown checks", validation)
        self.assertIn("tests/repository", validation)
        self.assertIn("scripts/check_markdown_links.py", validation)
        self.assertIn("scripts/check_task_slots.py", validation)
        self.assertIn("documentation-validation.yml", validation)
        self.assertIn("workflow_dispatch:", documentation)
        self.assertNotIn("push:", documentation)

    def test_signed_release_uses_one_validation_run_for_source_and_documentation(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:" + chr(10), 1)[1].split(chr(10) + "  build:" + chr(10), 1)[0]
        self.assertIn('test "$documentation_validation" = "$validation"', preflight)
        self.assertIn('test "$documentation_validation_sha" = "$source_sha"', preflight)
        self.assertIn('test "$validation_sha" = "$source_sha"', preflight)
        self.assertIn("workflow_run_url=", preflight)
        self.assertIn('.path == ".github/workflows/jexfyz-app-validation.yml"', preflight)
        self.assertNotIn("documentation_run_id=", preflight)
        self.assertNotIn(".github/workflows/documentation-validation.yml", preflight)

    def test_documentation_only_commits_do_not_invalidate_source_validation(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:" + chr(10), 1)[1].split(chr(10) + "  build:" + chr(10), 1)[0]
        self.assertIn('git merge-base --is-ancestor "$source_sha" "$expected_sha"', preflight)
        self.assertIn('git diff --name-status "$source_sha" "$expected_sha"', preflight)
        self.assertIn('git diff --quiet "$source_sha" "$expected_sha" --', preflight)
        self.assertIn('brain/operations/CHAT_TRANSFER.md|brain/operations/00_WORK_STATUS.md', preflight)
        self.assertNotIn('*.md|', preflight)
        self.assertIn('app/lib app/test app/assets', preflight)
        self.assertIn('tests/repository', preflight)

    def test_signed_release_verifies_the_current_unified_validation_event(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:" + chr(10), 1)[1].split(chr(10) + "  build:" + chr(10), 1)[0]
        for required in (
            "actions: read",
            "contents: read",
            "VALIDATION_RUN_ID",
            "VALIDATION_SHA",
            'test "$VALIDATION_CONCLUSION" = "success"',
            'test "$VALIDATION_SHA" = "$expected_sha"',
            "/actions/runs/$VALIDATION_RUN_ID",
            "/jobs?per_page=100",
            '.head_sha == $expected_sha',
            '.head_branch == "main"',
            '.status == "completed"',
            '.conclusion == "success"',
            '.path == ".github/workflows/jexfyz-app-validation.yml"',
        ):
            self.assertIn(required, preflight)

    def test_publisher_gh_release_commands_always_use_explicit_repository(self):
        workflow_lines = WORKFLOW.read_text(encoding="utf-8").splitlines()
        start = next(
            (
                index
                for index, line in enumerate(workflow_lines)
                if line.strip() == "- name: Publish APK and corresponding source to GitHub Release"
            ),
            None,
        )
        self.assertIsNotNone(start, "Signed workflow must define the existing Release publisher step.")
        end = next(
            (
                index
                for index in range(start + 1, len(workflow_lines))
                if workflow_lines[index].startswith("      - name: ")
            ),
            len(workflow_lines),
        )
        publisher = "\n".join(workflow_lines[start:end])
        release_commands = []
        for line in publisher.splitlines():
            if line.lstrip().startswith("#"):
                continue
            if "gh release " in line:
                release_commands.append(line[line.index("gh release "):])
        self.assertEqual(8, len(release_commands), "Every gh release invocation in the publisher must be explicit.")
        for command in release_commands:
            with self.subTest(command=command):
                self.assertIn('--repo "$GITHUB_REPOSITORY"', command)
        self.assertNotIn("actions/checkout@", publisher, "Publisher should not need a checkout when --repo is explicit.")
        verify_start = next(
            (
                index
                for index, line in enumerate(workflow_lines)
                if line.strip() == "- name: Verify downloaded GitHub Release asset"
            ),
            None,
        )
        self.assertIsNotNone(verify_start, "Signed workflow must verify the downloaded Release assets.")
        verify_end = next(
            (
                index
                for index in range(verify_start + 1, len(workflow_lines))
                if workflow_lines[index].startswith("      - name: ")
            ),
            len(workflow_lines),
        )
        verification = "\n".join(workflow_lines[verify_start:verify_end])
        download_commands = [
            line[line.index("gh release download "):].strip()
            for line in verification.splitlines()
            if "gh release download " in line
        ]
        self.assertEqual(2, len(download_commands), "Both Release assets must be downloaded for round-trip verification.")
        for command in download_commands:
            with self.subTest(command=command):
                self.assertIn('--repo "$GITHUB_REPOSITORY"', command)
    def test_release_workflow_uses_least_privilege_job_permissions(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        jobs = content.split("jobs:\n", 1)[1]
        preflight = jobs.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        build = jobs.split("  build:\n", 1)[1].split("\n  publish:\n", 1)[0]
        publisher = jobs.split("  publish:\n", 1)[1]
        self.assertIn("actions: read\n      contents: read", preflight)
        self.assertIn("permissions:\n      contents: read", build)
        self.assertNotIn("contents: write", preflight)
        self.assertNotIn("contents: write", build)
        self.assertIn("permissions:\n      contents: write", publisher)
        self.assertEqual(1, len(re.findall(r"(?m)^      contents: write$", content)))
        self.assertIn("actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02", build)
        self.assertIn("actions/download-artifact@d3f86a106a0bac45b974a628896c90dbdf5c8093", publisher)

    def test_source_validation_paths_cover_repository_scripts_android_and_signed_workflow(self):
        content = VALIDATION_WORKFLOW.read_text(encoding="utf-8")
        push_paths = re.search(r"(?ms)^  push:\n(.*?)^permissions:", content)
        self.assertIsNotNone(push_paths)
        for required in (
            '"tests/repository/**"',
            '"scripts/**"',
            '"app/android/**"',
            '"app/pubspec.yaml"',
            '"app/pubspec.lock"',
            '"docs/**"',
            '".github/workflows/jexfyz-app-build-trigger.yml"',
            '"app/lib/**"',
            '"app/test/**"',
        ):
            self.assertIn(required, push_paths.group(1))
        self.assertIn("permissions:\n  contents: read", content)
        self.assertNotIn("flutter build apk", content)
        self.assertNotIn("gh release", content)

    def test_source_archive_git_paths_are_resolved_from_repository_root(self):
        workflow_lines = WORKFLOW.read_text(encoding="utf-8").splitlines()
        start = next(
            (
                index
                for index, line in enumerate(workflow_lines)
                if line.strip().startswith('git -C "$GITHUB_WORKSPACE" archive --format=tar "$SOURCE_SHA"')
            ),
            None,
        )
        self.assertIsNotNone(start, "Source archive must resolve tracked paths from the repository root.")
        end = next(
            (
                index
                for index in range(start, len(workflow_lines))
                if '| tar -xf - -C "$SOURCE_ROOT"' in workflow_lines[index]
            ),
            None,
        )
        self.assertIsNotNone(end, "Source archive tar pipeline must extract the selected tracked paths.")
        archive_command = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in workflow_lines[start : end + 1]
        )
        with tempfile.TemporaryDirectory() as directory:
            temporary_root = Path(directory)
            repository_root = temporary_root / "repository"
            app_root = repository_root / "app"
            app_root.mkdir(parents=True)
            fixture_paths = (
                "lib/floating_monitor.dart",
                "assets/source_archive_marker.txt",
                "android/app/build.gradle",
                "test/source_archive_contract_test.dart",
                "pubspec.yaml",
                "pubspec.lock",
                "analysis_options.yaml",
                "README.md",
            )
            for relative_path in fixture_paths:
                path = app_root / relative_path
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("source archive fixture\\n", encoding="utf-8")

            subprocess.run(["git", "init", "-q"], cwd=repository_root, check=True)
            subprocess.run(["git", "config", "user.name", "Archive Contract Test"], cwd=repository_root, check=True)
            subprocess.run(["git", "config", "user.email", "archive-contract@example.invalid"], cwd=repository_root, check=True)
            subprocess.run(["git", "add", "."], cwd=repository_root, check=True)
            subprocess.run(["git", "commit", "-qm", "source archive fixture"], cwd=repository_root, check=True)
            source_sha = subprocess.run(
                ["git", "rev-parse", "HEAD"],
                cwd=repository_root,
                check=True,
                capture_output=True,
                text=True,
            ).stdout.strip()
            destination = temporary_root / "archive-root"
            destination.mkdir()
            environment = os.environ.copy()
            environment.update(
                {
                    "GITHUB_WORKSPACE": str(repository_root),
                    "SOURCE_SHA": source_sha,
                    "SOURCE_ROOT": str(destination),
                }
            )
            result = subprocess.run(
                ["bash", "-c", archive_command],
                cwd=app_root,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr + result.stdout)
            for relative_path in fixture_paths:
                self.assertTrue(
                    (destination / "app" / relative_path).is_file(),
                    "Corresponding source archive is missing app/" + relative_path,
                )
            self.assertFalse((destination / "lib").exists())
    def test_signed_release_integrity_gates_remain_present_after_job_split(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        for required in (
            'EXPECTED_SIGNING_CERT_SHA256: "dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0"',
            "EXPECTED_SIGNING_CERT_DN:",
            "Prepare production release signing",
            "Build latest release APK",
            "Enforce V1/V2/V3 APK signing",
            "Verify APK signature",
            "Package corresponding source archive",
            "Publish APK and corresponding source to GitHub Release",
            "Verify downloaded GitHub Release asset",
            "JEXFYZ-release.apk",
            "JEXFYZ-corresponding-source.zip",
            'git -C "$GITHUB_WORKSPACE" archive --format=tar "$SOURCE_SHA"',
            'RELEASE_TAG="jexfyz-latest"',
            "test \"$TAG_TARGET_SHA\" = \"$SOURCE_SHA\"",
            'test "$LOCAL_SHA" = "$DOWNLOADED_SHA"',
            'test "$LOCAL_SOURCE_SHA" = "$DOWNLOADED_SOURCE_SHA"',
        ):
            self.assertIn(required, content)


class NonPublishingDebugWorkflowContractTests(unittest.TestCase):
    def test_debug_workflow_is_owner_guarded_and_exact_task_sha_gated(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("JEXFYZ_APP_DEBUG_BUILD_V1", content)
        self.assertIn("github.event.issue.user.login == github.repository_owner", content)
        self.assertIn("EXPECTED_SOURCE_SHA=", content)
        self.assertIn("git merge-base --is-ancestor", content)
        self.assertIn("READY_FOR_BUILD_COMMAND", content)
        self.assertIn('index($0, heading " — ") == 1', content)
        self.assertIn("BUILD_APP_TASK packet heading not found for exact task ID", content)
        for field in (
            "WRITE_OBJECTIVE:",
            "WRITE_SCOPE:",
            "REPAIR_BASE_SHA:",
            "MAX_REPAIR_CYCLES:",
            "REPAIR_RETRY_ENABLED:",
            "REPAIR_COMMIT_MARKER:",
            "git diff --name-status",
        ):
            self.assertIn(field, content)
        self.assertNotIn("REPAIR_ALLOWLIST:", content)

    def _run_task_slot_parser(self, status: str, expected_task_id: str = "JE-DEBUG-APK-LATEST-001"):
        """Execute the workflow's actual Bash parser against a temporary status file."""
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        parser_match = re.search(
            r"(?ms)^          parse_build_app_task_row\(\) \{\n.*?^          \}\n",
            content,
        )
        self.assertIsNotNone(parser_match, "Workflow must define the tested task-slot parser.")
        parser_source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in parser_match.group(0).splitlines()
        )
        with tempfile.TemporaryDirectory() as directory:
            status_path = Path(directory) / "status.md"
            status_path.write_text(status, encoding="utf-8")
            command = (
                "set -euo pipefail\n"
                + parser_source
                + '\nparse_build_app_task_row "$1" "$2"'
            )
            return subprocess.run(
                ["bash", "-c", command, "task-slot-parser-test", str(status_path), expected_task_id],
                capture_output=True,
                text=True,
                check=False,
            )

    def _run_task_packet_extractor(self, checkpoint: str, expected_task_id: str):
        """Execute the workflow's actual Bash packet-heading extractor."""
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        parser_match = re.search(
            r"(?ms)^          extract_build_app_task_packet\(\) \{\n.*?^          \}\n",
            content,
        )
        self.assertIsNotNone(parser_match, "Workflow must define the tested task-packet extractor.")
        parser_source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in parser_match.group(0).splitlines()
        )
        with tempfile.TemporaryDirectory() as directory:
            checkpoint_path = Path(directory) / "checkpoint.md"
            checkpoint_path.write_text(checkpoint, encoding="utf-8")
            command = (
                "set -euo pipefail\n"
                + parser_source
                + '\nextract_build_app_task_packet "$1" "$2"'
            )
            return subprocess.run(
                ["bash", "-c", command, "task-packet-extractor-test", str(checkpoint_path), expected_task_id],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_packet_extractor_accepts_descriptive_heading_and_stops_at_next_task(self):
        task_id = "JE-DEBUG-APK-LATEST-001"
        checkpoint = (
            "### BUILD_APP_TASK — " + task_id + " — Latest non-publishing Android Debug APK\n"
            "- Status: READY_FOR_BUILD_COMMAND\n"
            "- Exact source SHA: abcdef0123456789\n"
            "### BUILD_APP_TASK — JE-DEBUG-APK-LATEST-002 — Later task\n"
            "- Status: READY_FOR_BUILD_COMMAND\n"
            "- Exact source SHA: fedcba9876543210\n"
        )
        result = self._run_task_packet_extractor(checkpoint, task_id)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("- Exact source SHA: abcdef0123456789", result.stdout)
        self.assertNotIn("JE-DEBUG-APK-LATEST-002", result.stdout)
        self.assertNotIn("fedcba9876543210", result.stdout)

    def test_packet_extractor_rejects_prefix_colliding_task_id(self):
        checkpoint = (
            "### BUILD_APP_TASK — JE-DEBUG-APK-LATEST-001-EXTRA — Colliding task\n"
            "- Status: READY_FOR_BUILD_COMMAND\n"
        )
        result = self._run_task_packet_extractor(checkpoint, "JE-DEBUG-APK-LATEST-001")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_status_row_parser_accepts_backticked_ready_row_with_suffix(self):
        task_id = "JE-DEBUG-APK-LATEST-001"
        tick = chr(96)
        status = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            + tick + task_id + tick
            + "; run-only, WRITE_SCOPE=NONE, MAX_REPAIR_CYCLES=0 |\n"
        )
        result = self._run_task_slot_parser(status)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), ["READY_FOR_BUILD_COMMAND", task_id])

    def test_status_row_parser_accepts_in_progress_exact_id_without_suffix(self):
        task_id = "JE-DEBUG-APK-LATEST-001"
        status = f"| BUILD_APP_TASK | IN_PROGRESS — {chr(96)}{task_id}{chr(96)} |\n"
        result = self._run_task_slot_parser(status)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), ["IN_PROGRESS", task_id])

    def test_status_row_parser_rejects_missing_or_duplicate_rows(self):
        missing = self._run_task_slot_parser("| CODE_WORK_PACKAGE | NONE |\n")
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("found 0", missing.stderr)

        row = "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — " + chr(96) + "JE-DEBUG-APK-LATEST-001" + chr(96) + " |\n"
        duplicate = self._run_task_slot_parser(row + row)
        self.assertNotEqual(duplicate.returncode, 0)
        self.assertIn("found 2", duplicate.stderr)

    def test_status_row_parser_rejects_wrong_and_prefix_colliding_ids(self):
        tick = chr(96)
        wrong = f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}JE-OTHER-TASK-001{tick} |\n"
        result = self._run_task_slot_parser(wrong)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("task ID mismatch", result.stderr)

        prefix = f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}JE-DEBUG-APK-LATEST-001-EXTRA{tick} |\n"
        result = self._run_task_slot_parser(prefix)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("task ID mismatch", result.stderr)

    def test_status_row_parser_rejects_invalid_states_and_malformed_rows(self):
        tick = chr(96)
        for state in ("NONE", "DRAFT", "UNKNOWN_STATE"):
            with self.subTest(state=state):
                status = f"| BUILD_APP_TASK | {state} — {tick}JE-DEBUG-APK-LATEST-001{tick} |\n"
                result = self._run_task_slot_parser(status)
                self.assertNotEqual(result.returncode, 0)

        malformed = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            + tick + "JE-DEBUG-APK-LATEST-001"
            + "; missing closing backtick |\n"
        )
        result = self._run_task_slot_parser(malformed)
        self.assertNotEqual(result.returncode, 0)

        missing_delimiter = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            + tick + "JE-DEBUG-APK-LATEST-001" + tick + "; suffix"
        )
        result = self._run_task_slot_parser(missing_delimiter)
        self.assertNotEqual(result.returncode, 0)

    def test_live_build_app_status_row_matches_active_checkpoint_packet(self):
        """A NONE slot is valid and must never be parsed as a dispatchable task."""
        root = Path(__file__).resolve().parents[2]
        status_path = root / "brain" / "operations" / "00_WORK_STATUS.md"
        checkpoint_path = root / "brain" / "operations" / "CHAT_TRANSFER.md"

        status_content = status_path.read_text(encoding="utf-8")
        rows = re.findall(
            r"^\|\s*BUILD_APP_TASK\s*\|\s*(.*?)\s*\|$",
            status_content,
            re.MULTILINE,
        )
        self.assertEqual(1, len(rows), "The canonical status must have one Build App row.")
        value = rows[0].strip()
        checkpoint_content = checkpoint_path.read_text(encoding="utf-8")
        active_checkpoint = checkpoint_content.split("<!-- ACTIVE_CHECKPOINT_START -->", 1)[-1].split(
            "<!-- ACTIVE_CHECKPOINT_END -->", 1
        )[0]

        if value == "NONE" or value.startswith("NONE —"):
            placeholders = re.findall(
                r"(?ms)^###\s*BUILD_APP_TASK\s*[—-]\s*NONE\s*\n- Status: \x60NONE\x60\s*$",
                active_checkpoint,
            )
            self.assertEqual(1, len(placeholders), "A NONE slot must have one explicit NONE task placeholder.")
            return

        parsed_row = self._run_task_slot_parser(status_content, expected_task_id="")
        self.assertEqual(0, parsed_row.returncode, parsed_row.stderr)
        parsed_values = parsed_row.stdout.splitlines()
        self.assertEqual(2, len(parsed_values), parsed_row.stdout)
        state, task_id = parsed_values
        self.assertIn(state, {"READY_FOR_BUILD_COMMAND", "IN_PROGRESS"})
        self.assertRegex(task_id, r"^[A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+$")
        matching_headings = re.findall(
            rf"^### BUILD_APP_TASK — {re.escape(task_id)}(?: — .*)?$",
            active_checkpoint,
            re.MULTILINE,
        )
        self.assertEqual(1, len(matching_headings))
        extracted_packet = self._run_task_packet_extractor(active_checkpoint, task_id)
        self.assertEqual(0, extracted_packet.returncode, extracted_packet.stderr)
        packet_states = re.findall(
            r"^- Status:\s*(.*?)\s*$",
            extracted_packet.stdout,
            re.MULTILINE,
        )
        self.assertEqual([state], packet_states)

    def test_historical_unbackticked_task_003_status_row_is_rejected(self):
        """Preserve the malformed row that failed Debug preflight at commit 53c6efb."""
        historical_row = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            "JE-DEBUG-APK-LATEST-003; run-only; WRITE_OBJECTIVE=NONE; WRITE_SCOPE=NONE; "
            "REPAIR_BASE_SHA=7e465596a302efa6aec4720732558ed425cbd1b5; "
            "MAX_REPAIR_CYCLES=0; retry NO; cycles 0/0. |\n"
        )
        result = self._run_task_slot_parser(
            historical_row,
            expected_task_id="JE-DEBUG-APK-LATEST-003",
        )
        self.assertNotEqual(0, result.returncode)
        self.assertIn("status row must contain", result.stderr)

    def test_task_field_reader_handles_slash_delimited_labels(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        parser_match = re.search(
            r"(?ms)^          field\(\) \{\n.*?^          \}\n",
            content,
        )
        self.assertIsNotNone(parser_match, "Workflow must define the task-field reader.")
        parser_source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in parser_match.group(0).splitlines()
        )
        packet = (
            "- Status: READY_FOR_BUILD_COMMAND\n"
            "- Source Validation run/job/result: 47677942097 / 146171998396 / SUCCESS\n"
        )
        command = (
            "set -euo pipefail\n"
            "packet=\"$1\"\n"
            "shift\n"
            + parser_source
            + '\nfield "$1"'
        )
        result = subprocess.run(
            [
                "bash",
                "-c",
                command,
                "task-field-reader-test",
                packet,
                "Source Validation run/job/result",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual("47677942097 / 146171998396 / SUCCESS", result.stdout.strip())

        duplicate_packet = packet + "- Source Validation run/job/result: duplicate\n"
        duplicate = subprocess.run(
            [
                "bash",
                "-c",
                command,
                "task-field-reader-test",
                duplicate_packet,
                "Source Validation run/job/result",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(0, duplicate.returncode)

    def test_repair_scope_keeps_execution_records_separate_from_write_scope(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        parser_match = re.search(
            r"(?ms)^            is_execution_record_change\(\) \{\n.*?^            \}\n",
            content,
        )
        self.assertIsNotNone(parser_match, "Workflow must define the fixed execution-record change allowlist.")
        parser_source = "\n".join(
            line[12:] if line.startswith("            ") else line
            for line in parser_match.group(0).splitlines()
        )
        command = (
            "set -euo pipefail\n"
            + parser_source
            + '\nis_execution_record_change "$1" "$2"'
        )
        for operation, path in (
            ("MODIFY", "brain/operations/CHAT_TRANSFER.md"),
            ("MODIFY", "brain/operations/00_WORK_STATUS.md"),
        ):
            result = subprocess.run(
                ["bash", "-c", command, "execution-record-change-test", operation, path],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(0, result.returncode, result.stderr)
        for operation, path in (
            ("ADD", "brain/operations/CHAT_TRANSFER.md"),
            ("DELETE", "brain/operations/00_WORK_STATUS.md"),
            ("MODIFY", "brain/operations/OTHER.md"),
            ("MODIFY", "app/lib/main.dart"),
            ("MODIFY", ".github/workflows/jexfyz-app-build-trigger.yml"),
        ):
            result = subprocess.run(
                ["bash", "-c", command, "execution-record-change-test", operation, path],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(0, result.returncode)

        self.assertIn(
            'if [ "$matched" -ne 1 ] && is_execution_record_change "$operation" "$path"; then',
            content,
        )
        self.assertIn(
            'if [ "$matched" -ne 1 ] && is_execution_record_change "$operation" "$changed_path"; then',
            content,
        )
        self.assertIn('if [ "$repair_file_changes" -eq 0 ]; then', content)
        self.assertIn('test "$repair_count" -le "$cycles"', content)

        checkpoint = Path(__file__).resolve().parents[2] / "brain" / "operations" / "CHAT_TRANSFER.md"
        checkpoint_content = checkpoint.read_text(encoding="utf-8")
        self.assertIn(
            "- WRITE_SCOPE: MODIFY .github/workflows/jexfyz-app-debug-build.yml; MODIFY tests/repository/test_je_app_workflow_contract.py",
            checkpoint_content,
        )

    def test_repair_push_validates_new_sha_without_replacing_pinned_baseline(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn('validation_sha="$(field "Source Validation exact SHA")"', content)
        self.assertIn('test "$validation_sha" = "$base_source_sha"', content)
        self.assertIn('git merge-base --is-ancestor "$base_source_sha" "$expected"', content)
        self.assertIn('verify_repair_source_validation "$expected"', content)
        self.assertIn('.head_sha == $expected_sha', content)
        self.assertIn('.head_sha == $sha', content)

    def test_repair_push_requires_task_state_scope_marker_and_cycle_budget(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("github.event_name == 'push'", content)
        self.assertIn("JE-BUILD-APP-REPAIR:", content)
        for required in (
            'test "$task_slot_state" = "IN_PROGRESS"',
            'test "$task_state" = "IN_PROGRESS"',
            'test "$retry" = "YES"',
            'test "$write_scope" != "NONE"',
            'test "$failure" != "NONE"',
            'grep -Fxq "$marker"',
            'grep -Fxq "JE-BUILD-APP-REPAIR: $task_id"',
            'test "$repair_count" -le "$cycles"',
            'test -s "$diff_file"',
            'git diff-tree --no-commit-id --name-status -r "$commit_sha"',
            'test "${#commit_changes[@]}" -gt 0',
        ):
            self.assertIn(required, content)

    def test_repair_push_waits_for_exact_commit_source_validation_api_success(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        for required in (
            '/actions/runs?branch=main&head_sha=$expected_sha&per_page=100',
            '.path == ".github/workflows/jexfyz-app-validation.yml"',
            '.head_sha == $sha',
            '.head_branch == "main"',
            '.event == "push"',
            '.status == "completed"',
            '.conclusion == "success"',
            '/jobs?per_page=100',
            'Flutter quality checks (non-publishing)',
            'VALIDATION_RUN_ID=$run_id',
            'VALIDATION_JOB_ID=$job_id',
        ):
            self.assertIn(required, content)

    def test_debug_initial_build_triggers_remain_child_owned(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        trigger_block = re.search(r"(?ms)^on:\n(.*?)^permissions:", content)
        self.assertIsNotNone(trigger_block)
        triggers = trigger_block.group(1)
        self.assertIn("  workflow_dispatch:", triggers)
        self.assertRegex(triggers, r"(?m)^  issues:\n    types: \[opened, reopened\]$")
        self.assertRegex(triggers, r"(?m)^  push:\n    branches: \[main\]$")
        self.assertNotRegex(triggers, r"(?m)^  workflow_run:")
        self.assertIn("JE-BUILD-APP-REPAIR:", content)
        self.assertIn("github.actor == github.repository_owner", content)
        self.assertIn("github.event.issue.user.login == github.repository_owner", content)
        self.assertIn('test "$task_state" = "$task_slot_state"', content)

    def test_debug_workflow_is_non_publishing_and_read_only_token(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("permissions:\n  contents: read\n  actions: read", content)
        permission_match = re.search(r"(?ms)^permissions:\n((?:  [a-z_]+: [a-z]+\n)+)", content)
        self.assertIsNotNone(permission_match)
        permissions = dict(re.findall(r"(?m)^  ([a-z_]+): ([a-z]+)$", permission_match.group(1)))
        self.assertEqual({"actions": "read", "contents": "read"}, permissions)
        self.assertNotIn("actions: write", content)
        self.assertNotIn("contents: write", content)
        self.assertNotIn("secrets.", content)
        self.assertNotIn("signingConfigs", content)
        self.assertNotIn("flutter build apk --release", content)
        self.assertNotIn("gh release", content)


    def test_source_tree_is_compared_with_the_actual_git_tree(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn('expected_tree="$(field "Exact recursive source tree SHA")"', content)
        self.assertIn('actual_tree="$(git rev-parse "$expected^{tree}")"', content)
        self.assertIn('if [ "$actual_tree" != "$expected_tree" ]; then', content)
        self.assertIn('echo "SOURCE_TREE_SHA=$actual_tree" >> "$GITHUB_ENV"', content)

    def test_source_validation_run_and_job_are_verified_through_actions_api(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        for required in (
            'GH_TOKEN: ${{ github.token }}',
            'validation_run_url="$GITHUB_API_URL/repos/$GITHUB_REPOSITORY/actions/runs/$validation_run_id"',
            '"$validation_run_url"',
            'validation_jobs_url="$validation_run_url/jobs?per_page=100"',
            '"$validation_jobs_url"',
            '.status == "completed"',
            '.conclusion == "success"',
            '.path == ".github/workflows/jexfyz-app-validation.yml"',
            '.head_branch == "main"',
            '.head_sha == $expected_sha',
            '.run_id == $expected_run_id',
            '.total_count == (.jobs | length)',
        ):
            self.assertIn(required, content)

    def test_debug_workflow_changes_trigger_validation_only(self):
        content = VALIDATION_WORKFLOW.read_text(encoding="utf-8")
        push_paths = re.search(r"(?ms)^  push:\n(.*?)^permissions:", content)
        self.assertIsNotNone(push_paths)
        self.assertIn('      - ".github/workflows/jexfyz-app-debug-build.yml"', push_paths.group(1))

    def test_apk_metadata_and_android_debug_certificate_are_verified_before_upload(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        inspect_index = content.index("- name: Verify Debug APK metadata, certificate and SHA-256")
        upload_index = content.index("- name: Upload Android Debug APK")
        self.assertLess(inspect_index, upload_index)
        for required in (
            'apkanalyzer" manifest application-id',
            'apkanalyzer" manifest version-name',
            'apkanalyzer" manifest debuggable',
            '"$application_id" = "com.horizontalzzz.jexfyz"',
            '"$version_name" = "Telegram @horizontalzzz"',
            '"$debuggable" = "true"',
            'apksigner" verify --verbose --print-certs',
            'CN=Android Debug, O=Android, C=US',
            'Signer #1 certificate SHA-256 digest:',
            "tr -d '[:space:]:'",
            '[[ "$certificate_sha256" =~ ^[0-9a-f]{64}$ ]]',
            'certificate_sha256=$certificate_sha256',
        ):
            self.assertIn(required, content)

    def test_debug_apk_summary_records_verified_metadata_and_provenance(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        for required in (
            'SOURCE_TREE_SHA: ${{ env.SOURCE_TREE_SHA }}',
            'VALIDATION_RUN_ID: ${{ env.VALIDATION_RUN_ID }}',
            'APPLICATION_ID: ${{ steps.apk.outputs.application_id }}',
            'VERSION_NAME: ${{ steps.apk.outputs.version_name }}',
            'DEBUGGABLE: ${{ steps.apk.outputs.debuggable }}',
            'CERTIFICATE_IDENTITY: ${{ steps.apk.outputs.certificate_identity }}',
            'echo "- Application ID: $APPLICATION_ID"',
            'echo "- Version name: $VERSION_NAME"',
            'echo "- Debuggable: $DEBUGGABLE"',
            'echo "- Signing certificate: $CERTIFICATE_IDENTITY"',
        ):
            self.assertIn(required, content)

    def test_debug_build_and_artifact_round_trip_are_required(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        for required in (
            "flutter pub get --enforce-lockfile",
            "dart format --output=none --set-exit-if-changed lib test",
            "flutter analyze --no-fatal-infos",
            "flutter test",
            "flutter build apk --debug",
            "sha256sum",
            "cmp --silent",
            "ARTIFACT_ROUND_TRIP=PASS",
        ):
            self.assertIn(required, content)

    def test_all_direct_actions_are_pinned_to_full_commit_shas(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        references = re.findall(r"^\s+uses:\s*([^\s#]+)", content, re.MULTILINE)
        self.assertGreaterEqual(len(references), 4)
        for reference in references:
            self.assertRegex(reference, r"^.+@[0-9a-f]{40}$")

    @staticmethod
    def _extract_debug_step_script(step_name: str) -> str:
        """Extract a workflow step's real Bash body for contract execution."""
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        heading = f"      - name: {step_name}\n"
        start = content.find(heading)
        if start < 0:
            raise AssertionError(f"Workflow step not found: {step_name}")
        next_step = content.find("\n      - name:", start + len(heading))
        step = content[start:next_step if next_step >= 0 else len(content)]
        run_marker = "        run: |\n"
        run_start = step.find(run_marker)
        if run_start < 0:
            raise AssertionError(f"Workflow step has no literal run block: {step_name}")
        script = step[run_start + len(run_marker):]
        return "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in script.splitlines()
        ).rstrip() + "\n"

    def test_gradle_runtime_setup_and_project_check_are_ordered_and_pinned(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        names = (
            "Set up Java 17",
            "Set up pinned Flutter stable",
            "Set up Gradle 9.3.1",
            "Restore temporary Gradle launcher if missing",
            "Verify complete Flutter project",
            "Resolve locked dependencies",
        )
        positions = [content.index(f"- name: {name}") for name in names]
        self.assertEqual(sorted(positions), positions)
        self.assertIn(
            "uses: gradle/actions/setup-gradle@8da46b539cd8fe6ab27ca75128919a18d757604c",
            content,
        )
        self.assertIn('gradle-version: "9.3.1"', content)
        self.assertIn('java-version: "17"', content)
        self.assertIn('flutter-version: "3.47.2"', content)
        self.assertIn("working-directory: app/android", content)

    def test_temporary_gradle_launcher_executes_runtime_gradle_and_is_executable(self):
        script = self._extract_debug_step_script(
            "Restore temporary Gradle launcher if missing"
        )
        self.assertIn("if [ ! -x gradlew ]; then", script)
        self.assertIn('exec gradle "$@"', script)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            android = root / "app" / "android"
            binary_dir = root / "bin"
            android.mkdir(parents=True)
            binary_dir.mkdir()
            args_file = root / "gradle-args.txt"
            fake_gradle = binary_dir / "gradle"
            fake_gradle.write_text("""#!/usr/bin/env sh
printf '%s\\n' "$@" > "$GRADLE_ARGS_FILE"
echo 'Gradle 9.3.1'
""", encoding="utf-8")
            fake_gradle.chmod(0o755)
            environment = dict(__import__("os").environ)
            environment["PATH"] = str(binary_dir) + ":" + environment.get("PATH", "")
            environment["GRADLE_ARGS_FILE"] = str(args_file)
            result = subprocess.run(
                ["bash", "-euo", "pipefail", "-c", script],
                cwd=android,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            launcher = android / "gradlew"
            self.assertTrue(launcher.is_file())
            self.assertTrue(launcher.stat().st_mode & 0o111)
            self.assertEqual("""#!/usr/bin/env sh
exec gradle "$@"
""", launcher.read_text(encoding="utf-8"))
            run = subprocess.run(
                ["./gradlew", "--no-daemon", ":app:help"],
                cwd=android,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertEqual("--no-daemon\n:app:help\n", args_file.read_text(encoding="utf-8"))
            self.assertFalse((android / "gradlew.bat").exists())
            self.assertFalse((android / "gradle" / "wrapper" / "gradle-wrapper.jar").exists())
            self.assertFalse((android / "gradle" / "wrapper" / "gradle-wrapper.properties").exists())

    def test_existing_executable_gradle_launcher_is_not_overwritten(self):
        script = self._extract_debug_step_script(
            "Restore temporary Gradle launcher if missing"
        )
        with tempfile.TemporaryDirectory() as directory:
            android = Path(directory) / "android"
            android.mkdir()
            launcher = android / "gradlew"
            original = """#!/usr/bin/env sh
echo preserved
"""
            launcher.write_text(original, encoding="utf-8")
            launcher.chmod(0o755)
            result = subprocess.run(
                ["bash", "-euo", "pipefail", "-c", script],
                cwd=android,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(original, launcher.read_text(encoding="utf-8"))

    def test_project_verification_checks_tracked_inputs_and_runtime_gradle(self):
        script = self._extract_debug_step_script("Verify complete Flutter project")
        for required in (
            "test -s pubspec.yaml",
            "test -s pubspec.lock",
            "test -s android/settings.gradle",
            "test -s android/app/build.gradle",
            "test -x android/gradlew",
            "gradle --version",
            'grep -Fxq "Gradle 9.3.1"',
        ):
            self.assertIn(required, script)
        for forbidden in (
            "gradlew.bat",
            "gradle-wrapper.jar",
            "gradle-wrapper.properties",
        ):
            self.assertNotIn(forbidden, script)
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            app = root / "app"
            (app / "android" / "app").mkdir(parents=True)
            (app / "pubspec.yaml").write_text("name: test\n", encoding="utf-8")
            (app / "pubspec.lock").write_text("packages: {}\n", encoding="utf-8")
            (app / "android" / "settings.gradle").write_text("include ':app'\n", encoding="utf-8")
            (app / "android" / "app" / "build.gradle").write_text("plugins {}\n", encoding="utf-8")
            launcher = app / "android" / "gradlew"
            launcher.write_text("""#!/usr/bin/env sh
exec gradle "$@"
""", encoding="utf-8")
            launcher.chmod(0o755)
            binary_dir = root / "bin"
            binary_dir.mkdir()
            fake_gradle = binary_dir / "gradle"
            fake_gradle.write_text("""#!/usr/bin/env sh
echo 'Gradle 9.3.1'
""", encoding="utf-8")
            fake_gradle.chmod(0o755)
            environment = dict(__import__("os").environ)
            environment["PATH"] = str(binary_dir) + ":" + environment.get("PATH", "")
            environment["RUNNER_TEMP"] = str(root)
            result = subprocess.run(
                ["bash", "-euo", "pipefail", "-c", script],
                cwd=app,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)


    def test_three_child_workspaces_own_their_independent_execution_phases(self):
        root = Path(__file__).resolve().parents[2]
        master = (root / "brain/policy/MASTER_POLICY.md").read_text(encoding="utf-8")
        operating = (root / "brain/policy/OPERATING_MODEL.md").read_text(encoding="utf-8")
        rules = (root / "brain/policy/CHAT_RULES.md").read_text(encoding="utf-8")
        starter = (root / "brain/operations/CHAT_TRANSFER_PROMPTS.md").read_text(encoding="utf-8")
        template = (root / "docs/templates/CODE_WORK_PACKAGE_TEMPLATE.md").read_text(encoding="utf-8")
        checkpoint = (root / "brain/operations/CHAT_TRANSFER.md").read_text(encoding="utf-8")
        decision_index = (root / "brain/registries/decisions/README.md").read_text(encoding="utf-8")

        self.assertIn("DEC-BRAIN-026", master)
        self.assertIn("Three dedicated Child workspaces", master)
        self.assertIn("DEC-JE-026", master)  # Retained as historical routing evidence.
        self.assertIn("Three separate conversations", operating)
        for document in (master, operating, rules, starter):
            for role in ("Diskusi!", "Eksekusi Code Full!", "Eksekusi Build App!"):
                self.assertIn(role, document)
            combined = document.lower()
            self.assertTrue(any(term in combined for term in ("owner does not", "never ask the owner", "do not ask the owner")))
            self.assertIn("SHA", document)
        self.assertIn("CODE_WORK_PACKAGE", template)
        self.assertIn("JE-AUTONOMOUS-ONE-PROMPT-EXECUTION-001", checkpoint)
        self.assertIn("DEC-JE-026", decision_index)

    def test_automatic_signed_release_keeps_v2_repairs_and_existing_release_guards(self):
        root = Path(__file__).resolve().parents[2]
        master = (root / "brain/policy/MASTER_POLICY.md").read_text(encoding="utf-8")
        operating = (root / "brain/policy/OPERATING_MODEL.md").read_text(encoding="utf-8")
        rules = (root / "brain/policy/CHAT_RULES.md").read_text(encoding="utf-8")
        template = (root / "docs/templates/BUILD_APP_TASK_TEMPLATE.md").read_text(encoding="utf-8")
        notes = (root / "docs/validation/APP_BUILD_NOTES.md").read_text(encoding="utf-8")
        for document in (master, operating, rules, template, notes):
            self.assertIn("APP_REPAIR_DOMAIN_V2", document)
            combined = document.lower()
            self.assertTrue(any(term in combined for term in ("owner never", "owner does not", "never ask the owner", "do not ask the owner")))
            self.assertTrue(any(term in combined for term in ("no manual issue", "no manual build issue", "no owner issue", "no owner-authored issue")))
        for document in (master, operating, rules, template, notes):
            self.assertTrue(any(phrase in document.lower() for phrase in (
                "must not be handed back", "never handed back",
                "without returning fixable v2 failures", "never hand one back",
                "do not hand a v2 failure", "is not handed back",
                "do not hand a fixable app-delivery failure",
                "no handback to another chat",
                "do not hand fixable failures",
            )))
        self.assertIn("same unified validation run/job", template)
        self.assertIn("workflow_run", notes)
        self.assertNotIn("fresh owner-authored issue", template)
        self.assertIn("- `MAX_REPAIR_CYCLES`: `UNBOUNDED`", template)
        self.assertIn("WRITE_SCOPE=NONE", template)
        self.assertIn("frozen V2 classifier", template)

    def test_build_app_genuine_blocker_rule_does_not_classify_v2_workflow_bugs_as_blockers(self):
        root = Path(__file__).resolve().parents[2]
        template = (root / "docs/templates/BUILD_APP_TASK_TEMPLATE.md").read_text(encoding="utf-8")
        notes = (root / "docs/validation/APP_BUILD_NOTES.md").read_text(encoding="utf-8")
        for document in (template, notes):
            self.assertIn("frozen V2 classifier", document)
            self.assertIn("A workflow defect by itself is not a blocker", document)
            self.assertIn("exact failing run/job/step", document.lower())

    def test_three_short_role_starters_are_published_and_legacy_route_is_not_active(self):
        root = Path(__file__).resolve().parents[2]
        starter = (root / "brain/operations/CHAT_TRANSFER_PROMPTS.md").read_text(encoding="utf-8")
        roles = ("Diskusi!", "Eksekusi Code Full!", "Eksekusi Build App!")
        blocks = re.findall(r"(?ms)^~~~text\s*\n([^\n]+)\n.*?^~~~\s*$", starter)
        self.assertEqual(3, len(blocks), "Exactly three active role starter blocks must be published.")
        self.assertEqual(list(roles), [block.splitlines()[0] for block in blocks])
        for number, role in enumerate(roles, start=1):
            self.assertIn(f"## {number}. {role}", starter)
            self.assertIn("~~~text" + chr(10) + role + chr(10), starter)
        self.assertNotRegex(starter, r"(?m)^##\s*\d+\.\s*Perbaiki!")
        self.assertNotRegex(starter, r"(?m)^Perbaiki!$")
        self.assertIn("manual GitHub issues", starter)
        self.assertIn("SHA/tree/blob/run/job IDs", starter)

    def test_project_memory_preserves_dec_je_026_history_and_current_three_lane_route(self):
        root = Path(__file__).resolve().parents[2]
        memory = (root / "brain/memory/MEMORY_INDEX.md").read_text(encoding="utf-8")
        state = (root / "brain/memory/PROJECT_STATE.md").read_text(encoding="utf-8")
        handover = (root / "brain/memory/HANDOVER.md").read_text(encoding="utf-8")
        changelog = (root / "brain/memory/CHANGELOG.md").read_text(encoding="utf-8")

        self.assertIn("DEC-BRAIN-024 / DEC-JE-026", memory)
        self.assertIn("DEC-JE-026", state)
        self.assertIn("JE-APP-HOME-VOLTAGE-INNER-ENERGY-005", state)
        self.assertIn("APP_REPAIR_DOMAIN_V2", state)
        self.assertIn("three separate Child conversations", changelog)
        self.assertIn("single owner-facing conversation", changelog.lower())  # Historical decision remains immutable.
        self.assertIn("workflow_run", changelog.lower())
        self.assertIn("No fixable V2 failure is returned to Code Full or Diskusi.", handover)
        self.assertNotIn("BUILD_APP_TASK = NONE", handover.split("## Latest Diskusi revalidation", 1)[0])




class JexSignalIconSystemContractTests(unittest.TestCase):
    def test_all_ten_status_glyphs_share_the_jex_signal_system(self):
        root = Path(__file__).resolve().parents[2]
        icon_source = (root / "app" / "lib" / "jex_animated_icon.dart").read_text(encoding="utf-8")
        painter = icon_source.split("class _JexIconPainter extends CustomPainter {", 1)[1]
        kinds = {"battery", "hotside", "voltage", "adaptive", "peltier", "fan", "speed", "led", "bluetooth", "generic"}
        enum_block = icon_source.split("enum JexAnimatedIconKind {", 1)[1].split("}", 1)[0]
        self.assertSetEqual(kinds, set(re.findall(r"^\s*(\w+),?$", enum_block, re.MULTILINE)))
        for kind in kinds:
            self.assertIn(f"case JexAnimatedIconKind.{kind}:", painter)
        self.assertIn("Paint _stroke(", painter)
        self.assertIn("Paint _fill(", painter)
        self.assertIn("StrokeCap.round", painter)
        self.assertIn("StrokeJoin.round", painter)
        self.assertIn("MaskFilter.blur", painter)
        self.assertIn("_drawGlow(", painter)
        self.assertIn("valueKnown", painter)
        self.assertIn("warningStrength", painter)
        self.assertIn("jexVoltageEdgePulsePath(", painter)
        self.assertIn("fanCoasting", painter)
        self.assertIn("_batterySilhouette(s)", painter)
        self.assertIn("_hotsideSilhouette(s)", painter)
        self.assertIn("_drawAdaptiveFlow(", painter)
        self.assertIn("_fanSilhouette(s, angle)", painter)
        self.assertIn("const tickCount = 11", painter)
        self.assertIn("jexVoltageEdgePulsePath(", painter)

        glyph_source = (root / "app" / "lib" / "jex_animated_glyph.dart").read_text(encoding="utf-8")
        home_source = (root / "app" / "lib" / "dashboard_home_tab.dart").read_text(encoding="utf-8")
        self.assertIn("class JexAnimatedGlyph extends StatelessWidget", glyph_source)
        self.assertIn("PhosphorIconsRegular.gear", home_source)
        self.assertIn("JexAnimatedGlyph(", home_source)
        self.assertNotIn("JexHandcraftedGlyphKind.settings", home_source)

        glyph_source = (root / "app" / "lib" / "jex_animated_glyph.dart").read_text(encoding="utf-8")
        self.assertIn("class JexStatusIconTile", glyph_source)
        self.assertIn("size * .28", glyph_source)
        self.assertIn("accent.withValues(alpha: lightTheme ? .26 : .34)", glyph_source)
        home_source = (root / "app" / "lib" / "dashboard_home_tab.dart").read_text(encoding="utf-8")
        control_source = (root / "app" / "lib" / "dashboard_control_components.dart").read_text(encoding="utf-8")
        self.assertIn("JexStatusIconTile(", home_source)
        self.assertIn("JexStatusIconTile(", control_source)
        self.assertIn("double iconSize = JexLayoutTokens.homeMetricIconGlyphSize,", home_source)
        self.assertIn("size: JexLayoutTokens.homeMetricIconFrameSize", home_source)
        self.assertIn("width: JexLayoutTokens.homeMetricIconColumnWidth", home_source)
        self.assertIn("animatedKind: JexAnimatedIconKind.battery,\n                                continuousLoop: true", home_source)
        self.assertIn("animatedKind: JexAnimatedIconKind.hotside,\n                                continuousLoop: true", home_source)

        tile_test = (root / "app" / "test" / "jex_status_icon_tile_test.dart").read_text(encoding="utf-8")
        self.assertIn("JexStatusIconTile", tile_test)
        app_test = (root / "app" / "test" / "jex_animated_icon_test.dart").read_text(encoding="utf-8")
        for golden in ("home_status_icons_dark.png", "home_status_icons_light.png", "jex_signal_icon_atlas_dark.png", "jex_signal_icon_atlas_light.png"):
            self.assertIn(golden, app_test)
            self.assertTrue((root / "app" / "test" / "goldens" / golden).is_file())
        self.assertIn("JexAnimatedIconKind.values", app_test)
        self.assertIn("_jexSignalAtlasFixture", app_test)


if __name__ == "__main__":
    unittest.main()
