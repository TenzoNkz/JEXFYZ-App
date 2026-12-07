from pathlib import Path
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


    def test_signed_release_trigger_requires_a_fresh_owner_issue_with_task_and_sha(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        trigger = re.search(r"(?ms)^on:\n(.*?)^permissions:", content)
        self.assertIsNotNone(trigger)
        self.assertRegex(trigger.group(1), r"(?m)^  issues:\n    types:\n      - opened$")
        self.assertNotRegex(trigger.group(1), r"(?m)^  (?:push|pull_request|workflow_dispatch|workflow_run):")
        self.assertNotIn("      - reopened", trigger.group(1))
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        for required in (
            "github.event.issue.user.login == github.repository_owner",
            "TASK_ID=",
            "EXPECTED_SOURCE_SHA=",
            "parse_issue_trigger()",
            'trigger_values="$(parse_issue_trigger "$ISSUE_BODY")"',
            "marker_count=",
            "task_line_count=",
            "source_line_count=",
            'test "$expected_sha" = "$current_main_sha"',
            'python3 scripts/check_task_slots.py',
            "fetch-depth: 0",
        ):
            self.assertIn(required, preflight)

    def _run_issue_trigger_parser(self, body: str):
        content = WORKFLOW.read_text(encoding="utf-8")
        parser_match = re.search(
            r"(?ms)^          parse_issue_trigger\(\) \{\n.*?^          \}\n",
            content,
        )
        self.assertIsNotNone(parser_match, "Workflow must define the tested issue-body parser.")
        parser_source = "\n".join(
            line[10:] if line.startswith("          ") else line
            for line in parser_match.group(0).splitlines()
        )
        command = "set -euo pipefail\n" + parser_source + '\nparse_issue_trigger "$1"'
        return subprocess.run(
            ["bash", "-c", command, "issue-trigger-parser-test", body],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_issue_trigger_parser_accepts_exactly_one_task_and_source_sha(self):
        task_id = "JE-APP-REPAIR-TO-RELEASE-001"
        source_sha = "a" * 40
        body = "\n".join(
            [
                "JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1",
                "TASK_ID=" + task_id,
                "EXPECTED_SOURCE_SHA=" + source_sha,
            ]
        )
        result = self._run_issue_trigger_parser(body)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual([task_id, source_sha], result.stdout.splitlines())

    def test_issue_trigger_parser_rejects_duplicate_or_malformed_fields(self):
        marker = "JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1"
        task = "JE-APP-REPAIR-TO-RELEASE-001"
        sha = "a" * 40
        invalid_bodies = {
            "missing marker": "\n".join(["TASK_ID=" + task, "EXPECTED_SOURCE_SHA=" + sha]),
            "duplicate marker": "\n".join([marker, marker, "TASK_ID=" + task, "EXPECTED_SOURCE_SHA=" + sha]),
            "missing task": "\n".join([marker, "EXPECTED_SOURCE_SHA=" + sha]),
            "duplicate task": "\n".join([marker, "TASK_ID=" + task, "TASK_ID=" + task, "EXPECTED_SOURCE_SHA=" + sha]),
            "missing source SHA": "\n".join([marker, "TASK_ID=" + task]),
            "duplicate source SHA": "\n".join([marker, "TASK_ID=" + task, "EXPECTED_SOURCE_SHA=" + sha, "EXPECTED_SOURCE_SHA=" + sha]),
            "malformed task ID": "\n".join([marker, "TASK_ID=bad task", "EXPECTED_SOURCE_SHA=" + sha]),
            "malformed source SHA": "\n".join([marker, "TASK_ID=" + task, "EXPECTED_SOURCE_SHA=ABC123"]),
        }
        for case, body in invalid_bodies.items():
            with self.subTest(case=case):
                result = self._run_issue_trigger_parser(body)
                self.assertNotEqual(0, result.returncode, case)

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
        self.assertIn(r"printf -v markdown_tick '\x60'", parser_source)
        self.assertIn(chr(36) + '{#markdown_tick}" -ne 1', parser_source)
        self.assertIn("$'\\x60'", parser_source)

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

    def test_live_signed_release_status_row_is_accepted_by_the_signed_workflow_parser(self):
        root = Path(__file__).resolve().parents[2]
        status_path = root / "brain" / "operations" / "00_WORK_STATUS.md"
        result = self._run_signed_release_status_row_parser(
            status_path.read_text(encoding="utf-8"),
            "JE-APP-REPAIR-TO-RELEASE-001",
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(
            ["READY_FOR_BUILD_COMMAND", "JE-APP-REPAIR-TO-RELEASE-001"],
            result.stdout.splitlines(),
        )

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
            ("MODIFY", "app/lib/example.PNG"),
            ("MODIFY", "app/lib/release.pem"),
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

    def test_v2_domain_is_versioned_frozen_from_repair_base_and_enforced_for_every_repair_commit(self):
        workflow = WORKFLOW.read_text(encoding="utf-8")
        preflight = workflow.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        self.assertIn("# APP_REPAIR_DOMAIN_V2_CONTRACT_START", workflow)
        self.assertIn("# APP_REPAIR_DOMAIN_V2_CONTRACT_END", workflow)
        self.assertIn('verify_app_repair_domain_v2_contract "$repair_base"', preflight)
        self.assertIn('cmp -s "$base_workflow" "$current_workflow"', preflight)
        self.assertIn('cmp -s "$base_checker" "$current_checker"', preflight)
        self.assertIn('app_repair_domain_v2_classify "$operation" "$path"', preflight)
        self.assertIn('app_repair_domain_v2_classify "$operation" "$changed_path"', preflight)
        self.assertIn("repair_commit_count=$((repair_commit_count + 1))", preflight)
        self.assertIn('test "$repair_commit_count" = "$cycles_used"', preflight)
        self.assertIn('grep -Fxq "$marker" <<< "$commit_message"', preflight)
        self.assertIn('grep -Fxq "JE-BUILD-APP-REPAIR: $task_id" <<< "$commit_message"', preflight)

    def test_signed_release_preflight_verifies_documentation_validation_run_and_job(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        for required in (
            "Documentation Validation run/job/result",
            "Documentation Validation exact SHA",
            'test "$documentation_validation_sha" = "$repair_base"',
            "/actions/runs/$documentation_run_id",
            "/jobs?per_page=100",
            '.path == ".github/workflows/documentation-validation.yml"',
            '.head_branch == "main"',
            '.head_sha == $documentation_sha',
            '.status == "completed"',
            '.conclusion == "success"',
            '.event == "push"',
            '.id == $expected_job_id',
            '"Markdown references and checker tests"',
        ):
            self.assertIn(required, preflight)

    def test_documentation_only_commits_do_not_invalidate_source_validation(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        self.assertIn('git merge-base --is-ancestor "$source_sha" "$expected_sha"', preflight)
        self.assertIn('git diff --name-status "$source_sha" "$expected_sha"', preflight)
        self.assertIn('git diff --quiet "$source_sha" "$expected_sha" --', preflight)
        self.assertIn('brain/operations/CHAT_TRANSFER.md|brain/operations/00_WORK_STATUS.md', preflight)
        self.assertNotIn('*.md|', preflight)
        self.assertIn('app/lib app/test app/assets', preflight)
        self.assertIn('tests/repository', preflight)

    def test_signed_release_preflight_verifies_exact_sha_source_validation_api(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        for required in (
            "actions: read",
            "contents: read",
            "Source Validation run/job",
            'test "$validation_sha" = "$source_sha"',
            'git merge-base --is-ancestor "$source_sha" "$expected_sha"',
            'git diff --quiet "$source_sha" "$expected_sha" --',
            "app/android scripts tests/repository",
            "/actions/runs/$validation_run_id",
            "/jobs?per_page=100",
            '.path == ".github/workflows/jexfyz-app-validation.yml"',
            '.head_branch == "main"',
            '.head_sha == $validation_sha',
            '.status == "completed"',
            '.conclusion == "success"',
            ".event == \"push\"",
            ".id == $expected_job_id",
        ):
            self.assertIn(required, preflight)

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
            '"app/android/gradle/**"',
            '".github/workflows/jexfyz-app-build-trigger.yml"',
            '"app/lib/**"',
            '"app/test/**"',
        ):
            self.assertIn(required, push_paths.group(1))
        self.assertIn("permissions:\n  contents: read", content)
        self.assertNotIn("flutter build apk", content)
        self.assertNotIn("gh release", content)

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



if __name__ == "__main__":
    unittest.main()
\\x60'", parser.group(1))

        ready = (
            "| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — "
            + tick + task_id + tick
            + "; signed Release, continuous repair |\\n"
        )
        result = self._run_signed_release_status_row_parser(ready, task_id)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(["READY_FOR_BUILD_COMMAND", task_id], result.stdout.splitlines())

        in_progress = (
            "| BUILD_APP_TASK | IN_PROGRESS — "
            + tick + task_id + tick + " |\\n"
        )
        result = self._run_signed_release_status_row_parser(in_progress, task_id)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(["IN_PROGRESS", task_id], result.stdout.splitlines())

    def test_signed_release_status_parser_rejects_wrong_and_prefix_colliding_ids(self):
        expected = "JE-APP-REPAIR-TO-RELEASE-001"
        tick = chr(96)
        for supplied in ("JE-APP-REPAIR-TO-RELEASE-002", expected + "-EXTRA"):
            with self.subTest(supplied=supplied):
                row = f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{supplied}{tick} |\\n"
                result = self._run_signed_release_status_row_parser(row, expected)
                self.assertNotEqual(0, result.returncode)
                self.assertIn("task ID mismatch", result.stderr)

    def test_signed_release_status_parser_rejects_missing_duplicate_invalid_and_malformed_rows(self):
        expected = "JE-APP-REPAIR-TO-RELEASE-001"
        tick = chr(96)
        missing = self._run_signed_release_status_row_parser("| CODE_WORK_PACKAGE | NONE |\\n", expected)
        self.assertNotEqual(0, missing.returncode)
        self.assertIn("found 0", missing.stderr)

        row = f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected}{tick} |\\n"
        duplicate = self._run_signed_release_status_row_parser(row + row, expected)
        self.assertNotEqual(0, duplicate.returncode)
        self.assertIn("found 2", duplicate.stderr)

        invalid_rows = (
            f"| BUILD_APP_TASK | DRAFT — {tick}{expected}{tick} |\\n",
            f"| BUILD_APP_TASK | NONE — {tick}{expected}{tick} |\\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {expected} |\\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected} |\\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected}; missing close |\\n",
            f"| BUILD_APP_TASK | READY_FOR_BUILD_COMMAND — {tick}{expected}{tick} ",
        )
        for malformed in invalid_rows:
            with self.subTest(malformed=malformed):
                result = self._run_signed_release_status_row_parser(malformed, expected)
                self.assertNotEqual(0, result.returncode)

    def test_live_signed_release_status_row_is_accepted_by_the_signed_workflow_parser(self):
        root = Path(__file__).resolve().parents[2]
        status_path = root / "brain" / "operations" / "00_WORK_STATUS.md"
        status_content = status_path.read_text(encoding="utf-8")
        rows = re.findall(r"(?m)^\|\s*BUILD_APP_TASK\s*\|", status_content)
        self.assertEqual(1, len(rows))
        result = self._run_signed_release_status_row_parser(
            status_content,
            "JE-APP-REPAIR-TO-RELEASE-001",
        )
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(
            ["READY_FOR_BUILD_COMMAND", "JE-APP-REPAIR-TO-RELEASE-001"],
            result.stdout.splitlines(),
        )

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
            ("MODIFY", "app/lib/example.PNG"),
            ("MODIFY", "app/lib/release.pem"),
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

    def test_v2_domain_is_versioned_frozen_from_repair_base_and_enforced_for_every_repair_commit(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        self.assertIn("# APP_REPAIR_DOMAIN_V2_CONTRACT_START", content)
        self.assertIn("# APP_REPAIR_DOMAIN_V2_CONTRACT_END", content)
        self.assertIn('verify_app_repair_domain_v2_contract "$repair_base"', preflight)
        self.assertIn('cmp -s "$base_workflow" "$current_workflow"', preflight)
        self.assertIn('cmp -s "$base_checker" "$current_checker"', preflight)
        self.assertIn('app_repair_domain_v2_classify "$operation" "$path"', preflight)
        self.assertIn('app_repair_domain_v2_classify "$operation" "$changed_path"', preflight)
        self.assertIn("repair_commit_count=$((repair_commit_count + 1))", preflight)
        self.assertIn('test "$repair_commit_count" = "$cycles_used"', preflight)
        self.assertIn('grep -Fxq "$marker" <<< "$commit_message"', preflight)
        self.assertIn('grep -Fxq "JE-BUILD-APP-REPAIR: $task_id" <<< "$commit_message"', preflight)

    def test_signed_release_preflight_verifies_documentation_validation_run_and_job(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        for required in (
            "Documentation Validation run/job/result",
            "Documentation Validation exact SHA",
            'test "$documentation_validation_sha" = "$repair_base"',
            "/actions/runs/$documentation_run_id",
            "/jobs?per_page=100",
            '.path == ".github/workflows/documentation-validation.yml"',
            '.head_branch == "main"',
            '.head_sha == $documentation_sha',
            '.status == "completed"',
            '.conclusion == "success"',
            '.event == "push"',
            '.id == $expected_job_id',
            '"Markdown references and checker tests"',
        ):
            self.assertIn(required, preflight)

    def test_documentation_only_commits_do_not_invalidate_source_validation(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        self.assertIn('git merge-base --is-ancestor "$source_sha" "$expected_sha"', preflight)
        self.assertIn('git diff --name-status "$source_sha" "$expected_sha"', preflight)
        self.assertIn('git diff --quiet "$source_sha" "$expected_sha" --', preflight)
        self.assertIn('brain/operations/CHAT_TRANSFER.md|brain/operations/00_WORK_STATUS.md', preflight)
        self.assertNotIn('*.md|', preflight)
        self.assertIn('app/lib app/test app/assets', preflight)
        self.assertIn('tests/repository', preflight)

    def test_signed_release_preflight_verifies_exact_sha_source_validation_api(self):
        content = WORKFLOW.read_text(encoding="utf-8")
        preflight = content.split("  preflight:\n", 1)[1].split("\n  build:\n", 1)[0]
        for required in (
            "actions: read",
            "contents: read",
            "Source Validation run/job",
            'test "$validation_sha" = "$source_sha"',
            'git merge-base --is-ancestor "$source_sha" "$expected_sha"',
            'git diff --quiet "$source_sha" "$expected_sha" --',
            "app/android scripts tests/repository",
            "/actions/runs/$validation_run_id",
            "/jobs?per_page=100",
            '.path == ".github/workflows/jexfyz-app-validation.yml"',
            '.head_branch == "main"',
            '.head_sha == $validation_sha',
            '.status == "completed"',
            '.conclusion == "success"',
            ".event == \"push\"",
            ".id == $expected_job_id",
        ):
            self.assertIn(required, preflight)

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
            '".github/workflows/jexfyz-app-build-trigger.yml"',
            '"app/lib/**"',
            '"app/test/**"',
        ):
            self.assertIn(required, push_paths.group(1))
        self.assertIn("permissions:\n  contents: read", content)
        self.assertNotIn("flutter build apk", content)
        self.assertNotIn("gh release", content)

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



if __name__ == "__main__":
    unittest.main()
