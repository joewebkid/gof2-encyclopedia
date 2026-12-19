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

## Shader construction evidence

A constructor pass checked 41 shader classes. Forty constructors reached 100% source-shape, while `BlurShader` reached 99.7%. `DrawFBOShader` at `0x88490` sets its index without assigning a name. `VertexColorAlphaTextureShader` uses its full class name at `0x91ae0`. The unsafe null write in the former `GenericShader` implementation was absent at `0x8e750`.

These are comparison metrics for the stated methods and verifier corpus. They do not mean the whole engine is recovered. A separate 1,009-row engine comparison recorded 93.2340% unweighted source-shape and 80.4917% strict score after that shader pass, below the stated 99.9% target.

## GL initialization and texture state

The original `Engine::AfterGLInit` uses the namespaced `AbyssEngine::MeshCreate`/`MeshRelease` contracts and stores `GL_VENDOR`/`GL_RENDERER` results in `Engine::vendor` and `Engine::renderer` objects. These static ARM32 `String` objects have a 12-byte stride. Replacing them with null pointer placeholders or changing the mesh function signatures would break the observed ABI.

`Engine::SetTextures` reads the texture environment and shader/dirty flags through shared storage; the flags are bytes, not `int`. The first slot selects `GL_TEXTURE0`, updates the environment and binds its name to `GL_TEXTURE_2D` unconditionally. `SetTextureSlot` retains a distinct cube-map-aware route for the extended path. The original second-slot selection depends on the shader flag and `glEnableFlags & 0x80008`; it must not be inferred from the first-slot rule.

A bounded trace of the first 90 binds found two GL names used with both `GL_TEXTURE_2D` and `GL_TEXTURE_CUBE_MAP` before the first-slot correction; in the corresponding after sample, both were used only as 2D. The process stayed alive and the trace had no `glBindTexture` errors, but the captured frame remained black after an unrelated store dialog was dismissed. Different sample timing and bind counts mean this only supports removal of that observed conflict, not overall rendering correctness.

## Material links at a station

One bounded Android ARM pass confirmed texture links for a contiguous group of 14 station material records, whose referenced entries were registered as texture resources. The encyclopedia omits their resource IDs and payloads. Other material entries still contain literal zero texture arguments; the report does not determine whether every such zero is erroneous. The recovered station group cannot establish that all materials or station variants are complete.

## Related entries

- [How evidence is graded](evidence.md)
- [AERandom](aerandom.md)
- [Source register](sources.md)

## Primary research notes

`AEGEOMETRY_RENDER_ARM_2026-10-16.md`, `ABYSSENGINE_SHADER_CONSTRUCTORS_SOURCE_SHAPE_2026-09-29.md`, `ABYSSENGINE_CANVAS_PERF_SOURCE_SHAPE_2026-09-29.md`, `ENGINE_AFTERGLINIT_MESH_ABI_ARM64_2026-10-25.md`, `ENGINE_RENDER_GLOBALS_ARM_2026-10-30.md`, and `ENGINE_SET_TEXTURES_FIRST_SLOT_ARM_2026-10-30.md`.
