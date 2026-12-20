## Lantern Skies Core 2.7.2

**Less wasted work on the render thread.**

- The noise behind Cosmonautics' sun texture is now computed on background threads. The render thread only builds and uploads the finished texture.
- Ars Nouveau drew the sky, the clouds and the rain a second time on every frame, for a hidden texture that only its Skyweave block shows. That now happens only while a Skyweave block is being drawn, or was in the last two seconds.

- Cosmonautics worked out the twinkle of every star on every frame, even by day, when their brightness is zero. By day it now skips them.
- Iron's Spells looked through the viewer's curio slots for its invisibility ring for every entity, name tag and radar dot on every frame. The client now looks once per tick.

In a client profile the first two went from 6.4% of the main loop's time to 0.2%.

**Flight limits, so that planes are worth building.**

- A firework rocket carries an elytra at 25 blocks a second instead of 33.5. Gliding and diving are unchanged.
- Oritech's jetpacks and Boosted Elytras, and the Cosmonautics jetpack, push a player sideways up to 25 blocks a second. Nothing changes where there is no gravity.
- Both speeds are in `caminhos-server.toml`, under `[voo]`.
