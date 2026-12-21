#!/usr/bin/env python3
"""Enforce the exact shared root and canonical repository path skeleton."""
from __future__ import annotations
import subprocess, sys
from pathlib import Path
ROOT_FILES={".gitignore","AGENTS.md","README.md"}
ROOT_DIRS={".agents",".github","archive","app","brain","docs","evidence","firmware","hardware","scripts","tests"}
REQUIRED={".agents/skills/repository-hygiene/SKILL.md",".github/skills/repository-hygiene/SKILL.md",".github/workflows/documentation-validation.yml","archive/README.md","app/README.md","brain/README.md","brain/policy/MASTER_POLICY.md","brain/policy/OPERATING_MODEL.md","brain/policy/CHAT_RULES.md","brain/operations/00_WORK_STATUS.md","brain/operations/CHAT_TRANSFER.md","brain/operations/CHAT_TRANSFER_PROMPTS.md","brain/operations/SYNC_PROTOCOL.md","brain/operations/AI_AGENT_MASTER_PROMPT.md","brain/operations/AI_AGENT_SESSION_STATE.md","brain/memory/MEMORY_INDEX.md","brain/memory/PROJECT_STATE.md","brain/memory/HANDOVER.md","brain/memory/CHANGELOG.md","brain/maps/REPOSITORY_LOAD_MANIFEST.md","brain/maps/REPOSITORY_UPGRADE_PLAN.md","brain/maps/REPOSITORY_GUIDE.md","brain/maps/REPOSITORY_LAYOUT_PROFILE.md","brain/maps/SKILLS_INDEX.md","brain/integration/PARENT_BRAIN.md","docs/README.md","docs/architecture/README.md","docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md","evidence/README.md","evidence/app/README.md","evidence/firmware/README.md","evidence/hardware/README.md","evidence/repository/README.md","firmware/README.md","firmware/sketches/README.md","hardware/README.md","hardware/components/README.md","hardware/datasheets/README.md","hardware/interfaces/README.md","hardware/pinout/README.md","hardware/power/README.md","hardware/thermal/README.md","hardware/hydraulic/README.md","scripts/README.md","scripts/check_repository_layout.py","tests/README.md","tests/app/README.md","tests/firmware/README.md","tests/integration/README.md","tests/repository/README.md","tests/repository/test_check_repository_layout.py"}
CATEGORIES={"docs/architecture","docs/decisions","docs/design","docs/engineering","docs/glossary","docs/interfaces","docs/legal","docs/product","docs/records","docs/research","docs/requirements","docs/safety","docs/templates","docs/validation","brain/policy","brain/operations","brain/memory","brain/maps","brain/integration","brain/registries/bugs","brain/registries/decisions","brain/registries/discoveries","brain/registries/projects","brain/registries/standards","brain/registries/templates","brain/registries/tools","evidence/app","evidence/firmware","evidence/hardware","evidence/repository","firmware/sketches","hardware/components","hardware/datasheets","hardware/interfaces","hardware/pinout","hardware/power","hardware/thermal","hardware/hydraulic","tests/app","tests/firmware","tests/integration","tests/repository"}
def validate_paths(paths):
 errors=[]
 roots={p for p in paths if "/" not in p}
 dirs={p.split("/",1)[0] for p in paths if "/" in p}
 for label,missing,extra in (("root files",ROOT_FILES-roots,roots-ROOT_FILES),("root dirs",ROOT_DIRS-dirs,dirs-ROOT_DIRS)):
  if missing: errors.append("Missing "+label+": "+", ".join(sorted(missing)))
  if extra: errors.append("Unexpected "+label+": "+", ".join(sorted(extra)))
 errors.extend("Missing required file: "+p for p in sorted(REQUIRED-paths))
 for d in sorted(CATEGORIES):
  if not any(p.startswith(d+"/") for p in paths): errors.append("Missing category content: "+d)
 if any(p.startswith(("lib/","test/","assets/","android/")) for p in paths): errors.append("Flutter files remain at root; all belong under app/.")
 if "app/app/pubspec.yaml" in paths: errors.append("Nested app/app package is forbidden.")
 return errors
def main():
 root=Path(__file__).resolve().parents[1]
 try:
  raw=subprocess.run(["git","ls-files","-z"],cwd=root,check=True,capture_output=True).stdout
  paths={p.decode("utf-8") for p in raw.split(b"\0") if p}
 except (OSError,subprocess.CalledProcessError) as exc:
  print(f"Layout check could not run: {exc}",file=sys.stderr); return 2
 errors=validate_paths(paths)
 if errors: print("\n".join(errors),file=sys.stderr); return 1
 print(f"Repository layout passed: {len(paths)} tracked paths."); return 0
if __name__=="__main__": raise SystemExit(main())
