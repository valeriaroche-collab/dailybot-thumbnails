#!/usr/bin/env python3
"""Composite the real Dailybot logo onto a generated thumbnail.

Image generators cannot reproduce the Dailybot robot mark accurately, so we
generate the thumbnail leaving clean empty space for it and paste the real PNG
on top. Positions are given as fractions of the base image size so they work at
any resolution.

Usage:
  python overlay_logo.py BASE OUTPUT --logo LOGO \
      --cx 0.66 --cy 0.83 --h 0.10 [--wordmark "dailybot"] [--gap 0.02]

  --cx/--cy  center of the logo mark, as fraction of width/height (0..1)
  --h        logo mark height, as fraction of image height
  --wordmark optional text drawn to the right of the mark (e.g. "dailybot")
  --gap      space between mark and wordmark, fraction of width
"""
import argparse
from PIL import Image, ImageDraw, ImageFont

FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "/Library/Fonts/Arial Bold.ttf",
]


def load_font(size: int):
    for path in FONT_CANDIDATES:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("base")
    ap.add_argument("output")
    ap.add_argument("--logo", required=True)
    ap.add_argument("--cx", type=float, default=0.66)
    ap.add_argument("--cy", type=float, default=0.83)
    ap.add_argument("--h", type=float, default=0.10)
    ap.add_argument("--wordmark", default=None)
    ap.add_argument("--gap", type=float, default=0.015)
    ap.add_argument("--text-color", default="#1A2127")
    # Default accent = Dailybot blue (NEVER orange)
    # Override per-tool with official brand hex when compositing.
    # Optional connector: draws a horizontal line + circled "+" ending just left
    # of the logo, all centered on --cy so the line, the "+" and the logo are
    # perfectly aligned. --conn-x0 is the line start (fraction of width).
    ap.add_argument("--connector", action="store_true")
    ap.add_argument("--conn-x0", type=float, default=None)
    ap.add_argument("--conn-label", default=None,
                    help="text inside the connector mark instead of '+'"
                         " (e.g. 'skill') — drawn as a rounded pill")
    ap.add_argument("--conn-fill", default="#FFFFFF",
                    help="fill color for connector circle/pill (use dark bg in dark mode)")
    ap.add_argument("--accent", default="#2F6BFF")
    # Optional joiner word (e.g. "on") drawn between two logos instead of the
    # line+plus connector — useful when it's NOT an integration.
    ap.add_argument("--joiner", default=None)
    ap.add_argument("--cross", action="store_true",
                    help="draw an 'x' collab mark at the joiner position")
    ap.add_argument("--joiner-cx", type=float, default=None)
    ap.add_argument("--joiner-cy", type=float, default=None)
    ap.add_argument("--joiner-h", type=float, default=0.032)
    ap.add_argument("--joiner-color", default="#8A8F98")
    # Optional: paint a filled rectangle (fractions of W/H) BEFORE the logo, to
    # erase a placeholder box/border so only the composited logo remains.
    ap.add_argument("--patch", default=None,
                    help="x0,y0,x1,y1 fractions to fill before compositing")
    ap.add_argument("--patch-color", default="#FFFFFF")
    args = ap.parse_args()

    base = Image.open(args.base).convert("RGBA")
    W, H = base.size
    draw = ImageDraw.Draw(base)

    if args.patch:
        px0, py0, px1, py1 = (float(v) for v in args.patch.split(","))
        draw.rectangle([px0 * W, py0 * H, px1 * W, py1 * H], fill=args.patch_color)

    logo = Image.open(args.logo).convert("RGBA")
    target_h = int(args.h * H)
    scale = target_h / logo.height
    target_w = int(logo.width * scale)
    logo = logo.resize((target_w, target_h), Image.LANCZOS)

    cx, cy = int(args.cx * W), int(args.cy * H)
    x = cx - target_w // 2
    y = cy - target_h // 2

    if args.connector and args.conn_x0 is not None:
        x0 = int(args.conn_x0 * W)
        x1 = x - int(0.02 * W)  # stop just left of the logo mark
        line_w = max(2, int(0.0025 * H))
        draw.line([(x0, cy), (x1, cy)], fill=args.accent, width=line_w)
        mid = (x0 + x1) // 2
        if args.conn_label:
            # Rounded pill with label (e.g. "skill") centered on the line
            label = args.conn_label
            lfont = load_font(int(0.028 * H))
            lb = draw.textbbox((0, 0), label, font=lfont)
            tw, th = lb[2] - lb[0], lb[3] - lb[1]
            pad_x, pad_y = int(0.018 * W), int(0.012 * H)
            pw, ph = tw + 2 * pad_x, th + 2 * pad_y
            px0, py0 = mid - pw // 2, cy - ph // 2
            px1, py1 = px0 + pw, py0 + ph
            radius = ph // 2
            draw.rounded_rectangle(
                [px0, py0, px1, py1], radius=radius,
                outline=args.accent, width=line_w, fill=args.conn_fill,
            )
            draw.text(
                (mid - tw // 2 - lb[0], cy - th // 2 - lb[1]),
                label, font=lfont, fill=args.accent,
            )
        else:
            # circled "+" at the midpoint of the line
            r = int(0.022 * H)
            draw.ellipse([mid - r, cy - r, mid + r, cy + r], outline=args.accent,
                         width=line_w, fill=args.conn_fill)
            pr = int(r * 0.45)
            draw.line([(mid - pr, cy), (mid + pr, cy)], fill=args.accent, width=line_w)
            draw.line([(mid, cy - pr), (mid, cy + pr)], fill=args.accent, width=line_w)

    base.alpha_composite(logo, (x, y))

    if args.wordmark:
        font = load_font(int(target_h * 0.92))
        gap = int(args.gap * W)
        tx = x + target_w + gap
        bbox = draw.textbbox((0, 0), args.wordmark, font=font)
        text_h = bbox[3] - bbox[1]
        ty = cy - text_h // 2 - bbox[1]
        draw.text((tx, ty), args.wordmark, font=font, fill=args.text_color)

    if args.cross and args.joiner_cx is not None:
        # Draw an "x" collab mark (two diagonal strokes) — robust vs missing glyphs.
        jcx = int(args.joiner_cx * W)
        jcy = int((args.joiner_cy if args.joiner_cy is not None else args.cy) * H)
        s = int(args.joiner_h * H) // 2
        lw = max(3, int(0.004 * H))
        draw.line([(jcx - s, jcy - s), (jcx + s, jcy + s)], fill=args.joiner_color, width=lw)
        draw.line([(jcx - s, jcy + s), (jcx + s, jcy - s)], fill=args.joiner_color, width=lw)
    elif args.joiner and args.joiner_cx is not None:
        jfont = load_font(int(args.joiner_h * H))
        jcx = int(args.joiner_cx * W)
        jcy = int((args.joiner_cy if args.joiner_cy is not None else args.cy) * H)
        jb = draw.textbbox((0, 0), args.joiner, font=jfont)
        jw, jh = jb[2] - jb[0], jb[3] - jb[1]
        draw.text((jcx - jw // 2 - jb[0], jcy - jh // 2 - jb[1]), args.joiner,
                  font=jfont, fill=args.joiner_color)

    base.convert("RGB").save(args.output, "PNG")
    print(f"Saved {args.output} ({W}x{H})")


if __name__ == "__main__":
    main()
