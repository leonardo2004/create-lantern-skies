## Create Lantern Skies 1.0.9

**Spawner and iron golem balance, three new Create-style resource packs, Lantern Skies Core 2.5.3.**

### Balance
- **Spawners are harder to turn into item farms.**
  - Carry On can no longer pick up spawners. Silk Touch is the only way to move one.
  - Breaking a spawner with Silk Touch costs 1000 durability: a netherite pickaxe survives it, a weaker vanilla tool is destroyed, and a Tinkers tool is left broken until repaired (it needs the Silky modifier).
  - ApotSpawner Nexus: the tool in its slot now loses 10 durability for every mob processed.
  - Spawner modifiers have lower limits: a spawn every 5 seconds at best (delay 100 ticks), at most 8 mobs per spawn and 16 mobs nearby.
- **Iron golems drop iron nuggets (3 to 5) and poppies instead of iron ingots.**
- The spawner quests now explain these rules.

### Looks
- Three Create-style resource packs are now part of the pack, each from its own CurseForge project: **Lantern Skies: AE2 Create Style**, **Oritech Create Style** and **Tinkers Create Style**. They go into `resourcepacks/` and turn on by themselves.
- Applied Energistics: Certus Quartz keeps an ice blue so it never reads as vanilla quartz, and the machine textures were fixed.

### Quests
- The book now has 832 quests in 40 chapters. The old palette chapter was removed; **progress on its quests is lost**, everything else is kept.

### Mods
- Lantern Skies Core 2.5.3 (open source, MIT).

Server owners: update the server too. Spawners already placed keep working; the new limits apply to modifiers added from now on.
