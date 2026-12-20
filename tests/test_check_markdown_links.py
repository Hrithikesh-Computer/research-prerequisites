"""Unit tests for the local Markdown link checker."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.check_markdown_links import heading_anchors, validate_links


class MarkdownLinkCheckerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def write(self, path: str, content: str) -> None:
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def test_valid_relative_link_and_anchor(self) -> None:
        self.write("README.md", "[Guide](docs/guide.md#overview)\n")
        self.write("docs/guide.md", "# Overview\n")
        self.assertEqual(validate_links(self.root), [])

    def test_missing_file_is_reported(self) -> None:
        self.write("README.md", "[Missing](missing.md)\n")
        self.assertIn("missing target", validate_links(self.root)[0])

    def test_missing_anchor_is_reported(self) -> None:
        self.write("README.md", "[Guide](guide.md#not-here)\n")
        self.write("guide.md", "# Overview\n")
        self.assertIn("missing anchor", validate_links(self.root)[0])

    def test_repository_escape_is_reported(self) -> None:
        self.write("README.md", "[Outside](../outside.md)\n")
        self.assertIn("escapes repository", validate_links(self.root)[0])

    def test_external_link_is_ignored(self) -> None:
        self.write("README.md", "[External](https://example.com/path)\n")
        self.assertEqual(validate_links(self.root), [])

    def test_duplicate_heading_anchors_get_suffixes(self) -> None:
        anchors = heading_anchors("# Setup\n# Setup\n# Setup\n")
        self.assertEqual(anchors, {"setup", "setup-1", "setup-2"})


if __name__ == "__main__":
    unittest.main()
