**English** · [Русский](ru/README.md)

# Galaxy on Fire 2 HD · Encyclopedia

**Abyss Engine**　 /　 Android ARMv7　 /　 Independent research

How does the engine choose a random number? What can a match between two sets of ARM instructions actually prove? This reference connects questions about the game to named functions, evidence and open questions.

### Read the first entry

[**AERandom**](aerandom.md)　→　Why the upper bound changes the way the engine draws a number.

[Publication roadmap](roadmap.md)　·　[How to read the evidence](evidence.md)　·　[Source register](sources.md)

[Rendering pipeline](rendering.md)　·　[Transforms](transforms.md)　·　[Meshes](mesh-internals.md)　·　[Particles](particles.md)　·　[CutScene](cutscene.md)　·　[EaseInOutMatrix](easing-matrix.md)　·　[HackingGame](hacking-game.md)　·　[Bounding volumes](bounding-volumes.md)　·　[SpaceLounge](space-lounge.md)　·　[Save files](save-files.md)　·　[AEM and AEI resource loaders](asset-loaders.md)　·　[String](strings.md)

[Layout windows and UI metrics](ui-layout.md)

[Render systems and call contracts](render-systems.md)

[VirtualInput: keys, pointer and touch routing](virtual-input.md)

### Atlas of planned coverage

| Section | Questions to explore |
| --- | --- |
| Engine | How do startup, memory, transforms and scene objects fit together? |
| Rendering | How does a mesh reach the screen? Where do shaders and bloom enter the frame? |
| Flight and combat | How do controls, targeting, projectiles and damage interact? |
| World and campaign | What advances a mission? How do stations, cargo and trade affect saved state? |
| Interface and sound | How do HUD elements, menus, localization and audio events reach the player? |
| Resources and platforms | How are resources loaded? Which findings depend on a particular build or ABI? |

Unofficial documentation. No game downloads, proprietary assets or binary distributions.


[Native ABI](native-abi.md)


[Android lifecycle](android-lifecycle.md)


[Open space](open-space.md)


[StarSystem](starsystem.md)


[Mesh rendering](mesh-render.md)


[Station lighting](station-lighting.md)


[Station module lifecycle](station-lifecycle.md)


[Station radio scene](station-radio.md)


[Flight HUD](flight-hud.md)


[Audio events](audio.md)


[Campaign](campaign.md)　·　[Mission generation](mission-generation.md)


[Status and wanted movement](status.md)


[Coverage by topic](coverage.md)


[Trade and cargo](trade-cargo.md)


[File access](file-access.md)


[Asteroid mining](mining.md)


[Collision and combat](combat.md)

[Flight controls](flight-controls.md)

[Shader programs](shaders.md)

[Post-effects](post-effects.md)

[Main-menu startup](startup.md)

[Main-menu lifecycle and touch routing](main-menu.md)

[Materials and ship fitting](materials.md)

[ChoiceWindow and medal dialogs](choice-window.md)

[Medal awards and achievement state](medals.md)　·　[StatusWindow](status-window.md)

[Android store integration](android-store.md)

[Android NFC bridge](nfc-bridge.md)

[Configuration parsing](configuration.md)

[Engine state defaults](engine-state.md)　·　[Cross-version evidence](cross-version.md)

[Android language tables and GameText](localization.md)

[Hangar windows, item cards and transactions](hangar.md)

[World-data and assembly formats](data-formats.md)

[Radar, target lock and HUD feedback](radar.md)

- [Wanted board](wanted.md) — native list, selection and touch lifecycle.

- [PlayerEgo flight, docking and survival](player-ego.md) — movement, asteroid approach, cloak, emergency and revival contracts.

- [PlayerAsteroid state and force](player-asteroid.md) — ARM32 layout, quality, projection and push.
