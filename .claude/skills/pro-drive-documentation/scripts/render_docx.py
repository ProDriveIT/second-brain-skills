#!/usr/bin/env python3
"""Render a simple Pro Drive branded .docx from a Markdown-ish outline.

Usage:
  python render_docx.py --type sop --title "Alert delivery testing" --out sop.docx
  python render_docx.py --type user-guide --title "Passkeys for M365" --out guide.docx --body draft.md

Requires: python-docx
Templates: ../assets/pro-drive-*-template.docx (copied and retitled; body paragraphs appended from --body if given).
"""
from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
BLACK = RGBColor(0x00, 0x00, 0x00)
GREEN = RGBColor(0xB1, 0xFF, 0x53)


def set_tiktok(run, size=11, bold=False, color=BLACK):
    run.font.name = "TikTok Sans"
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = color


def load_template(doc_type: str) -> Path:
    name = {
        "sop": "pro-drive-sop-template.docx",
        "user-guide": "pro-drive-user-guide-template.docx",
        "guide": "pro-drive-user-guide-template.docx",
    }[doc_type]
    path = ASSETS / name
    if not path.exists():
        raise SystemExit(f"Missing template: {path}")
    return path


def replace_title_placeholders(doc: Document, title: str) -> None:
    needles = ("[SOP Title Goes Here]", "[Guide Title Goes Here]")
    for p in doc.paragraphs:
        for n in needles:
            if n in p.text:
                for r in p.runs:
                    r.text = r.text.replace(n, title)
                if n in p.text and not p.runs:
                    p.text = p.text.replace(n, title)


def append_markdownish(doc: Document, text: str) -> None:
    """Very small subset: # ## ### headings, paragraphs, - bullets, NOTE lines."""
    for raw in text.splitlines():
        line = raw.rstrip()
        if not line.strip():
            continue
        if line.startswith("### "):
            p = doc.add_paragraph()
            set_tiktok(p.add_run(line[4:].strip()), 12, bold=True)
        elif line.startswith("## "):
            p = doc.add_paragraph()
            set_tiktok(p.add_run(line[3:].strip()), 14, bold=True)
        elif line.startswith("# "):
            p = doc.add_paragraph()
            set_tiktok(p.add_run(line[2:].strip()), 18, bold=True)
        elif line.lstrip().startswith(("- ", "* ")):
            p = doc.add_paragraph(style="List Bullet")
            set_tiktok(p.add_run(re.sub(r"^[\s]*[-*]\s+", "", line)), 11)
        elif line.upper().startswith("NOTE"):
            p = doc.add_paragraph()
            r = p.add_run(line)
            set_tiktok(r, 11, bold=True, color=GREEN)
        else:
            p = doc.add_paragraph()
            set_tiktok(p.add_run(line), 11)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--type", choices=["sop", "user-guide", "guide"], required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--body", type=Path, help="Optional markdown-ish file to append")
    args = ap.parse_args()

    src = load_template(args.type)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, args.out)
    doc = Document(str(args.out))
    replace_title_placeholders(doc, args.title)
    if args.body:
        append_markdownish(doc, args.body.read_text(encoding="utf-8"))
    doc.save(str(args.out))
    print(f"Wrote {args.out}")


if __name__ == "__main__":
    main()
