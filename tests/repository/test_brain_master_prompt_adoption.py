from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
STANDARD_URL = "https://github.com/TenzoNkz/Brain-Memory/blob/b5aa9cf2408fe07f9c8557e818c8761a66bf2b2b/brain/operations/MASTER_PROMPT_STANDARD.md"


def read_repo_file(relative_path):
    return (ROOT / relative_path).read_text(encoding="utf-8")


class BrainMasterPromptAdoptionTests(unittest.TestCase):
    def test_parent_standard_is_loaded_by_all_active_entry_points(self):
        for path in (
            "AGENTS.md",
            "README.md",
            "brain/policy/MASTER_POLICY.md",
            "brain/policy/OPERATING_MODEL.md",
            "brain/policy/CHAT_RULES.md",
            "brain/maps/REPOSITORY_LOAD_MANIFEST.md",
            "brain/operations/CHAT_TRANSFER.md",
            "brain/operations/CHAT_TRANSFER_PROMPTS.md",
            "brain/integration/PARENT_BRAIN.md",
            "brain/memory/MEMORY_INDEX.md",
        ):
            with self.subTest(path=path):
                self.assertIn("MASTER_PROMPT_STANDARD.md", read_repo_file(path))
        self.assertIn(STANDARD_URL, read_repo_file("AGENTS.md"))
        self.assertIn(STANDARD_URL, read_repo_file("brain/integration/PARENT_BRAIN.md"))

    def test_three_independent_child_roles_have_distinct_starters(self):
        content = read_repo_file("brain/operations/CHAT_TRANSFER_PROMPTS.md")
        for role in ("Diskusi!", "Eksekusi Code Full!", "Eksekusi Build App!"):
            with self.subTest(role=role):
                self.assertIn(role, content)
        self.assertEqual(content.count("~~~text"), 3)
        self.assertIn("independent 10-owner-message counter", content)

    def test_active_authority_compiles_ordinary_requests_without_switching_scope(self):
        agents = read_repo_file("AGENTS.md")
        policy = read_repo_file("brain/policy/MASTER_POLICY.md")
        rules = read_repo_file("brain/policy/CHAT_RULES.md")
        for content in (agents, policy, rules):
            self.assertIn("DEC-BRAIN-026", content)
            self.assertIn("DEC-BRAIN-027", content)
            self.assertIn("role-aware Master Prompt", content)
        self.assertIn("does not implement App/Firmware source", agents)
        self.assertIn("WRITE_SCOPE=NONE", rules)

    def test_legacy_product_protections_remain_explicit(self):
        policy = read_repo_file("brain/policy/MASTER_POLICY.md")
        for invariant in ("BLE/P1", "OTA", "APP_REPAIR_DOMAIN_V2", "signing", "physical"):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, policy)


    def test_repository_scoped_agent_is_local_and_chatgpt_roles_remain_three(self):
        prompt = read_repo_file("brain/operations/AI_AGENT_MASTER_PROMPT.md")
        state = read_repo_file("brain/operations/AI_AGENT_SESSION_STATE.md")
        starters = read_repo_file("brain/operations/CHAT_TRANSFER_PROMPTS.md")
        self.assertIn("TenzoNkz/JEXFYZ-App", prompt)
        self.assertIn("BLE/P1", prompt)
        self.assertIn("CHAT_CREATED | false", state)
        self.assertIn("PROMPT_COUNTER | 0", state)
        self.assertIn("ACTIVE_MODE | NONE", state)
        self.assertEqual(3, starters.count("~~~text"))
        self.assertIn("DEC-BRAIN-031", read_repo_file("AGENTS.md"))

if __name__ == "__main__":
    unittest.main()
