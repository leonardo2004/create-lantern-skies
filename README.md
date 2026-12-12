# Create: Lantern Skies

![The main menu, with the ring selector](docs/images/menu.png)

A NeoForge 1.21.1 modpack where engineering, magic and exploration lead to the Lantern Corps: an 847-quest book,
Create with space travel, Applied Energistics tied into Create, and Tinkers-style smithing.
Download: [CurseForge](https://www.curseforge.com/minecraft/modpacks/create-lantern-skies).

This repository holds how the pack is made, not the mods themselves (they come from CurseForge through the manifest).

| Folder | What |
|---|---|
| `quests/` | the quest book source, in English (chapters, tasks, rewards) and the generator that builds the FTB Quests files |
| `pack/` | mod list, config overrides, CurseForge project ids |
| `tools/` | export to the CurseForge zip and the server zip, quest preview and checks |
| `art/` | generators for the logo, the menu and the Create-style textures (Applied Energistics, Tinkers, Oritech) |
| `testdriver/` | small client mod that drives the game from a file, used for in-game tests |
| `docs/curseforge/` | CurseForge descriptions and changelogs |

Related projects: [Lantern Skies Core](https://github.com/leonardo2004/lantern-skies-core) (the companion mod) and the
[Modern Foundry fork](https://www.curseforge.com/minecraft/mc-mods/modern-foundry-lantern-skies-fork).

## Notes

- `art/` expects Create Energistics 1.1.2 by Halex (MIT, [Modrinth](https://modrinth.com/resourcepack/create-energistics)) in `art/source/`; it is not included.
- No licence file yet: until one is added, the content is all rights reserved by default.
