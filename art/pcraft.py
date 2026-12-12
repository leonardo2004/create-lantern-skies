"""Saves a stack of layers as a PhotoCraft document with photocraft-cli, then checks the saved file
against the stack: same layer names in the same order, same picture when flattened."""
import json, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageChops

CLI = "photocraft-cli"


def composite(layers):
    out = Image.new("RGBA", layers[0][1].size, (0, 0, 0, 0))
    for _, img in layers:
        out.alpha_composite(img)
    return out


def run(*args):
    done = subprocess.run([CLI, *args], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f"{CLI} {args[0]} failed: {done.stderr.strip() or done.stdout.strip()}")
    return done.stdout


def save(layers, path):
    """layers: [(name, RGBA image)] from the bottom up, all the same size. Returns the worst pixel difference."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.unlink(missing_ok=True)
    width, height = layers[0][1].size
    assert len({name for name, _ in layers}) == len(layers), "layer names must be unique"
    with tempfile.TemporaryDirectory() as tmp:
        args = ["run", "--new", json.dumps({"width": width, "height": height, "background": "transparent",
                                            "name": path.stem})]
        for i, (name, img) in enumerate(layers):
            assert img.size == (width, height), name
            source = Path(tmp) / f"{i:02d}.png"
            img.save(source)
            args += ["--cmd", "file.placeEmbedded", "--params",
                     json.dumps({"path": str(source), "scale": 100, "fit": False, "smartObject": False}),
                     "--cmd", "layer.renameLayer", "--params", json.dumps({"name": name})]
        # drop the empty layer every new document starts with
        args += ["--cmd", "layer.select", "--params", json.dumps({"name": "Layer 1"}),
                 "--cmd", "layer.delete", "--out", str(path)]
        run(*args)
        saved = [layer["name"] for layer in json.loads(run("info", str(path)))["layers"]]
        expected = [name for name, _ in reversed(layers)]
        if saved != expected:
            raise SystemExit(f"{path.name}: layers {saved} != {expected}")
        flat = Path(tmp) / "flat.png"
        run("convert", str(path), str(flat))
        return difference(composite(layers), Image.open(flat).convert("RGBA"))


def difference(a, b):
    """Largest channel difference between two pictures as seen over black and over white."""
    if a.size != b.size:
        return 255
    worst = 0
    for shade in (0, 255):
        over = []
        for img in (a, b):
            base = Image.new("RGBA", img.size, (shade, shade, shade, 255))
            base.alpha_composite(img)
            over.append(base.convert("RGB"))
        worst = max(worst, max(high for _, high in ImageChops.difference(*over).getextrema()))
    return worst
