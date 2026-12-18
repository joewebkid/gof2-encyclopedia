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

## Related entries

- [Open-space camera and station data](open-space.md)
- [AERandom](aerandom.md)
- [Rendering pipeline](rendering.md)
- [Transforms and geometry](transforms.md)

## Merged research notes

`STARSYSTEM_SEED_ARM_2026-10-20.md`, `STARSYSTEM_FIRST_GEOMETRY_ARM_2026-10-20.md`, `STARSYSTEM_FIRST_PLANET_ARM_2026-10-20.md`, `STARSYSTEM_SUN_SETUP_ARM_2026-10-20.md`, `STARSYSTEM_FLARE_HANDOFF_ARM_2026-10-14.md`, `STARSYSTEM_SUPERNOVA_SCALE_ARM_2026-10-11.md`, `STARSYSTEM_ALL_PLANETS_LIGHT_ARM_2026-10-20.md`, and `STARSYSTEM_ORBIT_GEOMETRY_ARM_2026-11-30.md`.
