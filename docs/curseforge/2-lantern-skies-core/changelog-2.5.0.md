# Lantern Skies Core 2.5.0

## Tinkers slots work like Apotheosis
- Every upgrade and defense modifier takes its slot only at level 1. The next levels cost materials only.
- Removing a modifier gives the slot back when its last level goes.
- Tools and armor made before this update get the slots of their extra levels back, once: as soon as they are in your inventory, in a chest or backpack you open, or on the table when you modify them.

## Defense follows Apothic Enchanting
- Defense modifiers stop where Apothic stops the enchantment they copy: Melee and Magic Protection, Dragonborn, Shulking and Turtle Shell at 8, Fire and Blast Protection at 9, Projectile Protection at 11, Revitalizing at 5.
- Each protection point now protects 2.5%, like Apothic's protection (was 4%). The total cap is still 80%.

- Item Frame, Minimap, Shield Strap and Tank have no level cap, so they still take one slot per level (they add capacity).

## Metal rebalance
Every metal this pack adds now has its own handle, bow and armor profile, and the strength follows what it costs to make:
- **Duratium** (platinum + netherite) is on par with Manyullyn: same 1250 durability, but a mining metal (8.5 speed, +20% mining handle) where Manyullyn is a weapon metal.
- **Prometheum** (atomic forge: Heisenberg compensator + 2 overcharged crystals) is far above everything else: 9000 durability, 9 attack, 20 mining speed, and a handle with +45% attack speed. Its Tinkers tools beat Oritech's promethium tools in durability, mining speed, damage per hit and damage per second.
- **Adamant** (nickel + diamond, no netherite) is a little below Manyullyn: 1150 durability, 3.25 attack, sturdy armor with 10% knockback resistance.
- Nethersteel (heavy hitter), Pyrium (quick strikes, fast bows) and Void Metal (glass cannon: 3.5 attack, 900 durability) now differ in handle, bow and armor.
- Cast Iron, Nickel, Thaumium, Biosteel, Energite and Mithril got their own handle, bow and armor profiles too.

## Tinkers books
- Netherite-tier metals of this pack (Titanium Alloy, Adamant, Duratium, Nethersteel, Pyrium, Void Metal, Prometheum) now show in Fantastic Foundry. The others already showed by tier.
- New pages for the Electric Heater (Mighty Smelting and Fantastic Foundry) and for the metals this pack adds to the smeltery.

## Fixes
- **Mending on Tinkers tools works again.** Experience orbs now repair a damaged Tinkers tool or armor piece with Mending, 2 durability per point, like vanilla.
- **Broken textures:** Luck and Experienced (and some other modifiers) showed a purple and black square on swords, hand axes, kamas, mattocks, pickadzes and other tools. Every modifier now has its texture.
- **Experienced** now works on all armor pieces (helmet, chestplate, leggings and boots), not only leggings.
- The enchantment modifiers (Mending, Life Mending, Miner's Fervor, Capturing and the rest) no longer give the enchantment glint. Each one draws its own mark on the tool instead.

## Iron's Spells 'n Spellbooks
- The 11 upgrade orbs are Tinkers modifiers: Fire, Ice, Lightning, Holy, Ender, Blood, Evocation, Nature, Mana, Cooldown and Protection. Each level gives the same bonus as at the arcane anvil (+5% spell power of the school; Mana: +50 max mana), up to 3. Armor while worn, tools while held.
- The arcane anvil imbues spells into any Tinkers tool or armor piece.

## Ars Nouveau
- New armor modifiers **Mana Boost** (+25 max mana per level) and **Mana Regen** (+2 mana regen per level), up to 7 like the enchantments with Apothic Enchanting. Level 1 takes an upgrade slot.

## Thaumaturge
- New modifier **Vis Attunement** for Tinkers armor: 2% vis discount per level, up to 3 per piece.
- Goggles of Revealing go onto a Tinkers helmet at the infusion matrix.
- Runic shielding works on Tinkers armor.

## Electric Heater: heating coils
- The Electric Heater now needs a **heating coil** inside, never used up. **Heating Coil** (copper, redstone, iron): 1000 degrees. **Blazing Heating Coil** (a Heating Coil wrapped in blaze rods and gold): 1500 degrees, as before.
- Right-click the heater with a coil to put it in (swaps out the old one); sneak with an empty hand to take it out. Breaking the heater drops the coil.
- **Existing heaters have no coil after the update and stop heating until you put one in.**

## Performance
- Tool levelling: the per-tick check of every inventory no longer copies each Tinkers tool's data twice per tick; it reads it in place and only does work when a tool needs Improvable or has a level up to show.
- Slot refund, ring charging and the Electric Heater spread their periodic work across ticks, the ring charge rules are parsed once instead of every second, and the refund check reads the tool's mark without copying its data.

## Create Style resource pack (built in, always on)
- **Applied Energistics 2** in Create's look, with the textures of Create Energistics 1.1.2 by Halex (MIT). The pieces made for an older AE2 that would draw broken on AE2 19 (covered, smart and dense cables, charger, inscriber, crafting CPU lights and a few more) keep AE2's own look.
- **Tinkers smeltery and foundry** in Create's style: the original grain and detail on warmer tones, bevelled bricks and casings, riveted copper fittings on the smeltery and brass on the foundry.
- **Oritech machines** recoloured to Create's brass (copper for the heat machines: foundry, powered furnace, generators, steam engine, atomic forge), dark wood and andesite, including the machine paint colours (softened).
- It loads on top of other resource packs and shows as "Lantern Skies: Create Style" in the resource pack list.
