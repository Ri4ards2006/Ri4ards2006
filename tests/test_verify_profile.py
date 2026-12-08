"""Unit tests for scripts/verify_profile.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import verify_profile  # noqa: E402


class TestVerifyProfile(unittest.TestCase):
    def test_live_repo_passes(self) -> None:
        errors = verify_profile.verify_repo(REPO_ROOT)
        self.assertEqual(errors, [])

    def test_detects_broken_html_image_src(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "README.md").write_text(
                '<a href="./README.zh-CN.md"><img src="https://img.shields.io/badge/Docs-English-2ea44f" /></a>\n\n'
                '<img src="images/home_lab.jpg" alt="Lab" />\n',
                encoding="utf-8",
            )
            (root / "README.zh-CN.md").write_text(
                '<a href="./README.md"><img src="https://img.shields.io/badge/文档-简体中文-2ea44f" /></a>\n',
                encoding="utf-8",
            )
            svg_dir = root / "profile-3d-contrib"
            svg_dir.mkdir()
            (svg_dir / "sample.svg").write_text(
                '<svg xmlns="http://www.w3.org/2000/svg"></svg>',
                encoding="utf-8",
            )

            errors = verify_profile.verify_repo(root)
            self.assertTrue(
                any("images/home_lab.jpg" in err for err in errors),
                f"Expected missing image error, got: {errors}",
            )

    def test_detects_broken_markdown_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            doc = root / "README.md"
            doc.write_text("[Broken](docs/nonexistent.md)\n", encoding="utf-8")
            errors = verify_profile.check_markdown_links(root, [doc])
            self.assertEqual(len(errors), 1)
            self.assertIn("docs/nonexistent.md", errors[0])

    def test_detects_missing_language_switcher(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "README.md").write_text("# Hello\n", encoding="utf-8")
            (root / "README.zh-CN.md").write_text("# 你好\n", encoding="utf-8")
            errors = verify_profile.check_language_switchers(root)
            self.assertEqual(len(errors), 2)

    def test_detects_invalid_svg_xml(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            svg_dir = root / "profile-3d-contrib"
            svg_dir.mkdir()
            (svg_dir / "broken.svg").write_text("<svg><unclosed></svg>", encoding="utf-8")
            errors = verify_profile.check_svgs(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("invalid XML", errors[0])


if __name__ == "__main__":
    unittest.main()
