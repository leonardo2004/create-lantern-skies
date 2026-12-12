"""CurseForge project logo: the pack icon (brass sky lantern, nine lights, cogwheel, night sea) kept as separate layers,
enlarged with whole-pixel steps, saved as PhotoCraft documents with photocraft-cli and exported to PNG by photocraft-cli.

    python3 curseforge.py          (needs Pillow and photocraft-cli)

Writes publish/curseforge/logo-1024.pcraft/.png and logo-512.pcraft/.png."""
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import gui, pcraft  # noqa

OUT = HERE.parent / "publish/curseforge"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    base = gui.pack_icon_layers()  # 64 px art, one layer per part
    for size in (1024, 512):
        layers = [(name, img.resize((size, size), Image.NEAREST)) for name, img in base]
        document = OUT / f"logo-{size}.pcraft"
        worst = pcraft.save(layers, document)
        pcraft.run("convert", str(document), str(OUT / f"logo-{size}.png"))
        print(f"logo-{size}: {len(layers)} layers, pixel difference against the drawing {worst}/255")
        if worst > 3:
            sys.exit("the PhotoCraft document does not match the drawing")


if __name__ == "__main__":
    main()
