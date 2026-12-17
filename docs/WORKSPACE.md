# Lantern Skies workspace

How the four Lantern Skies projects fit together, how to set them up on a new machine, how to build and test each one,
and how a release goes out. The players' changelogs are in [`docs/curseforge/`](curseforge/).

## The projects

All of them sit side by side in one folder, the *workspace* (any name, for example `~/Projetos/lantern-skies/`):

| Folder | What | Remote |
|---|---|---|
| `create-lantern-skies/` | the modpack: quests, mod list, configs, export tools, art generators, test driver | [GitHub](https://github.com/leonardo2004/create-lantern-skies) |
| `lantern-skies-core/` | Lantern Skies Core, the companion mod (MIT) | [GitHub](https://github.com/leonardo2004/lantern-skies-core) |
| `modern-foundry-lantern-skies-fork/` | Tinkers' Construct port fork, branch `lantern-skies` (Gradle) | [GitHub](https://github.com/leonardo2004/modern-foundry-lantern-skies-fork) |
| `lantern-skies-create-style/` | the three optional Create Style resource packs | none yet (local Git only) |
| `dist/` | build outputs: `mods/` (our two current jars), `upload/` (what was sent to CurseForge), `releases-github/` | not in Git |
| `thirdparty/` | the 50 extra mod jars listed in `create-lantern-skies/pack/extra-mods.json` | not in Git (re-downloadable) |
| `base/` | what the next version is built on: the mods of the last release (without the extra mods and our two jars) and the configs it shipped | not in Git (made by `setup_workspace.py --base`) |

The repositories find each other through symbolic links that Git ignores:

```
create-lantern-skies/dist        -> ../dist
create-lantern-skies/thirdparty  -> ../thirdparty
create-lantern-skies/core        -> ../lantern-skies-core/core
create-lantern-skies/leveling    -> ../lantern-skies-core/leveling
lantern-skies-core/dist          -> ../dist
lantern-skies-core/thirdparty    -> ../thirdparty
lantern-skies-core/art           -> ../create-lantern-skies/art
lantern-skies-core/tools         -> ../create-lantern-skies/tools
```

`python3 create-lantern-skies/tools/setup_workspace.py` creates these links and checks everything below.

### What lives outside the workspace

- **The last release, installed in Prism.** `base/` is made from it: install the modpack from CurseForge in Prism (or update
  that instance to the release) and run `python3 create-lantern-skies/tools/setup_workspace.py --base`. That copies the
  instance's mods minus the extra ones and our two builds (146 jars at 1.0.11), and takes the configs from `pack/overrides`
  in Git; the instance is only read, and its version must match `VERSION`. `tools/pack.py` reads `base/`, adds
  `pack/extra-mods.json` and `dist/mods` on top, and leaves out `tools/pack.py: DROPPED`. Until 1.0.11 the base was the
  playtested instance `mf fix`; since then every version is built on the one before.
- **`pack/curseforge-ids.json`** gives the CurseForge project and file of every base jar, checked by sha1. A mod added to
  the base by hand needs an entry there (or goes into `pack/extra-mods.json`).
- **Prism Launcher's libraries.** The Core and the test mods compile with plain `javac` against the Minecraft 1.21.1 and
  NeoForge 21.1.267 libraries Prism downloaded, with Prism's bundled Java 21 (`java/java-runtime-delta`).
- **Create Energistics 1.1.2** (MIT, by Halex, Modrinth) in `create-lantern-skies/art/source/`. Only needed to regenerate the
  AE2 Create Style textures.

## Moving to a new machine

On the old machine, copy:

1. the whole workspace folder (repositories with any uncommitted work, `dist/`, `thirdparty/`);
2. nothing from Prism: the base is remade from the release on CurseForge, and `LanternSkies-Teste` by `tools/test_instance.py`.

On the new machine:

1. Install Git, Python 3, Prism Launcher, and optionally `gh` (GitHub releases) and Pillow (`pip install pillow`, for `art/`
   and the quest preview).
2. Put the workspace anywhere. If you only have Git: clone `create-lantern-skies` into an empty workspace folder and run
   `python3 create-lantern-skies/tools/setup_workspace.py --clone --fetch`. That clones the other repositories and downloads the
   extra mods into `thirdparty/`, checked against their sha1. `lantern-skies-create-style` has no remote, so copy that folder.
3. Install the modpack's current release from CurseForge in Prism and launch it once, so Prism downloads Minecraft, NeoForge
   21.1.267 and Java 21. Close the game.
4. Run `python3 create-lantern-skies/tools/setup_workspace.py --base` (it finds the instance by the modpack's CurseForge
   project; name it if there are several), then without arguments until it prints `All set.`

If Prism or the instance is elsewhere, set the environment variables:

| Variable | Default | Used by |
|---|---|---|
| `PRISM` | `~/.local/share/PrismLauncher` | `tools/pack.py`, `core/build.py` and everything built on them |
| `LS_SOURCE` | `<workspace>/base` | `tools/pack.py` (mod list and configs) |
| `JDK` | `$PRISM/java/java-runtime-delta` | `core/build.py`, the test mods |
| `CREATELANTERNS` | first `createlanterns-*.jar` in a Prism instance | `core/build.py` |

`dist/mods/` must hold exactly our two jars (the Tinkers fork and the Core). They are copied from the old machine or from the
release instance's `mods/` (same sha1 as `pack/own-projects.json`), or rebuilt as below. The CurseForge export refuses jars whose sha1 does not match `pack/own-projects.json`, so a rebuilt jar must be
uploaded to CurseForge and its file ID and sha1 recorded before it can be shipped.

## Building

### Tinkers fork (`modern-foundry-lantern-skies-fork`, branch `lantern-skies`)

```
JAVA_HOME=~/.local/share/PrismLauncher/java/java-runtime-delta bash ./gradlew build -x test
```

The jar is `build/libs/TinkersConstruct-Unofficial-Port-1.21.1-<version>-NeoForge.jar`. The first build downloads Gradle 9.2.1
and the NeoForge toolchain (needs internet, takes a while). After that `--offline` works. Version: `mod_version` in
`gradle.properties`. Changelog: `CHANGELOG.md`. Copy the jar into `dist/mods/` in place of the old one.

### Lantern Skies Core (`lantern-skies-core`)

```
python3 core/build.py
```

Runs the data generator (`core/data.py`), compiles against Prism's libraries plus the Tinkers jar in `dist/mods/`, and writes
`dist/mods/lantern-skies-core-<version>.jar`. Version: `version=` in `core/src/main/resources/META-INF/neoforge.mods.toml`.
Never edit `core/src/main/resources/data` by hand: it is generated. Changelog: `CHANGELOG.md`.

### Create Style resource packs (`lantern-skies-create-style`)

```
python3 build.py            # all three, reproducible zips in dist/
```

The textures are generated by `create-lantern-skies/art/create_style/` (`generate.py`, needs Pillow and, for AE2,
`thirdparty/appliedenergistics2-19.2.20.jar` and `art/source/`).

### Modpack (`create-lantern-skies`)

```
python3 quests/generate.py         # quest book (add --check-only to only validate)
python3 tools/check_en.py          # spelling check of the quest texts (American English)
python3 tools/overrides.py         # config and quest overrides into pack/overrides
python3 tools/export_cf.py         # dist/Create-Lantern-Skies-<version>-CurseForge.zip
python3 tools/export_server.py     # dist/Create-Lantern-Skies-<version>-Server.zip
```

Version: `VERSION` in both export scripts. The CurseForge zip only references mods (manifest); the server zip carries the
server-side jars, without client-only mods and without the 5 mods whose licence forbids redistribution (the server README
tells the owner to download them).

## Testing

- **Test instance.** `python3 tools/test_instance.py --memory 4096` builds the Prism instance `LanternSkies-Teste` from the pack
  (replaces `mods/`, `config/`, `defaultconfigs/`; keeps `options.txt` and worlds) and adds the test driver. Use new worlds and
  delete them afterwards.
- **Test driver** (`testdriver/`, never shipped). Write commands one per line to
  `instances/LanternSkies-Teste/minecraft/testdriver/cmd.txt`; results go to `testdriver/out.log`. Main commands: `world <name>`
  (new creative world), `waitworld <ticks>`, `wait <ticks>`, `cmd <command>`, `shot <name>`, `state`, `click x y`, `key <glfw>`,
  `useon x y z face`, `dig x y z [ticks]` (breaks with the real client), `tinkers <tool> <block>` (a random-material Tinkers
  tool that can harvest the block), `drops x y z`, `packed x y z`, `srvbreak x y z`, `watch` (logs drops and break events),
  `quests`, `chapter <id>`, `quest <id>`, `mem`, `quit`. `testdriver/smoke-test.txt` is a full launch check. Do not start a
  script with `waitscreen TitleScreen`: the pack's menu is another screen class.
- **Core test harness** (`lantern-skies-core/testharness/`): `python3 testharness/build.py` builds a test-only mod whose
  `/lsbancada` command runs every Tinkers upgrade through a real Tinker Station on a test server.
- Game tests break blocks through the real client (`dig`), not with a fake player: a fake player calling vanilla
  `destroyBlock` skips the Tinkers harvest code entirely.

## Releasing

Order matters: the modpack can only reference files CurseForge has already approved.

1. **Tinkers fork and/or Core**: bump the version, add the `CHANGELOG.md` entry, build, test, upload the jar to its CurseForge
   project, wait for approval. Record the file ID and the jar's sha1 in `pack/own-projects.json`.
2. **Modpack**: bump `VERSION`, run the commands above, write `docs/curseforge/3-modpack/changelog-<version>.md` and prepend it
   to `docs/curseforge/3-modpack/changelog.md`, upload the CurseForge zip. Server owners also need the new server zip.
3. **GitHub**: commit and push each repository.
4. **Next base**: once CurseForge approves the modpack file, update the Prism instance to it, then run
   `setup_workspace.py --base` so the next version starts from this one. Releases with files: `gh release create v<version> --repo leonardo2004/<repo>
   --notes-file <changelog> <files>`.

CurseForge projects:

| Project | Project ID |
|---|---|
| Create: Lantern Skies (modpack) | 1846005 |
| Lantern Skies Core | 1846020 |
| Modern Foundry (Lantern Skies fork) | 1846027 |
| Lantern Skies: AE2 Create Style | 1871247 |
| Lantern Skies: Tinkers Create Style | 1871253 |
| Lantern Skies: Oritech Create Style | 1871260 |

The current file IDs are in `pack/own-projects.json`. The style packs are optional in the manifest.

## Rules that are easy to break

- **Quest IDs**: never rename or delete a quest id and never reorder an existing quest's tasks. The in-game IDs are hashes of
  them, so worlds would lose progress. Only add new ones.
- **Create's assets are All Rights Reserved**: never copy them into any of these projects. The Core must stay MIT-clean; third-party
  art goes only into the style packs, each with its own licence.
- **Server zips**: never include client-only mods (Sodium, Iris, Xaero's maps and the like); the server crashes. The list is
  `CLIENT_ONLY` in `tools/export_server.py`.
- Every version bump touches two places for the modpack (`tools/export_cf.py` and `tools/export_server.py`).
