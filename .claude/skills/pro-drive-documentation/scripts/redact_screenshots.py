#!/usr/bin/env python3
"""Redact rectangular regions on screenshots (blur).

Usage:
  python redact_screenshots.py input.png output.png --box 100,80,400,140
  python redact_screenshots.py input.png output.png --box 100,80,400,140 --box 10,10,80,40

Coordinates are left,top,right,bottom in pixels. Prefer re-capturing from a lab
tenant when possible; this is a safety net for missed PII.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageFilter


def parse_box(s: str) -> tuple[int, int, int, int]:
    parts = [int(x.strip()) for x in s.split(",")]
    if len(parts) != 4:
        raise argparse.ArgumentTypeError("box must be left,top,right,bottom")
    return parts[0], parts[1], parts[2], parts[3]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--box", action="append", type=parse_box, required=True,
                    help="left,top,right,bottom (repeatable)")
    ap.add_argument("--blur", type=int, default=12, help="Gaussian blur radius")
    args = ap.parse_args()

    img = Image.open(args.input).convert("RGB")
    for left, top, right, bottom in args.box:
        region = img.crop((left, top, right, bottom))
        region = region.filter(ImageFilter.GaussianBlur(radius=args.blur))
        img.paste(region, (left, top))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    img.save(args.output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
