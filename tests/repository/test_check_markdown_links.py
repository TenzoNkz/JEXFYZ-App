"""Unit tests for the repository-local Markdown link checker."""

from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from check_markdown_links import check_repository


class MarkdownLinkCheckerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self._initialize_git_repository()

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def _initialize_git_repository(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.root, check=True)
        subprocess.run(
            ["git", "config", "user.name", "Markdown Link Tests"],
            cwd=self.root,
            check=True,
        )
        subprocess.run(
            ["git", "config", "user.email", "markdown-tests@example.invalid"],
            cwd=self.root,
            check=True,
        )

    def _write(self, relative: str, content: str) -> None:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def _check(self) -> list:
        subprocess.run(["git", "add", "-A"], cwd=self.root, check=True)
        _, issues = check_repository(self.root)
        return issues

    def test_valid_relative_link_and_heading_fragment_pass(self) -> None:
        self._write("README.md", "# Home\n\n[Details](docs/guide.md#installation)\n")
        self._write("docs/guide.md", "# Guide\n\n## Installation\n")
        self.assertEqual(self._check(), [])

    def test_missing_file_is_reported(self) -> None:
        self._write("README.md", "[Missing](docs/missing.md)\n")
        issues = self._check()
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].reason, "target is not tracked")

    def test_missing_heading_fragment_is_reported(self) -> None:
        self._write("README.md", "[Guide](guide.md#not-here)\n")
        self._write("guide.md", "# Guide\n")
        issues = self._check()
        self.assertEqual(len(issues), 1)
        self.assertIn("heading fragment not found", issues[0].reason)

    def test_valid_heading_only_fragment_passes(self) -> None:
        self._write("README.md", "# Contents\n\n[Local](#contents)\n")
        self.assertEqual(self._check(), [])

    def test_fenced_code_links_are_ignored(self) -> None:
        self._write(
            "README.md",
            "```markdown\n[Missing](not-present.md#bad)\n```\n\n~~~\n[Also missing](absent.md)\n~~~\n",
        )
        self.assertEqual(self._check(), [])

    def test_external_and_mailto_links_are_ignored(self) -> None:
        self._write(
            "README.md",
            "[Web](https://example.com/path) [Mail](mailto:team@example.com) "
            "[FTP](ftp://example.com/file) [Protocol relative](//example.com/path)\n",
        )
        self.assertEqual(self._check(), [])

    def test_inline_code_link_syntax_is_ignored(self) -> None:
        self._write("README.md", "Use \x60[missing](no.md)\x60 as an example.\n")
        self.assertEqual(self._check(), [])

    def test_flutter_keyed_text_notation_is_not_a_markdown_link(self) -> None:
        self._write(
            "README.md",
            "Text-[<'usage-session-elapsed'>]('00:10') is widget notation.\n"
            "[Guide](guide.md)\n",
        )
        self._write("guide.md", "# Guide\n")
        self.assertEqual(self._check(), [])

    def test_reference_and_image_links_are_checked(self) -> None:
        self._write(
            "README.md",
            "![Guide][guide]\n\n[guide]: docs/guide.md#start \"Guide\"\n",
        )
        self._write("docs/guide.md", "# Guide\n\n## Start\n")
        self.assertEqual(self._check(), [])

    def test_duplicate_heading_fragments_use_numeric_suffixes(self) -> None:
        self._write(
            "README.md",
            "# Status\n\n# Status\n\n[First](#status) [Second](#status-1)\n",
        )
        self.assertEqual(self._check(), [])

    def test_percent_encoded_paths_and_fragments_pass(self) -> None:
        self._write("README.md", "[Guide](docs/user%20guide.md#setup%20steps)\n")
        self._write("docs/user guide.md", "# User guide\n\n## Setup steps\n")
        self.assertEqual(self._check(), [])

    def test_repository_root_relative_path_passes(self) -> None:
        self._write("README.md", "[Guide](/docs/guide.md)\n")
        self._write("docs/guide.md", "# Guide\n")
        self.assertEqual(self._check(), [])

    def test_parent_traversal_outside_repository_is_reported(self) -> None:
        self._write("docs/README.md", "[Outside](../../../outside.md)\n")
        issues = self._check()
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].reason, "target escapes the repository root")

    def test_directory_link_resolves_as_repository_directory(self) -> None:
        self._write("README.md", "[Docs](docs/)\n")
        self._write("docs/README.md", "# Docs\n")
        self.assertEqual(self._check(), [])

    def test_setext_heading_fragment_passes(self) -> None:
        self._write("README.md", "[Install](guide.md#installation)\n")
        self._write("guide.md", "Installation\n============\n")
        self.assertEqual(self._check(), [])

    def test_query_parameters_do_not_change_target_resolution(self) -> None:
        self._write("README.md", "[Guide](guide.md?view=compact#installation)\n")
        self._write("guide.md", "# Guide\n\n## Installation\n")
        self.assertEqual(self._check(), [])

    def test_angle_destination_supports_parentheses_and_spaces(self) -> None:
        self._write("README.md", "[Guide](<guides/installation (draft).md>)\n")
        self._write("guides/installation (draft).md", "# Installation\n")
        self.assertEqual(self._check(), [])

    def test_missing_reference_definition_target_is_reported(self) -> None:
        self._write("README.md", "[Guide][missing]\n\n[missing]: missing.md\n")
        issues = self._check()
        self.assertEqual(len(issues), 1)
        self.assertEqual(issues[0].reason, "target is not tracked")

    def test_duplicate_heading_slug_avoids_existing_suffix_collision(self) -> None:
        self._write(
            "README.md",
            "# Topic\n\n# Topic-1\n\n# Topic\n\n[Third](#topic-2)\n",
        )
        self.assertEqual(self._check(), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
