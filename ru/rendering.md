[English](../rendering.md) · **Русский**

# Графический конвейер

**Abyss Engine · Android ARMv7 · Реконструкция на основе свидетельств**

The available evidence describes a pipeline assembled from several independently checked methods. Geometry first checks its visibility byte, then routes a transform to `PaintCanvas`. The canvas prepares and submits meshes. `Engine::ShaderInit` constructs and registers shader implementations, while post-effect flags decide whether effects such as refraction participate.

```mermaid
flowchart LR
  G[AEGeometry::render] -->|transform, null matrix| C[PaintCanvas::DrawTransform]
  C --> M[Mesh and material preparation]
  M --> S[Engine shader dispatch]
  S --> F[Optional post-effect FBO]
  F --> O[Frame output]
```

## Установленные контракты

| Entry | Android ARM reference | Finding | Limit |
| --- | --- | --- | --- |
| `AEGeometry::render()` | `0xa4a50` | If the low visibility byte at `+0x48` is nonzero, calls `PaintCanvas::DrawTransform(transformIndex, nullptr)`. | Confirms routing, not live ARM32 scene rendering. |
| `Engine::ShaderInit` | `0x846ac` | Registers 39 concrete shader allocations. | Focused source-shape reached 99.5%; not byte-exact. |
| `PaintCanvas::CheckNUseRefractFBO` | `0x7d504` | Checks shader/refraction flags and post-effect activation before enabling the refraction FBO. | Method-level evidence does not establish every frame configuration. |
| `PaintCanvas::ChangeCubeTexture` | `0x7c288` | Selects cube texture, binds texture unit 7 and restores unit 0. | Local and original resource-pointer reload scheduling differ. |

## Данные об инициализации шейдеров

A constructor pass checked 41 shader classes. Forty constructors reached 100% source-shape, while `BlurShader` reached 99.7%. `DrawFBOShader` at `0x88490` sets its index without assigning a name. `VertexColorAlphaTextureShader` uses its full class name at `0x91ae0`. The unsafe null write in the former `GenericShader` implementation was absent at `0x8e750`.

These are comparison metrics for the stated methods and verifier corpus. They do not mean the whole engine is recovered. A separate 1,009-row engine comparison recorded 93.2340% unweighted source-shape and 80.4917% strict score after that shader pass, below the stated 99.9% target.

## Связанные статьи

- [Как оцениваются свидетельства](evidence.md)
- [AERandom](aerandom.md)
- [Реестр источников](sources.md)

## Основные исследовательские заметки

`AEGEOMETRY_RENDER_ARM_2026-10-16.md`, `ABYSSENGINE_SHADER_CONSTRUCTORS_SOURCE_SHAPE_2026-09-29.md`, and `ABYSSENGINE_CANVAS_PERF_SOURCE_SHAPE_2026-09-29.md` in the native research corpus.
