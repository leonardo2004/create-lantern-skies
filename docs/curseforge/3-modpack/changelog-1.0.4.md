# Create Lantern Skies 1.0.4

## New mods
- Apothic Spawners: pick up spawners with Silk Touch and change them with items (faster, more mobs, no AI, no player needed...).
- ApotSpawner Nexus: spawners process mobs virtually, with storage, experience and a tool slot. No mobs in the world, no lag.
- Apothic Enchanting (with Apothic Attributes): reworked enchanting table with special shelves; enchantments go higher than vanilla.
- Cosmetic Armor Reworked: cosmetic armor slots, to show other armor or hide yours.
- Sounds Be Gone!: mute any sound you heard in the last minute (Ctrl+M).

## Tinkers (Modern Foundry)
- Raw titanium and raw mithril melt in the smeltery with the ore bonus, like the mod's own ores: 1.33 ingots per raw ore, 2.67 per ore block.
- The Luck modifier is cheaper and goes up to level 5 (Fortune V / Looting V).
- Tinkers' weapons in the Nexus tool slot earn tool experience for every mob processed.
- Fixed: with Thaumaturge, a working Nexus spawned thousands of vis orbs and stalled the server. The vis now goes into an Essentia Reservoir touching the spawner, or a Warded Jar under it (or is lost if there is none).
- Crushed ores melt in the smeltery with the ore bonus, including crushed titanium, Propulsion's crushed platinum and TFMG's crushed lithium (lithium now has a molten form).
- 14 new modifiers that work like enchantments: Boon of the Earth, Miner's Fervor, Chainsaw, Nature's Blessing, Tempting, Knowledge of the Ages, Scavenger, Capturing, Mending, Life Mending, Icy Thorns, Berserker's Fury, Rebounding and Stable Footing.
- Enchantment modifiers only take a slot at level 1; higher levels cost materials only. Tools with them shimmer like enchanted gear, and each has its own icon.
- New Arcane Affinity modifier: takes no slot, +1 upgrade slot per level (up to 3), and level 3 adds an ability slot. Made with Apothic Enchanting materials.
- Tool levels go up to 50 (was 5), so tools keep earning slots and stats. Up to level 15 experience per level grows more slowly (x1.4 instead of x2), so early levels come sooner; past level 15 it jumps x4 and keeps climbing, so the last levels are a real grind.
- The Experienced modifier also gives tools +50% tool experience per level.
- New Electric Smeltery Heater: a smeltery/foundry tank that turns Forge Energy (Oritech cables and others) into heat as hot as Blazing Blood, at 200 FE/t. A scorched version matches the foundry.
- Mob drops melt into what the mob gives when melted alive, so spawner farms are enough: phantom membranes, ghast tears, shulker shells, turtle scutes, glow ink sacs and pufferfish become potions; raw meat becomes meat soup; rotten flesh becomes a little molten iron; bones become milk, as Tinkers always did with skeletons.
- Fixed: Tinkers' loot modifiers never ran (the port lacked NeoForge's list). Severing now drops heads (also from ApotSpawner Nexus kills), and Autosmelt, Melting, Lustrous, Chrysophilite and the necrotic bone drop work.
- Fixed: obsidian and blaze rods/powder now melt; the Golden armor modifier and Create's steel alloy (with TFMG coal coke) work again.

## Oritech
- The pulverizer and grinder take titanium, cobalt, lithium, thorium, nitrate, cerulean crystal, raw cinnabar and raw zinc.
- The fuel generator burns the fuels of TFMG, Diesel Generators, Crafts and Additions, Propulsion and Planetary Expansion.
- The lava generator burns Blazing Blood (twice as long as lava) and Quickened Lava.

## Spice of Life
- No more heart limit: every 5 new foods give 2 more hearts, up to 1000 foods.

## Quests
- New chapters: Spawners and Apothic Enchanting. New quests for Luck V, the Apothic modifiers, Arcane Affinity, the electric heaters, high tool levels, Experienced, severed heads, melting mob drops, the Nexus vis jar, Cosmetic Armor, Sounds Be Gone, melting titanium and mithril, Oritech's new ores and fuels, and the unlimited hearts. 723 quests in 39 chapters.

## Performance
- Added AllTheLeaks: fixes memory leaks in vanilla and many mods.
- Added fix GPU memory leak: fixes video memory leaks on the client.
- Added Noisiumed: faster terrain generation.
- Added AI Improvements: cheaper mob AI (mobs no longer waste time looking around).
- Added Better Block Entities: chests, signs, beds, bells and other vanilla block entities render faster.
- Added Memory Settings: warns at launch when the RAM given to the game is too low or too high.
- ServerCore dynamic mode is now on: when the server falls behind, it lowers mob caps and simulation distance by itself, and restores them later.
- ModernFix now frees Mixin's class data after launch, lowering memory use.

## Changes
- Lantern deed points no longer fade over time. They only change through what you do.

## Server owners
Replace `mods/` and `config/` with the ones in the server pack (keep your world). Spice of Life's new heart limit is in `config/solcarrot-server.toml`. If you keep your old `config/tinkerslevellingaddon-server.toml`, set `maxLevel = 50` and `requiredXpMultiplier = 1.4` in it. The mods listed in `LEIA-ANTES.txt` still have to be downloaded separately.

## Updating players
Updating may replace `options.txt`, resetting your video settings and custom key bindings. Back it up first if you want to keep them.

## Known issues
- Steam 'n' Rails, Railways Navigator and Planetary Expansion are beta: back up your world before using them.
- Give the game at least 4 GB of RAM.
