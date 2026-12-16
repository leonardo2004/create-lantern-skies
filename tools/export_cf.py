#!/usr/bin/env python3
"""Builds the CurseForge modpack zip (manifest.json + overrides) into dist/.

    python3 export_cf.py

Our two mods (the Tinkers port build and Lantern Skies Core) are referenced by the manifest once their
CurseForge ids are in pack/own-projects.json. Until then their jars go into overrides/mods: that zip is only
for importing and testing, CurseForge does not accept it."""
import hashlib, json, subprocess, sys, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.dont_write_bytecode = True
import pack

NAME, VERSION = "Create Lantern Skies", "1.0.10"
MINECRAFT, LOADER = "1.21.1", "neoforge-21.1.267"


def sha1(path):
    return hashlib.sha1(path.read_bytes()).hexdigest()


def main():
    subprocess.run([sys.executable, str(pack.ROOT / "tools/overrides.py")], check=True)
    known = json.loads((pack.ROOT / "pack/curseforge-ids.json").read_text())
    extra = {e["file"]: e for e in pack.extra()}
    own = json.loads((pack.ROOT / "pack/own-projects.json").read_text())

    files, bundled, problems, notes = [], [], [], []
    for jar in pack.mod_jars():
        if jar.parent == pack.ROOT / "dist/mods":
            key = "core" if jar.name.startswith("lantern-skies-core") else "tinkers"
            entry = own[key]
            if entry.get("projectID") and entry.get("fileID"):
                if entry.get("sha1") != sha1(jar):
                    notes.append(f"{jar.name} was rebuilt after you uploaded it: upload the new jar, then update "
                                 f"fileID and sha1 ({sha1(jar)}) of '{key}' in pack/own-projects.json")
                    bundled.append(jar)
                    continue
                files.append((entry["projectID"], entry["fileID"]))
            else:
                bundled.append(jar)
        elif jar.name in extra:
            files.append((extra[jar.name]["projectID"], extra[jar.name]["fileID"]))
        elif jar.name in known and known[jar.name]["sha1"] == sha1(jar):
            files.append((known[jar.name]["projectID"], known[jar.name]["fileID"]))
        else:
            problems.append(f"{jar.name}: no verified CurseForge id")
    # the three Create-style resource packs (approved on CurseForge): CurseForge puts them in resourcepacks/ and the Core turns them on
    optional = set()
    for pack_id in own["styles"].values():
        files.append((pack_id["projectID"], pack_id["fileID"]))
        optional.add(pack_id["projectID"])  # the player can switch these off
    if problems:
        sys.exit("\n".join(problems))

    manifest = {
        "minecraft": {"version": MINECRAFT, "modLoaders": [{"id": LOADER, "primary": True}]},
        "manifestType": "minecraftModpack", "manifestVersion": 1,
        "name": NAME, "version": VERSION, "author": "Create Lantern Skies",
        "files": [{"projectID": p, "fileID": f, "required": p not in optional} for p, f in sorted(files)],
        "overrides": "overrides",
    }
    assert len({p for p, _ in files}) == len(files), "a project appears twice"
    publishable = not bundled
    target = pack.ROOT / "dist" / f"Create-Lantern-Skies-{VERSION}-CurseForge{'' if publishable else '-TESTE'}.zip"
    for old in (pack.ROOT / "dist").glob("Create-Lantern-Skies-*.zip"):
        old.unlink()
    overrides = pack.ROOT / "pack/overrides"
    assert not (overrides / "config/createlanterns/recipes").exists(), "read-only files would break updates on Windows"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("manifest.json", json.dumps(manifest, indent=2) + "\n")
        for path in sorted(overrides.rglob("*")):
            if path.is_file():
                z.write(path, "overrides/" + path.relative_to(overrides).as_posix())
        for jar in bundled:
            z.write(jar, "overrides/mods/" + jar.name)
    print(f"{target.relative_to(pack.ROOT)}: {len(files)} mods in the manifest, {len(bundled)} jars in overrides, "
          f"{target.stat().st_size / 1048576:.1f} MB")
    for note in notes:
        print("NOTE:", note)
    if not publishable:
        print("This zip is for testing only. Publish our mods first (see PUBLICAR.md), fill pack/own-projects.json "
              "and export again.")


if __name__ == "__main__":
    main()
