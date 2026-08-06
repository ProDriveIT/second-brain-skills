#!/usr/bin/env python3
"""Validate Pro Drive Markdown doc structure.

Usage:
  python validate_structure.py path/to/doc.md
  python validate_structure.py path/to/doc.md --type sop
  python validate_structure.py path/to/doc.md --type user-guide
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SOP_HINTS = (
    r"(?i)^#\s+SOP",
    r"(?i)\*\*Owner:\*\*",
    r"(?i)\*\*Purpose:\*\*",
    r"(?i)^##\s+.*Procedure|^##\s+\d+\.",
)

USER_GUIDE_HINTS = (
    r"(?i)audience",
    r"(?i)before you start|prerequisites",
    r"(?i)^##?\s+.*step|^###?\s+\d+\.|\n1\.\s",
    r"(?i)troubleshoot|what success|need help",
)


def score(patterns: tuple[str, ...], text: str) -> list[str]:
    missing = []
    for pat in patterns:
        if not re.search(pat, text, flags=re.M):
            missing.append(pat)
    return missing


def detect_type(text: str) -> str:
    if re.search(r"(?i)^#\s+SOP", text, re.M) or "**Owner:**" in text:
        return "sop"
    return "user-guide"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", type=Path)
    ap.add_argument("--type", choices=["sop", "user-guide", "auto"], default="auto")
    args = ap.parse_args()

    text = args.path.read_text(encoding="utf-8")
    doc_type = detect_type(text) if args.type == "auto" else args.type
    patterns = SOP_HINTS if doc_type == "sop" else USER_GUIDE_HINTS
    missing = score(patterns, text)

    print(f"File: {args.path}")
    print(f"Type: {doc_type}")
    if missing:
        print("FAIL — missing expected patterns:")
        for m in missing:
            print(f"  - {m}")
        return 1
    print("PASS — core structure signals present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
