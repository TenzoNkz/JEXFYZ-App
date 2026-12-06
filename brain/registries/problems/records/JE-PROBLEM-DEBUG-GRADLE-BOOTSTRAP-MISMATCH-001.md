# JE-PROBLEM-DEBUG-GRADLE-BOOTSTRAP-MISMATCH-001 — Debug Gradle runtime bootstrap mismatch

- Status: RESOLVED_VERIFIED.
- Category: CI-WORKFLOW / BUILD.
- First reported: 2026-12-07 (Asia/Jakarta).
- Last updated: 2026-12-07 (Asia/Jakarta).
- Reporter / source: VERIFIED CI / SOURCE-INSPECTED.
- Severity / priority: HIGH.
- Confidence: HIGH.

## Owner-reported problem

Parent Phase 2 authorized a narrow correction after task 002's non-publishing Debug Build stopped before Flutter setup because its workflow required generated Gradle wrapper files intentionally not tracked in the repository. The Debug pipeline had to use the existing Gradle runtime setup without adding wrapper binaries to source control.

## Expected versus observed behavior

- Expected: install Gradle 9.3.1 at runtime, create a temporary executable gradlew launcher only if needed, verify tracked Flutter/Android inputs, and preserve owner, source, task, APK and artifact checks.
- Observed: the previous Debug workflow required app/android/gradlew, app/android/gradlew.bat and app/android/gradle/wrapper/gradle-wrapper.jar before Java/Flutter setup. These files are absent by design.
- User impact: task 002 reached its 3/3 repair cap without an APK or artifact; a fresh run-only task was needed after a separately authorized workflow correction.
- Frequency / recurrence: task-002 Debug run 47683021824 / job 146188191395; the same preflight assumption would recur on a new task.

## Affected system and environment

- Component / feature: JE X FYZ non-publishing Android Debug APK workflow.
- Repository / branch: TenzoNkz/JEXFYZ-App, main.
- Relevant source SHA / tree SHA: failing source ae2f6490c3d40ad01c5818a75c04c3f2839d9ed2; fixed Stage A SHA 7e465596a302efa6aec4720732558ed425cbd1b5; tree 3ca00bc4fb382c478dbc3d0faf681ea52a75b391.
- Versions: GitHub-hosted Ubuntu 24.04; Java 17; Flutter 3.47.2 stable; Gradle 9.3.1 runtime.
- Exact affected paths: .github/workflows/jexfyz-app-debug-build.yml; tests/repository/test_je_app_workflow_contract.py.
- Related IDs: DEC-BRAIN-023; BRAIN-JE-LOGOS-CLEAR-001 Amendment 1 / Phase 2; JE-DEBUG-APK-LATEST-002; JE-DEBUG-GRADLE-BOOTSTRAP-ALIGNMENT-001; JE-DEBUG-APK-LATEST-003.

## Reproduction and evidence

1. Start the guarded task-002 Debug Build using its exact authorized issue payload and source SHA.
2. Task 002 reached Verify complete Flutter project on main SHA ae2f6490c3d40ad01c5818a75c04c3f2839d9ed2.
3. Step 4 failed because the three Android wrapper files listed above were absent. Java/Flutter, Pub, formatter, analyzer, tests, APK and artifact steps were skipped.
4. Debug run 47683021824 / job 146188191395 / step 4; issue #53. Issue #52 is older task-001 history and remains untouched.
5. Evidence: https://github.com/TenzoNkz/JEXFYZ-App/actions/runs/47683021824
6. Classification: SOURCE-INSPECTED / LOG-VERIFIED / VERIFIED CI.

## Diagnosis

- Root cause: CONFIRMED.
- Explanation: Debug workflow diverged from Release runtime pattern. It required wrapper binaries although repository intentionally does not commit them; Release installs pinned Gradle 9.3.1 and creates a temporary executable shell launcher that delegates to installed Gradle.
- Supporting evidence: .github/workflows/jexfyz-app-build-trigger.yml uses action pin 8da46b539cd8fe6ab27ca75128919a18d757604c, Gradle 9.3.1 and the temporary executable shim. Stage A applied this pattern and added shell-fragment contract tests.
- Alternative causes ruled out: task-002 owner/title/body/task/source/repair and exact-SHA validation preflight passed before the project-verification failure. No later build result exists.
- Unknowns: task 003 must still prove the full Android Debug build and artifact/QC path. Stage A itself produces no APK, device or Release evidence.

## Resolution plan and authorization

- Matching tasks: JE-DEBUG-GRADLE-BOOTSTRAP-ALIGNMENT-001; JE-DEBUG-APK-LATEST-003; Parent DEC-BRAIN-023 Phase 2.
- Authorized implementation paths: MODIFY .github/workflows/jexfyz-app-debug-build.yml; MODIFY tests/repository/test_je_app_workflow_contract.py.
- Exclusions: no wrapper binaries/properties in Git; no App source/dependency/lockfile changes; preserve Java 17, Flutter 3.47.2, read-only permissions, owner/task/source gates, APK metadata/debug-certificate and artifact integrity; no Release workflow/secrets changes; no Firmware/hardware/physical work.
- Minimum repair: install pinned runtime Gradle 9.3.1; create only a temporary executable launcher when absent; verify tracked inputs and runtime version.
- Acceptance: exact two-path MODIFY diff; Documentation and Flutter Source Validation both SUCCESS on identical final SHA.
- Stop conditions: Stage A closed on 7e465596a302efa6aec4720732558ed425cbd1b5; task 003 run-only with zero repair cycles; any failed Debug/QC/artifact gate stops task 003.

## Resolution evidence

- Fix SHA: 7e465596a302efa6aec4720732558ed425cbd1b5.
- Changed paths: exactly the two authorized workflow/test paths.
- Tests actually run: repository unittest discovery through Documentation Validation; Flutter locked Pub, Dart formatter, Flutter analyzer and tests through Source Validation. Regression tests execute the actual workflow shell fragment in temporary directories.
- CI: Documentation run 47700300551 / job 146242574406 SUCCESS; Source Validation run 47700300623 / job 146242611317 SUCCESS; identical exact SHA. Ordinary-push Debug run 47700300741 / job 146242576538 SKIPPED, zero artifacts.
- APK/device evidence: task 002 produced no APK/artifact. Task 003 READY; no task-003 build/artifact/Release claimed yet.
- Final disposition: RESOLVED_VERIFIED for the workflow/bootstrap mismatch; task-003 QC remains pending.
- Verification: exact two-path diff; exact blob read-back; complete recursive JE tree; both validations passed on same SHA.
- Date verified: 2026-12-07.

## Occurrence and handoff history

- 2026-12-07: Stage A corrected the Debug workflow to use runtime Gradle 9.3.1 and a temporary executable launcher; exact-SHA Docs and Source Validation both passed. Task 003 became a fresh zero-repair run-only task only after both validations were terminal SUCCESS.

## Resume without the original chat

- Search terms: missing Android Gradle wrapper files; Verify complete Flutter project; Gradle 9.3.1 runtime shim.
- Current status: workflow/bootstrap problem RESOLVED_VERIFIED; task-003 Debug run/QC/artifact pending.
- Re-fetch: .github/workflows/jexfyz-app-debug-build.yml; tests/repository/test_je_app_workflow_contract.py; CHAT_TRANSFER.md; 00_WORK_STATUS.md; run 47683021824; Docs run 47700300551; Source run 47700300623.
- Task: JE-DEBUG-APK-LATEST-003 — READY_FOR_BUILD_COMMAND, run-only, zero repair cycles.
- Next action: create and inspect the fresh owner-authored task-003 issue; then verify its one Debug run and complete APK/artifact gates.
- Owner input required: NONE.
