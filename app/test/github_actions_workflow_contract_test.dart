// AI-MEMORY / TEST CONTRACT
// Static source-contract checks for the guarded App release workflow.
// These checks protect authorization, credential scope and release gates;
// they do not execute GitHub Actions or prove a published build.

import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

String _namedStep(String workflow, String name) {
  final marker = '      - name: $name\n';
  final start = workflow.indexOf(marker);
  if (start < 0) {
    throw StateError('Missing workflow step: $name');
  }
  final next = workflow.indexOf('\n      - name: ', start + marker.length);
  return workflow.substring(start, next < 0 ? workflow.length : next);
}

void main() {
  late String workflow;
  late String validationOnlyWorkflow;

  setUpAll(() {
    workflow = File('../.github/workflows/jexfyz-app-build-trigger.yml')
        .readAsStringSync();
    validationOnlyWorkflow = File(
      '../.github/workflows/jexfyz-app-validation.yml',
    ).readAsStringSync();
  });

  test(
    'only a successful owner-authored Validation Only event can enter the release workflow',
    () {
      for (final fragment in [
        '  workflow_run:',
        '    workflows:',
        '      - JE X FYZ — Validation Only',
        '    types:',
        '      - completed',
        '    branches:',
        '      - main',
      ]) {
        expect(workflow, contains(fragment));
      }
      for (final guard in [
        "github.event.workflow_run.name == 'JE X FYZ — Validation Only'",
        "github.event.workflow_run.head_branch == 'main'",
        "github.event.workflow_run.event == 'push'",
        "github.event.workflow_run.conclusion == 'success'",
        'github.event.workflow_run.actor.login == github.repository_owner',
      ]) {
        expect(workflow, contains(guard));
      }
      expect(
        workflow,
        contains('No active signed-release task. Automatic build is a no-op.'),
      );
      expect(
        workflow,
        contains(
          'This validation commit did not update both task records. Automatic build is a no-op.',
        ),
      );
      expect(
        RegExp(
          r'^  (?:issues|push|pull_request|workflow_dispatch):',
          multiLine: true,
        ).hasMatch(workflow),
        isFalse,
      );
      expect(workflow, isNot(contains('github.event.issue.')));
      expect(workflow, isNot(contains('JEXFYZ_EKSEKUSI_BUILD_TRIGGER_V1')));
      expect(workflow, contains('group: jexfyz-cooler-build'));
      expect(workflow, contains('cancel-in-progress: false'));
      expect(workflow, contains('queue: max'));
    },
  );

  test(
    'every direct third-party action is pinned to its verified full commit SHA',
    () {
      final uses = RegExp(
        r'^\s+uses:\s*([^\s#]+)',
        multiLine: true,
      ).allMatches(workflow).map((match) => match.group(1)!).toList();

      expect(uses, [
        'actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803',
        'actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803',
        'actions/setup-java@d1374f8ac74474200d16ef8ecee22c7ae7a51880',
        'subosito/flutter-action@1a449444c387b1966244ae4d4f8c696479add0b2',
        'gradle/actions/setup-gradle@8da46b539cd8fe6ab27ca75128919a18d757604c',
        'actions/upload-artifact@ea165f8d65b6e75b540449e92b4886f43607fa02',
        'actions/download-artifact@d3f86a106a0bac45b974a628896c90dbdf5c8093',
      ]);
      for (final reference in uses) {
        expect(
          reference,
          matches(RegExp(r'^.+@[0-9a-f]{40}$')),
          reason: 'Action reference is not immutable: $reference',
        );
      }
    },
  );

  test(
    'checkout drops its token and nested Flutter cache action stays disabled',
    () {
      final preflightCheckout = _namedStep(
        workflow,
        'Checkout main with complete ancestry',
      );
      final buildCheckout = _namedStep(workflow, 'Checkout validated source');
      expect(preflightCheckout, contains('fetch-depth: 0'));
      expect(preflightCheckout, contains('persist-credentials: false'));
      expect(buildCheckout, contains('persist-credentials: false'));

      final flutter = _namedStep(workflow, 'Set up Flutter');
      expect(flutter, contains('cache: false'));
    },
  );

  test('main-only Validation Only disables the composite action cache', () {
    expect(
      _namedStep(validationOnlyWorkflow, 'Set up Flutter'),
      contains('cache: false'),
    );
  });

  test('Validation Only is direct-main, read-only and cannot mutate repository refs', () {
    expect(
      RegExp(
        r'^  push:\n    branches:\n      - main$',
        multiLine: true,
      ).hasMatch(validationOnlyWorkflow),
      isTrue,
    );
    expect(
      RegExp(
        r'^permissions:\n  contents: read$',
        multiLine: true,
      ).hasMatch(validationOnlyWorkflow),
      isTrue,
    );
    expect(validationOnlyWorkflow, contains('persist-credentials: false'));
    expect(
      validationOnlyWorkflow,
      contains('dart format --output=none --set-exit-if-changed lib test'),
    );
    expect(
      validationOnlyWorkflow,
      contains('flutter analyze --no-fatal-infos'),
    );
    expect(validationOnlyWorkflow, contains('flutter test'));
    expect(validationOnlyWorkflow, isNot(contains('pull_request:')));
    expect(validationOnlyWorkflow, isNot(contains('contents: write')));
    expect(validationOnlyWorkflow, isNot(contains('git push')));
    expect(validationOnlyWorkflow, isNot(contains('dart format lib test')));
    expect(
      File('../.github/workflows/jexfyz-app-pr-validation.yml').existsSync(),
      isFalse,
    );
  });

  test('write permission is denied by default and granted only to the guarded release job', () {
    expect(workflow, contains('\npermissions: {}\n'));
    expect(workflow, contains('\n    permissions:\n      contents: write\n'));
    expect(
      RegExp(r'^\s*permissions:', multiLine: true).allMatches(workflow),
      hasLength(4),
    );
    expect(
      RegExp(r'^\s*contents:\s*write\s*', multiLine: true).allMatches(workflow),
      hasLength(1),
    );
  });

  test(
    'keystore and signing credentials are scoped to steps that consume them',
    () {
      final prepare = _namedStep(
        workflow,
        'Prepare production release signing',
      );
      expect(
        prepare,
        contains(
          r'ANDROID_KEYSTORE_BASE64: ${{ secrets.ANDROID_KEYSTORE_BASE64 }}',
        ),
      );
      expect(
        RegExp(r'ANDROID_KEYSTORE_BASE64:').allMatches(prepare),
        hasLength(1),
      );
      for (final secret in [
        'ANDROID_KEYSTORE_PASSWORD',
        'ANDROID_KEY_ALIAS',
        'ANDROID_KEY_PASSWORD',
      ]) {
        expect(prepare, isNot(contains(secret)));
      }

      final build = _namedStep(workflow, 'Build latest release APK');
      final enforce = _namedStep(workflow, 'Enforce V1/V2/V3 APK signing');
      final verify = _namedStep(workflow, 'Verify APK signature');
      for (final secret in [
        'ANDROID_KEYSTORE_PASSWORD',
        'ANDROID_KEY_ALIAS',
        'ANDROID_KEY_PASSWORD',
      ]) {
        expect(build, contains('secrets.$secret'));
        expect(enforce, contains('secrets.$secret'));
        expect(
          RegExp(RegExp.escape('secrets.$secret')).allMatches(workflow),
          hasLength(2),
          reason: '$secret must be exposed only to the build and signing steps',
        );
      }
      expect(verify, isNot(contains('secrets.ANDROID_')));

      final environmentWrites = workflow
          .split('\n')
          .where((line) => line.contains('GITHUB_ENV'))
          .toList();
      expect(environmentWrites, hasLength(1));
      expect(environmentWrites.single, contains('ANDROID_KEYSTORE_FILE='));
      for (final secret in [
        'ANDROID_KEYSTORE_PASSWORD',
        'ANDROID_KEY_ALIAS',
        'ANDROID_KEY_PASSWORD',
        'ANDROID_KEYSTORE_BASE64',
      ]) {
        expect(environmentWrites.single, isNot(contains(secret)));
      }
    },
  );

  test('Actions API tokens are scoped to the preflight, build checks and publisher jobs', () {
    final preflightStart = workflow.indexOf('\n  preflight:\n');
    final buildStart = workflow.indexOf('\n  build:\n');
    final publisherStart = workflow.indexOf('\n  publish:\n');
    expect(preflightStart, greaterThanOrEqualTo(0));
    expect(buildStart, greaterThan(preflightStart));
    expect(publisherStart, greaterThan(buildStart));

    final preflight = workflow.substring(preflightStart, buildStart);
    final build = workflow.substring(buildStart, publisherStart);
    final publisher = workflow.substring(publisherStart);
    expect(preflight, contains('actions: read'));
    expect(preflight, contains(r'GH_TOKEN: ${{ github.token }}'));
    expect(build, contains(r'GH_TOKEN: ${{ github.token }}'));
    expect(publisher, contains(r'GH_TOKEN: ${{ github.token }}'));
    expect(preflight, isNot(contains('contents: write')));
    expect(build, isNot(contains('contents: write')));
    expect(publisher, contains('contents: write'));
    expect(
      RegExp(r'^\s*GH_TOKEN:', multiLine: true).allMatches(workflow),
      hasLength(6),
    );

    for (final stepName in [
      'Reconfirm validated source is still current main',
      'Reconfirm current main before production signing',
      'Reconfirm current main before Release publication',
      'Publish APK and corresponding source to GitHub Release',
      'Verify downloaded GitHub Release asset',
    ]) {
      expect(
        _namedStep(workflow, stepName),
        contains(r'GH_TOKEN: ${{ github.token }}'),
      );
    }
  });

  test(
    'release validation, signing and artifact integrity gates remain present',
    () {
      for (final gate in [
        'flutter analyze --no-fatal-infos',
        'flutter test',
        './gradlew --no-daemon :app:testDebugUnitTest',
        'flutter build apk --release --obfuscate --split-debug-info=build/symbols',
        'Verified using v1 scheme (JAR signing): true',
        'Verified using v2 scheme (APK Signature Scheme v2): true',
        'Verified using v3 scheme (APK Signature Scheme v3): true',
        r'test "$TAG_TARGET_SHA" = "$SOURCE_SHA"',
        r'test "$APK_COUNT" = "1"',
        r'test "$ASSET_COUNT" = "2"',
      ]) {
        expect(
          workflow,
          contains(gate),
          reason: 'Required release gate missing: $gate',
        );
      }
      expect(
        workflow,
        contains(
          'EXPECTED_SIGNING_CERT_SHA256: "dd6ca6bec4e8f4d594214730426048c06081c2e977dfd8f260606849c2c2e0e0"',
        ),
      );
    },
  );

  test('Floating Monitor audit follows the dedicated bridge module and native method contract', () {
    final audit = _namedStep(
      workflow,
      'JE X FYZ security and architecture audit',
    );

    expect(
      audit,
      contains(
        'floating_bridge = Path("lib/floating_monitor_bridge.dart").read_text(encoding="utf-8")',
      ),
    );
    expect(audit, contains("MethodChannel('je_x_fyz/floating')"));
    expect(audit, contains('missing_floating_methods'));
    expect(
      audit,
      contains(
        'floating_models = Path("lib/floating_monitor_models.dart").read_text(encoding="utf-8")',
      ),
    );
    expect(
      audit,
      contains(
        'if "metricSchemaVersion" not in floating_models or "fromStored" not in floating_models:',
      ),
    );
    expect(
      audit,
      isNot(
        contains(
          'if "metricSchemaVersion" not in floating or "fromStored" not in floating:',
        ),
      ),
    );
    expect(
      audit,
      isNot(
        contains("if \"MethodChannel('je_x_fyz/floating')\" not in floating:"),
      ),
    );

    for (final method in [
      'hasOverlayPermission',
      'openOverlaySettings',
      'startFloatingMonitor',
      'stopFloatingMonitor',
      'updateFloatingConfig',
      'updateFloatingData',
      'getFloatingRuntimeState',
    ]) {
      expect(audit, contains(method));
    }
  });

  test('debug-only Android Gradle tasks do not require production signing credentials', () {
    final androidBuild = File('android/app/build.gradle').readAsStringSync();

    expect(androidBuild, contains('gradle.taskGraph.whenReady'));
    expect(
      androidBuild,
      contains(
        "task.project.path == ':app' &&\n                task.name.toLowerCase().contains('release')",
      ),
    );
    expect(
      androidBuild,
      contains('if (releaseVariantRequested && !productionSigningReady)'),
    );
    expect(androidBuild, contains('if (productionSigningReady) {'));
    expect(androidBuild, contains('signingConfig signingConfigs.release'));
    expect(
      androidBuild,
      isNot(contains('if (!productionSigningReady)')),
      reason: 'Signing credentials must not block debug-only Gradle tasks.',
    );
    expect(androidBuild, contains('versionName "Telegram @horizontalzzz"'));
  });

  test('Debug Build App workflow is separately guarded, non-publishing and task-scoped', () {
    final debugWorkflow = File(
      '../.github/workflows/jexfyz-app-debug-build.yml',
    ).readAsStringSync();
    expect(debugWorkflow, contains('JEXFYZ_APP_DEBUG_BUILD_V1'));
    expect(
      debugWorkflow,
      contains("github.event.issue.user.login == github.repository_owner"),
    );
    expect(debugWorkflow, contains('READY_FOR_BUILD_COMMAND'));
    expect(debugWorkflow, contains('Exact source SHA:'));
    expect(debugWorkflow, contains('WRITE_OBJECTIVE:'));
    expect(debugWorkflow, contains('WRITE_SCOPE:'));
    expect(debugWorkflow, contains('REPAIR_BASE_SHA:'));
    expect(debugWorkflow, contains('MAX_REPAIR_CYCLES:'));
    expect(debugWorkflow, contains('REPAIR_RETRY_ENABLED:'));
    expect(debugWorkflow, contains('REPAIR_COMMIT_MARKER:'));
    expect(
      debugWorkflow,
      contains(r'failure="$(field "Failing step record")"'),
    );
    expect(debugWorkflow, contains('git diff --name-status'));
    expect(debugWorkflow, isNot(contains('REPAIR_ALLOWLIST:')));
    expect(debugWorkflow, contains('permissions:\n  contents: read'));
    expect(debugWorkflow, isNot(contains('contents: write')));
    expect(debugWorkflow, isNot(contains('secrets.')));
    expect(debugWorkflow, isNot(contains('flutter build apk --release')));
    expect(debugWorkflow, contains('flutter build apk --debug'));
    expect(debugWorkflow, contains('sha256sum'));
    expect(debugWorkflow, contains('cmp --silent'));
  });
}
Formatted 1 file (1 changed) in 0.01 seconds.
