"""Tests for src/slugify.py — one assertion per acceptance criterion."""

import unittest

from src.slugify import slugify


class SlugifyTest(unittest.TestCase):
    """Verify every acceptance criterion from TASK-001."""

    def test_slugify_returns_normalized_branch_suffix(self):
        """AC1: slugify("Add Profile Editing") returns "add-profile-editing"."""
        self.assertEqual(slugify("Add Profile Editing"), "add-profile-editing")

    def test_slugify_collapses_spaces_and_punctuation(self):
        """AC2: slugify("  Hello,   World!! ") returns "hello-world"."""
        self.assertEqual(slugify("  Hello,   World!! "), "hello-world")

    def test_slugify_returns_empty_for_non_alphanumeric_input(self):
        """AC3: slugify("---") returns ""."""
        self.assertEqual(slugify("---"), "")


if __name__ == "__main__":
    unittest.main()
