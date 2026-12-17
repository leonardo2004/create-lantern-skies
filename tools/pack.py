"""What goes into the pack: the single list of mods used by the quest generator, the test instance and the export."""
import hashlib, json, os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Prism Launcher data folder, and the base the mod list and configs come from (only ever read): the workspace's base/
# folder, made from the last release by `tools/setup_workspace.py --base` (see docs/WORKSPACE.md). Until 1.0.11 the base
# was the playtested Prism instance "mf fix". Override with the PRISM and LS_SOURCE environment variables.
PRISM = Path(os.environ.get("PRISM", Path.home() / ".local/share/PrismLauncher"))
SOURCE = Path(os.environ.get("LS_SOURCE", ROOT.parent / "base"))
MC_JAR = PRISM / "libraries/com/mojang/minecraft/1.21.1/minecraft-1.21.1-client.jar"

# jars of the base replaced by our builds, or redundant with them (a base made from a release has none of them)
DROPPED = {
    "friendsandfoes-neoforge-5.0.5": "replaced by 5.0.6 (pack/extra-mods.json): 5.0.5 crashes servers",
    "ModernFoundry-": "replaced by the Tinkers' Construct port build with the three fixes",
    "Hilt-": "already embedded (jar-in-jar) in the Tinkers' Construct port build",
    "caminhos-integracao-": "replaced by Lantern Skies Core (its drop mixin is covered by the Tinkers fix)",
    "noisium-": "worldgen speed-up whose CurseForge project is archived with no files, so a pack cannot reference it",
}


def mod_jars():
    """Every mod jar of the pack, sorted by file name."""
    kept = [p for p in (SOURCE / "mods").glob("*.jar") if not p.name.startswith(tuple(DROPPED))]
    ours = list((ROOT / "dist/mods").glob("*.jar"))
    if len(ours) != 2:
        raise SystemExit(f"expected our 2 builds in dist/mods, found {[p.name for p in ours]}")
    return sorted(kept + ours + extra_mods(), key=lambda p: p.name.lower())


def extra():
    """Mods added on top of the base (downloaded into thirdparty/ from CurseForge)."""
    return json.loads((ROOT / "pack/extra-mods.json").read_text())


def extra_mods():
    jars = []
    for entry in extra():
        jar = ROOT / "thirdparty" / entry["file"]
        if not jar.is_file() or hashlib.sha1(jar.read_bytes()).hexdigest() != entry["sha1"]:
            raise SystemExit(f"thirdparty/{entry['file']} is missing or differs from pack/extra-mods.json")
        jars.append(jar)
    return jars
