from pathlib import Path
import unittest
import re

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
        self.assertIn("permissions:\n  actions: read\n  contents: read", content)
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
