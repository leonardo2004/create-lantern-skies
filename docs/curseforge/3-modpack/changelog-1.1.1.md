## Create Lantern Skies 1.1.1

**Smoother frame rate.** Four mods did needless work on every frame. A profile on a mid-range PC (Ryzen 5 1600, GTX 1050 Ti) showed them taking about a third of the time spent drawing each frame:

- Cosmonautics redrew the plasma texture of its sun on the CPU every game tick, even with its custom sky turned off: 25% of the drawing time. It is now redrawn every 10 ticks (Lantern Skies Core 2.7.1), for about 2%.
- ShowTheLyrics drew sparkles around the lyrics in party mode: about 9%. Party mode is now off by default (turn it back on in its settings); the lyrics stay.
- Modern Foundry copied each tool's data every time it read it, and worked out each tool's durability again on every frame just to pick its model: about 6%, now about 2% (Modern Foundry fork 1.6.5). This also lightens the server, which reads every player's tools and armor each tick.
- Xaero's World Map asked the graphics driver for its free video memory on every frame; now once a second (Lantern Skies Core 2.7.1).

Server owners: update the server too.
