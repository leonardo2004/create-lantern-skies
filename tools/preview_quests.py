#!/usr/bin/env python3
"""Draws chapters of the generated book (nodes, links, lines, banner) to review layouts: preview_quests.py out.png Chapter..."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from snbt import parse
import pack

Q = pack.ROOT / "pack/overrides/config/ftbquests/quests"
RES = pack.ROOT / "core/src/main/resources/assets"
U = 46  # pixels per quest unit
lang = parse((Q / "lang/en_us.snbt").read_text())
chapters = {f.stem: parse(f.read_text()) for f in (Q / "chapters").glob("*.snbt")}
all_quests = {q["id"]: (q, name) for name, c in chapters.items() for q in c["quests"]}
font = ImageFont.load_default(size=11)


def render(name):
    c = chapters[name]
    nodes = {q["id"]: (q["x"], q["y"], q.get("size", 1.0), q, False) for q in c["quests"]}
    for l in c["quest_links"]:
        nodes[l["linked_quest"]] = (l["x"], l["y"], l["size"], all_quests[l["linked_quest"]][0], True)
    boxes = [(x - s / 2, y - s / 2, x + s / 2, y + s / 2) for x, y, s, _, _ in nodes.values()]
    for i in c["images"]:
        boxes.append((i["x"] - i["width"] / 2, i["y"] - i["height"] / 2, i["x"] + i["width"] / 2, i["y"] + i["height"] / 2))
    x0, y0 = min(b[0] for b in boxes) - 0.5, min(b[1] for b in boxes) - 0.3
    x1, y1 = max(b[2] for b in boxes) + 0.5, max(b[3] for b in boxes) + 0.9
    img = Image.new("RGBA", (int((x1 - x0) * U), int((y1 - y0) * U)), (14, 17, 38, 255))
    P = lambda x, y: ((x - x0) * U, (y - y0) * U)
    d = ImageDraw.Draw(img)
    for qid, (x, y, s, q, link) in nodes.items():
        if q.get("hide_dependency_lines") and not link:
            continue
        hidden = next((l.get("dep_line_visibility", {}) for l in c["quest_links"] if l["linked_quest"] == qid), {})
        for dep in q.get("dependencies", []):
            if dep in nodes and hidden.get(dep, True):
                d.line([P(*nodes[dep][:2]), P(x, y)], fill=(160, 128, 66, 255), width=3)
    for i in c["images"]:
        art = Image.open(RES / i["image"].replace(":", "/")).convert("RGBA").resize((int(i["width"] * U), int(i["height"] * U)), Image.LANCZOS)
        img.alpha_composite(art, tuple(int(v) for v in P(i["x"] - i["width"] / 2, i["y"] - i["height"] / 2)))
    d = ImageDraw.Draw(img)
    for qid, (x, y, s, q, link) in nodes.items():
        a, b = P(x - s / 2, y - s / 2), P(x + s / 2, y + s / 2)
        shape = (150, 110, 230) if link else (244, 233, 208)
        if link:
            cx, cy = P(x, y); r = s * U / 2
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=(40, 36, 80), outline=shape)
        else:
            d.ellipse([a, b], fill=(40, 36, 66), outline=shape, width=2)
        title = lang[f"quest.{q['id']}.title"]
        w = d.textlength(title[:22], font=font)
        d.text((P(x, y)[0] - w / 2, b[1] - 3), title[:22], font=font, fill=(190, 170, 255) if link else (230, 225, 205))
    return img.convert("RGB")


imgs = [render(n) for n in sys.argv[2:]]
W = sum(i.width for i in imgs) + 20 * (len(imgs) - 1)
sheet = Image.new("RGB", (W, max(i.height for i in imgs)), (0, 0, 0))
x = 0
for i in imgs:
    sheet.paste(i, (x, 0)); x += i.width + 20
sheet.save(sys.argv[1])
print(sheet.size)
