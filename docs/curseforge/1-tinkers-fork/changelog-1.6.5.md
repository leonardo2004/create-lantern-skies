## 1.6.5 (Create: Lantern Skies build)

- Faster tool and armor reads. Every read of a Tinkers tool (damage, stats, modifiers, broken) copied all of the item's data and compared it with what the tool had already loaded, even when nothing had changed. Item data can't change in place in 1.21, so the copy is now skipped while the item still holds the same data. With armor on and tools in the hotbar, this halved the time Modern Foundry took on each frame, and it lightens the server the same way, since it reads every player's tools and armor each tick.
- The durability shown for a tool is remembered until its data changes. Drawing a tool picks its model from its durability, so this was worked out again for every tool on screen, every frame.
