"""Builds the dedicated-server pack: mods (client-only ones left out), config, defaultconfigs and a short README.
Run after tools/export_cf.py (it needs pack/overrides). Output: dist/Create-Lantern-Skies-1.0.0-Server.zip"""
import re, sys, zipfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pack

VERSION = re.search(r'VERSION = .*"([^"]+)"$', (pack.ROOT / "tools/export_cf.py").read_text(), re.M).group(1)  # one version, set in export_cf.py
OUT = pack.ROOT / f"dist/Create-Lantern-Skies-{VERSION}-Server.zip"

# jar name prefixes of mods that only do something on the client (checked against a real dedicated server start)
CLIENT_ONLY = (
    "sodium-", "sodium-extra", "reeses-sodium", "iris-", "ImmediatelyFast", "BadOptimizations", "entityculling",
    "moreculling", "dynamic-fps", "zume-", "xaerominimap", "xaeroworldmap", "MouseTweaks", "Controlling",
    "ToastControl", "Searchables", "showthelyrics", "CraftPresence", "UniLib", "athena-", "fusion-",
    "BetterAdvancements", "particle_core", "cloth-config", "bbe-", "gpumemleakfix-", "soundsbegone-",
    "gnetum-", "e4mc-",
    # Cupboard only serves GPU Memory Leak Fix and Memory Settings (client RAM warning); neither has networking,
    # and both are All Rights Reserved, so they stay out of the server pack
    "cupboard-", "memorysettings-",
)
# config files that belong to those mods
CLIENT_CONFIG = ("sodium", "iris", "immediatelyfast", "bad_optimizations", "badoptimizations", "entityculling",
                 "moreculling", "dynamic_fps", "zume", "xaero", "mousetweaks", "controlling", "toastcontrol",
                 "searchables", "showthelyrics", "craftpresence", "unilib", "athena", "fusion", "betteradvancements",
                 "particle_core", "cloth", "fzzy_config", "cupboard", "memorysettings")

README = """CREATE LANTERN SKIES %s SERVER PACK - Minecraft 1.21.1 / NeoForge 21.1.267 / Java 21

Contains mods/ (only what the server uses), config/ (with the quests) and defaultconfigs/.
Does not contain NeoForge, the world or an accepted EULA.

DOWNLOAD THESE 6 MODS INTO mods/ (their licence forbids redistributing them here; players cannot join without them)
- netherportalfix-neoforge-1.21.1-21.1.1.jar       https://www.curseforge.com/minecraft/mc-mods/netherportalfix
- sophisticatedcore-1.21.1-1.5.43.2504.jar         https://www.curseforge.com/minecraft/mc-mods/sophisticated-core
- sophisticatedbackpacks-1.21.1-3.26.23.2263.jar   https://www.curseforge.com/minecraft/mc-mods/sophisticated-backpacks
- sophisticatedstorage-1.21.1-1.6.22.2244.jar      https://www.curseforge.com/minecraft/mc-mods/sophisticated-storage
- cookingforblockheads-neoforge-1.21.1-21.1.25.jar https://www.curseforge.com/minecraft/mc-mods/cooking-for-blockheads
- almostunified-neoforge-1.21.1-1.4.2.jar          https://www.curseforge.com/minecraft/mc-mods/almost-unified

STEPS
1. Pick NeoForge 21.1.267, Minecraft 1.21.1, Java 21. Stop the server.
2. New server: delete any existing mods/, config/ and defaultconfigs/. Existing world: keep the world, replace only those three.
3. Upload this zip to the server root and extract it there.
4. Read and accept the EULA (eula.txt).
5. server.properties: allow-flight=true (rings, jetpacks, ships), online-mode=true, white-list=true,
   view-distance=6, simulation-distance=5
6. Memory: start at 4 GB or more (a starting point, not measured).
7. Ports: TCP 25565 and UDP 24454 (Simple Voice Chat).

NOTES
- config/sable-common.toml sets disable_udp_pipeline = true (avoids UDP packet errors behind Docker/NAT).
- config/spark/config.json turns the background profiler off (otherwise the server is slow to stop).
- Players use the same version of the Create Lantern Skies modpack from CurseForge.
- Existing chunks do not get the ores of mods added later.
""" % VERSION


# CurseForge refuses to host these inside a server pack: whoever runs the server downloads them
NOT_REDISTRIBUTABLE = ("netherportalfix-", "sophisticatedbackpacks-", "sophisticatedcore-", "sophisticatedstorage-",
                       "cookingforblockheads-", "almostunified-")


def keep_jar(name):
    return not name.startswith(CLIENT_ONLY + NOT_REDISTRIBUTABLE)


def keep_config(rel):
    base = Path(rel).name.lower()
    if "-client" in base or base.startswith(CLIENT_CONFIG):
        return False
    return not (rel.startswith("config/") and rel.split("/")[1].lower().startswith(CLIENT_CONFIG))


def build():
    jars = [j for j in pack.mod_jars() if keep_jar(j.name)]
    OUT.parent.mkdir(exist_ok=True)
    cfgs = 0
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("LEIA-ANTES.txt", README)
        for j in jars:
            z.write(j, f"mods/{j.name}")
        for sub in ("config", "defaultconfigs"):
            for f in sorted((pack.ROOT / "pack/overrides" / sub).rglob("*")):
                rel = f.relative_to(pack.ROOT / "pack/overrides").as_posix()
                if f.is_file() and keep_config(rel):
                    z.write(f, rel); cfgs += 1
    print(f"{OUT.name}: {len(jars)} mods, {cfgs} config files, {OUT.stat().st_size // 2**20} MB")
    return jars


if __name__ == "__main__":
    build()
