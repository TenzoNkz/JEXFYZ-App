from pathlib import Path
import unittest
import re
import subprocess
import tempfile

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-build-trigger.yml"
DEBUG_WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-debug-build.yml"
VALIDATION_WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-validation.yml"


class IssueTriggeredBuildWorkflowContractTests(unittest.TestCase):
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

    def test_release_pipeline_remains_owner_issue_gated(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("github.event.issue.user.login == github.repository_owner", content)
        self.assertIn("JE X FYZ — EKSEKUSI BUILD APP TRIGGER", content)
        self.assertIn("permissions: {}", content)
        self.assertIn("contents: write", content)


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


if __name__ == "__main__":
    unittest.main()
