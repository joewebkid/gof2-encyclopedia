**English** · [Русский](ru/mesh-render.md)

# Mesh submission and material flow

**Abyss Engine · Android 2.0.16 ARMv7 · `PaintCanvas` to `Engine::RenderMesh`**

The rendering path turns a transform into mesh work, prepares material and index state, then dispatches either an engine shader or the fixed-function GLES branch. The recovered notes establish call contracts and ARM-observed state changes. They do not prove that the project produces visible rendering on a device.

```mermaid
flowchart LR
 T[Transform traversal] --> P[PaintCanvas mesh selection]
 P --> V[MeshConvertToVBO]
 P --> M[Material propagation]
 V --> E[Engine::RenderMesh]
 M --> E
 E --> S[Shader selection and activation]
 E --> F[Fixed-function GLES path]
 S --> D[Indexed or array draw]
 F --> D
```

## PaintCanvas dispatch and mesh preparation

`AMeshMerger::render()` at Android ARM `0x1811e4` reads its canvas from `this +0x14` and transform ID from `this +0x1c`, then calls `PaintCanvas::DrawTransform(unsigned, Matrix const*)` with a null matrix. Its destructor accesses the mesh array at `this +0x08`. The corrected reconstruction removes the former extra four-byte pad, restoring these ARM32 field offsets, and replaces an undefined draw helper with the typed canvas call. This is a class-layout and call-contract correction; the method's exact ARM match does not prove device rendering, and full ARM32 shared linking remains unverified.

`PaintCanvas::MeshConvertToVBO(unsigned)` at Android ARM `0x7a292` checks the index against the mesh count, loads the mesh pointer from canvas offset `+0x28`, and calls `AbyssEngine::MeshConvertToVBO`. A focused host smoke verified valid-index dispatch and that an invalid index makes no call. The smoke stubs the converter, so it does not verify GPU buffer creation or upload.

`PaintCanvas::MeshChangeMaterialIntern(Transform*, Material*)` at `0x7a322` visits meshes and child transforms when both arguments are non-null. Its mesh overload at `0x7a372` writes the material pointer at mesh offset `+0x30`, then recurses through the animation transform at `+0x34` while preserving the same material pointer. A recording host fixture covered nested meshes, animation transforms and null guards. It did not cover cyclic malformed graphs or original GPU materials.

## Engine::RenderMesh stages

The primary ARM method is `Engine::RenderMesh` at `0x85f24`. `Engine::ShaderSetActive` is at `0x85e60`.

| Stage | ARM-backed behavior | Evidence status |
| --- | --- | --- |
| Vertex-format tests | Bits `2`, `4`, `8` and `0x10` control texture coordinates, normals, colors and indexed drawing. | Direct bit tests restored after unsigned comparisons disabled paths. |
| Shader selection | Render-mode flags and vertex format select a shader; index `-1` can fall back to `TextureShader` or `SimpleShader`. | Selector and draw flag restored in the ARMv7 path. |
| Indexed shader drawing | Valid shader path can issue `glDrawElements`; counter updates depend on the documented client/uploaded indices and bucket. | Specific fields and arithmetic are backed by ARM, but remaining omissions were noted in earlier reports. |
| Fixed-function drawing | Texture-coordinate client state depends on vertex bit 2 and whether a second texture exists. State is reset and active texture returns to `0x84c0` after drawing. | State transitions restored; GL functions are compatibility stubs in this project. |
| Statistics | With stats enabled in the fixed-function indexed path, triangles add unsigned `indexCount / 3`; bucket selects counter offsets. Shader-path counters have their own original gates. | ARM-observed gates and offsets; not a visual performance test. |

For fixed-function indexed draws, `statsEnabled` is byte `0xfe`, and `statsBucketFlag` is byte `0xfd`. Client triangle counters are at `0x58` and `0x5c`, uploaded-index counters at `0x68` and `0x6c`, with draw-count fields at `0x64` and `0x60`. These offsets are 32-bit engine-layout findings and should not be generalized to an unverified host layout.

## Focused recovery history

| Research batch | `RenderMesh` source-shape | Strict fuzzy | Meaning |
| --- | ---: | ---: | --- |
| Shader dispatch | `15.9% → 65.2%` | `7.1% → 56.8%` | Restored ARMv7 selector, fallbacks and draw flag. |
| Vertex bits and counters | `65.2% → 90.0%` | `56.8% → 58.3%` | Re-enabled format-controlled and indexed paths and counter fields. |
| Fixed-function state | `90.0% → 93.0%` | `58.3% → 60.9%` | Matched texture-coordinate and statistics transitions. |

Later focused reports show progress, not exactness. `RenderMesh` remains nonexact. The GL entry points are compatibility stubs, so restored source transitions do not establish visible output.

## Evidence boundaries

The source reports include extracted-production-body host fixtures and ARM compilation. They verify selected dispatch contracts, pointer propagation and normalized instruction comparisons. They do not establish GPU VBO upload, live Android rendering, every material/mesh combination, complete recursive scene correctness or frame performance.

## Related entries

- [Rendering pipeline](rendering.md)
- [Transforms, geometry and animation](transforms.md)
- [StarSystem orbit and lighting](starsystem.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`PAINTCANVAS_INDEX_VBO_ARM_2026-10-13.md`, `PAINTCANVAS_MATERIAL_PROPAGATION_ARM_2026-10-13.md`, `ENGINE_RENDER_MESH_SHADER_DISPATCH_ARM_2026-11-03.md`, `ENGINE_RENDER_MESH_VERTEX_FLAGS_STATS_ARM_2026-11-03.md`, and `ENGINE_RENDER_MESH_FIXED_FUNCTION_ARM_2026-11-03.md`.
