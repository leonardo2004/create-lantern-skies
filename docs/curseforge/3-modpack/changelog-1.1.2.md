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
