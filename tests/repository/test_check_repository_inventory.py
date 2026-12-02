import unittest

from check_repository_inventory import inventory_differences, parse_inventory


class RepositoryInventoryTests(unittest.TestCase):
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
