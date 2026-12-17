## 1.6.4 (Create: Lantern Skies build)

- Fixed blocks losing their drop or their contents when broken with a Tinkers tool. Waystones dropped nothing when the bottom half was mined, and Sophisticated Storage chests could lose what they held. NeoForge 1.21 no longer runs the block's "about to be destroyed" step from the removal call the port used, so the port now runs it itself, like vanilla does.
