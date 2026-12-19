**English** · [Русский](ru/render-systems.md)

# Render systems and call contracts

**Abyss Engine · Android 2.0.16 ARMv7 · selected source-backed paths**

This entry connects renderer work that crosses `PaintCanvas`, global services, shaders, game objects and UI. Addresses below identify functions in the original Android library. They document selected control flow and ABI calls; they do not imply that every scene or GPU path runs in a reconstructed game.

## Shared Canvas and shader state

`Globals::Canvas` is the shared pointer used by `Globals::init` and by recovered rendering callers. On Android ARM, initialization preserves an existing non-null pointer; otherwise it assigns the application manager's typed `paintCanvas` field. This avoids copying the pointer through an `int`, which would truncate it on a 64-bit build. `BeamGun` (`0x177754`, `0x1778a4`), `Trail` (`0x15c36c` and related methods), and `Sprite` use this global route. The separate `PaintCanvas::gCanvas` is initialized along a different path, so equality between the two globals is not assumed.

The shader-enabled state is `Engine::enableShader`. `Engine::InitGL` receives and stores the shared byte before shader initialization. Texture and texture-alpha-test shader paths consult `Engine::fogEnabled` to choose the fog program, and their mesh updates select the matching uniform/attribute slots and update `u_EnableFog`. A machine-code load used for `u_eyeposmodel` reads three floats from Engine `+0x34c`; the historical member name is `lightColor`, but this address evidence does not establish its semantic meaning.

`TextureVtxColorShader::Init` references one embedded vertex source and two fragment sources in the original library. The encyclopedia records their role and the recovered source alignment, not GLSL payload text. Runtime shader compilation and rendering on a target device remain unverified in the source report.

## Canvas primitives, transforms and scene submission

`DrawRectangle` (`0x79368`) uses `Engine::DrawLine2D(lineVerts, 4, true)` in the shader path. Its fixed-function path disables texture 2D, enables the vertex client array, draws four vertices with GL mode 2, then restores texture 2D. `DrawLine` (`0x794d8`) uses `DrawLine2D(lineVerts, 2, false)` or draws two vertices with GL mode 1; the Android path does not enable texture 2D before that fixed-function draw. Both use `Engine::enableShader` and typed 15-float matrices.

See [PaintCanvas transforms, resources and rendering](paint-canvas.md) for matrix composition, DrawTransform/DrawMesh traversal, sprite camera/orientation variants, clipping, blending, fog, FBO shutdown and texture lifecycle. See [shader programs](shaders.md) for reviewed shader interfaces and [mesh rendering](mesh-render.md) for material and draw routing.

## Object and effect callers

| Caller | Recovered route | Limits |
| --- | --- | --- |
| `PlayerEgo::render(bool)` at `0xa1b78` | Dead/live branches gate explosion, ship, auxiliary/turret geometry, tractor/repair beams and moving stars. Stars require a live ship, unfrozen state, allowed HUD rendering and `dockingPointIndex != 1`. | The extracted method smoke checks order and gates; live Android rendering is unverified. |
| `PlayerFighter::render` at `0xdfa50` | Draws wreck geometry first when present; active states 3/4 render explosion and conditionally body, with state 4 stopping at `field_0x1f8 >= 300`; other paths control trail and temporary subgeometry matrix replacement. | State-4 source assumes `subGeometry` is non-null; host fixture does not establish live GPU behavior. |
| `LensFlare::render2D` at `0x11d088` | Requires negative depth and coordinates strictly inside `(-width,2*width) × (-height,2*height)`, computes fade and performs seven image passes via `Globals::Canvas`. | No original texture, camera projection or ARM32 execution was part of the host smoke. |
| `MiningGame::render2D` at `0x11f12c` | Uses globals for layout/canvas/status/font/text; ring quadrants use the eight-argument image path, icons/core and labels use the five-argument path. Campaign prompt uses key 616 and a 1,000-tick pulse divisor. | Recording service/string fixture verifies arguments, not game assets or device output. |
| `BeamGun::update` at `0x1778a4` | Resolves transforms through Canvas, rotates offsets with `MatrixRotateVector`, advances positions with `Vector::operator+=`, and reads secondary direction through `MatrixGetDir`. | The secondary mesh selection table remains unresolved; visual beam behavior is unverified. |
| `Trail::render` at `0x15c36c` | Reads `Globals::Canvas` and calls `DrawTransform(transformIndex, nullptr)`; type changes route through `TransformSetColor`. | Fixture checks routing and selected colors, not mesh construction or GPU output. |
| `StarSystem::render` at `0x135104` | Uses typed `AEMath` matrix APIs, preserving hidden structure-return ABI; planet-ring path copies the geometry matrix into the local matrix that is then scaled and applied. | Sun, streak and ring rendering are not established by static call recovery. |
| `Hud::draw` at `0x163b90` | The inspected shield/armor/gamma and hit-pulse cluster uses `(rate * 0.01f) * width`, `gammaHP / 100.0f * width`, four 300 ms hit pulses and branch-specific color restoration. | Image IDs, layout coordinates and new gameplay predicates were not inferred; other lifetime/cleanup differences remain. |
| `Level::Level(int)` / `Level::init()` at `0xadac8` / `0xadf94` | Matrix members construct implicitly once; initialization obtains `Globals::Canvas` for the first particle-system manager. | Full resource-backed level initialization and first-frame execution remain open. |
| `Sprite` constructors/draw at `0xd0d18`–`0xd0f8c` | Uses `Globals::Canvas`; the multi-image unscaled branch tests only `scaleX == 1.0f`, preserving horizontal scaling when `scaleY == 1.0f`. | Host fixture separates the two Canvas globals; original image ownership and GL remain unverified. |

## Resource and sprite contracts

`ResourceTexture`'s ARMv7 constructor (`0x11b6d2`) calls `String::GetAEChar`, reads the saved String length at `+8`, allocates `length + 1`, copies that exact byte count and stores the scale. Its destructor deletes the separately owned name buffer and clears the pointer. The conversion is not claimed to be UTF-8. These offsets describe the 32-bit ARM layout; host offsets are not an ABI oracle.

`Globals::getLine(unsigned, String, int, String*)` at `0xe4230` measures characters through `Globals::Canvas`. Its ARM control flow stops when width reaches the limit or the current character is LF/CR; the newline path copies through `i + 1`, while overflow uses the last space only when its index is at least one, otherwise copying through `i + 1`. This confirms branch order, not Unicode width or live text layout.

`Globals::createBillBoard` (`0xe3e08`) creates a mesh with 12 vertices, six triangles and mesh type 19. Its final argument supplies the low 16-bit material handle; the two preceding extents build the planes, with each plane receiving the four UV corners. The `MovingStars` caller supplies extents `70` and `500`. No resource payload is reproduced. `Globals::drawLines` (`0xe458c`, `0xe4608`) measures and draws through the shared canvas and advances each row by `Globals::layout` field `+4`; the short wrapper at `0xe4688` selects the centered overload with `false`. ARM source confirms these call contracts; live layout and rendering remain unverified.

`MovingStars::MovingStars` at `0x146050` allocates four 50-entry arrays and initializes each entry's lifetime to `-1`. It makes 50 random draws, creates billboard meshes and Canvas transforms, attaches one mesh per transform, then requests its texture. A constructor-prefix gate ran the production constructor on Windows SwiftShader and Android ARMv7, but the fixture did not contain the requested texture, so this does not establish a rendered starfield. Texture/material identifiers and asset data are omitted.

`Globals::getLineArray` (`0xe4384`) appends a newline sentinel before its two-pass split. The original literal is `"\n"`; trimming and line-allocation behavior are separate steps. This matters because line count feeds callers such as `ScrollTouchBox`, `StatusWindow` and `Radio`, but it does not establish exact font metrics. `Globals::releaseResources` (`0xe479c`) calls `ReleaseAllResources()` on `Globals::Canvas` and then `Layout::reload()` on `Globals::layout`. The canvas is specifically `Globals::Canvas`, not `PaintCanvas::gCanvas`; live reload remains untested and `Layout::reload` has unresolved dependencies.

`SpriteSystemCreate` at `0x86adc` calls `MeshCreate(Engine*, unsigned short, unsigned short, signed char, Mesh**)` with format `0x1f` and a typed mesh-slot output. UV and RGBA wrappers validate system/sprite indices before invoking their helpers; details are in the [PaintCanvas article](paint-canvas.md).

One bounded station-orbit texture investigation confirms call order from station-mode selection through RGBA upload and mipmap generation for an initial loop iteration. It deliberately does not claim later station uploads, ring geometry, all placement logic or generated mip pixels as original data. The measured pixel/runtime checks belong to that isolated fixture, not to a general game rendering guarantee. See [StarSystem](starsystem.md).

## Evidence boundary

The cited records include original ARM disassembly, typed relocation/call-target checks and isolated extracted-body fixtures. Their scope varies by function. A successful static archive, signature check, shader-source comparison, or host fixture does not prove a complete executable, APK gameplay, live renderer state, exact visual parity or behavior on every Android GPU. Resource payloads, proprietary images, full shader strings and full decompiled listings are intentionally omitted.

## Related entries

- [PaintCanvas transforms, resources and rendering](paint-canvas.md)
- [Shader programs](shaders.md)
- [Mesh rendering](mesh-render.md)
- [StarSystem](starsystem.md)
- [Native font loading and text rendering](fonts.md)
- [Source register](sources.md)

## Merged research notes

`ARM_TEXTURE_FOG_DISPATCH_2026-10-26.md`, `ARM_TEXTURE_VTX_COLOR_GLSL_2026-10-28.md`, `BEAM_GUN_CANVAS_VECTOR_ARM64_2026-10-26.md`, `GLOBALS_CANVAS_NATIVE_POINTER_ARM_2026-10-11.md`, `GLOBALS_GETLINE_CANVAS_BREAKS_ARM_2026-10-11.md`, `HUD_HEALTH_HIT_CANVAS_ARM_2026-08-23.md`, `LENS_FLARE_RENDER_ARM_2026-10-14.md`, `LEVEL_ENTRY_CTOR_CANVAS_ARM_2026-10-17.md`, `MINING_RENDER_ARM_2026-10-14.md`, `PAINT_CANVAS_LINE_DRAW_ARM64_2026-10-26.md`, `PLAYER_EGO_RENDER_ARM_2026-10-14.md`, `PLAYER_FIGHTER_RENDER_ARM_2026-10-20.md`, `RESOURCE_TEXTURE_STRING_ARM_2026-10-19.md`, `SPRITE_CANVAS_SCALE_ARM_2026-10-13.md`, `SPRITE_SYSTEM_MESH_CALL_ARM64_2026-10-26.md`, `STAR_SYSTEM_RENDER_MATRIX_ABI_ARM64_2026-10-25.md`, `STATION_TEXTURE_STARSYSTEM_ARM_2026-10-19.md`, `TEXTURE_ATLAS_REAL_GLES_ARM_2026-10-19.md` and `TRAIL_CANVAS_ROUTING_ARM_2026-10-16.md`.
