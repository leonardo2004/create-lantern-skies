## Create Lantern Skies 1.2.1

**Play with friends without a server.** Added e4mc: open your world with "Open to LAN" as usual and the chat shows a public address (something like `word-word.cl.e4mc.link`). Friends type it in Multiplayer and join over the internet, with no port forwarding. Only the host needs the mod; the address changes every time, and you can close it by clicking the chat message. Traffic goes through the e4mc relay.

Server owners: nothing changes on a dedicated server (e4mc is client only).

## Create Lantern Skies 1.2.0

**Five eras.** Technology now grows in steps, and Create, Applied Energistics and Oritech need each other along the way. Magic, exploration, building and the lantern rings are as free as before.

| Era | What it brings | The part that opens the next one |
|---|---|---|
| I. Cogs and Canvas | basic Create, the first planes | Electron Tube |
| II. Brass and Flame | automation, trains, better planes | Precision Mechanism |
| III. Sparks and Steel | electricity, Oritech, ME storage | Processing Unit |
| IV. Logic and Light | autocrafting, nuclear power | Skybound Core |
| V. Beyond the Sky | rockets, the Moon, the planets | |

**New item: Skybound Core.** A titanium sheet, a Precision Mechanism, a Flux Gate and an Electron Tube, on an assembly line. Rocket and booster thrusters, the space jetpack, the methane thruster mount and the AE2 quantum link take it.

**Recipes**

- Steel, electrum and adamant are no longer made by hand: use a heated Create mixer or the Oritech foundry.
- Oritech's motor, pulverizer, foundry, refinery, pump, tree feller and assembler take Create parts.
- The AE2 Inscriber takes two mechanical presses and an Electron Tube. The ME Drive, Chest and Controller take a Precision Mechanism.
- Pattern Providers, Crafting Units and Molecular Assemblers take a Processing Unit.
- So do the Create: Nuclear reactor controller, the New Age reactor fuel acceptor, the ion thruster, the Tesla coil and the radar fire controller. The New Age reinforced motor takes an Oritech motor.
- The Methane Thruster Mount can be made in survival now. It asked for a part that had no recipe.

**Create Propulsion's fuel thrusters need air.** In the Overworld they have full thrust up to a height of 2000 blocks and none at 4000. Planes don't notice, but leaving the planet takes a rocket now. If you have a ship that went to space on them, add rocket thrusters before the next trip. Server owners can change it: `motorCheioAte` and `motorParaEm` in `caminhos-server.toml`.

**Quest book**

- Technology chapters are grouped by era, and a new chapter, The Five Eras, explains them: 850 quests in 41 chapters. Your progress is kept.

**Updating a world:** machines you already built keep working. Only new ones use the new recipes.

**Servers:** update the mods, `config/paxi` and `config/ftbquests`. Lantern Skies Core 2.8.0 is needed on both sides.

## Create Lantern Skies 1.1.2

**Higher frame rate.** The HUD (minimap, hotbar, spell bars, goggles) was redrawn from scratch on every frame and took about a quarter of the frame time. The new client mod Gnetum redraws it in parts over several frames. In our test scene (Ryzen 5 1600, GTX 1050 Ti, looking at the sky) the median went from about 205 to 315 fps; expect a smaller gain in big bases. You can tune it, or turn it off per element, in Video Settings.

- Lantern Skies Core 2.7.2: the sun of Cosmonautics is computed on background threads, Ars Nouveau no longer draws the sky twice when no Skyweave block is in view, and two smaller fixes (stars by day, Iron's Spells' invisibility ring).

**Fixed an occasional crash on startup.** Twenty-one Create addons were loaded at the same time as Create and could make it lose an item ("Trying to access unbound value: create:sand_paper"). They now wait for Create.

**Planes are now the fast way to travel.** Personal flight was faster than almost anything you can build with Create Aeronautics.

- Power rings: three gears, 10, 18 and 25 blocks a second (it was 25 to 1000). The same goes for flying on a construct (it was 10 to 100).
- Elytra: a firework rocket carries you at 25 blocks a second (it was 33.5). Gliding and diving are unchanged.
- Oritech's jetpacks and Boosted Elytras, and the Cosmonautics jetpack, push you sideways up to 25 blocks a second. The Cosmonautics jetpack is unchanged in space.
- Aeronautics propellers keep pulling up to speeds 50% higher, with the same thrust from a standstill. At 256 RPM, a small propeller pulls up to 38 blocks a second (it was 25.6), and a propeller bearing with 16 sails up to 77 (it was 51). Planes you already built get faster too.
- Server owners can change it: `[flight]` and `[ride]` in `createlanterns-server.toml`, `[voo]` in `caminhos-server.toml`, the `Airflow` values in `aeronautics-server.toml`.

- The minimap keeps north up by default.

Server owners: update the server too.

## Create Lantern Skies 1.1.1

**Smoother frame rate.** Four mods did needless work on every frame. A profile on a mid-range PC (Ryzen 5 1600, GTX 1050 Ti) showed them taking about a third of the time spent drawing each frame:

- Cosmonautics redrew the plasma texture of its sun on the CPU every game tick, even with its custom sky turned off: 25% of the drawing time. It is now redrawn every 10 ticks (Lantern Skies Core 2.7.1), for about 2%.
- ShowTheLyrics drew sparkles around the lyrics in party mode: about 9%. Party mode is now off by default (turn it back on in its settings); the lyrics stay.
- Modern Foundry copied each tool's data every time it read it, and worked out each tool's durability again on every frame just to pick its model: about 6%, now about 2% (Modern Foundry fork 1.6.5). This also lightens the server, which reads every player's tools and armor each tick.
- Xaero's World Map asked the graphics driver for its free video memory on every frame; now once a second (Lantern Skies Core 2.7.1).

Server owners: update the server too.

## Create Lantern Skies 1.1.0

**Ore processing is one line across Create, Oritech and Thaumaturge.** Stop at any step and come back for more: every intermediate item smelts or melts, and each machine you add multiplies what you already get.

| Per raw ore | Ingots |
|---|---|
| Furnace | 1 |
| Oritech pulverizer or fragment forge | 1.33 |
| Thaumaturge cluster (crucible) | 2 |
| Create crushing wheels + centrifuge with water + heated mixer | 3 |
| Fragment forge + centrifuge with sulfuric acid | 4 |
| ... + atomic forge | 8 |
| Crushing wheels + fragment forge + acid + atomic forge | 10 |
| Refinery with sheol fire + acid + atomic forge | 12 |
| Crucible + crushing wheels + fragment forge + acid + atomic forge | **25** |

- Added JAOPCA. Zinc, lead, titanium, lithium, cobalt, thorium and mithril now have Oritech's full chain like iron: clumps, gems and dusts, plus Create crushed ores and Thaumaturge clusters where they were missing.
- Create crushed ores and Thaumaturge clusters go in Oritech's fragment forge, and clusters crush into 2.5 crushed ores on average in Create's crushing wheels.
- Clumps now smelt into an ingot, and the smeltery melts clumps, gems, dusts and clusters.
- Every metal's gems make 3 ingots from 2 in a heated Create mixer.
- The refinery gives 2 clumps per raw ore for every metal.
- Thaumaturge's lead cluster comes from raw lead too, and smelts into 2 lead ingots.

**New resource nodes for Oritech's bedrock extractor** (Lantern Skies Core 2.7.0).

- Groups of ores that belong together, and the rarer the ore, the rarer its group: zinc and lead, lithium and titanium, thorium and uranium, cinnabar and mithril in the overworld.
- Quartz, gold and cobalt on the bedrock floor of the Nether, under magma blocks; a blackstone boulder with quartz ore, gilded blackstone and the new cobalt ore in blackstone marks them. Very rarely, a node of ancient debris under a basalt boulder.
- They only generate in new chunks: explore further out in existing worlds.

**Create Ore Excavation, balanced against the Deep Drill.** New veins for the metals it lacked, in the same groups as the nodes, slower than its vanilla veins; and only 2 drilling machines per vein (new worlds only: existing worlds keep their server config). The Deep Drill on a node is the fast late-game source; the drilling machine is the slower mid-game one.

**Ore Processing page in EMI**, like GregTech's: for each metal, a tree of every step from the raw ore to ingots, with its yield. Look up the uses of a raw ore.

**One book to start with.** New players get an Akashic Tome (new mod) holding the quest book, Materials and You and the Tattered Tome, in place of the loose books. Right-click it to pick a book.

**Quest book shortcuts:** the apostrophe key (change it in Controls) and a book button beside the inventory.

**Quests:** 8 new quests (840 in total):

- Oritech: gems from the centrifuge.
- Oritech frontier: clumps, crushing wheels first, gems into dust, ore in the refinery, the new nodes and the Nether cobalt nodes.
- Thaumaturge: metal purification.
- "Every Ore Counts" was rewritten for the new chain. Progress is kept.

Server owners: update the server too. JAOPCA and Akashic Tome are in the server zip.

## Create Lantern Skies 1.0.12

**One ore and one item per metal: no more two thorium ores, two leads, two nickels or five steels.** Thanks for the feedback!

- Added Almost Unified. When several mods add the same metal, one version is kept: recipes give it, accept any version, and the duplicates are hidden in EMI and JEI.
  - Create: Nuclear: thorium, lead, uranium.
  - TFMG: steel, nickel, cast iron, plastic.
  - Oritech: platinum, electrum.
  - Cosmonautics: titanium.
  - Create: brass, zinc, copper (the Thaumaturge brass merges into Create's).
- New chunks generate one ore per metal: Create: New Age thorium, TFMG lead, Oritech nickel and Create Propulsion platinum ores no longer generate. Oritech's uranium patches and resource nodes keep their crystals and nodes but use the Create: Nuclear uranium and TFMG nickel ores.
- Existing worlds: duplicate ores that are already generated now drop the unified raw metal, and duplicate items you already have still work in every recipe.
- Create: New Age thorium is now Create: Nuclear raw thorium. Radioactive thorium comes from milling raw thorium in a millstone (20% chance), since crushing it gives thorium dust. New Age's thorium duplication recipe was removed.
- TFMG nickel and Create: Nuclear uranium have the same Thaumaturge aspects as the Oritech raws.
- Quests: the Steel (Create: Nuclear), Nickel and Steel and Coils (Oritech) quests ask for the unified items. Progress is kept.

**Spawners are a side source of metals, not the main one.**

- Mobs never drop a whole ore, raw ore, ingot or gem anymore: each one becomes 1 to 3 nuggets of the same material. This covers every mob and the ApotSpawner Nexus. The Citadel Keeper (Iron's Spells) drops Debris Scrap instead of netherite scrap.
- New diamond and emerald nuggets (Lantern Skies Core 2.6.0). Nine make a gem.
- Spawner modifiers have lower limits: at least 10 to 20 seconds between spawns (was 5 to 10), and at most 6 mobs per spawn (was 8). Spawners you already sped up keep their current speed.
- Quests: the Spawners chapter explains the new limits and the nugget drops.

Server owners: update the server too. Almost Unified's licence does not allow it in the server zip, so download it into mods/ as the server README says.

---

## Create Lantern Skies 1.0.11

**Fixes blocks losing their drop or contents when broken with a Tinkers tool.**

- Modern Foundry (Lantern Skies fork) updated to 1.6.4.
- Waystones now drop when the bottom half is mined with a Tinkers pickaxe (before, nothing dropped).
- Sophisticated Storage chests sealed with Packing Tape or Super Packing Tape keep their contents when broken with a Tinkers tool, including double chests.
- Items already lost before this update do not come back.

Server owners: update the server too (Tinkers 1.6.4).

---

## Create Lantern Skies 1.0.10

**Fixes the Create-style texture packs, which showed up twice and could not be switched off.** Includes everything from 1.0.9.

- The three optional resource packs (AE2, Tinkers, Oritech Create Style) are now ordinary resource packs. Each one appears once in Options > Resource Packs and you can switch it off. The modpack also lists them as optional in the CurseForge app.
- Lantern Skies Core 2.5.4 switches each pack on once, the first time it finds it; after that your choice is respected.
- If you already have 1.0.9 installed and saw the packs twice: update, then open Options > Resource Packs and make sure each "lantern-skies-...-style" pack appears once.

### Balance (from 1.0.9)
- Carry On can no longer pick up spawners; Silk Touch is the only way and costs 1000 durability (a weaker vanilla tool is destroyed, a Tinkers tool is left broken until repaired).
- ApotSpawner Nexus: the tool in its slot loses 10 durability per mob processed.
- Spawner modifiers have lower limits: a spawn every 5 seconds at best, at most 8 mobs per spawn and 16 nearby.
- Iron golems drop iron nuggets and poppies instead of iron ingots.

### Quests (from 1.0.9)
- 832 quests in 40 chapters. The old palette chapter was removed; progress on its quests is lost, everything else is kept.

Server owners: update the server too (Core 2.5.4).

---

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

---

## Create Lantern Skies 1.0.8

**Updates Lantern Skies Core to 2.5.2.** Same gameplay as 1.0.7: no recipe, quest or balance changes.

- The Core is now open source under the MIT licence, with its source on GitHub (leonardo2004/lantern-skies-core).
- Internal clean-up only (English class and file names); the mod id and all quest IDs are unchanged, so worlds and quest progress carry over.

Server owners: updating is optional; only `lantern-skies-core` changes (2.5.1 to 2.5.2).

---

## Create Lantern Skies 1.0.7

**Fixes upgrades that could not be added to Tinkers tools and armor** ("requires the tool to have at least ... I"), with Lantern Skies Core 2.5.1.

- Every upgrade now picks the recipe that matches the tool's level; later levels cost materials only, no new slot.
- Miner's Fervor levels that share the same items apply in order.
- The small Hydraulic recipe takes Prismarine Shards (it was colliding with Cooling over Prismarine Crystals).

Server owners: update the server too. Tools you already upgraded are not changed.

---

Everything below came in 1.0.6.

# Create Lantern Skies 1.0.6

## Updating an existing instance? Do this first (once)
Updating from 1.0.5 or older can fail on Windows with "Failed to remove old conflicting files". With the game closed, open the instance folder and:
1. **Delete the folder** `minecraft/config/createlanterns/recipes` (the game recreates it).
2. **Copy `minecraft/options.txt` somewhere safe** and put it back after updating, or your keybinds and video settings reset.

Then update. If an update already failed, do the same two steps and run it again. From 1.0.6 on, neither file is part of the pack. New installs need nothing.

## New mods
- **Ribbits**: frog villages in swamps, with their own traders.
- **EMI Loot**: EMI now shows what mobs drop, what chests hold and what blocks drop.
- **Applied Energistics 2** (with GuideME), fully tied to Create:
  - **Applied Create**: power the ME network with rotation (Kinetic Energy Acceptor), turn stress into ME energy and back (ME Gearbox), store stress in ME cells, and andesite and brass pattern providers.
  - **Create Package**: AE2 autocrafting runs processing patterns on real Create machines, including sequenced assembly.
  - **Schematic Energistics**: the Schematicannon takes its blocks from the ME network and asks it to craft what is missing.

## Fixes
- **Updating on Windows failed.** The pack shipped Create: Lanterns recipe copies that the game turns read-only, which Windows refuses to remove during an update. They are no longer shipped.
- The pack no longer ships `options.txt`: after this update your keybinds, video and sound settings are never overwritten again. (New installs start with Minecraft's default options.)
- Mending on Tinkers tools works.
- Purple and black textures on Tinkers tools with Luck, Experienced and other modifiers are fixed.
- Experienced works on all armor pieces.
- Tinkers tools with enchantment modifiers no longer glow; each modifier has its own texture.

## Tinkers (Modern Foundry)
- Upgrades and defenses take a slot only at level 1, like enchanting with Apotheosis. Tools made before this update get their extra slots back.
- Defense modifiers are capped at Apothic's levels and each point protects 2.5%, like Apothic's protection.
- Metals rebalanced by cost: Prometheum is now the best metal of the pack by far (its Tinkers tools beat Oritech's promethium tools), Duratium matches Manyullyn, Adamant sits a little below it, and similar metals differ in handle, bow and armor.
- Ars Nouveau: Mana Boost and Mana Regen modifiers for Tinkers armor (up to 7).
- The pack's netherite-tier metals now show in the Fantastic Foundry book, with new pages for the Electric Heater and the pack's metals.
- Iron's Spells upgrade orbs work as Tinkers modifiers, and the arcane anvil imbues spells into Tinkers tools and armor.
- Thaumaturge: Vis Attunement (vis discount) on Tinkers armor, Goggles of Revealing on Tinkers helmets, runic shielding on Tinkers armor.

## Smeltery
- **Electric Heater tiers:** it now needs a heating coil inside (never used up). Heating Coil: 1000 degrees; Blazing Heating Coil (made from the first): 1500 degrees. Existing heaters stop heating until you put a coil in.
- **Casting follows the heat:** the hotter the metal, the faster it pours from the faucet and the faster it sets in the table or basin.
- The Tinkers fork now carries the pack's lantern on its logo and book covers.

## Create style
- AE2, the Tinkers smeltery and foundry, and Oritech's machines now match Create's look (built-in "Lantern Skies: Create Style" pack, always on). The AE2 textures are Create Energistics by Halex (MIT).

## Lanterns
- **Fixed: a ring bearer could not move in space.** The ring's own space travel put them on an orbit at thousands of blocks a second, where the keys did almost nothing. It is off now (`cosmonautics.spaceFlight`): the ring keeps you breathing and flying freely in space, and ships and rockets do the travelling between worlds.
- **Crash explosions and craters are off.** Hitting the ground at speed while flying still hurts and is still shielded, but no longer blows up or digs anything.
- **Calling rebalanced:** blue (Hope), indigo (Compassion) and violet (Love) were much harder to earn than the others, harder even than black, because their deeds were worth little and the common combat and treasure deeds of their opposites drained them. Their bars are lower (blue 85%, indigo 75%, violet 65%) and their deeds are worth more (taming, breeding, naming, giving flowers, tending, freeing, rescuing...). Black and white stay the rarest.

## Quests
- New chapter **Tinkers' Material Rankings**: the best materials for mining, weapons, durability, handles, armor and bows, and one quest for every material (91) with its stats, traits, where it comes from and what sets it apart.
- New quests: Spell-Forged, A Blade That Casts, Thaumic Smithing, Source-Woven Plates (Tinkers' Forge) and Frogs in the Swamp (Explorer).
- New chapter **Applied Energistics**: from the first meteorite to Create machines answering AE2 crafting jobs (19 quests). 847 quests in 41 chapters.

## Server owners
Replace `mods/lantern-skies-core-2.4.0.jar` with `lantern-skies-core-2.5.0.jar` and `mods/TinkersConstruct-Unofficial-Port-1.21.1-1.6.2.1-NeoForge.jar` with `TinkersConstruct-Unofficial-Port-1.21.1-1.6.3-NeoForge.jar`, add `mods/Ribbits-1.21.1-NeoForge-4.1.6.jar`, `mods/emi_loot-0.7.10-1.21-neoforge.jar`, `mods/appliedenergistics2-19.2.20.jar`, `mods/guideme-21.1.22.jar`, `mods/appliedcreate-1.21.1-1.1.8.jar`, `mods/createpackage-1.0.0.jar` and `mods/schematicenergistics-1.21.1-1.5.6.jar` and replace `config/ftbquests` and `config/createlanterns-server.toml` (or set `crashExplosions`, `craters` and `spaceFlight` to false and copy `deedWorths` and the `callBar` values of blue, indigo and violet).
