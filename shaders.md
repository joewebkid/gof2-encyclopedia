**English** · [Русский](ru/shaders.md)

# Shader programs and mesh dispatch

**Galaxy on Fire 2 HD · Android 2.0.16 ARM · `Engine`, `ShaderBaseStruct` and shader classes**

This entry consolidates the audited shader-registration and mesh-selection path with selected shader-interface recoveries. It describes the program families and their role without reproducing embedded GLSL, binary strings, assets or generated code.

## Registration and selection

`ShaderBaseStruct::shaderIndexIntern` begins at `-1` in the observed Android image. Construction increments the counter, so the first registered shader receives index zero and corresponds to the first `Engine::shaders` entry.

`Engine::RenderMesh` at `0x85f24` selects a program from render-mode flags and the mesh vertex format. The restored dispatch distinguishes texture, vertex-color and no-texture paths and retains the observed priority of effect modes. In the previous ARM64 reconstruction, all meshes selected the first program; correcting only a shader's source text would not have repaired that selector.

```mermaid
flowchart LR
 M[Mesh format and render flags] --> R[Engine::RenderMesh]
 R --> P[Effect-mode priority]
 R --> F[Texture / vertex-color / no-texture path]
 P --> S[Registered shader index]
 F --> S
 S --> I[Init: embedded program and named bindings]
 I --> U[UpdateMeshData: matrices, material, light, texture state]
 U --> G[OpenGL ES draw]
 D[DrawFBOShader] --> I
 D --> G
```

## Recovered program families

| Program class | Android ARM entry | Observed interface or purpose |
| --- | ---: | --- |
| `SimpleShader` | `Init` `0x88fdc` | Position, world matrix and color binding for a basic path. |
| `DrawFBOShader` | `Init` `0x884d4` | Position and texture coordinates; world transform and base texture for framebuffer draws. |
| `TextureAlphaTestShader` | `Init` `0x89230`; `UseShader` `0x8914c` | Textured alpha path with optional fog program; selection depends on fog state and the alternate program being present. |
| `TextureLightShader` | `Init` `0x8db68` | Textured lighting interface with world/model/UV transforms, vertex attributes, light vectors and material response. |
| `GenericShader` | `Init` `0x8e7dc` | Position, texture, normal, tangent and bitangent attributes for a general material path. |
| `NoTexShader` | `Init` `0x90654` | Position, world transform and color without a texture input. |
| `NoTexVtxColorShader` | `Init` `0x8dfb8` | No-texture path with per-vertex color input. |
| `VertexColorShader` | `Init` `0x901fc` | Vertex color plus position, texture/normal basis, transform and lighting/material bindings. |
| `TextureVtxColorShader` | `Init` `0x8bed0`; `ConnectShaderComponents` `0x8bdc8` | Textured vertex-color path with an alternate fragment-program option. |

Across these reports, the significant correction was to pass the original embedded program sources to program creation and query the attribute/uniform names actually used by each shader. Filename placeholders and synthetic names such as `a0` or `u0` are not equivalent to shader source and bindings. Some queries, including `u_ModelMatrix` and `glColor` in `GenericShader`, are present in ARM even though they are not declared in that program's source; the observed query behavior is retained, and a driver may return `-1`.

The reports establish source strings and binding names against the Android binary; the encyclopedia intentionally does not include those full strings. A syntax pass with `glslangValidator` succeeded for the audited literals. This establishes stage syntax, not successful compilation on every device, correct uniforms at runtime or a visually correct game frame.

## Verification boundary

| Evidence | What it supports | What remains unverified |
| --- | --- | --- |
| Android ARM call sites and embedded-string comparison | Program entrypoints, registration order, dispatch conditions, source identity and binding queries. | Behavior of other Android builds and iOS. |
| Native/AArch64 build and ARMv7 translation-unit checks | The reconstructed paths compile for the checked targets. | Live GPU execution and visual parity. |
| Standalone GLSL stage validation | Shader syntax for the reviewed source strings. | Device-driver compilation, render-state correctness and scene output. |
| Device install/log observations | Some startup behavior and shader failures from remaining placeholders were observed. | A valid foreground GOF2 capture; the available dark screenshot was not confirmed to show GOF2. |

No screenshot with a verified GOF2 foreground activity is treated as rendering evidence. Several shader classes outside this reviewed group remain incomplete, so this is not a complete shader inventory.

## Related entries

- [Mesh submission and material flow](mesh-render.md)
- [Station lighting](station-lighting.md)
- [Rendering pipeline](rendering.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`ARM64_BASIC_SHADER_DISPATCH_2026-10-26.md`, `ARM_GENERIC_SHADER_GLSL_2026-10-28.md`, `ARM_DRAW_FBO_SHADER_GLSL_2026-10-28.md`, `ARM64_TEXTURE_LIGHT_SHADER_2026-10-26.md`, `ARM64_ALPHA_TEST_SHADER_2026-10-26.md`, `ARM64_NO_TEXTURE_SHADERS_2026-10-26.md`, and `ARM64_VERTEX_COLOR_SHADER_2026-10-30.md`.
