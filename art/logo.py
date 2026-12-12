"""The CREATE / LANTERN SKIES wordmark for the menu: art/source/title-generator.png, rendered with the Minecraft Title
Generator (mctitlegenerator.com, by Ewan Howell) -- CREATE in "Bevelled Gold", LANTERN SKIES in the "Update Text"
placement turned green, the two lines touching -- pixelated here to a 16-bit look and saved as a PhotoCraft document
with one layer, "Title". The generator's licence lets you use the titles you make with it; its fonts recreate Mojang's,
so this is for a non-commercial Minecraft project (see PUBLICAR.md).

    python3 logo.py out.png [out.pcraft]"""
import sys
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pcraft

SOURCE = Path(__file__).resolve().parent / "source"
ART_WIDTH = 420   # the lettering is brought down to this many art pixels wide: the smaller, the more pixelated
SCALE = 4         # game picture = document x SCALE


def hard(img):
    """Pixel art has no half-transparent pixels."""
    out = img.copy()
    out.putalpha(img.getchannel("A").point(lambda v: 255 if v >= 128 else 0))
    return out


def pixelated(path, width):
    img = Image.open(path).convert("RGBA")
    img = img.crop(img.getchannel("A").getbbox())
    return hard(img.resize((width, max(1, round(img.height * width / img.width))), Image.BOX))


def layers():
    if not (SOURCE / "title-generator.png").exists():
        raise SystemExit(f"{SOURCE / 'title-generator.png'} is missing (see this file's docstring)")
    title = pixelated(SOURCE / "title-generator.png", ART_WIDTH)
    margin = 4
    layer = Image.new("RGBA", (title.width + 2 * margin, title.height + 2 * margin), (0, 0, 0, 0))
    layer.alpha_composite(title, (margin, margin))
    return [("Title", layer)]


def build(pcraft_path):
    """Writes the PhotoCraft document and returns the picture for the game."""
    stack = layers()
    worst = pcraft.save(stack, pcraft_path)
    if worst > 1:
        raise SystemExit(f"logo.pcraft differs from the drawing by {worst}/255")
    small = pcraft.composite(stack)
    return small.resize((small.width * SCALE, small.height * SCALE), Image.NEAREST)


if __name__ == "__main__":
    picture = build(sys.argv[2] if len(sys.argv) > 2 else "logo.pcraft")
    picture.save(sys.argv[1], optimize=True)
    print("logo", picture.size)
