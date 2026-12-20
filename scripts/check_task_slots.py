#!/usr/bin/env python3
"""Fail-closed task-slot contract for JE X FYZ."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "brain" / "operations" / "00_WORK_STATUS.md"
CHECKPOINT = ROOT / "brain" / "operations" / "CHAT_TRANSFER.md"
STARTERS = ROOT / "brain" / "operations" / "CHAT_TRANSFER_PROMPTS.md"
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
STATUS_VALUES = {"DRAFT", "BLOCKED", "READY_FOR_BUILD_COMMAND", "IN_PROGRESS", "COMPLETED", "SUPERSEDED"}


APP_REPAIR_ANDROID_BUILD_PATHS = frozenset(
    {
        "app/android/app/build.gradle",
        "app/android/build.gradle",
        "app/android/settings.gradle",
        "app/android/gradle.properties",
        "app/android/app/proguard-rules.pro",
    }
)
APP_REPAIR_KOTLIN_ROOTS = (
    "app/android/app/src/main/kotlin/",
    "app/android/app/src/test/kotlin/",
)


def _is_app_repair_path(path: str) -> bool:
    if path in APP_REPAIR_ANDROID_BUILD_PATHS:
        return True
    if path.startswith(("app/lib/", "app/test/")) and path.endswith(".dart"):
        return True
    return any(path.startswith(root) for root in APP_REPAIR_KOTLIN_ROOTS) and path.endswith(".kt")



# APP_REPAIR_DOMAIN_V2_CONTRACT_START
APP_REPAIR_DOMAIN_V2_TOKEN = "APP_REPAIR_DOMAIN_V2"
APP_REPAIR_DOMAIN_V2_METADATA_PATHS = frozenset(
    {
        "brain/operations/CHAT_TRANSFER.md",
        "brain/operations/00_WORK_STATUS.md",
    }
)
APP_REPAIR_DOMAIN_V2_ALLOWED_EXACT_PATHS = frozenset(
    {
        ".github/workflows/jexfyz-app-build-trigger.yml",
        ".github/workflows/jexfyz-app-validation.yml",
        "app/android/app/build.gradle",
        "app/android/build.gradle",
        "app/android/settings.gradle",
        "app/android/gradle.properties",
        "app/android/app/proguard-rules.pro",
        "app/android/gradle/wrapper/gradle-wrapper.properties",
        "app/android/gradlew",
        "app/pubspec.yaml",
        "app/pubspec.lock",
        "docs/templates/BUILD_APP_TASK_TEMPLATE.md",
        "docs/validation/APP_BUILD_NOTES.md",
    }
)
APP_REPAIR_DOMAIN_V2_PROTECTED_EXACT_PATHS = frozenset(
    {
        ".github/workflows/jexfyz-app-debug-build.yml",
        "app/android/app/src/main/AndroidManifest.xml",
        "app/android/app/google-services.json",
        "app/android/google-services.json",
        "app/lib/main.dart",
        "app/lib/app_security.dart",
        "app/lib/p1_ack_waiters.dart",
        "app/lib/p1_command_contract.dart",
        "app/lib/p1_frame_decoder.dart",
        "app/lib/p1_telemetry_contract.dart",
        "app/lib/firebase_options.dart",
        "app/test/app_security_test.dart",
        "app/test/firmware_qc_contract_test.dart",
        "app/test/home_notify_ota_copy_test.dart",
        "app/test/p1_ack_waiters_test.dart",
        "app/test/p1_command_contract_test.dart",
        "app/test/p1_frame_decoder_test.dart",
        "app/test/p1_telemetry_contract_test.dart",
        "app/android/app/src/main/kotlin/com/horizontalzzz/jexfyz/MainActivity.kt",
    }
)
APP_REPAIR_DOMAIN_V2_PROTECTED_ROOTS = (
    "firmware/",
    "hardware/",
    "app/assets/",
    "app/android/app/src/main/res/",
    "app/android/app/src/androidTest/",
    "secrets/",
    "credentials/",
    "certificates/",
    "keys/",
)
APP_REPAIR_DOMAIN_V2_PROTECTED_SUFFIXES = (
    ".apk",
    ".aab",
    ".aar",
    ".jar",
    ".so",
    ".jks",
    ".keystore",
    ".p12",
    ".pfx",
    ".pem",
    ".key",
    ".crt",
    ".cer",
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
    ".gif",
    ".ico",
)


def app_repair_domain_v2_classify(path: str, operation: str = "MODIFY") -> str | None:
    """Return implementation/metadata for the fixed V2 domain, else None."""
    if operation not in {"ADD", "MODIFY"}:
        return None
    if (
        not path
        or path.startswith("/")
        or "\\" in path
        or "//" in path
        or any(part in {"", ".", ".."} for part in path.split("/"))
    ):
        return None

    lowered = path.lower()
    name = path.rsplit("/", 1)[-1].lower()
    if path in APP_REPAIR_DOMAIN_V2_METADATA_PATHS:
        return "metadata" if operation == "MODIFY" else None
    if path in APP_REPAIR_DOMAIN_V2_PROTECTED_EXACT_PATHS:
        return None
    if any(path.startswith(root) for root in APP_REPAIR_DOMAIN_V2_PROTECTED_ROOTS):
        return None
    if any(token in name for token in ("ota", "p1", "firmware", "firebase", "security", "identity", "signing", "ble", "bluetooth", "gatt", "radio", "permission")):
        return None
    if (
        name.startswith(".env")
        or name in {"key.properties", "google-services.json", ".firebaserc"}
        or lowered.endswith(APP_REPAIR_DOMAIN_V2_PROTECTED_SUFFIXES)
        or (lowered.endswith(".lock") and path != "app/pubspec.lock")
        or "firebase" in name
        or "signing" in path.lower()
    ):
        return None

    if path in APP_REPAIR_DOMAIN_V2_ALLOWED_EXACT_PATHS:
        return "implementation"
    if path.startswith("app/lib/") and path.endswith(".dart"):
        return "implementation"
    if path.startswith("app/test/") and path.endswith(".dart"):
        return "implementation"
    if path.startswith(("app/android/app/src/main/kotlin/", "app/android/app/src/test/kotlin/")) and path.endswith(".kt"):
        return "implementation"
    if path.startswith(("app/android/app/src/main/java/", "app/android/app/src/test/java/")) and path.endswith(".java"):
        return "implementation"
    if path.startswith("app/android/") and path.endswith((".gradle", ".gradle.kts", ".properties", ".toml")):
        return "implementation"
    if path.startswith("scripts/") and path.endswith((".py", ".sh")):
        return "implementation"
    if path.startswith("tests/repository/") and path.endswith(".py"):
        return "implementation"
    return None
# APP_REPAIR_DOMAIN_V2_CONTRACT_END


def _slot(status: str, name: str) -> str:
    rows = re.findall(rf"^\|\s*{re.escape(name)}\s*\|\s*(.*?)\s*\|", status, re.M)
    if len(rows) != 1:
        raise ValueError(f"{name}: expected exactly one current status row; found {len(rows)}")
    return rows[0].strip()


def _field(packet: str, label: str) -> str:
    match = re.search(rf"^-\s*{re.escape(label)}\s*(.*?)\s*$", packet, re.M)
    return match.group(1).strip() if match else ""


def _field_count(packet: str, label: str) -> int:
    return len(re.findall(rf"^-\s*{re.escape(label)}\s*.*$", packet, re.M))


def _none_placeholder(active: str, name: str) -> list[str]:
    errors: list[str] = []
    headings = re.findall(rf"^###\s*{re.escape(name)}\s*[—-]\s*NONE\s*$", active, re.M)
    if len(headings) != 1:
        errors.append(f"{name}: NONE requires exactly one matching '### {name} — NONE' placeholder; found {len(headings)}.")
        return errors
    start = active.find(headings[0])
    packet = active[start:]
    next_heading = re.search(r"^###\s+", packet[len(headings[0]):], re.M)
    if next_heading:
        packet = packet[: len(headings[0]) + next_heading.start()]
    states = re.findall(r"^-\s*Status:\s*(.*?)\s*$", packet, re.M)
    if states != ["`NONE`"]:
        errors.append(f"{name}: NONE placeholder must contain exactly one '- Status: `NONE`' line.")
    return errors


def _starter_errors(starters: str) -> list[str]:
    errors: list[str] = []
    required = ((1, "Diskusi!"), (2, "Eksekusi Code Full!"), (3, "Eksekusi Build App!"))
    for number, role in required:
        matches = re.findall(
            rf"^##\s*{number}\.\s*{re.escape(role)}\s*\n\s*~~~text\s*\n([^\n]+)",
            starters,
            re.M,
        )
        if len(matches) != 1:
            errors.append(f"{role} starter heading/block must exist exactly once; found {len(matches)}.")
        elif matches[0].strip() != role:
            errors.append(f"{role} starter must begin with the exact bare command {role}.")
    blocks = re.findall(r"(?ms)^~~~text\s*\n([^\n]+)\n.*?^~~~\s*$", starters)
    if len(blocks) != 3:
        errors.append(f"Exactly three active role starter blocks are required; found {len(blocks)}.")
    if any(line.strip() == "Perbaiki!" for line in blocks):
        errors.append("Retired Perbaiki! must not be published as an active starter.")
    return errors


def _scope_errors(scope: str) -> list[str]:
    errors: list[str] = []
    entries = [part.strip() for part in scope.split(";") if part.strip()]
    if not entries:
        return ["BUILD_APP_TASK: WRITE_SCOPE must contain exact path/operation entries or NONE."]
    if len(entries) != len(set(entries)):
        errors.append("BUILD_APP_TASK: WRITE_SCOPE contains duplicate entries.")
    for entry in entries:
        match = re.fullmatch(r"(MODIFY|ADD|DELETE)\s+([A-Za-z0-9_./-]+)", entry)
        if not match:
            errors.append(f"BUILD_APP_TASK: invalid WRITE_SCOPE entry: {entry}")
            continue
        path = match.group(2)
        if path.startswith("/") or ".." in path.split("/") or "*" in path:
            errors.append(f"BUILD_APP_TASK: WRITE_SCOPE must use a safe exact relative path: {entry}")
            continue
        lowered = path.lower()
        prohibited = (
            path.startswith(("firmware/", "hardware/", "secrets/", "credentials/", "keys/"))
            or any(token in lowered for token in (
                "pubspec.yaml", "pubspec.lock", "gradle-wrapper", "key.properties",
                ".jks", ".keystore", ".p12", ".pem", ".lock",
            ))
            or path in {".github/workflows/jexfyz-app-build-trigger.yml", ".github/workflows/jexfyz-app-debug-build.yml"}
        )
        if prohibited:
            errors.append(f"BUILD_APP_TASK: prohibited high-impact or dependency path: {path}")
            continue
        if not _is_app_repair_path(path):
            errors.append(
                "BUILD_APP_TASK: path is outside the approved App repair envelope "
                "(App Dart, Flutter tests, named Kotlin source or approved Android build file): "
                f"{path}"
            )
    return errors


def _status_slot_identity(value: str) -> tuple[str, str | None]:
    if value == "NONE" or value.startswith("NONE —"):
        return ("NONE", None)
    match = re.fullmatch(
        r"(DRAFT|BLOCKED|READY_FOR_BUILD_COMMAND|IN_PROGRESS|COMPLETED|SUPERSEDED)"
        r"\s+—\s+\x60([A-Z][A-Z0-9]+(?:-[A-Z0-9]+)+)\x60(?:\s*;\s*[^|]+)?",
        value,
    )
    if not match:
        raise ValueError(
            "BUILD_APP_TASK status row must contain an allowed state, one backticked task ID "
            "and an optional semicolon suffix."
        )
    return (match.group(1), match.group(2))


def validate(status: str, checkpoint: str, starters: str) -> list[str]:
    errors: list[str] = []
    try:
        code_slot = _slot(status, "CODE_WORK_PACKAGE")
        build_slot = _slot(status, "BUILD_APP_TASK")
    except ValueError as exc:
        return [str(exc)]

    active = checkpoint.split("<!-- ACTIVE_CHECKPOINT_START -->", 1)[-1].split(
        "<!-- ACTIVE_CHECKPOINT_END -->", 1
    )[0]
    errors.extend(_starter_errors(starters))
    if re.search(r"^\|\s*(?:APP_EXECUTION_TASK|CODE_EXECUTION_TASK)\s*\|", status, re.M):
        errors.append("Retired task alias must not appear in current status slots.")

    if code_slot.upper().startswith("NONE"):
        errors.extend(_none_placeholder(active, "CODE_WORK_PACKAGE"))
    if build_slot.upper().startswith("NONE"):
        errors.extend(_none_placeholder(active, "BUILD_APP_TASK"))
        return errors

    try:
        slot_state, task_id = _status_slot_identity(build_slot)
    except ValueError as exc:
        errors.append(str(exc))
        return errors
    if slot_state == "NONE" or task_id is None:
        errors.append("BUILD_APP_TASK: non-NONE status row must identify one active task.")
        return errors

    headings = re.findall(
        rf"^###\s*BUILD_APP_TASK\s*[—-]\s*{re.escape(task_id)}\b[^\n]*$",
        active,
        re.M,
    )
    if len(headings) != 1:
        errors.append(f"BUILD_APP_TASK: expected one active packet heading for {task_id}.")
        return errors

    start = active.find(headings[0])
    packet = active[start:]
    next_heading = re.search(r"^###\s+", packet[len(headings[0]):], re.M)
    if next_heading:
        packet = packet[: len(headings[0]) + next_heading.start()]

    required = (
        "Status:",
        "Exact source SHA:",
        "Exact recursive source tree SHA:",
        "Source Validation run/job/result:",
        "Source Validation exact SHA:",
        "Documentation Validation run/job/result:",
        "Documentation Validation exact SHA:",
        "REPAIR_BASE_SHA:",
        "WRITE_OBJECTIVE:",
        "WRITE_SCOPE:",
        "MAX_REPAIR_CYCLES:",
        "REPAIR_RETRY_ENABLED:",
        "REPAIR_COMMIT_MARKER:",
        "Failing step record:",
    )
    for label in required:
        count = _field_count(packet, label)
        if count == 0:
            errors.append(f"BUILD_APP_TASK: missing {label}")
        elif count != 1:
            errors.append(f"BUILD_APP_TASK: expected exactly one {label}; found {count}.")

    for label in ("Build mode:", "Repair mode:", "Owner authorization:", "REPAIR_CYCLES_USED:"):
        count = _field_count(packet, label)
        if count > 1:
            errors.append(f"BUILD_APP_TASK: expected at most one {label}; found {count}.")

    state = _field(packet, "Status:").split()[0].strip(chr(96))
    if state not in STATUS_VALUES:
        errors.append(f"BUILD_APP_TASK: unsupported task state {state!r}.")
    if state != slot_state:
        errors.append(
            f"BUILD_APP_TASK: status row state {slot_state!r} does not match packet state {state!r}."
        )

    source_sha = _field(packet, "Exact source SHA:")
    tree_sha = _field(packet, "Exact recursive source tree SHA:")
    repair_base = _field(packet, "REPAIR_BASE_SHA:")
    if not SHA_RE.fullmatch(source_sha):
        errors.append("BUILD_APP_TASK: Exact source SHA must be 40 lowercase hexadecimal characters.")
    if not SHA_RE.fullmatch(tree_sha):
        errors.append("BUILD_APP_TASK: Exact recursive source tree SHA must be 40 lowercase hexadecimal characters.")
    if not SHA_RE.fullmatch(repair_base):
        errors.append("BUILD_APP_TASK: REPAIR_BASE_SHA must be a 40-character commit SHA.")

    validation = _field(packet, "Source Validation run/job/result:")
    validation_sha = _field(packet, "Source Validation exact SHA:")
    documentation_validation = _field(packet, "Documentation Validation run/job/result:")
    documentation_validation_sha = _field(packet, "Documentation Validation exact SHA:")
    if not re.fullmatch(r"\s*\d{8,}\s*/\s*\d{8,}\s*/\s*SUCCESS\s*", validation):
        errors.append("BUILD_APP_TASK: Source Validation must record exactly one numeric run ID, job ID and SUCCESS result.")
    if not re.fullmatch(r"\s*\d{8,}\s*/\s*\d{8,}\s*/\s*SUCCESS\s*", documentation_validation):
        errors.append("BUILD_APP_TASK: Documentation Validation must record exactly one numeric run ID, job ID and SUCCESS result.")
    if source_sha and validation_sha != source_sha:
        errors.append("BUILD_APP_TASK: Source Validation exact SHA must equal Exact source SHA.")
    if not SHA_RE.fullmatch(documentation_validation_sha):
        errors.append("BUILD_APP_TASK: Documentation Validation exact SHA must be a 40-character commit SHA.")

    objective = _field(packet, "WRITE_OBJECTIVE:")
    scope = _field(packet, "WRITE_SCOPE:")
    retry = _field(packet, "REPAIR_RETRY_ENABLED:").upper()
    marker = _field(packet, "REPAIR_COMMIT_MARKER:")
    failure = _field(packet, "Failing step record:")
    build_mode = _field(packet, "Build mode:")
    repair_mode = _field(packet, "Repair mode:")
    owner_authorization = _field(packet, "Owner authorization:")
    domain_activation_state = _field(packet, "Repair domain activation state:")
    cycles_raw = _field(packet, "MAX_REPAIR_CYCLES:")
    cycles_used_raw = _field(packet, "REPAIR_CYCLES_USED:")

    mode_fields_present = any((build_mode, repair_mode, owner_authorization))
    mode_fields_complete = all((build_mode, repair_mode, owner_authorization))
    if mode_fields_present and not mode_fields_complete:
        errors.append("BUILD_APP_TASK: signed Release mode requires Build mode, Repair mode and Owner authorization together.")

    continuous_mode = (
        build_mode == "SIGNED_GITHUB_RELEASE"
        and repair_mode == "CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER"
        and owner_authorization == "DEC-BRAIN-024"
    )
    domain_state_count = _field_count(packet, "Repair domain activation state:")
    if continuous_mode and domain_state_count != 1:
        errors.append("BUILD_APP_TASK: continuous signed Release task requires exactly one Repair domain activation state field.")
    if mode_fields_complete and not continuous_mode:
        errors.append("BUILD_APP_TASK: unsupported signed Release mode or owner authorization.")
    if continuous_mode:
        if documentation_validation != validation:
            errors.append("BUILD_APP_TASK: continuous signed Release must use the same unified validation run/job for source and documentation checks.")
        if documentation_validation_sha != source_sha:
            errors.append("BUILD_APP_TASK: Documentation Validation exact SHA must equal the current Exact source SHA.")
    elif repair_base and documentation_validation_sha != repair_base:
        errors.append("BUILD_APP_TASK: historical finite-scope Documentation Validation exact SHA must equal REPAIR_BASE_SHA.")
    cycles_used = 0
    if cycles_raw == "UNBOUNDED":
        if not continuous_mode:
            errors.append(
                "BUILD_APP_TASK: UNBOUNDED repair requires SIGNED_GITHUB_RELEASE, "
                "CONTINUOUS_UNTIL_RELEASE_SUCCESS_OR_CONCRETE_BLOCKER and DEC-BRAIN-024."
            )
        if not cycles_used_raw:
            errors.append("BUILD_APP_TASK: continuous repair requires REPAIR_CYCLES_USED.")
        else:
            try:
                cycles_used = int(cycles_used_raw)
                if cycles_used < 0:
                    raise ValueError
            except ValueError:
                cycles_used = -1
                errors.append("BUILD_APP_TASK: REPAIR_CYCLES_USED must be a non-negative integer.")
        if scope.upper() == "NONE":
            errors.append("BUILD_APP_TASK: continuous signed Release repair requires a non-empty WRITE_SCOPE.")
            errors.append("BUILD_APP_TASK: UNBOUNDED repair is prohibited for run-only tasks.")
        if not SHA_RE.fullmatch(repair_base):
            errors.append("BUILD_APP_TASK: continuous repair requires a valid REPAIR_BASE_SHA.")
        if state not in {"READY_FOR_BUILD_COMMAND", "IN_PROGRESS"}:
            errors.append("BUILD_APP_TASK: continuous signed Release task must be READY_FOR_BUILD_COMMAND or IN_PROGRESS.")
    else:
        if continuous_mode:
            errors.append("BUILD_APP_TASK: DEC-BRAIN-024 continuous signed Release repair requires MAX_REPAIR_CYCLES=UNBOUNDED.")
        try:
            cycles = int(cycles_raw)
        except ValueError:
            cycles = -1
            errors.append("BUILD_APP_TASK: MAX_REPAIR_CYCLES must be an integer or an authorized UNBOUNDED value.")
        if cycles_used_raw:
            try:
                cycles_used = int(cycles_used_raw)
                if cycles_used < 0:
                    raise ValueError
            except ValueError:
                cycles_used = -1
                errors.append("BUILD_APP_TASK: REPAIR_CYCLES_USED must be a non-negative integer.")
        if cycles >= 0 and cycles_used > cycles:
            errors.append("BUILD_APP_TASK: REPAIR_CYCLES_USED cannot exceed MAX_REPAIR_CYCLES.")

    if scope.upper() == "NONE":
        if objective.upper() != "NONE":
            errors.append("BUILD_APP_TASK: WRITE_SCOPE=NONE requires WRITE_OBJECTIVE=NONE.")
        if cycles_raw != "0":
            errors.append("BUILD_APP_TASK: WRITE_SCOPE=NONE requires MAX_REPAIR_CYCLES=0.")
        if retry != "NO" or marker.upper() != "NONE":
            errors.append("BUILD_APP_TASK: run-only task requires REPAIR_RETRY_ENABLED=NO and REPAIR_COMMIT_MARKER=NONE.")
        if repair_base and source_sha and repair_base != source_sha:
            errors.append("BUILD_APP_TASK: run-only task requires REPAIR_BASE_SHA equal to Exact source SHA.")
        if cycles_used_raw and cycles_used != 0:
            errors.append("BUILD_APP_TASK: run-only task requires REPAIR_CYCLES_USED=0.")
    elif scope == APP_REPAIR_DOMAIN_V2_TOKEN:
        if domain_activation_state != "ACTIVE":
            errors.append("BUILD_APP_TASK: APP_REPAIR_DOMAIN_V2 requires Repair domain activation state=ACTIVE.")
        if not continuous_mode or cycles_raw != "UNBOUNDED":
            errors.append(
                "BUILD_APP_TASK: APP_REPAIR_DOMAIN_V2 is permitted only for the DEC-BRAIN-024 "
                "continuous SIGNED_GITHUB_RELEASE task."
            )
        if objective.upper() == "NONE":
            errors.append("BUILD_APP_TASK: APP_REPAIR_DOMAIN_V2 requires a specific WRITE_OBJECTIVE.")
        if not marker or marker.upper() == "NONE":
            errors.append("BUILD_APP_TASK: APP_REPAIR_DOMAIN_V2 requires a task-specific REPAIR_COMMIT_MARKER.")
        elif not re.fullmatch(r"[A-Z0-9][A-Z0-9-]{7,63}", marker):
            errors.append("BUILD_APP_TASK: REPAIR_COMMIT_MARKER must be a unique uppercase task marker.")
        elif task_id not in marker:
            errors.append("BUILD_APP_TASK: REPAIR_COMMIT_MARKER must contain the exact active task ID.")
    else:
        if continuous_mode and domain_activation_state != "PENDING":
            errors.append(
                "BUILD_APP_TASK: legacy exact WRITE_SCOPE is accepted only while "
                "Repair domain activation state=PENDING."
            )
        elif not continuous_mode and domain_activation_state:
            errors.append("BUILD_APP_TASK: Repair domain activation state is reserved for DEC-BRAIN-024 continuous signed Release tasks.")
        if objective.upper() == "NONE":
            errors.append("BUILD_APP_TASK: non-empty WRITE_SCOPE requires a specific WRITE_OBJECTIVE.")
        errors.extend(_scope_errors(scope))
        if cycles_raw != "UNBOUNDED":
            if cycles < 1 or cycles > 3:
                errors.append("BUILD_APP_TASK: scoped finite repairs require MAX_REPAIR_CYCLES between 1 and 3.")
        if not marker or marker.upper() == "NONE":
            errors.append("BUILD_APP_TASK: scoped repairs require a task-specific REPAIR_COMMIT_MARKER.")
        elif not re.fullmatch(r"[A-Z0-9][A-Z0-9-]{7,63}", marker):
            errors.append("BUILD_APP_TASK: REPAIR_COMMIT_MARKER must be a unique uppercase task marker.")
        elif task_id not in marker:
            errors.append("BUILD_APP_TASK: REPAIR_COMMIT_MARKER must contain the exact active task ID.")

    if retry not in {"YES", "NO"}:
        errors.append("BUILD_APP_TASK: REPAIR_RETRY_ENABLED must be YES or NO.")
    if retry == "YES" and (state != "IN_PROGRESS" or not failure or failure.upper() == "NONE"):
        errors.append("BUILD_APP_TASK: retries require IN_PROGRESS and an actual failing-step record.")
    if retry == "YES" and not re.fullmatch(r"\s*\d{8,}\s*/\s*\d{8,}\s*/\s*\S.+\s*", failure):
        errors.append("BUILD_APP_TASK: retry evidence must identify a concrete numeric run ID, job ID and failing step.")
    if retry == "NO" and failure.upper() != "NONE":
        errors.append("BUILD_APP_TASK: failing-step evidence must be NONE while retry is disabled.")
    if cycles_raw == "UNBOUNDED" and state == "READY_FOR_BUILD_COMMAND":
        if retry != "NO" or failure.upper() != "NONE" or cycles_used != 0:
            errors.append("BUILD_APP_TASK: initial signed Release task requires retry NO, failure NONE and REPAIR_CYCLES_USED=0.")
        if source_sha and repair_base != source_sha:
            errors.append("BUILD_APP_TASK: initial signed Release task requires REPAIR_BASE_SHA equal to Exact source SHA.")
    if cycles_raw == "UNBOUNDED" and state == "IN_PROGRESS":
        if retry != "YES":
            errors.append("BUILD_APP_TASK: continuous repair continuation requires REPAIR_RETRY_ENABLED=YES.")
        if retry == "YES" and cycles_used < 1:
            errors.append("BUILD_APP_TASK: repair continuation requires REPAIR_CYCLES_USED greater than zero.")
    if "REPAIR_ALLOWLIST:" in packet:
        errors.append("BUILD_APP_TASK: legacy REPAIR_ALLOWLIST is retired; use exact WRITE_SCOPE.")
    return errors

def main() -> int:
    missing = [path for path in (STATUS, CHECKPOINT, STARTERS) if not path.is_file()]
    if missing:
        for path in missing:
            print(f"Missing required task-state file: {path.relative_to(ROOT)}")
        return 1
    try:
        errors = validate(
            STATUS.read_text(encoding="utf-8"),
            CHECKPOINT.read_text(encoding="utf-8"),
            STARTERS.read_text(encoding="utf-8"),
        )
    except (OSError, UnicodeError) as exc:
        print(f"Unable to read task-state files: {exc}")
        return 1
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("JE task-slot validation passed: unique slots, explicit NONE packets, pointer-only starters and task-scoped Build App writes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
