#!/usr/bin/env python3
"""Sets up the Lantern Skies workspace on a machine and checks that every build input is there.

    python3 tools/setup_workspace.py            # create the links between the repos, then check
    python3 tools/setup_workspace.py --clone    # also clone the repos that are missing next to this one
    python3 tools/setup_workspace.py --fetch    # also download the extra mods of pack/extra-mods.json into thirdparty/

The workspace is the folder that holds this repository (see docs/WORKSPACE.md). Nothing outside it is changed.
"""
import argparse, hashlib, importlib.util, json, os, shutil, subprocess, sys, urllib.parse, urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
WS = REPO.parent
REPOS = {
    "create-lantern-skies": ("https://github.com/leonardo2004/create-lantern-skies.git", None),
    "lantern-skies-core": ("https://github.com/leonardo2004/lantern-skies-core.git", None),
    "modern-foundry-lantern-skies-fork": ("https://github.com/leonardo2004/modern-foundry-lantern-skies-fork.git", "lantern-skies"),
}
# link inside a repo -> target, relative to the repo (all ignored by Git)
LINKS = {
    "create-lantern-skies": {"dist": "../dist", "thirdparty": "../thirdparty",
                             "core": "../lantern-skies-core/core", "leveling": "../lantern-skies-core/leveling"},
    "lantern-skies-core": {"dist": "../dist", "thirdparty": "../thirdparty",
                           "art": "../create-lantern-skies/art", "tools": "../create-lantern-skies/tools"},
}
NEO, MC = "21.1.267", "1.21.1"
problems = []


def ok(msg):
    print("  ok   " + msg)


def bad(msg, fix):
    print("  MISSING " + msg + "\n          -> " + fix)
    problems.append(msg)


def clone():
    for name, (url, branch) in REPOS.items():
        if not (WS / name).exists():
            cmd = ["git", "clone", url, str(WS / name)] + (["-b", branch] if branch else [])
            print("+", " ".join(cmd))
            subprocess.run(cmd, check=True)


def links():
    (WS / "dist" / "mods").mkdir(parents=True, exist_ok=True)
    (WS / "thirdparty").mkdir(exist_ok=True)
    for repo, table in LINKS.items():
        if not (WS / repo).is_dir():
            continue
        for name, target in table.items():
            link = WS / repo / name
            if link.is_symlink() or not link.exists():
                if link.is_symlink():
                    link.unlink()
                link.symlink_to(target, target_is_directory=True)
            elif not link.is_symlink():
                print(f"  note {repo}/{name} is a real folder, not a link; left as it is")


def fetch():
    for entry in json.loads((REPO / "pack/extra-mods.json").read_text()):
        jar = WS / "thirdparty" / entry["file"]
        if jar.is_file() and hashlib.sha1(jar.read_bytes()).hexdigest() == entry["sha1"]:
            continue
        fid = entry["fileID"]
        url = f"https://mediafilez.forgecdn.net/files/{fid // 1000}/{fid % 1000}/{urllib.parse.quote(entry['file'])}"
        print("  get ", entry["file"])
        data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "lantern-skies-setup"})).read()
        if hashlib.sha1(data).hexdigest() != entry["sha1"]:
            sys.exit(f"{entry['file']}: downloaded file does not match the sha1 in pack/extra-mods.json")
        jar.write_bytes(data)


def check():
    print("Repositories")
    for name in list(REPOS) + ["lantern-skies-create-style"]:
        if (WS / name / ".git").exists():
            ok(name)
        else:
            bad(name, "run with --clone (lantern-skies-create-style has no remote: copy the folder)")

    print("Tools")
    for tool in ("git", "python3"):
        (ok(tool) if shutil.which(tool) else bad(tool, "install it"))
    ok("gh (GitHub releases)") if shutil.which("gh") else print("  opt  gh not found: only needed for GitHub releases")
    ok("Pillow") if importlib.util.find_spec("PIL") else print("  opt  Pillow not found: only needed by art/ and tools/preview_quests.py")

    print("Prism Launcher")
    prism = Path(os.environ.get("PRISM", Path.home() / ".local/share/PrismLauncher"))
    jdk = Path(os.environ.get("JDK", prism / "java/java-runtime-delta"))
    if prism.is_dir():
        ok(str(prism))
    else:
        bad(str(prism), "install Prism Launcher or set PRISM=/path/to/PrismLauncher")
    ok(f"JDK 21 {jdk}") if (jdk / "bin/javac").exists() else bad(f"JDK 21 ({jdk}/bin/javac)",
        "launch any 1.21.1 instance once in Prism so it downloads java-runtime-delta, or set JDK=/path/to/jdk21")
    neo = prism / f"libraries/net/neoforged/neoforge/{NEO}/neoforge-{NEO}-client.jar"
    ok(f"NeoForge {NEO} libraries") if neo.exists() else bad(f"NeoForge {NEO} libraries",
        "launch the source instance once in Prism (it downloads Minecraft and NeoForge)")
    source = Path(os.environ.get("LS_SOURCE", prism / "instances/mf fix/minecraft"))
    if (source / "mods").is_dir():
        ok(f"source instance {source} ({len(list((source / 'mods').glob('*.jar')))} mods)")
    else:
        bad(f"source instance {source}", "copy the 'mf fix' Prism instance from the old machine, or set LS_SOURCE=/path/to/instance/minecraft")
    for pattern, why in (("createlanterns-*.jar", "Create: Lanterns"), ("thaumaturge-1.21.1-NeoForge-*.jar", "Thaumaturge")):
        found = sorted(prism.glob(f"instances/*/minecraft/mods/{pattern}"))
        ok(f"{why} jar (Core build)") if found else bad(f"{why} jar in a Prism instance", "comes with the source instance")

    print("Workspace files (not in Git)")
    for repo, table in LINKS.items():
        for name in table:
            p = WS / repo / name
            ok(f"{repo}/{name}") if p.exists() else bad(f"{repo}/{name} link", "run this script without arguments")
    ours = sorted(p.name for p in (WS / "dist/mods").glob("*.jar"))
    ok(f"dist/mods: {', '.join(ours)}") if len(ours) == 2 else bad(f"dist/mods has {ours}",
        "build the Tinkers fork and the Core (docs/WORKSPACE.md), or copy dist/mods from the old machine")
    wrong = []
    for entry in json.loads((REPO / "pack/extra-mods.json").read_text()):
        jar = WS / "thirdparty" / entry["file"]
        if not jar.is_file() or hashlib.sha1(jar.read_bytes()).hexdigest() != entry["sha1"]:
            wrong.append(entry["file"])
    ok("thirdparty: all extra mods match pack/extra-mods.json") if not wrong else bad(f"{len(wrong)} extra mods in thirdparty/", "run with --fetch")
    src = REPO / "art/source"
    ok("art/source (Create Energistics)") if src.is_dir() and any(src.iterdir()) else \
        print("  opt  art/source is empty: only needed to regenerate the AE2 style textures (Create Energistics 1.1.2, Modrinth)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--clone", action="store_true")
    ap.add_argument("--fetch", action="store_true")
    args = ap.parse_args()
    if args.clone:
        clone()
    links()
    if args.fetch:
        fetch()
    check()
    print("\nAll set." if not problems else f"\n{len(problems)} thing(s) missing, see above.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
