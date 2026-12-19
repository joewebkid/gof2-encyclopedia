**English** · [Русский](ru/coverage.md)

# Source coverage by topic

This index is a planning view generated from filename-based preliminary topics in `sources.csv`. It is not a content audit. Every source still needs a human-readable disposition supported by content review.

| Preliminary topic | Inventory rows | Coverage |
| --- | ---: | --- |
| Engine core | 893 | [Catalog](catalog.md) |
| UI and input | 406 | [Catalog](catalog.md) |
| Combat and flight | 340 | [Catalog](catalog.md) |
| Campaign and world | 334 | [Catalog](catalog.md) |
| Rendering | 273 | [Catalog](catalog.md) |
| Files and resources | 162 | [Catalog](catalog.md) |
| Shaders | 128 | [Catalog](catalog.md) |

## Current published coverage

- [Layout windows and UI metrics](ui-layout.md) — Android `Layout` constructor metrics, windows, footers, fades, help/tips, scrollbars and formatting

- [ObjectGun rendering and mesh replacement](object-gun.md) — Render gates, matrix ABI, turret orientation and mesh replacement

- [Native font loading and text rendering](fonts.md) — UTF-16 glyph advance, font texture ownership, clipping and text line splitting

- [String storage and operations](strings.md) — Android ARM32 UTF-16 layout, numeric/float conversion, append, substring and reverse behavior

- [Mission generation](mission-generation.md) — stage-one dispatch, mission branches, agent offer text and reward banner
- [PaintCanvas transforms and projection](paint-canvas.md) — DrawRegion2D coordinate/matrix contracts, projection precision and recursive texture-region picking

- [Materials and ship fitting](materials.md) — material creation and ambient sentinel

- [Main-menu startup](startup.md) — global service initialization and observed failures

- [Main-menu lifecycle and touch routing](main-menu.md) — initialization, logo text, frame updates, suspend/resume, resource release and touch routing

- [Post-effects](post-effects.md) — Bloom, Glow and Blur effects

- [Shader programs](shaders.md) — dispatch and selected shader families

- [Flight controls](flight-controls.md) — formulas, manoeuvres, waypoint, boost and jump drive

- [Campaign](campaign.md)
- [Flight HUD](flight-hud.md)
- [Mesh rendering](mesh-render.md)
- [Audio events](audio.md)
- [StarSystem](starsystem.md)
- [Save files](save-files.md)
- [Save record pointer layout](save-files.md) — `GameRecord` offsets, preview strings and native width-smoke limits
- [AEM and AEI resource loaders](asset-loaders.md) — mesh, image, font and texture parsing and ownership

- [Station module lifecycle and input routing](station-lifecycle.md) — module entry/exit, keyboard action gates, child window state, close routes, rendering and cleanup

- [Station radio scene and timing](station-radio.md) — radio initialization, scroll direction and fade formula; live playback remains unverified

- [Status records and wanted movement](status.md) — mission ownership, station selection, planet arrays, new-game catalog setup, wanted paths, orbit masks and difficulty option

- [ChoiceWindow and medal dialogs](choice-window.md) — modal globals and sizing, medal values/images, and button-array ownership

- [Medal awards and achievement state](medals.md) — threshold lookup, award state, reward credits and UI handoff
- [StatusWindow](status-window.md) — medal-grid placement, selected-medal detail and requirement hints

- [Android store integration](android-store.md) — JNI callbacks, consumable/premium results and item-info ownership; live billing remains unverified

- [File access](file-access.md) — Android disk/archive/JNI paths, PAK lookup and file-handle ownership; live Android I/O remains unverified

- [Android NFC bridge](nfc-bridge.md) — device queries, menu links, purchase requests and restore/free-credit JNI calls; live Java execution remains unverified

- [EaseInOutMatrix interpolation](easing-matrix.md) — ARM32 constructors, `2π` interpolation weight, vector/quaternion deltas and clamp bounds

- [HackingGame minigame](hacking-game.md) — object offsets, RNG and shared services, tile/arrow geometry; live screen remains unverified

- [Bounding volumes and collision geometry](bounding-volumes.md) — object/vtable layout, child traversal, sphere/AAB projection, Level shape conversion and culling flag limits
- [SpaceLounge encounters and offers](space-lounge.md) — station scene/layout, ARM32 touch and keyboard branches, dialogue construction, offer transactions and runtime gaps
- [CutScene cameras and processing](cutscene.md) — ARM32 time layout, camera modes, race-specific transforms, fog, turret geometry and ship replacement
- [Particle systems](particles.md) — settings ABI, emitter timing/RNG/UV dispatch, Sprite lifecycle and area-exit, Mesh trail state and call-boundary evidence
- [Mesh data, loading and ownership](mesh-internals.md) — AEM/enhanced readers, bounds, materials, VBO uploads, release ownership and EABI calls
- [MissionsWindow](campaign.md) — station mission-screen setup, map state, update routing and touch-close ABI

## Review status snapshot

At the latest register update, 1,085 of 2,536 rows have an explicit review disposition or are linked to a published summary. The remaining 1,451 rows are inventory-only and still await content review. Within the 197 workspace Markdown records, 65 native GOF2 candidates and 10 candidate findings still await review; 71 remake/task/design records, nine internal prompts, eight GOF1-specific notes, eight context packs and seven metadata files are separately classified. Nineteen additional records have an explicit cross-check, summary or exclusion decision. These counts describe the register, not completed encyclopedia coverage.
