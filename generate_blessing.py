#!/usr/bin/env python3
"""
Generate a wedding blessing image with 1 Corinthians 13:4-7
Wabi-sabi (侘寂) aesthetic, minimalist CJK style
"""

from PIL import Image, ImageDraw, ImageFont
import random

# === Configuration ===
WIDTH = 2480
HEIGHT = 3200   # slightly less tall for better proportion
BG_COLOR = (244, 240, 233)        # warm off-white, aged rice paper
TEXT_COLOR = (55, 48, 42)          # warm dark charcoal
ACCENT_COLOR = (165, 150, 128)    # muted warm grey for subtitles
LIGHT_ACCENT = (210, 202, 190)    # lighter accent for decorative lines
VERY_LIGHT = (232, 227, 220)      # near-invisible for watermark elements

FONT_PATH_REGULAR = "/workspace/fonts/LXGWWenKai-Regular.ttf"
FONT_PATH_LIGHT = "/workspace/fonts/LXGWWenKai-Light.ttf"

OUTPUT_PATH = "/workspace/wedding_blessing.png"


def draw_horizontal_line(draw, x_start, x_end, y, color, width=1):
    draw.line([(x_start, y), (x_end, y)], fill=color, width=width)


def draw_vertical_line(draw, x, y_start, y_end, color, width=1):
    draw.line([(x, y_start), (x, y_end)], fill=color, width=width)


def add_paper_texture(img):
    """Add very subtle paper-like noise for wabi-sabi feel"""
    rng = random.Random(42)
    pixels = img.load()
    w, h = img.size
    for _ in range(w * h // 25):
        x = rng.randint(0, w - 1)
        y = rng.randint(0, h - 1)
        r, g, b = pixels[x, y]
        offset = rng.randint(-5, 5)
        pixels[x, y] = (
            max(0, min(255, r + offset)),
            max(0, min(255, g + offset)),
            max(0, min(255, b + offset)),
        )


def text_center_x(draw, text, font, center):
    """Get x position to center text"""
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    return center - tw // 2


def main():
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Add subtle paper texture
    add_paper_texture(img)

    # Load fonts at various sizes
    font_happiness = ImageFont.truetype(FONT_PATH_LIGHT, 160)
    font_ref = ImageFont.truetype(FONT_PATH_LIGHT, 44)
    font_body = ImageFont.truetype(FONT_PATH_REGULAR, 60)
    font_closing = ImageFont.truetype(FONT_PATH_REGULAR, 76)
    font_blessing = ImageFont.truetype(FONT_PATH_LIGHT, 34)

    cx = WIDTH // 2  # center x

    # ========================================
    # Top region: subtle 囍 watermark
    # ========================================
    happiness_text = "囍"
    hx = text_center_x(draw, happiness_text, font_happiness, cx)
    draw.text((hx, 320), happiness_text, font=font_happiness, fill=VERY_LIGHT)

    # ========================================
    # Thin decorative line + dot
    # ========================================
    line_w = 160
    line_y = 570
    draw_horizontal_line(draw, cx - line_w, cx + line_w, line_y, LIGHT_ACCENT, 2)

    # Small dot above line
    dot_r = 3
    dot_y = line_y - 40
    draw.ellipse(
        [cx - dot_r, dot_y - dot_r, cx + dot_r, dot_y + dot_r],
        fill=ACCENT_COLOR,
    )

    # ========================================
    # Verse reference
    # ========================================
    ref_text = "哥林多前书 13:4–7"
    rx = text_center_x(draw, ref_text, font_ref, cx)
    draw.text((rx, line_y + 40), ref_text, font=font_ref, fill=ACCENT_COLOR)

    # ========================================
    # Main body — the scripture
    # ========================================
    verse_lines = [
        ("爱是恒久忍耐", False),
        ("又有恩慈", False),
        ("", True),    # spacer
        ("爱是不嫉妒", False),
        ("不自夸  不张狂", False),
        ("", True),
        ("不做害羞的事", False),
        ("不求自己的益处", False),
        ("", True),
        ("不轻易发怒", False),
        ("不计算人的恶", False),
        ("", True),
        ("不喜欢不义", False),
        ("只喜欢真理", False),
        ("", True),
        ("凡事包容  凡事相信", False),
        ("凡事盼望  凡事忍耐", False),
    ]

    y = 720
    line_h = 110
    spacer_h = 50

    for text, is_spacer in verse_lines:
        if is_spacer:
            y += spacer_h
            continue
        tx = text_center_x(draw, text, font_body, cx)
        draw.text((tx, y), text, font=font_body, fill=TEXT_COLOR)
        y += line_h

    # ========================================
    # Closing: 爱是永不止息 (larger, emphasized)
    # ========================================
    closing_y = y + 70
    closing_text = "爱是永不止息"
    ctx = text_center_x(draw, closing_text, font_closing, cx)
    draw.text((ctx, closing_y), closing_text, font=font_closing, fill=TEXT_COLOR)

    # ========================================
    # Bottom decorative line + dot
    # ========================================
    bot_line_y = closing_y + 160
    draw_horizontal_line(draw, cx - line_w, cx + line_w, bot_line_y, LIGHT_ACCENT, 2)
    dot_y_bot = bot_line_y + 40
    draw.ellipse(
        [cx - dot_r, dot_y_bot - dot_r, cx + dot_r, dot_y_bot + dot_r],
        fill=ACCENT_COLOR,
    )

    # ========================================
    # Blessing text at bottom
    # ========================================
    blessing_y = bot_line_y + 90
    blessings = ["愿你们的爱", "如经上所言", "永不止息"]
    for bl in blessings:
        bx = text_center_x(draw, bl, font_blessing, cx)
        draw.text((bx, blessing_y), bl, font=font_blessing, fill=ACCENT_COLOR)
        blessing_y += 60

    # ========================================
    # Subtle side accent lines (very faint)
    # ========================================
    side_color = (228, 223, 215)
    side_x_left = 220
    side_x_right = WIDTH - 220
    side_top = 680
    side_bottom = closing_y + 100
    draw_vertical_line(draw, side_x_left, side_top, side_bottom, side_color, 1)
    draw_vertical_line(draw, side_x_right, side_top, side_bottom, side_color, 1)

    # Save
    img.save(OUTPUT_PATH, "PNG")
    print(f"Image saved to {OUTPUT_PATH}")
    print(f"Dimensions: {WIDTH} x {HEIGHT}")


if __name__ == "__main__":
    main()
