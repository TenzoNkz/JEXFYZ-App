import unittest

from check_repository_inventory import REQUIRED_AGENT_PATHS, inventory_differences, missing_required_agent_paths, parse_inventory


class RepositoryInventoryTests(unittest.TestCase):
    def test_repository_agent_prompt_and_state_are_required(self):
        self.assertEqual([], missing_required_agent_paths(list(REQUIRED_AGENT_PATHS)))
        self.assertEqual(list(REQUIRED_AGENT_PATHS), missing_required_agent_paths([]))

    def test_parse_inventory_markdown_links(self):
        markdown = "\n".join([
            "## Tracked-file inventory",
            "",
            "| Repository path | Purpose | State |",
            "|---|---|---|",
            "| [README.md](../../README.md) | Entry point. | TRACKED |",
        ])
        self.assertEqual(parse_inventory(markdown), ["../../README.md"])

    def test_exact_inventory_has_no_differences(self):
        self.assertEqual(inventory_differences(["README.md"], ["README.md"]), ([], [], []))

    def test_missing_stale_and_duplicate_rows_are_reported(self):
        missing, stale, duplicates = inventory_differences(
            ["README.md", "AGENTS.md"],
            ["README.md", "OLD.md", "README.md"],
        )
        self.assertEqual(missing, ["AGENTS.md"])
        self.assertEqual(stale, ["OLD.md"])
        self.assertEqual(duplicates, ["README.md"])


if __name__ == "__main__":
    unittest.main()
