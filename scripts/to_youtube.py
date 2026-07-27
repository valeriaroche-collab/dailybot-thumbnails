#!/usr/bin/env python3
"""Fit a thumbnail into the YouTube 16:9 canvas (1920x1080) without cropping.

The generated thumbnails are 3:2; YouTube wants 16:9. This scales the image to
fit inside 1920x1080 and pads the remaining space with a solid color (white by
default), keeping the whole composition intact and centered.

Usage:
  python to_youtube.py INPUT OUTPUT [--w 1920] [--h 1080] [--bg "#FFFFFF"]
"""
import argparse
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("output")
    ap.add_argument("--w", type=int, default=1920)
    ap.add_argument("--h", type=int, default=1080)
    ap.add_argument("--bg", default="#FFFFFF")
    args = ap.parse_args()

    img = Image.open(args.input).convert("RGB")
    iw, ih = img.size
    scale = min(args.w / iw, args.h / ih)
    nw, nh = int(round(iw * scale)), int(round(ih * scale))
    img = img.resize((nw, nh), Image.LANCZOS)

    canvas = Image.new("RGB", (args.w, args.h), args.bg)
    canvas.paste(img, ((args.w - nw) // 2, (args.h - nh) // 2))
    canvas.save(args.output, "PNG")
    print(f"Saved {args.output} ({args.w}x{args.h}), image fit to {nw}x{nh}")


if __name__ == "__main__":
    main()
