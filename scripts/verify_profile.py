#!/usr/bin/env python3
"""Verify GitHub profile documentation, language switchers, relative links, and SVGs."""

from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from typing import Iterable

EN_SWITCHER_MARKERS = ("./README.zh-CN.md", "Docs-English-2ea44f")
ZH_SWITCHER_MARKERS = ("./README.md", "文档-简体中文-2ea44f")

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
HTML_ATTR_RE = re.compile(r"""(?:src|href)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)
IGNORED_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "#")


def extract_relative_targets(markdown_text: str) -> list[str]:
    """Return all local relative link/media targets referenced in Markdown or HTML."""
    targets: list[str] = []
    for pattern in (MD_LINK_RE, HTML_ATTR_RE):
        for raw_target in pattern.findall(markdown_text):
            target = raw_target.strip()
            if not target or target.startswith(IGNORED_SCHEMES):
                continue
            parsed = urllib.parse.urlsplit(target)
            if parsed.scheme:
                continue
            clean_path = urllib.parse.unquote(parsed.path)
            if clean_path:
                targets.append(clean_path)
    return targets


def check_markdown_links(repo_root: pathlib.Path, doc_paths: Iterable[pathlib.Path]) -> list[str]:
    """Verify every local relative link/image in each markdown file resolves inside repo_root."""
    errors: list[str] = []
    resolved_root = repo_root.resolve()
    for doc_path in doc_paths:
        if not doc_path.exists():
            errors.append(f"Missing required document: {doc_path.relative_to(repo_root)}")
            continue
        text = doc_path.read_text(encoding="utf-8")
        for target in extract_relative_targets(text):
            resolved = (doc_path.parent / target).resolve()
            try:
                resolved.relative_to(resolved_root)
            except ValueError:
                errors.append(
                    f"{doc_path.relative_to(repo_root)}: relative path escapes repository: {target}"
                )
                continue
            if not resolved.exists():
                errors.append(
                    f"{doc_path.relative_to(repo_root)}: broken relative link/asset: {target}"
                )
    return errors


def check_language_switchers(repo_root: pathlib.Path) -> list[str]:
    """Verify README.md and README.zh-CN.md contain the bidirectional language switcher."""
    errors: list[str] = []
    en_path = repo_root / "README.md"
    zh_path = repo_root / "README.zh-CN.md"

    if not en_path.exists():
        errors.append("Missing README.md")
    else:
        head = "\n".join(en_path.read_text(encoding="utf-8").splitlines()[:35])
        if not all(m in head for m in EN_SWITCHER_MARKERS):
            errors.append("README.md is missing top bilingual badge switcher")

    if not zh_path.exists():
        errors.append("Missing README.zh-CN.md")
    else:
        head = "\n".join(zh_path.read_text(encoding="utf-8").splitlines()[:35])
        if not all(m in head for m in ZH_SWITCHER_MARKERS):
            errors.append("README.zh-CN.md is missing top bilingual badge switcher")

    return errors


def check_svgs(repo_root: pathlib.Path) -> list[str]:
    """Verify every SVG under profile-3d-contrib/ is well-formed XML with an <svg> root."""
    errors: list[str] = []
    svg_dir = repo_root / "profile-3d-contrib"
    if not svg_dir.is_dir():
        return ["Missing profile-3d-contrib/ directory"]

    svg_files = sorted(svg_dir.glob("*.svg"))
    if not svg_files:
        return ["No SVG files found in profile-3d-contrib/"]

    for svg_path in svg_files:
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
            local_tag = root.tag.rsplit("}", 1)[-1]
            if local_tag != "svg":
                errors.append(f"{svg_path.relative_to(repo_root)}: unexpected root tag <{local_tag}>")
        except ET.ParseError as exc:
            errors.append(f"{svg_path.relative_to(repo_root)}: invalid XML ({exc})")
    return errors


def verify_repo(repo_root: pathlib.Path) -> list[str]:
    """Run all profile repository verification checks and return a list of errors."""
    errors: list[str] = []
    errors.extend(check_language_switchers(repo_root))
    docs = [repo_root / "README.md", repo_root / "README.zh-CN.md"]
    zh_docs_dir = repo_root / "docs" / "zh-CN"
    if zh_docs_dir.is_dir():
        docs.extend(sorted(zh_docs_dir.glob("*.md")))
    errors.extend(check_markdown_links(repo_root, docs))
    errors.extend(check_svgs(repo_root))
    return errors


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    errors = verify_repo(repo_root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    print("OK: profile READMEs, language switchers, relative links, and SVGs verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
