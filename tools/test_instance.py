#!/usr/bin/env python3
"""Creates or refreshes the Prism test instance from the pack contents. It writes only inside that
instance; worlds created there are kept between refreshes.

    python3 test_instance.py [--memory MB] [--no-driver] [--mute]"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pack

ID = "LanternSkies-Teste"
INSTANCE = pack.PRISM / "instances" / ID
JAVA = pack.PRISM / "java/java-runtime-delta/bin/java"


def main():
    args = argparse.ArgumentParser()
    args.add_argument("--memory", type=int, default=3072)
    args.add_argument("--no-driver", action="store_true")
    args.add_argument("--mute", action="store_true", help="master volume 0; it stays at 0 in the instance until raised again")
    args = args.parse_args()

    marker = INSTANCE / ".lantern-skies-test"
    if INSTANCE.exists() and not marker.exists():
        sys.exit(f"{INSTANCE} exists and was not created by this script")
    game = INSTANCE / "minecraft"
    (game / "logs").mkdir(parents=True, exist_ok=True)
    marker.touch()

    for folder in ("mods", "config", "defaultconfigs"):
        shutil.rmtree(game / folder, ignore_errors=True)
    shutil.copytree(pack.ROOT / "pack/overrides", game, dirs_exist_ok=True)
    (game / "mods").mkdir()
    mods = pack.mod_jars()
    for jar in mods:
        shutil.copy(jar, game / "mods" / jar.name)
    if not args.no_driver:
        shutil.copy(pack.ROOT / "testdriver/build/lstestdriver.jar", game / "mods/lstestdriver.jar")

    # test-only settings: keeps running when another window has focus; silent only with --mute
    options_file = game / "options.txt"  # the pack no longer ships one (1.0.6): keep the instance's own, if any
    options = options_file.read_text().splitlines() if options_file.exists() else []
    forced = {"pauseOnLostFocus": "false"} | ({"soundCategory_master": "0.0"} if args.mute else {})
    options = [f"{k}:{forced.pop(k)}" if (k := line.split(":", 1)[0]) in forced else line for line in options]
    options += [f"{k}:{v}" for k, v in forced.items()]
    (game / "options.txt").write_text("\n".join(options) + "\n")

    # Minecraft, its LWJGL and NeoForge: Prism resolves the rest (without LWJGL listed, the first launch starts before
    # Prism has resolved it and the game dies at once)
    (INSTANCE / "mmc-pack.json").write_text(json.dumps({"formatVersion": 1, "components": [
        {"uid": "org.lwjgl3", "version": "3.3.3", "dependencyOnly": True},
        {"uid": "net.minecraft", "version": "1.21.1", "important": True},
        {"uid": "net.neoforged", "version": "21.1.267"}]}, indent=2) + "\n")
    (INSTANCE / "instance.cfg").write_text("\n".join([
        "[General]", "ConfigVersion=1.3", "InstanceType=OneSix", "name=Lantern Skies - Teste",
        "AutomaticJava=false", "OverrideJavaLocation=true", f"JavaPath={JAVA}",
        "OverrideMemory=true", "MinMemAlloc=512", f"MaxMemAlloc={args.memory}",
        "OverrideJavaArgs=true", "JvmArgs=-Xlog:gc:file=logs/gc.log:time,uptime",
        "OverrideWindow=true", "LaunchMaximized=false", "MinecraftWinWidth=1600", "MinecraftWinHeight=900",
    ]) + "\n")
    print(f"{INSTANCE.name}: {len(mods)} pack mods{'' if args.no_driver else ' + test driver'}, {args.memory} MB")


if __name__ == "__main__":
    main()
