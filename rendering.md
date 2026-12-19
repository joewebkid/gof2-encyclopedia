**English** · [Русский](ru/rendering.md)

# Rendering pipeline

**Abyss Engine · Android ARMv7 · Evidence-led reconstruction**

The available evidence describes a pipeline assembled from several independently checked methods. Geometry first checks its visibility byte, then routes a transform to `PaintCanvas`. The canvas prepares and submits meshes. `Engine::ShaderInit` constructs and registers shader implementations, while post-effect flags decide whether effects such as refraction participate.

```mermaid
flowchart LR
  G[AEGeometry::render] -->|transform, null matrix| C[PaintCanvas::DrawTransform]
  C --> M[Mesh and material preparation]
  M --> S[Engine shader dispatch]
  S --> F[Optional post-effect FBO]
  F --> O[Frame output]
```

## Recovered contracts

| Entry | Android ARM reference | Finding | Limit |
| --- | --- | --- | --- |
| `AEGeometry::render()` | `0xa4a50` | If the low visibility byte at `+0x48` is nonzero, calls `PaintCanvas::DrawTransform(transformIndex, nullptr)`. | Confirms routing, not live ARM32 scene rendering. |
| `Engine::ShaderInit` | `0x846ac` | Registers 39 concrete shader allocations. | Focused source-shape reached 99.5%; not byte-exact. |
| `PaintCanvas::CheckNUseRefractFBO` | `0x7d504` | Checks shader/refraction flags and post-effect activation before enabling the refraction FBO. | Method-level evidence does not establish every frame configuration. |
| `PaintCanvas::ChangeCubeTexture` | `0x7c288` | Selects cube texture, binds texture unit 7 and restores unit 0. | Local and original resource-pointer reload scheduling differ. |
| `Engine::AfterGLInit` | `0x8428c` | Calls typed `AbyssEngine::MeshCreate` at `0x842b2`; writes GL vendor/renderer into 12-byte ARM32 `String` statics. `Engine::~Engine` calls `MeshRelease` at `0x841c6`. | Host-extracted call checks are not a live GL-context startup. |
| `Engine::SetTextures` | `0x84c44–0x84d66` | Reads externally visible byte flags and environment state. The first texture entry binds as `GL_TEXTURE_2D`; the second target has a separate shader/enable-flag branch. | Exact second-slot behavior and complete material equivalence remain unverified. |
| `BumpShaderRefract::Init` / ARM64 update | shader initializer; `UpdateMeshData` call path at `0x8f964` | `u_UvMatrix` is bound during initialization and must receive `Engine::uvMatrix`; an ARM64 path uploaded the camera/model-view matrix instead. | Source-confirmed uniform correction; disappearance of all visual artifacts is not established. |

## Shader construction evidence

A constructor pass checked 41 shader classes. Forty constructors reached 100% source-shape, while `BlurShader` reached 99.7%. `DrawFBOShader` at `0x88490` sets its index without assigning a name. `VertexColorAlphaTextureShader` uses its full class name at `0x91ae0`. The unsafe null write in the former `GenericShader` implementation was absent at `0x8e750`.

These are comparison metrics for the stated methods and verifier corpus. They do not mean the whole engine is recovered. A separate 1,009-row engine comparison recorded 93.2340% unweighted source-shape and 80.4917% strict score after that shader pass, below the stated 99.9% target.

## GL initialization and texture state

The original `Engine::AfterGLInit` uses the namespaced `AbyssEngine::MeshCreate`/`MeshRelease` contracts and stores `GL_VENDOR`/`GL_RENDERER` results in `Engine::vendor` and `Engine::renderer` objects. These static ARM32 `String` objects have a 12-byte stride. Replacing them with null pointer placeholders or changing the mesh function signatures would break the observed ABI.

`Engine::SetTextures` reads the texture environment and shader/dirty flags through shared storage; the flags are bytes, not `int`. The first slot selects `GL_TEXTURE0`, updates the environment and binds its name to `GL_TEXTURE_2D` unconditionally. `SetTextureSlot` retains a distinct cube-map-aware route for the extended path. The original second-slot selection depends on the shader flag and `glEnableFlags & 0x80008`; it must not be inferred from the first-slot rule.

A bounded trace of the first 90 binds found two GL names used with both `GL_TEXTURE_2D` and `GL_TEXTURE_CUBE_MAP` before the first-slot correction; in the corresponding after sample, both were used only as 2D. The process stayed alive and the trace had no `glBindTexture` errors, but the captured frame remained black after an unrelated store dialog was dismissed. Different sample timing and bind counts mean this only supports removal of that observed conflict, not overall rendering correctness.

### Refraction UV matrix across ARM targets

`BumpShaderRefract::Init` binds `uViewMatrix` to the GLSL uniform `u_UvMatrix`. Android ARM64's update path supplied `Engine::worldViewMatrixGL` (camera/model-view) where it must supply `Engine::uvMatrix`; Android ARMv7 already uses the UV matrix and remains unchanged. The field offsets are architecture-specific:

| Engine matrix | ARMv7 | AArch64 |
| --- | ---: | ---: |
| MVP | `+0x104` | `+0x13c` |
| Camera/model-view | `+0x184` | `+0x1bc` |
| UV | `+0x1c4` | `+0x1fc` |

The cited focused production-body harness used distinct camera/UV sentinels and covered CPU/VBO, dirty/clean and missing-uniform cases at O0/O2; the incorrect camera substitution failed its negative control. That validates the matrix-source contract, not the disappearance of every in-game artifact. Neighboring consumers were checked separately; a model-view uniform in the energy-shield path is intentional.

### Retina-phone HUD metrics

The native layout constructor uses a separate profile gate, `retina && !hd && !n9 && !ipad && !ipadLarge`. For that profile the reviewed ARM stores correct the following `Layout` metrics; other device profiles are unchanged:

| Offset | Previous value | Native phone value |
| ---: | ---: | ---: |
| `+0x174` | 42 | 60 |
| `+0x178` | 60 | 44 |
| `+0x17c` | 155 | 170 |
| `+0x184` | 210 | 232 |
| `+0x18c` | 320 | 348 |
| `+0x190` | -8 | -2 |
| `+0x1a8` | 24 | 32 |
| `+0x1e8` | 6 | 1 |
| `+0x1ec` | 26 | 38 |

The recovered consumers apply `+0x1e8` to bar-outline Y, subtract `+0x1ec` from cargo background X, and use `+0x178/+0x17c` for the report segment. The original status-bar coordinate vector and generic image/region/atlas coordinate equations were independently checked and not changed. The constructor metrics were checked at O0/O2 for the ordinary, Retina, iPad HD and N9 profiles; this does not demonstrate all text/button collisions are resolved in a rendered game.

## Material links at a station

One bounded Android ARM pass confirmed texture links for a contiguous group of 14 station material records, whose referenced entries were registered as texture resources. The encyclopedia omits their resource IDs and payloads. Other material entries still contain literal zero texture arguments; the report does not determine whether every such zero is erroneous. The recovered station group cannot establish that all materials or station variants are complete.

### Material alpha and the GL call target

Android ARM `Engine::LightSetMaterialColorAlpha` at `0x856b4` calls the resolved `glMaterialfv` target at `0x856c0–0x856e2` and again at `0x856f8`, then tail-branches to the same target at `0x85714`. The recovered C++ function's instruction shape matched, but its local function pointer was left zero-initialized in `.bss`; `SetColor` reaches it on the lit, non-shader path. The correction initializes that pointer to the project's existing compatibility function, with a data relocation in the rebuilt objects. This fixes target initialization without claiming identical dynamic-linker storage or proving live rendering; the lit path has not been executed in a live GL frame.

## MovingStars streak geometry and update cycle

`MovingStars` owns 50 billboard/transform pairs. Construction seeds all life counters to `-1`, creates each transform and places it initially at `(100000,100000,100000)`. `update(delta, matrix, boost, speedFactor)` changes the streak mesh only when the boost state changes: normal extents are `x/y = ±70`, `z = ±500`; boost uses `zStretch = int(speedFactor * 4500)`, `z = ±(500 + zStretch)`, `widthStretch = int(speedFactor * -20)`, and `x/y` extents `pos = 70 + widthStretch`, `neg = -70 - widthStretch`. Boost velocity is `int(speedFactor * 1000) + 1000`; normal respawn velocity is `nextInt(500) + 500`. A respawn samples local `x` from `nextInt(20000)-10000`, `y` from `nextInt(18000)-9000`, sets `z=20000`, transforms the point by the supplied matrix, and assigns a 500 ms boost or 2000 ms normal life. Per-frame movement subtracts each basis-axis component times its velocity from translation. The constructor and update bodies are source-backed; the reference's shader/material and visible screen appearance are not established by this geometry description.

```mermaid
flowchart TD
  U[update(delta, matrix, boost, speed)] --> B{Boost state changed?}
  B -->|yes| G[Rebuild streak extents and velocity]
  B -->|no| L[Keep current mesh extents]
  G --> T[Advance live transforms]
  L --> T
  T --> D{Expired or initial life?}
  D -->|no| M[Move along local basis]
  D -->|yes| R[Sample local respawn point]
  R --> X[Transform point and reset life]
```

This records the method-level contract from `MovingStars::MovingStars`, `update`, `translate` and `render`; it does not prove a rendered frame or timing parity on a live Android device.

## Related entries

- [How evidence is graded](evidence.md)
- [AERandom](aerandom.md)
- [Source register](sources.md)

## Primary research notes

`AEGEOMETRY_RENDER_ARM_2026-10-16.md`, `ABYSSENGINE_SHADER_CONSTRUCTORS_SOURCE_SHAPE_2026-09-29.md`, `ABYSSENGINE_CANVAS_PERF_SOURCE_SHAPE_2026-09-29.md`, `ENGINE_AFTERGLINIT_MESH_ABI_ARM64_2026-10-25.md`, `ENGINE_RENDER_GLOBALS_ARM_2026-10-30.md`, `ENGINE_SET_TEXTURES_FIRST_SLOT_ARM_2026-10-30.md`, and `NATIVE_HUD_REFRACTION_FIXES_2026-11-29.md`.

Additional merged source: `ENGINE_LIGHT_MATERIAL_ALPHA_GL_TARGET_ARM_2026-11-03.md`.
