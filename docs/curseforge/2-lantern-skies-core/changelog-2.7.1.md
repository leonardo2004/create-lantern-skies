## Lantern Skies Core 2.7.1

**Smoother frame rate.** Cosmonautics redrew the plasma texture of its sun on the CPU every game tick, even with its custom sky turned off. A client profile showed it taking 13% of the render thread. The Core now redraws it every 10 ticks: it costs about 1%, and the sun still moves.

Xaero's World Map asked the graphics driver for its free video memory on every frame, a synchronous query on the render thread. It now asks once a second.

