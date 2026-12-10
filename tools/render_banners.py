#!/usr/bin/env python3
"""Render GitHub-safe, looping profile banners using local fonts and Pillow.

Run from the repository root with:
    python tools/render_banners.py

The output is animated GIF (supported by GitHub README images). The matching SVGs
remain the static/reduced-motion fallbacks. No external fonts or services are
loaded by the published README.
"""
from __future__ import annotations

import math
from pathlib import Path
from typing import Dict, Tuple

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
W, H = 1200, 360
FRAMES = 36
FRAME_MS = 110  # 3.96-second loop; intentionally gentle, with no flashing.

NAME = "RIN THAROMPANHA"
IDENTITY = "RT-CSDevs"
ROLE = "JUNIOR COMPUTER SCIENCE LEARNER  /  JUNIOR SOFTWARE ENGINEER"
TAGLINE = "Learning software. Exploring systems. Building step by step."
TOPICS = "WEB DEVELOPMENT  /  AI  /  ELECTRONICS  /  MATHEMATICS"

Palette = Dict[str, Tuple[int, int, int]]
THEMES: Dict[str, Palette] = {
    "dark": {
        "bg": (11, 16, 32),
        "panel": (18, 28, 44),
        "main": (244, 247, 251),
        "body": (215, 224, 236),
        "muted": (155, 170, 189),
        "grid": (40, 55, 76),
        "line": (41, 54, 75),
        "accent_a": (69, 230, 208),
        "accent_b": (140, 124, 255),
        "inner": (11, 16, 32),
    },
    "light": {
        "bg": (244, 247, 251),
        "panel": (230, 236, 244),
        "main": (18, 28, 44),
        "body": (37, 51, 71),
        "muted": (83, 100, 119),
        "grid": (207, 217, 229),
        "line": (203, 213, 225),
        "accent_a": (0, 123, 114),
        "accent_b": (102, 86, 206),
        "inner": (244, 247, 251),
    },
}


def font(path: Path, size: int, variation: str) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size=size)
    try:
        f.set_variation_by_name(variation)
    except (AttributeError, OSError):
        pass
    return f


def blend(a: Tuple[int, int, int], b: Tuple[int, int, int], amount: float) -> Tuple[int, int, int]:
    amount = max(0.0, min(1.0, amount))
    return tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


def spaced_text(draw: ImageDraw.ImageDraw, xy: Tuple[int, int], text: str,
                selected_font: ImageFont.FreeTypeFont, fill: Tuple[int, int, int],
                spacing: float = 1.0) -> None:
    x, y = xy
    for char in text:
        draw.text((round(x), y), char, font=selected_font, fill=fill)
        x += draw.textlength(char, font=selected_font) + spacing


def make_base(theme: Palette) -> Image.Image:
    image = Image.new("RGB", (W, H), theme["bg"])
    draw = ImageDraw.Draw(image)

    # Fine, quiet grid: structure without taking attention from the content.
    grid_color = blend(theme["bg"], theme["grid"], 0.54)
    for x in range(0, W + 1, 48):
        draw.line((x, 0, x, H), fill=grid_color, width=1)
    for y in range(0, H + 1, 48):
        draw.line((0, y, W, y), fill=grid_color, width=1)

    # Abstract right-side panel and a restrained sweeping contour.
    draw.polygon([(816, 0), (W, 0), (W, H), (1050, H), (1008, 291),
                  (954, 230), (906, 163), (856, 82)], fill=theme["panel"])
    draw.line([(790, 0), (836, 89), (885, 175), (936, 252),
               (995, 313), (1116, H)], fill=blend(theme["bg"], theme["accent_b"], 0.20), width=2)

    # Editorial title block.
    draw.rounded_rectangle((72, 52, 78, 274), radius=3, fill=theme["accent_a"])
    top_font = font(FONTS / "JetBrainsMono-variable.ttf", 13, "Medium")
    name_font = font(FONTS / "SpaceGrotesk-variable.ttf", 53, "Bold")
    brand_font = font(FONTS / "SpaceGrotesk-variable.ttf", 22, "Bold")
    role_font = font(FONTS / "JetBrainsMono-variable.ttf", 12, "Medium")
    tagline_font = font(FONTS / "SpaceGrotesk-variable.ttf", 18, "Medium")
    bottom_font = font(FONTS / "JetBrainsMono-variable.ttf", 12, "Medium")

    spaced_text(draw, (96, 54), "DEVELOPER PROFILE  /  CAMBODIA", top_font, theme["muted"], 1.2)
    draw.text((94, 91), NAME, font=name_font, fill=theme["main"])
    draw.text((96, 169), IDENTITY, font=brand_font, fill=theme["accent_a"])
    draw.ellipse((218, 179, 224, 185), fill=theme["accent_b"])
    spaced_text(draw, (239, 174), ROLE, role_font, theme["body"], 0.15)
    draw.text((96, 222), TAGLINE, font=tagline_font, fill=theme["body"])
    spaced_text(draw, (96, 282), TOPICS, bottom_font, theme["muted"], 0.65)
    draw.line((72, 326, 1128, 326), fill=theme["line"], width=1)

    # Orbital system: static geometry plus moving light is added per frame.
    cx, cy = 1002, 178
    draw.ellipse((cx - 112, cy - 112, cx + 112, cy + 112),
                 outline=blend(theme["bg"], theme["accent_a"], 0.55), width=2)
    draw.ellipse((cx - 84, cy - 84, cx + 84, cy + 84),
                 outline=blend(theme["bg"], theme["muted"], 0.36), width=1)
    draw.ellipse((cx - 57, cy - 57, cx + 57, cy + 57),
                 fill=theme["inner"], outline=theme["line"], width=2)
    draw.line((cx, cy - 112, cx, cy - 81), fill=theme["accent_a"], width=2)
    draw.line((cx, cy + 82, cx, cy + 112), fill=theme["accent_b"], width=2)
    draw.line((cx - 112, cy, cx - 81, cy), fill=theme["accent_a"], width=2)
    draw.line((cx + 81, cy, cx + 112, cy), fill=theme["accent_b"], width=2)
    draw.line((875, 138, 911, 138, 932, 159), fill=theme["accent_a"], width=2)
    draw.line((1128, 220, 1093, 220, 1071, 199), fill=theme["accent_b"], width=2)
    for px, py, color in [(875, 138, theme["accent_a"]), (1128, 220, theme["accent_b"]),
                          (cx, cy - 112, theme["accent_a"]), (cx + 112, cy, theme["accent_b"])]:
        draw.ellipse((px - 3, py - 3, px + 3, py + 3), fill=color)

    monogram_font = font(FONTS / "SpaceGrotesk-variable.ttf", 38, "Bold")
    draw.text((cx, cy - 2), "RT", font=monogram_font, fill=theme["main"], anchor="mm")
    caption_font = font(FONTS / "JetBrainsMono-variable.ttf", 10, "Medium")
    caption = "LEARN  /  BUILD  /  EXPLORE"
    caption_width = draw.textlength(caption, font=caption_font)
    draw.text((cx - caption_width / 2, 307), caption, font=caption_font, fill=theme["muted"])
    return image


def make_frame(base: Image.Image, theme: Palette, frame_index: int) -> Image.Image:
    image = base.copy()
    draw = ImageDraw.Draw(image)
    t = frame_index / FRAMES
    cx, cy, radius = 1002, 178, 112
    angle = 2 * math.pi * t - math.pi / 2

    # Gentle right-side scan beam; it never crosses the title or flashes.
    scan_x = 770 + ((t * 520) % 520)
    for offset in range(-24, 25, 2):
        x = round(scan_x + offset)
        if 770 <= x <= 1188:
            strength = (1.0 - abs(offset) / 25.0) * (0.075 + 0.025 * math.sin(2 * math.pi * t))
            color = blend(theme["bg"], theme["accent_a"], strength)
            draw.line((x, 20, x, 315), fill=color, width=2)

    # A short orbiting highlight and softly pulsing node.
    start = math.degrees(angle) - 22
    end = math.degrees(angle) + 28
    box = (cx - radius, cy - radius, cx + radius, cy + radius)
    draw.arc(box, start=start, end=end, fill=theme["accent_a"], width=3)
    px = cx + math.cos(angle) * radius
    py = cy + math.sin(angle) * radius
    pulse = 0.5 + 0.5 * math.sin(2 * math.pi * t)
    halo = blend(theme["bg"], theme["accent_b"], 0.20 + 0.20 * pulse)
    dot = blend(theme["accent_a"], theme["accent_b"], 0.12 + 0.42 * pulse)
    draw.ellipse((px - 9, py - 9, px + 9, py + 9), fill=halo)
    draw.ellipse((px - 4, py - 4, px + 4, py + 4), fill=dot)

    # Tiny moving status point on the outer circuit path.
    status_x = 875 + 253 * t
    status_y = 138 + 82 * t
    status = blend(theme["accent_a"], theme["accent_b"], t)
    draw.ellipse((status_x - 3, status_y - 3, status_x + 3, status_y + 3), fill=status)
    return image


def shared_palette(frames: list[Image.Image]) -> Image.Image:
    # Build one palette from representative frames to avoid per-frame color flicker.
    sample = Image.new("RGB", (W * 3, H * 3), (0, 0, 0))
    for idx, frame in enumerate((frames[0], frames[len(frames) // 3], frames[2 * len(frames) // 3], frames[-1])):
        x = (idx % 2) * W
        y = (idx // 2) * H
        sample.paste(frame, (x, y))
    return sample.quantize(colors=192, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)


def render(theme_name: str, theme: Palette) -> Path:
    base = make_base(theme)
    frames = [make_frame(base, theme, idx) for idx in range(FRAMES)]
    palette = shared_palette(frames)
    pal_frames = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
    output = ASSETS / f"banner-{theme_name}.gif"
    pal_frames[0].save(
        output,
        save_all=True,
        append_images=pal_frames[1:],
        duration=FRAME_MS,
        loop=0,
        optimize=True,
        disposal=2,
    )
    return output


def main() -> None:
    outputs = [render(name, theme) for name, theme in THEMES.items()]
    for output in outputs:
        print(f"Rendered {output.relative_to(ROOT)} ({output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
