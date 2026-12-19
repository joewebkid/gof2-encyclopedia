**English** · [Русский](ru/starsystem.md)

# StarSystem construction, orbit and lighting

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Progressive recovery evidence**

`StarSystem` creates the sun and planets from seeded random state, station metadata and orbit slots. Later rendering uses those slots to draw the sun, textured planet quads, optional rings and a lens flare. The reports form a dated evidence chain. A November correction supersedes the earlier selected-planet sector interpretation.

```mermaid
flowchart TD
  S[Station index] --> R[Seed AERandom]
  R --> G[Create sun geometry and select sun slot]
  G --> P[Construct planet orbit slots]
  P --> L[Initialize lights and flare]
  L --> D[Render sun, planets and rings]
```

## Constructor order and deterministic seed

At Android ARM `StarSystem::StarSystem(int)` around `0x1340a4–0x1340b8`, the station index is multiplied in 32-bit arithmetic by 300 and then sign-extended for `AERandom::setSeed(long long)`. Casting to 64-bit before multiplication would retain a different full product for large or negative indices. A focused test covers `7`, `-1`, `7,158,279`, `-7,158,279`, `INT_MIN` and `INT_MAX` at `-O0/-O2`. For the Pan station index 7, the seed is 2100.

The original constructor creates and stores the first `AEGeometry` before calling `nextInt(14)` at `0x134206–0x13420c`. An earlier recovery drew the sun slot before entering the geometry loop. The corrected order is confirmed by ARM instructions and a continuous original-asset Level/GLES gate, which stops at the tested constructor boundary.

## Sun slot, scales and orbit

The first bounded draw uses `nextInt(14)`. ARM then checks the station texture index. For texture index zero, the Pan fixture uses the random value plus five. A 14-element override table is used for selected texture indices and matches the reported C++ values `{6 × 12, 4, 16}`.

For a normal system, the sun uses scale `0.2288818359375` on all axes. The streak uses `{0.457763671875, 0.0457763671875, 0.2288818359375}`. In a supernova, the scale depends on whether campaign mission is below 106. Other supernova paths use literal scales `0.2288818359375` and `1.373291015625`; the intro path changes scale by `0.00004` per delta unit. These float values are decoded from ARM literal words and should remain tied to their specific methods and branches.

The orbit report records seeded fixed-point angles converted using 2π and positions formed with `moveForward(-20000.0f)`. Rendering draws the additive sun first, then textured planets in station-table order, with a ring following its planet. A conditional half-turn uses π. The earlier port's `0.11444` value was corrected by the cited ARM analysis.

## Planet placement and November correction

Non-selected station planets draw `nextInt(11)+7` and retry candidates within two slots of the sun or already occupied. Scale jitter comes from `nextInt(40)`. Pitch jitter for non-selected planets comes from `nextInt(4096)-2048`.

The selected station planet uses a separate range and orientation path. An earlier October report described the selected sector using the preceding planet's orbit sector. The November 30 ARM trace corrected that interpretation: the selected branch clears the carried sector, and the selected planet is placed in sector zero at `(0,0,-20000)` relative to the camera. A host probe using the production orbit expressions and matrix rotation verifies both turn branches and preserves position through the half-turn. The report's Kernstal (station 79) fixture was used to compare the large selected planet with the preceding small planet.

The sun and each following planet use the `plane.aem` mesh. The planet images already contain a bright limb and dark side; the planet's phase is carried by quad orientation. World-space lighting for ships and flare projection use the negated sun direction. The native render path does not contain a station shadow-map pass or station-occlusion sample in the cited report.

An earlier IDA review of `StarSystem` clarifies the coordinate-space boundary: sun, planet and station backdrop bodies are planes moved along their rotated slot by `-20000.0`; at render time the stored position is combined with the current camera position. They are camera-relative visual backdrops, not physical planet bodies, station exterior meshes or docking/launch geometry. Do not use their apparent scale or distance to size the gameplay station. The later selected-planet correction below supersedes the earlier orbit-sector interpretation in that July review.

## Star map mesh selection

Android `StarMap::initStarSystem` constructs the map geometry with a resource index derived from the system's `textureIndex`: `mapMeshResourceId = 18180 + textureIndex` (equivalently, the ARM call passes `textureIndex + 0x4704` to `AEGeometry`). A bounded cross-check against the Android resource tables covered all 20 entries in the main family and found the same material binding. The family formula is a native resource-selection contract; the asset payloads and per-entry catalog are not reproduced here. Valkyrie/Supernova and a selected-system special branch use separate handling, so the main-family formula must not be generalized to them. The third-party PC mod hook corroborates a similar interception point only; its addresses and calling convention are not Android evidence.

## Light and flare handoff

`StarSystem::render2D` at `0x1354e8` obtains the camera and local matrix through `Globals::Canvas`, adds `lightDirection * 65536.0f` to translation entries `3, 7, 11`, calls `LensFlare::update(0)`, and draws only when `PaintCanvas::GetScreenPosition` succeeds. The recovered path previously used a different canvas pointer and ignored the projection result.

The lighting report records shininess `20.0f` passed to `LightSetMaterialColorShininess` and a second light direction `(0,0,-1)` for light `0x4001`. The cited correction changed earlier mismatched values. A host smoke checked absent flare, failed/successful projection, matrix arithmetic, projected coordinates and tint; it did not exercise the production projection implementation or a live graphics context.

## Executed boundaries and remaining scope

Some continuous constructor gates executed real production constructors and asset loading at `-O0/-O2` on Windows SwiftShader and Android ARMv7/Adreno. The recorded boundaries progressed from seed setup, to first geometry, first sun draw, planet orbit construction and `initLight`. They report concrete mesh, transform, collision-volume and file-close counts at each boundary. These focused gates do not cover the complete `StarSystem` lifetime, every station/texture case, a full Level stage, or a playable native frame.

| Claim | Current evidence |
| --- | --- |
| Seed width and call order | Original ARM instructions and focused tests. |
| Sun-slot selection and scales | ARM literal/table analysis and bounded constructor gate. |
| Planet placement and selected sector | ARM trace, production-expression host probe and later corrected orbit report. |
| Lens flare dispatch | ARM call flow and recording host fixture. |
| Full game scene and all assets | Not established by these method-level gates. |

## SolarSystem ownership, names and discovery flags

Android ARM evidence places `SolarSystem` constructor setup at `0x1555dc`: it initializes the name member, stores the system ID, constructs a temporary `AbyssEngine::String(const String&, false)` from the input, assigns it to the member, then destroys the temporary. `SolarSystem::getName()` at `0x1556f0` returns through the same two-argument copy constructor with `reverse=false`. The getter reached linked-exact comparison in the cited recovery; the constructor remained non-exact, with independent scalar-store ordering as the residual difference. These findings do not establish another platform's implementation.

The destructor at `0x155694` releases the three owned `Array<int>` payloads at offsets 56, 60 and 64, then deletes and clears their array objects. ARM source comparison reached linked-exact status for both destructor aliases. Gameplay allocation instrumentation was not run, so this is a source-backed ownership sequence rather than a live lifetime trace.

The discovery methods use initialized runtime globals: `currentOrbitHasWarpGate()` reads current station state through `Globals::status` at `0x155818`; `isFullyDiscovered()` reads visited-station flags through `Globals::galaxy` during iteration at `0x15585c`. Earlier reconstruction roots were uninitialized. ARM-focused comparisons reached linked-exact for both methods; the original assumes initialized globals, and no new null-guard behavior is implied.

Android data tables referenced by `hasPirateBase()` (`0x155720`), `hasHiddenBlueprint()` (`0x155790`) and `getAttackRace()` (`0x155708`) were recovered at `0x1fb7e8`, `0x203114` and `0x1fb878`, respectively:

| Table | Values in Android 2.0.16 | Use |
| --- | --- | --- |
| Pirate-base station IDs | `1, 33, 47, 86` | `hasPirateBase()` |
| Hidden-blueprint station IDs | `132, 133, 134, 129, 123` | `hasHiddenBlueprint()` |
| Attack-race lookup | `1, 0, 3, 2` | `getAttackRace()` |

The discovery functions inspect status flag arrays at offsets `0x4c` and `0x58` (lengths 4 and 5 in the recovered layout). The method comparisons reached linked-exact after correction, but instruction matching alone would not have detected incorrect table contents. The evidence is specific to the stated Android build; other platform tables are not established. No gameplay discovery sequence was run.

## System-catalog cross-check

A separate host fixture compiled the unmodified `FileRead::loadSystemsBinary`, `SolarSystem` constructor/destructor and `SolarSystem::stationIsInSystem` bodies with a read-only file boundary. At `-O0` and `-O2`, it loaded 34 system records in index order; selected names, map coordinates, jumpgate IDs, station membership and visibility matched an independent decoded comparison for selected systems. All 135 station IDs were contained in the system named by their station record. Without the mounted data, the loader returned null. Combined station/system reads balanced 42 opens and 42 closes. This is a bounded host catalog check, not a game scene or complete executable; the loader's ARM comparison is nonexact.

## Sun pose, supernova transition and executed light boundary

The first sun draw in `StarSystem::StarSystem(int)` consumes `nextInt(4096)`, subtracts 2048 for pitch, and combines it with `sunSlot * 0xaaa` for yaw. Each angle is multiplied in sequence by `2^-16` and `0.2288818359375f` before `AEGeometry::setRotation`; the geometry then moves forward by `-20000.0f`. The same forward distance is used by sun and non-sun orbit bodies. A source-shaped host/device gate executed the second random draw and first sun pose for one Pan fixture, but stopped before building the next planet. Other station/texture cases, non-sun rotation, full constructor lifetime and a playable frame remain open.

`StarSystem::switchSunForSupernovaIntro` at `0x134ea0` changes the sun mesh/scale, obtains the transform through `Globals::Canvas`, and sets animation state in order `0, 3, 1`, passing null as the second argument. ARM reloads the sun geometry and transform for each call and reloads `sunStreak` after mesh replacement; the method reads `Globals::status` as well. Focused ARM comparison reached 100% source-shape/strict fuzzy (108/108 instructions), but not linked- or byte-exact. The transition was not exercised on device; invalid transform handles can return null and the original has no guard.

A bounded Pan gate executed production `StarSystem::initLight` through Engine light setters and `PaintCanvas::FogEnable`, then observed the `StarSystem` constructor return. It checked the fixed-function light state and Pan no-fog branch under Windows SwiftShader and Android ARMv7/Adreno at `-O0/-O2`. Shader-enabled propagation, fog-color variants, other systems and `Level` stage 0 were not covered. A separate ETC1 gate verified the uploader and original four-byte table stride, but stopped before the first station texture; the sun resource itself and its binary contents are intentionally not reproduced here.

## Target-array destruction

`StarSystem::~StarSystem` at ARM `0x134d10` releases each `KIPlayer*` in the target array through `ArrayReleaseClasses<KIPlayer*>` (`0x0adebc`), destroys the array (`0x0adf06`) and then deletes its allocation. ARM reloads the `playerTargets` field for a second null check after element destruction; that reload is retained because virtual destructors may run before array teardown. Focused comparisons remain nonexact, and a populated-target destructor has not been exercised in a running game. Static archive/link progress does not establish a working Android executable.

## Related entries

- [Open-space camera and station data](open-space.md)
- [AERandom](aerandom.md)
- [Rendering pipeline](rendering.md)
- [Transforms and geometry](transforms.md)

## Merged research notes

`STARSYSTEM_SEED_ARM_2026-10-20.md`, `STARSYSTEM_FIRST_GEOMETRY_ARM_2026-10-20.md`, `STARSYSTEM_FIRST_PLANET_ARM_2026-10-20.md`, `STARSYSTEM_SUN_SETUP_ARM_2026-10-20.md`, `STARSYSTEM_FLARE_HANDOFF_ARM_2026-10-14.md`, `STARSYSTEM_SUPERNOVA_SCALE_ARM_2026-10-11.md`, `STARSYSTEM_ALL_PLANETS_LIGHT_ARM_2026-10-20.md`, `STARSYSTEM_ORBIT_GEOMETRY_ARM_2026-11-30.md`, `gof2_starsystem_exact_scene_reconstruction_ru.md` and `gof2_starsystem_ida_render_model_notes_ru.md` (earlier IDA/camera-relative notes; later orbit-sector correction is retained above).

Additional merged sources: `SOLARSYSTEM_CONSTRUCTOR_NAME_LIFETIME_ARM_2026-10-02.md`, `SOLARSYSTEM_DESTRUCTOR_ARRAY_RELEASE_ARM_2026-10-02.md`, `SOLARSYSTEM_DISCOVERY_TABLES_ARM_2026-10-02.md`, `SOLARSYSTEM_GETNAME_COPY_ARM_2026-10-02.md`, `SOLARSYSTEM_RUNTIME_GLOBALS_ARM_2026-10-02.md`, `SYSTEMS_CATALOG_ASSET_CROSSCHECK_2026-10-17.md`, `STARSYSTEM_PAN_LIGHT_CONSTRUCTOR_GATE_2026-10-20.md`, `STARSYSTEM_SUN_POSE_ARM_2026-10-20.md`, `STARSYSTEM_SUPERNOVA_INTRO_ARM_2026-10-11.md`, `SUN_ETC1_STARSYSTEM_ARM_2026-10-19.md`, `STARSYSTEM_KIPLAYER_RELEASE_ARM64_2026-10-26.md` and `gof2_kaamo_modapi_105_intake_20260821_ru.md`.
