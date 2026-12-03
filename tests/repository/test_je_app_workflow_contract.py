from pathlib import Path
import unittest
import re

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-build-trigger.yml"
DEBUG_WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-debug-build.yml"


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

    def test_debug_workflow_is_non_publishing_and_read_only_token(self):
        content = DEBUG_WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("permissions:\n  contents: read", content)
        self.assertNotIn("contents: write", content)
        self.assertNotIn("secrets.", content)
        self.assertNotIn("signingConfigs", content)
        self.assertNotIn("flutter build apk --release", content)
        self.assertNotIn("gh release", content)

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
