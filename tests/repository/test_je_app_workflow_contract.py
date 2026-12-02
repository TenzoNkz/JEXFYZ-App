from pathlib import Path
import unittest

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "jexfyz-app-build-trigger.yml"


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


if __name__ == "__main__":
    unittest.main()
