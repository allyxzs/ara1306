#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark premium dashboard, bronze-green neon, vertical
guided trail with numbered stops linked by a dashed path.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BRONZE = (201, 151, 79)
GREEN = (168, 194, 86)
STOPS = [("Bronze Gate", "09:00-09:25"), ("Market Hall", "09:33-09:58"),
         ("Garden Court", "10:06-10:26"), ("Tile Workshop", "10:34-11:09"),
         ("Archive House", "11:17-11:37")]


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(p):
        return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (7, 19, 12))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(int(7 + 8 * y / H), int(19 + 14 * y / H),
                     int(12 + 6 * y / H)))
    d.ellipse([-200, -240, 440, 300], fill=GREEN + (42,))
    d.ellipse([840, 430, 1380, 920], fill=BRONZE + (40,))
    # top bar
    d.rounded_rectangle([48, 34, 620, 90], 28, fill=(255, 255, 255, 16),
                        outline=BRONZE + (110,))
    d.text((74, 48), "ARA 1306 · Cultural Heritage Guide",
           font=font(25, True), fill=(240, 245, 230))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28,
                            fill=GREEN if i == 0 else (255, 255, 255, 18))
        d.text((x + 16, 50), lab, font=font(20, True),
               fill=(23, 34, 12) if i == 0 else (230, 221, 196))
    d.text((52, 112), "Guided trail · narration per stop",
           font=font(30, True), fill=(242, 247, 232))
    # trail panel
    d.rounded_rectangle([48, 168, 700, 706], 32, fill=(255, 255, 255, 13),
                        outline=(255, 255, 255, 42), width=2)
    x_line, y0, step = 128, 222, 96
    # dashed path
    y = y0
    while y < y0 + step * (len(STOPS) - 1):
        d.line([(x_line, y), (x_line, min(y + 16, y0 + step * 4))],
               fill=GREEN + (170,), width=4)
        y += 28
    active = min(len(STOPS) - 1, int(t * len(STOPS)))
    for i, (name, when) in enumerate(STOPS):
        cy = y0 + i * step
        if i == active:
            d.ellipse([x_line - 40, cy - 40, x_line + 40, cy + 40],
                      fill=GREEN + (70,))
        col = GREEN if i == active else BRONZE
        d.ellipse([x_line - 30, cy - 30, x_line + 30, cy + 30], fill=col,
                  outline=(34, 57, 31), width=4)
        d.text((x_line - 8, cy - 15), str(i + 1), font=font(26, True),
               fill=(28, 21, 7))
        d.rounded_rectangle([188, cy - 38, 664, cy + 38], 18,
                            fill=(10, 24, 15, 150),
                            outline=GREEN + (220,) if i == active
                            else (255, 255, 255, 36), width=2)
        d.text((212, cy - 26), name, font=font(25, True),
               fill=(240, 245, 230))
        d.text((212, cy + 6), when, font=font(20), fill=(196, 207, 178))
    # side KPI cards
    cards = [("STOPS", "5 / 7"), ("TOTAL", "157 / 180 min"),
             ("TRANSFER", "32 min")]
    for i, (lab, val) in enumerate(cards):
        y = 168 + i * 132
        d.rounded_rectangle([732, y, 1152, y + 112], 28,
                            fill=(255, 255, 255, 15),
                            outline=BRONZE + (90,))
        d.text((762, y + 16), lab, font=font(19, True), fill=GREEN)
        d.text((762, y + 46), val, font=font(36, True), fill=(255, 255, 255))
    # narration card
    d.rounded_rectangle([732, 564, 1152, 706], 28, fill=(255, 255, 255, 13),
                        outline=(255, 255, 255, 42))
    d.text((762, 582), "NARRATION", font=font(19, True), fill=BRONZE)
    name, when = STOPS[active]
    d.text((762, 614), f"Stop {active + 1}: {name}", font=font(24, True),
           fill=(240, 245, 230))
    d.text((762, 650), when + " · story + access notes", font=font(20),
           fill=(196, 207, 178))
    # trail progress bar (varies every frame)
    d.rounded_rectangle([762, 686, 1122, 696], 5, fill=(255, 255, 255, 35))
    d.rounded_rectangle([762, 686, 762 + int(360 * t), 696], 5, fill=GREEN)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.35).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=220, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
