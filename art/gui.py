"""The small round glow, the paper lantern used on the quest banners and the layered pack icon."""
import math
from PIL import Image, ImageDraw, ImageFilter
from palette import SPECTRUM, INK, BRASS, BRASS_LIGHT, BRASS_DARK
from helpers import mix, clamp, noise01


def lantern_sprite():
    """White paper sky lantern, tinted in game with each light's colour."""
    rows = [
        "..ddddd..",
        ".dwwwwwd.",
        "dwwlllwwd",
        "dwlllllwd",
        "dwlllllwd",
        "dwlllllwd",
        "dwwlllwwd",
        ".dwwwwwd.",
        "..wwwww..",
        "..ddddd..",
        "...f.f...",
    ]
    cols = {"d": (150, 140, 130, 255), "w": (226, 226, 226, 255), "l": (255, 255, 255, 255), "f": (255, 238, 190, 220)}
    img = Image.new("RGBA", (9, 11), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c in cols:
                img.putpixel((x, y), cols[c])
    return img


def glow_sprite(size=64):
    img = Image.new("RGBA", (size, size), (255, 255, 255, 0))
    px = img.load()
    c = (size - 1) / 2
    for y in range(size):
        for x in range(size):
            r = math.hypot(x - c, y - c) / c
            a = max(0.0, 1 - r) ** 2.2
            px[x, y] = (255, 255, 255, int(255 * a))
    return img


def pack_icon_layers():
    """64px art: a brass sky lantern over the night sea, nine lights circling a cogwheel."""
    n = 64

    def blank():
        img = Image.new("RGBA", (n, n), (0, 0, 0, 0))
        return img, ImageDraw.Draw(img)

    night, d = blank()
    for y in range(n):
        d.line([(0, y), (n, y)], fill=clamp(mix((9, 12, 40), (28, 86, 128), (y / n) ** 1.3)) + (255,))
    stars, d = blank()
    for i in range(46):
        x, y = int(noise01(i, 1, 40) * n), int(noise01(i, 2, 40) * n * 0.85)
        v = int(120 + 130 * noise01(i, 3, 40))
        d.point((x, y), fill=(v, v, 255, 255))
    cx, cy = 31.5, 31.5
    cog, d = blank()
    for y in range(n):
        for x in range(n):
            dx, dy = x - cx, y - cy
            r, a = math.hypot(dx, dy), math.atan2(dy, dx)
            tooth = math.cos(a * 12) > 0.35
            if 20.5 <= r <= 24.5 or (24.5 < r <= 28 and tooth):
                col = BRASS
                if r > 23.2 and r <= 24.5 or r > 26.8:
                    col = BRASS_DARK
                elif dx + dy < -14:
                    col = BRASS_LIGHT
                cog.putpixel((x, y), col + (255,))
            elif 19.4 <= r < 20.5 or (28 < r <= 29 and tooth) or (24.5 < r <= 25.4 and not tooth):
                cog.putpixel((x, y), INK + (255,))
    halo, d = blank()
    d.ellipse([17, 15, 46, 48], fill=(110, 255, 160, 120))
    halo = halo.filter(ImageFilter.GaussianBlur(6))
    # lantern: ring handle, cap, base and posts
    frame, d = blank()
    d.rectangle([28, 8, 35, 14], outline=INK + (255,))
    d.rectangle([29, 9, 34, 13], outline=BRASS_LIGHT + (255,))
    for box, col in (([24, 14, 39, 19], BRASS), ([21, 19, 42, 22], BRASS_DARK), ([22, 43, 41, 46], BRASS_DARK), ([19, 46, 44, 52], BRASS)):
        d.rectangle([box[0] - 1, box[1] - 1, box[2] + 1, box[3] + 1], fill=INK + (255,))
        d.rectangle(box, fill=col + (255,))
        d.line([(box[0], box[1]), (box[2], box[1])], fill=BRASS_LIGHT + (255,))
    d.rectangle([22, 23, 41, 42], fill=INK + (255,))
    for x, y in ((22, 49), (41, 49), (25, 16), (38, 16)):
        d.point((x, y), fill=(255, 240, 180, 255))
    # glass split into nine vertical bands of light
    glass, d = blank()
    bands = [rgb for _, rgb in SPECTRUM]
    for x in range(23, 41):
        rgb = bands[min(8, (x - 23) // 2)]
        for y in range(24, 42):
            t = abs((y - 32.5) / 9.0)
            col = mix((255, 255, 255), rgb, min(1.0, 0.45 + t * 0.75))
            glass.putpixel((x, y), clamp(col) + (255,))
    bars, d = blank()
    for x in (28, 35):
        d.line([(x, 23), (x, 42)], fill=BRASS_DARK + (255,))
    d.line([(22, 32), (41, 32)], fill=BRASS_DARK + (140,))
    sea, d = blank()
    d.rectangle([0, 58, 63, 63], fill=(8, 20, 46, 255))
    for i in range(18):
        x, y = int(noise01(i, 7, 41) * 60), 59 + int(noise01(i, 8, 41) * 4)
        d.line([(x, y), (x + 3, y)], fill=(60, 130, 170, 255))
    return [("Night sky", night), ("Stars", stars), ("Cogwheel", cog), ("Halo", halo), ("Lantern frame", frame),
            ("Lantern glass", glass), ("Lantern bars", bars), ("Sea", sea)]
