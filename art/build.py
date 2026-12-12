#!/usr/bin/env python3
"""Builds every artwork of the pack: the game textures and one layered PhotoCraft document each.

    python3 build.py           (needs Pillow and photocraft-cli)

Textures go into the Lantern Skies Core resources, the pack icon into out/, the documents into pcraft/."""
import sys
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import gui, logo, pcraft, quests, sky  # noqa

CORE = HERE.parent / "core/src/main/resources"
MENU = CORE / "assets/caminhos/textures/gui/menu"


def main():
    MENU.mkdir(parents=True, exist_ok=True)
    documents = []

    layers, picture = sky.build()
    picture.convert("RGB").save(MENU / "background.png", optimize=True)
    documents.append(("menu/background", layers))

    picture = logo.build(HERE / "pcraft/menu/logo.pcraft")  # made in PhotoCraft, type layers included
    picture.save(MENU / "logo.png", optimize=True)
    picture.resize((picture.width // 2, picture.height // 2), Image.LANCZOS).save(CORE / "lantern_skies.png", optimize=True)
    print(f"logo {picture.width}x{picture.height}")

    glow = gui.glow_sprite()
    glow.save(MENU / "glow.png", optimize=True)
    documents.append(("menu/glow", [("Glow", glow)]))

    icon = [(name, img.resize((512, 512), Image.NEAREST)) for name, img in gui.pack_icon_layers()]
    (HERE / "out").mkdir(exist_ok=True)
    pcraft.composite(icon).convert("RGB").save(HERE / "out/icon-512.png", optimize=True)
    documents.append(("pack/icon", icon))

    documents += quests.main()

    worst = {name: pcraft.save(stack, HERE / "pcraft" / f"{name}.pcraft") for name, stack in documents}
    off = {name: value for name, value in worst.items() if value > 3}
    print(f"{len(worst)} PhotoCraft documents; largest pixel difference against the textures: {max(worst.values())}/255")
    if off:
        sys.exit(f"documents that do not match their texture: {off}")


if __name__ == "__main__":
    main()
