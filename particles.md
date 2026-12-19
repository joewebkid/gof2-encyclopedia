**English** · [Русский](ru/particles.md) · [Home](README.md) · [Catalog](catalog.md)

# Particle systems: definitions, emission, sprite and mesh paths

This reference consolidates 22 Android ARMv7/AArch64 particle-system reports. The Android ARMv7 image is the primary behavioral reference for addresses and formulas; AArch64 reports concern static call ABI and bridge compatibility. Repeated checkpoints are summarized as evidence snapshots, not combined into one score. Host fixture results and static builds do not prove live GPU output or in-game behavior.

## Architecture

```mermaid
flowchart TD
  L[Level / ParticleSystemManager] --> S[ParticleSettingsRef]
  S -->|48 sets × 0xa0 bytes| D[SetDefinition]
  L --> M[ParticleSystemMesh]
  L --> P[ParticleSystemSprite]
  M --> B[IParticleSystem base emitter]
  P --> B
  B -->|virtual setParticle| M
  B -->|virtual setParticle| P
  B --> R[AERandom]
  M --> T[trail sections and edge geometry]
  P --> U[sprite position / UV / color / size]
  M --> C[PaintCanvas Mesh* calls]
  P --> C[PaintCanvas sprite calls]
```

The diagram shows the recovered relationships and virtual dispatch, not every manager mode. Related references: [AERandom](aerandom.md), [transforms and geometry](transforms.md), [rendering](rendering.md), and [resource loaders](asset-loaders.md).

## Definition table and ABI

`ParticleSettings` contains 48 set definitions with a stride of `0xa0` bytes. `ParticleSettingsRef::cur` is the mutable live table; `init` is the baseline used by scaling and interpolation. Android initializes `cur` first, then `init`, and stores `42` in `assertInit`. `ParticleSettings::multiplyAll` reads the baseline and writes scaled entries; `Interpolate` blends two baseline entries into a live entry. Callers address a set as `cur + set * 0xa0`.

| SetDefinition offset | Observed field |
| --- | --- |
| `0x00..0x0b` | Android `String` (12-byte ARM object); host 64-bit adapter treats this region opaquely. |
| `0x0c` | Flags. |
| `0x10` | Particle count. |
| `0x14` | Lifetime used by emitter call mapping. |
| `0x18` | Random lifetime delta in the audited call path. |
| `0x1c`, `0x20` | Start/end sizes in caller-side emission mapping. |
| `0x28` | Lifetime read by `interpolateColor`. |
| `0x34` | Packed color. |
| `0x38` | Second packed color. |
| `0x3c` | Fade frames. |
| `0x40` | `colorFlag` in the corrected sprite layout. |
| `0x44` | Integer `posBase`. |
| `0x48` | `posSpread`. |
| `0x58..0x60` | Sprite area-exit base velocity. |
| `0x64` | Sprite area-exit velocity. |
| `0x6c` | Signed particle-set ID in area-exit path. |
| `0x70` | Directional velocity. |
| `0x78`, `0x7c`, `0x80` | Area-exit radii/bands used in squared-distance and alpha paths. |
| `0x88..0x94` | Default live UV rectangle `U0,V0,U1,V1`. |

The reports identify `ParticleSettings` static objects of size `0x1e00` bytes (`48 × 0xa0`). The host pointer width cannot fit the Android 12-byte `String` layout in the same stride, so only the host adapter keeps that region opaque. Particle-name payload and full renderer parity are not claimed. `ParticleSystemSprite::init` and mesh overloads tail-jump through virtual `reset` and create no integer result; the reconstructed interface uses `void`, although this return type is not encoded in the mangled names.

## Base emission

`IParticleSystem::emit(int)` is the ordinary path selected by `ParticleSystemMesh::emit` when flag `0x8000` is clear; when set, mesh emission tail-branches to `ParticleSystemMesh::emitTrail`. The ARM call target is part of the evidence: normalized call bytes alone do not prove the destination.

The base emitter's audited state includes speed-squared input and inverse-square-root intermediates in VFP registers. The inverse travel length is used to place particles along the frame path; a distinct inverse-speed estimate is not interchangeable with that position multiplier. The retained emission step is either traveled distance divided by count or the configured step when flag `0x10` is set. The update delay is observed as `S26 * (S17 * (count - phase) * 1000)`, capped by frame delta. This register expression is preserved as an ARM data-flow description; the whole emitter is not claimed recovered.

Rate mode computes the emission count from:

```text
rate × (emitTimer + delta) × 0.001
```

and stores leftover timer. In a documented four-frame host fixture with rate 5/s and deltas 100, 200, 100, 200 ms, emissions are 0, 1, 1, 1; timer values 100, 100, 0, 0 ms; a three-slot ring advances 0, 1, 2, 0. This verifies selected extracted-body state transitions only.

Random calls have branch-specific order. The audited spread path draws velocity X/Y/Z, then a phase; flag `0x80` draws three position components, while the ordinary path draws direction spread, X/Z spread and Y spread. When lifetime randomization is enabled, additional draws determine lifetime and two sizes. The production-body smoke compares the final seed and selected output values against an independently seeded generator, but this does not prove complete `AERandom` equivalence.

Base emission rotates UVs when `(flags & 0x02000000) != 0`, corresponding to bit 1 of byte `+0x37`; testing `0x80000000` was incorrect. Neighboring flags `0x80` and `0x40` suppress a second emission in the observed branches. `rotateUVs` sign-extends the integer seed, calls `AERandom::nextInt(40000)`, and selects among four UV permutations using the result's low two bits. A focused host check covers 256 negative and nonnegative seeds. This supports the selector mapping, not live texture coordinates or independent RNG equivalence.

`ParticleSystemMesh::emit(int)` sets `newSectionStarted` at `+0x90` when emission or rendering is disabled. `ParticleSystemMesh::emitTrail(int)` uses an ARM32 class size of `0xa0`; observed fields include signed emitter coordinates at `+0x78/+0x7c`, a vector at `+0x80`, and signed frame counter at `+0x94`. Its recovered path computes mirrored right/up/direction edges, transformed emitter position, optional leading cap, live quad edges/UVs, frame timer, distant-section completion, ring advancement and new-section state. The body remains nonexact and host fixtures substitute canvas/math services.

## Sprite particle lifecycle

`ParticleSystemSprite::setParticle` at `0x182c7c–0x182d6c` receives the initial size from explicit argument `p2` in `r2`; later stack argument `p9` is not used for size. It calls SetPosition, SetSize, SetUv and SetRGBA in the observed order, masks the low color byte when the clear-color flag is set, and truncates `resourceOffset + currentParticle` to a 16-bit sprite ID. The argument mapping is unintuitive: caller-side analysis identifies `p2` as lifetime in another call contract, while this callee also uses it for initial size. The evidence records the register behavior; it does not rename arguments to resolve the semantic ambiguity.

In ordinary `updateSingle(int,float)` at `0x1830b4–0x18335c`, flag `0x80` dispatches to area-exit update. The normal path:

- truncates new age to integer;
- keeps a particle alive at `age == lifetime`;
- at `age > lifetime`, writes age `-1`, sets position to `4294967296.0f` on each axis, and size to zero;
- computes preceding animation frame using integer-converted `dt` subtracted from `age - 1` before division;
- applies a `1/1024` UV fractional bias;
- performs size/color/UV work before movement `velocity * dt * 0.001`.

These are instruction-derived ordering and boundary results. Host tests use recording canvas and fixture math/definition data, not an original ARM runtime or GPU.

`interpolateColor` at `0x181c1c–0x181d54` reads age and signed set index, uses set stride `0xa0`, lifetime at `+0x28`, colors at `+0x34/+0x38`, fade frames at `+0x3c`, and caps the age fraction at 1. With `alphaFade` at `IParticleSystem+0x45`, it scales alpha/red/green; otherwise it scales blue. A fixture checks half-life blend, clamp, both fade modes, a second set, and propagation to current/adjacent/wrapped trail vertices. Zero/negative lifetime, NaN and live sprite rendering remain untested.

`setAlpha` at `0x183028–0x1830b4` loads color channels low to high, normalizes by `1/255`, then multiplies only blue when `alphaFade == 0`, or alpha/red/green otherwise. It passes RGBA at a 16-bit resource-offset index. Its focused comparison remained nonexact; host call-recording checks the channel order and branches.

### Area-exit behavior

`updateAreaExitParticle(int,float)` at `0x182d6c–0x183028` integrates velocity by `dt * 0.001`, reads sprite and emitter matrix positions, and compares squared distance with configured squared radii. Beyond the outer radius it clears the selected alpha/color channel. Beyond `outer² * 1.01`, it draws four `nextInt(2000)` values. A four-component candidate with squared length below 1 is rejected; otherwise the normalized candidate positions the sprite on the outer radius and velocity is replaced with the definition's base velocity. Inner/middle/outer fade bands use fields `+0x7c`, `+0x80`, and `+0x40`; the latter is `colorFlag`, while `+0x44` is integer `posBase` and `+0x48` is `posSpread`. Earlier interpretation of `+0x40` as float position base was corrected.

Fixtures cover band boundaries, near/far outside cases, accepted/rejected random candidates and color output placement. They use scripted RNG and fixture renderer/math; they do not prove production RNG timing or visual output.

## Mesh trail state and geometry

`updateSingleColor` at `0x1863d0` uses masked `color1` when the preceding trail slot is inactive, otherwise calls `interpolateColor`; it writes the current section's front vertices and, if the next slot is active, the next section's back vertices. `updateSingle` at `0x186968` updates color before expiry. Equality `age == lifetime` remains active; only `age > lifetime` deactivates and clears all vertices.

The dormant sentinel path in `updateSingle(int,float)` calls `updateTrailEdges`, checks age sentinel `-2`, and returns without advancing age/color when `newSectionStarted` at `+0x90` is zero. When a new section has started, it finishes the pending trail particle and continues. This is distinct from base `IParticleSystem::update`, which skips only age `-1`.

In `updateTrailEdges`, both edge movement vectors are negated on all three axes before `MeshTranslatePoint`; the paired movements are positive. ARM uses sign-bit XOR for X and VFP `VNEG` for Y/Z. A prior source passed positive Y to both negative calls. Host recording checks nonzero XYZ deltas; no live GPU frame is established.

`ParticleSystemSprite::render(PaintCanvas*,uint32_t)` at `0x18347c` checks handle `-1`, obtains current camera local 15-float matrix twice, copies both 60-byte values, and passes them to `DrawSpriteSystem`. The original has no default Matrix constructor or element-copy loop in this body. A separate four-argument render overload is not covered. The call ABI audit reports typed matrix operations and virtual mesh endpoints replacing placeholder globals, but full shared-library and renderer linking remains incomplete in those reports.

## Ship-engine emitters and sprite-system queues

`Level::initParticleSystems()` at Android `0x000bd6f8` creates one manager system for each player engine-nozzle geometry when both `Level::player` and the nozzle array exist. It stores each handle and uses `ParticleSet(0x1d + i)` with the player transform and a false flag. Each corresponding settings slot has ARM stride `0xa0` and receives nozzle position, scale-derived lifetime/size and velocity direction, `count = 20`, `flLifetime = 8.0`, `posBase = -1000`, plus color/fade and sprite-UV state. A one-based ship selector chooses one of nine UV rectangles; zero retains the default. `Level::setPlayerEngineColor(short)` writes packed RGB into `color0` for dynamic slots beginning at `ParticleSettingsRef::cur + 0x1254` (slot 29, `color0 + 0x34`). Particle-name payloads remain opaque; the broader renderer and ARM matching for this method are not established.

`SpriteSystemDraw` at `0x86ddc` computes `view * world`, while generating vertices from `world`. On the material path it queues the mesh, 15-float view matrix, a UV matrix with `m[5] = -1` and `m[12..14] = 1`, 15-float world matrix and opaque white color. Without a material it calls `MeshDraw` directly. A production-body host fixture checked null-system, particle-size variants, quad positions and both render routes, but uses fixture math/array/render services. Source-shape improved to 86.6% in the cached-array follow-up while strict fuzzy was 22.7%; neither result is exact. The queue's `new[]`/`realloc`/`delete[]` pairing raises a portability concern and remains unchanged; no original ARM process or GL frame was run.

## ParticleSystem ABI, manager setup and render dispatch

The Android ARM `IParticleSystem` base is `0x70` bytes. Its verified fields include reset/velocity-dirty bytes at `+0x04/+0x05`, canvas at `+0x08`, enable gates at `+0x0c..+0x0e`, inline `AERandom` at `+0x10`, emitter matrix at `+0x18`, velocity and last position at `+0x1c/+0x28`, flags at `+0x34`, inline `Array<ParticleSet>` at `+0x38`, selected set at `+0x44`, max-particle count at `+0x48`, mirror at `+0x4c`, ring cursor at `+0x50`, resource/offset at `+0x54/+0x58`, initialization flag at `+0x5c`, timer at `+0x60`, and velocity/age/set-ID payload pointers at `+0x64..+0x6c`. `ParticleSystemSprite` is `0x78` bytes and `ParticleSystemMesh` is `0xa0`; unconfirmed tail/work words remain unnamed. The settings definition stride is `0xa0`.

`ParticleSystemManager::update` first updates each system. If `resetEmitterVelocityPending` is set, it resets the emitter velocity; otherwise it calculates velocity when accumulated delta is greater than 9 or `emitterVelocityDirty` is set, then emits. Canvas-nullness is not the reset predicate. `addSystem(matrix,set,flag)` reads `ParticleSettingsRef::cur.sets[set].flags`: bit `0x01` selects sprite, otherwise bit `0x02` selects mesh with `index | 0x4000`; neither returns `-1`. When bit `0x01000000` is present, the created system is disabled for updates using the observed false argument.

`initSprites` runs only for a nonempty sprite array and nonzero `cameraSet`; it initializes the system handle to `0xffffffff`. A concrete texture selector creates a sprite system directly; the alternate UV selector creates a system and a generated texture. It then initializes sprite sizes/UVs and calls each system's `init` with cumulative 16-bit particle offsets. `initMesh` likewise initializes mesh/transform handles to `0xffffffff`; a concrete texture selector creates mesh capacity `count*4` vertices and `count*2` indices with primitive `0x1b`, while the UV route creates a generated texture. The mesh count is the low 16 bits of `meshParticleCount`; transform construction attaches the mesh, and system offsets advance by `particleCount*4`. This describes selector/control contracts, not asset contents.

For mesh trails, `ParticleSystemManager::initMesh` at Android ARMv7 `0x1a4522–0x1a4528` obtains each emitter's quad count through vtable slot `+0x10` (`getQuadCount`). The emitter base advances by four vertices per quad, so its vertex span is `4 * quadCount`; advancing by only four vertices per particle would overlap ranges when a particle occupies multiple quads. The reviewed repair uses the same quad count for allocation and initialization. This source-level contract is distinct from any asset-specific range table. The accompanying native fixture reports 25 systems, 5,360 vertices used/capacity and zero overlaps; this is a bounded fixture result, not a claim about every runtime asset or GPU frame.

`ParticleSystemManager::render3d` returns when disabled, dispatches meshes first when flag byte `+0x01` is set, then sprites when `+0x00` is set. Normal sprite and mesh routes draw through the system handles. Special textured routes bind the texture at slot `0xffffffff`, select blend mode and use the appropriate camera/world transform. In the special mesh route, Android checks `spriteUvId` rather than `meshUvId`; this asymmetry is preserved as observed behavior. These methods reached 100% normalized source-shape in the cited audit, but normalized equality is not byte identity or visual equivalence. Particle call sites do not separately issue depth/cull changes: `PaintCanvas::SetBlendMode` owns the blend/cull/lighting choice and `SetTexture` delegates the texture/slot pair to Engine.

Consumer audits also confirm that the `0xa0` settings definition is read through `ParticleSettingsRef::cur.sets[setIndex]`: Sprite uses lifetime `+0x28`, size/base scalar `+0x44`, frame count `+0x9c`, and UV bounds `+0x88..+0x94`; Mesh reads color flag `+0x40`, `color1` at `+0x38`, plus base/lifetime fields. Sprite canvas IDs are `idOffset + particleIndex`; packed ARGB channels are scaled by `1/255`, and velocity displacement uses `particleVelocities[index] * dt`. Host/source audits do not prove live GPU rendering or full Android frame behavior.

## Level particle handles, colour configuration and supernova velocity

`Level::initParticleSystems` creates six ordinary sprite-system handles through the manager at `Level+0x74`, each with an identity matrix and `false` flag. Their particle-set values are `0x0a`, `0x0b`, `0x14`, `0x15`, `0x16` and `0x17`. After manager initialization, emission is disabled for the handles using sets `0x16` and `0x17`. Mission 80 creates two additional handles with separate identity matrices and set `0x18` for both, then disables both after initialization. The second mission-80 set is confirmed as `0x18`, not `0x19`. This is separate from the engine-nozzle loop documented above.

The manager uses `ParticleSettingsRef::cur` with a `SetDefinition` stride of `0xa0`. In a normal system, sets 7 and 8 receive colour configuration; set 8 uses fixed packed values, while set 7 derives RGB from a 19-entry Android texture-index lookup and scales it by `0.6` (alpha `0xbb`) or `0.5` (alpha `0xff` in the supernova branch). Normal colour packing is `alpha | (green << 16) | (red << 24) | (blue << 8)` with signed float-to-int RGB conversion. In alien orbit, the upper 24 bits of `color0` are replaced by `0x9274d4` while the low byte is preserved.

Set 7's base velocity is zero when no valid supernova branch is active, including mission 89 and mission values above 157. In the active supernova branch it is `-normalize(StarSystem::getLightDirection()) * 2000.0f`. These initialization values are source-backed; actual particle appearance and renderer output have not been verified by this configuration audit.

## Manager calls and evidence limits

The ARM `ParticleSystemManager::init` at `0x1836c6` calls `initSprites`, `initMesh`, sets enabled, then tail-branches to `update(0)`; the reconstructed method uses `void` and removes a placeholder call. `cameraToggle` releases sprites and tail-branches to `initSprites` when camera set changes. `String::PrintOut` calls `GetAEChar` and then `operator delete[]`; on this build the method has no output call despite its name.

The manager/ABI notes identify typed `AEMath::MatrixGetRight/Up/Dir/Position`, virtual `IParticleSystem::reset`, `getQuadCount`, and `getParticleCount` calls replacing undefined stand-ins. A mesh bridge audit reports typed `PaintCanvas::MeshSetPoint`, `MeshSetUv`, color, triangle and translate operations. These are call-target findings, not proof that every renderer function is behaviorally exact.

The reviewed checkpoints report varying focused source-shape/fuzzy scores and corpus sizes (some reports cover 4,323 originals; one particle-control gate used 4,274). They have different dates, source revisions, comparison sets and objectives. They are intentionally not collapsed into a single global quality score. Host `-O0/-O2` extracted-body fixtures, native archives and ARM translation-unit compiles establish bounded source/build evidence only. Live ARM32, GPU output, full Android `.so` link, complete renderer integration, asset-backed behavior and some iOS/PC ABI correspondence remain open.

## Reviewed source notes

<details>
<summary>23 reviewed reports</summary>

- `PARTICLE_BASE_EMIT_TIMING_ARM_2026-10-16.md`
- `NATIVE_PROJECTILE_TRAIL_RANGES_2026-12-10.md`
- `PARTICLE_CAMERA_STRING_PRINT_ARM_2026-11-06.md`
- `PARTICLE_CONTROL_SOURCE_SHAPE_ARM_2026-10-02.md`
- `PARTICLE_EMIT_ARGUMENT_ABI_ARM_2026-10-16.md`
- `PARTICLE_INIT_VOID_SPRITE_ALPHA_ARM_2026-10-16.md`
- `PARTICLE_INTERPOLATE_COLOR_ARM_2026-10-16.md`
- `PARTICLE_MANAGER_INIT_UPDATE_ARM_2026-11-06.md`
- `PARTICLE_MESH_COLOR_EXPIRY_OUTPUT_ARM_2026-10-16.md`
- `PARTICLE_MESH_DIRECT_TRAIL_DISPATCH_ARM_2026-10-16.md`
- `PARTICLE_MESH_EMIT_DISPATCH_ARM_2026-10-16.md`
- `PARTICLE_MESH_EMIT_TRAIL_ARM_2026-10-16.md`
- `PARTICLE_MESH_SENTINEL_UPDATE_ARM_2026-10-16.md`
- `PARTICLE_MESH_TRAIL_EDGE_SIGN_ARM_2026-10-16.md`
- `PARTICLE_SETTINGS_REF_ABI_RUNTIME_2026-07-21.md`
- `PARTICLE_SPRITE_AREA_EXIT_ARM_2026-10-15.md`
- `PARTICLE_SPRITE_AREA_EXIT_ARM_2026-10-16.md`
- `PARTICLE_SPRITE_RENDER_ARM_2026-10-15.md`
- `PARTICLE_SPRITE_SPAWN_SIZE_ARM_2026-10-16.md`
- `PARTICLE_SPRITE_UPDATE_ARM_2026-10-15.md`
- `PARTICLE_SPRITE_UPDATE_OUTPUT_ARM_2026-10-16.md`
- `PARTICLE_SYSTEM_CALL_ABI_ARM64_2026-10-26.md`
- `PARTICLE_SYSTEM_MESH_BRIDGE_ARM64_2026-10-26.md`

</details>

---

[Catalog](catalog.md) · [Sources](sources.md)

Additional merged sources: `LEVEL_PARTICLE_SYSTEMS_2026-07-21.md`, `SPRITE_SYSTEM_DRAW_MATRIX_QUEUE_ARM_2026-10-13.md`.

Additional merged workspace sources: `gof2_particle_system_abi_constructor_audit_20260824_ru.md`, `gof2_particle_system_consumers_source_audit_20260824_ru.md`, `gof2_particle_system_manager_init_audit_20260824_ru.md`, `gof2_particle_system_render_state_audit_20260824_ru.md`.

Additional merged workspace source: `gof2_level_initparticlesystems_source_audit_20260824_ru.md`.
