"""Art of the quest book: chapter banners, the lantern quest shape, the night background and the theme.
Run through build.py, or alone with an optional preview path: python quests.py [preview.png]"""
import json, math, random, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "quests")]
from palette import INK, BRASS, BRASS_LIGHT, BRASS_DARK, CREAM
from pixelfont import SMALL, text_cells
from gui import lantern_sprite, glow_sprite
from pcraft import composite
from helpers import mix, clamp, noise01
from estilo import CORES, LUZES
from en_loader import load

RES = HERE.parent / "core/src/main/resources/assets"
OUT = RES / "caminhos/textures/gui/quests"
SCALE = 4


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def tinted(sprite, color):
    out = sprite.copy()
    px = out.load()
    for y in range(out.height):
        for x in range(out.width):
            r, g, b, a = px[x, y]
            if a:
                px[x, y] = clamp([r * color[0] / 255, g * color[1] / 255, b * color[2] / 255]) + (a,)
    return out


def banner_layers(title, color):
    cells, tw, th = text_cells(title.upper(), SMALL)
    cell = 2
    w, h = tw * cell + 76, 32

    def blank():
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        return img, ImageDraw.Draw(img)

    # a soft glow of the chapter color behind each end
    glow = glow_sprite(32)
    gpx = glow.load()
    for y in range(32):
        for x in range(32):
            gpx[x, y] = color + (int(gpx[x, y][3] * 0.6),)
    halo, _ = blank()
    for x in (0, w - 32):
        halo.alpha_composite(glow, (x, 0))
    # plate: ink outline, brass rim, night inside
    plate, d = blank()
    d.rounded_rectangle([14, 3, w - 15, h - 4], radius=3, fill=INK + (255,))
    d.rounded_rectangle([15, 4, w - 16, h - 5], radius=2, fill=BRASS + (255,))
    d.line([(17, 5), (w - 18, 5)], fill=BRASS_LIGHT + (255,))
    d.line([(17, h - 6), (w - 18, h - 6)], fill=BRASS_DARK + (255,))
    d.rectangle([17, 6, w - 18, h - 7], fill=INK + (255,))
    for y in range(7, h - 7):
        k = (y - 7) / (h - 14)
        d.line([(18, y), (w - 19, y)], fill=clamp(mix((22, 26, 62), mix((22, 26, 62), color, 0.28), k)) + (255,))
    d.line([(20, h - 8), (w - 21, h - 8)], fill=color + (255,))
    for x in (19, w - 20):
        for y in (8, h - 13):
            d.point((x, y), fill=BRASS_LIGHT + (255,))
    # text: shadow, then cream fading to the chapter color
    x0, y0 = (w - tw * cell) // 2, (h - th * cell) // 2 - 1
    shadow, d = blank()
    for cx, cy in cells:
        d.rectangle([x0 + cx * cell + 1, y0 + cy * cell + 1, x0 + cx * cell + cell, y0 + cy * cell + cell], fill=INK + (255,))
    text, d = blank()
    for cx, cy in cells:
        c = clamp(mix(CREAM, color, max(0.0, (cy - 2) / 5)))
        d.rectangle([x0 + cx * cell, y0 + cy * cell, x0 + cx * cell + cell - 1, y0 + cy * cell + cell - 1], fill=c + (255,))
    # a lantern of the chapter color hanging at each end
    lamp = tinted(lantern_sprite(), clamp(mix(color, (255, 255, 255), 0.18)))
    lamp = lamp.resize((lamp.width * 2, lamp.height * 2), Image.NEAREST)
    cords, d = blank()
    lamps, _ = blank()
    for x in (5, w - 5 - lamp.width):
        d.line([(x + lamp.width // 2, 0), (x + lamp.width // 2, 5)], fill=BRASS_DARK + (255,))
        lamps.alpha_composite(lamp, (x, 5))
    stack = [("Glow", halo), ("Plate", plate), ("Title shadow", shadow), ("Title", text), ("Cords", cords),
             ("Lanterns", lamps)]
    return [(name, img.resize((w * SCALE, h * SCALE), Image.NEAREST)) for name, img in stack]


def lantern_shape():
    """White layers of a lantern outline, tinted by FTB Quests like its own shapes."""
    s = 4

    def pts(p):
        return [(x * s, y * s) for x, y in p]

    mask = Image.new("L", (128 * s, 128 * s), 0)
    d = ImageDraw.Draw(mask)
    d.ellipse([53 * s, 1 * s, 75 * s, 21 * s], fill=255)
    d.ellipse([59 * s, 7 * s, 69 * s, 17 * s], fill=0)
    d.polygon(pts([(43, 15), (85, 15), (104, 27), (24, 27)]), fill=255)
    d.polygon(pts([(24, 26), (104, 26), (120, 46), (120, 91), (104, 110), (24, 110), (8, 91), (8, 46)]), fill=255)
    d.polygon(pts([(30, 109), (98, 109), (88, 123), (40, 123)]), fill=255)
    inner = mask.filter(ImageFilter.MinFilter(6 * s + 1))
    ring = Image.composite(Image.new("L", mask.size, 0), mask, inner)
    ImageDraw.Draw(ring).line(pts([(25, 28), (103, 28)]), fill=255, width=3 * s)

    fade = Image.new("L", mask.size, 0)
    px = fade.load()
    for y in range(mask.height):
        for x in range(mask.width):
            r = math.hypot(x / s - 64, (y / s - 68) * 1.05) / 66
            px[x, y] = int(250 - 145 * min(1.0, r))
    back = Image.composite(fade, Image.new("L", mask.size, 0), mask)

    folder = RES / "ftbquests/textures/shapes/lantern"
    folder.mkdir(parents=True, exist_ok=True)
    layers = {}
    for name, alpha in (("shape", mask), ("outline", ring), ("background", back)):
        layer = Image.new("RGBA", (128, 128), (255, 255, 255, 0))
        layer.putalpha(alpha.resize((128, 128), Image.LANCZOS))
        layer.save(folder / f"{name}.png")
        (folder / f"{name}.png.mcmeta").write_text(json.dumps({"texture": {"blur": True}}, indent=2) + "\n")
        layers[name] = layer
    return layers


def night_layers(n=256):
    """Seamless night sky with faint stars and two ghost cogwheels."""
    rnd = random.Random(7)
    sky = Image.new("RGBA", (n, n), (14, 17, 38, 255))
    px = sky.load()
    for y in range(n):
        for x in range(n):
            k = 1 + (noise01(x // 2, y // 2, 61) - 0.5) * 0.09
            px[x, y] = clamp((14 * k, 17 * k, 38 * k)) + (255,)

    cogs = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    cpx = cogs.load()

    def cog(cx, cy, r, teeth, color):
        for y in range(-r - 6, r + 7):
            for x in range(-r - 6, r + 7):
                dist, a = math.hypot(x, y), math.atan2(y, x)
                on = r - 5 <= dist <= r or (r < dist <= r + 5 and math.cos(a * teeth) > 0.4) or dist <= 5
                spoke = 5 < dist < r - 5 and abs(math.sin(a * 3)) * dist < 2.2
                if on or spoke:
                    cpx[(cx + x) % n, (cy + y) % n] = color + (255,)

    cog(52, 196, 34, 14, (21, 25, 50))
    cog(202, 58, 22, 10, (21, 25, 50))
    stars = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    spx = stars.load()
    for _ in range(150):
        x, y, v = rnd.randrange(n), rnd.randrange(n), rnd.randrange(60, 150)
        spx[x, y] = (v, v, min(255, v + 55), 255)
    for _ in range(7):
        x, y = rnd.randrange(n), rnd.randrange(n)
        for dx, dy, v in ((0, 0, 220), (1, 0, 110), (-1, 0, 110), (0, 1, 110), (0, -1, 110)):
            spx[(x + dx) % n, (y + dy) % n] = (v, v, min(255, v + 30), 255)
    return [("Night", sky), ("Cogwheels", cogs), ("Stars", stars)]


def theme():
    lines = """// Lantern Skies quest book: layered over the FTB Quests default theme.
[*]
background: caminhos:textures/gui/quests/night.png; color=#F8FFFFFF; tile_size=256
key_reference_background: caminhos:textures/gui/quests/night.png; color=#F8FFFFFF; tile_size=256
selected_chapter_highlight_1: #70F5C95A
selected_chapter_highlight_2: #20F5C95A

text_color:          #F4E9D0
hover_text_color:    #FFD86B
disabled_text_color: #8C86A0

widget_border:     #8A6A2E
widget_background: #50100C1E
symbol_in:         #FFD86B
symbol_out:        #B8862F

tasks_text_color:                   #6FE7FF
rewards_text_color:                 #FFB84D
quest_view_title:                   #FFD86B
quest_completed_color:              #E65CFF8A
quest_started_color:                #E66FD8FF
quest_not_started_color:            #D8F4E9D0
quest_locked_color:                 #FF6A6680
dependency_line_completed_color:    #D25CFF8A
dependency_line_uncompleted_color:  #D2D9A441
dependency_line_unavailable_color:  #705E5878
dependency_line_requires_color:     #FF6FE7FF
dependency_line_required_for_color: #FFFFD86B
dependency_line_thickness:          0.2
""".splitlines()
    for name, color in LUZES.items():
        lines += ["", f"[#light_{name}]", f"quest_not_started_color: #FF{color[1:]}"]
    path = RES / "ftbquests/ftb_quests_theme.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def main(preview=None):
    """Writes the textures into the mod and returns [(document name, layers)] for the PhotoCraft files."""
    titles, _ = load(HERE.parent / "quests/en")
    OUT.mkdir(parents=True, exist_ok=True)
    sizes, banners, documents = {}, [], []
    for key, color in CORES.items():
        stack = banner_layers(titles[key], rgb(color))
        img = composite(stack)
        img.save(OUT / f"banner_{key.lower()}.png", optimize=True)
        sizes[key] = img.size
        banners.append(img)
        documents.append((f"quests/banner_{key.lower()}", stack))
    (HERE.parent / "quests/banners.json").write_text(json.dumps(sizes, indent=1) + "\n")
    night_stack = night_layers()
    night = composite(night_stack)
    night.save(OUT / "night.png", optimize=True)
    documents.append(("quests/night", night_stack))
    layers = lantern_shape()
    documents.append(("quests/lantern_shape", [("Background", layers["background"]), ("Shape", layers["shape"]),
                                               ("Outline", layers["outline"])]))
    theme()
    print(len(banners), "banners, night tile, lantern shape and theme written")
    if preview:
        wide = max(b.width for b in banners)
        sheet = Image.new("RGBA", (wide * 2 + 60, 140 * ((len(banners) + 1) // 2) + 200), (0, 0, 0, 255))
        for y in range(0, sheet.height, 256):
            for x in range(0, sheet.width, 256):
                sheet.alpha_composite(night, (x, y))
        for i, b in enumerate(banners):
            sheet.alpha_composite(b, (20 + (i % 2) * (wide + 20) + (wide - b.width) // 2, 10 + (i // 2) * 140))
        for i, name in enumerate(("green", "red", "blue", "violet", "yellow", "white", "black")):
            sheet.alpha_composite(tinted(layers["background"], (40, 36, 66)), (20 + i * 150, sheet.height - 170))
            sheet.alpha_composite(tinted(layers["outline"], rgb(LUZES[name])), (20 + i * 150, sheet.height - 170))
        sheet.convert("RGB").save(preview)
    return documents


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
