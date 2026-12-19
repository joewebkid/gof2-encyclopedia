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
| `TextureConference` | `Init` `0x8cb98`; `UpdateMeshData` `0x8cc4a` | Six input locations map texture, position, UV, world matrix, time and color to their observed ARM offsets. |

## Additional recovered families and state contracts

The following Android ARM reports extend the registration overview above. Their embedded GLSL was compared with the original library, but the encyclopedia records interfaces and behavior rather than reproducing those strings.

| Family or class | Confirmed entrypoints and findings |
| --- | --- |
| `GenericShader1`, `GenericShader2` | `Init` at `0x8ec2c` and `0x8e15c`; both use position, UV, normal, tangent and bitangent attributes in that order. Their source strings and nine uniform queries are distinct despite similar names. |
| `DNSShader` | `Init` `0x8f360`, `UpdateMeshData` `0x8f504`; attempts file-backed loading first, then uses embedded source on the observed fallback branch. Its updates use `Engine::lodBiasDiffuse` and `Engine::lodBiasNormal`. |
| `TexOnlyShader` | `Init` `0x8b6c0`; binds `a_position`, `a_texCoord`, `u_WorldMatrix` and `s_texture_base`. |
| `CubeMapping`, `CubeNormalMapping`, `SandboxShader` | `Init` at `0x907d8`, `0x90b4c` and `0x91818`; recovered queries align texture coordinates, normals, tangents and bitangents with their mesh fields. The Sandbox query order specifically corrected a former field-location mismatch. |
| Bump and refraction family | `BumpShader` `Init` `0x8b880`; `BumpShaderCloak` `0x8ac7c`; `BumpShaderRefract` `0x8f7ec`; `SimpleRefractionShader` `0x8c74c`; `BumpShaderParticle` `0x87dc0`; variants V2/V3/V4 at `0x8d744`, `0x8c1a8`, `0x8b29c`; and old/new `BumpRimCubeShader` at `0x8fb60` / `0x888ac`. Reports verify embedded source bytes and query ordering. In `BumpShaderRefract` and `BumpShaderParticle`, the vertex-color slot is an attribute; treating it as a uniform was a recovered mismatch. V2 stores UV and normal locations in historically misnamed fields without changing offsets. `BumpShaderCloak` has three layout slots whose purpose is not established. The newer rim-cube update reads `Engine::LodDistShader` as a four-byte float. Several update paths read engine-owned fog and LOD fields; they do not prove material appearance in a live scene. |
| `SpecCubeMapping`, `SpecCubeAlphaMapping` | `Init` at `0x9286c` and `0x87a10`; use file-backed sources first and embedded sources on failure. The recovered query sets differ, including `u_envValue` only in `SpecCubeMapping`. |
| `GreenShader`, `PulseShader`, `MaskShader`, `VertexColorAlphaTextureShader` | `Init` at `0x882a0`, `0x92424`, `0x9156c` and `0x91b6c`; their report sets establish input order and source identity. `GreenShader` contains unusual original identifiers and a declared but unqueried time uniform; these are recorded as source observations, not silently corrected semantics. `GreenShader` and `PulseShader` share byte-identical fragment source. `PulseShader::UpdateMeshData` reads time through the passed `Engine`'s application manager and divides milliseconds by the original `1000.0f` literal. |
| `ShaderBaseStruct` dirty state | Constructor at `0x8e424` writes halfword `0x0100` at `+0x08`; `Update` at `0x8e74a` accesses byte `+0x09`. The adjacent bytes are distinct fields; the lower byte's meaning beyond its initial value is unknown. |
| `Engine` shader arrays and update call | The ARM32 `Engine` owns inline arrays at `+0x3d8` (`Array<int>`) and `+0x510` (`Array<ShaderBaseStruct*>`). Color/light update paths branch through veneer `0x19b658` to PLT `0x60768`, `Engine::ShaderUpdate()`. Separate invented per-color helper targets are not present in the observed original call path. |
| `RenderEffect` dispatch | The original `BlurShader` vtable places two-, four-, three- and five-argument overloads at address-point offsets `0x14`, `0x18`, `0x1c` and `0x20`; the five-argument implementation is at `0x8a7a8`. These slot types and order matter to virtual dispatch. |
| Canvas and sprite integration | `MaskShader::UpdateMeshData` reads the active mask through `Engine::appManager` and the `PaintCanvas` mask field at `+0x20`; `MeshSet2DMask`/`MeshClear2DMask` are at `0x78b30`/`0x78b60`. `PaintCanvas::MeshChangeShaderAnimValue` overloads at `0x7a2a4` and `0x7a2d2` propagate a value to nested meshes: mode 4 writes `+0x24`, mode 2 writes `+0x20`, and mode 1 writes bitwise at `+0x1c`. `AbyssEngine::SpriteSystemCreate` at `0x86adc` always writes normals and writes tangent/binormal basis vectors only when `Engine::enableShader` is nonzero. |

These are static Android ARM observations. For many rows, source strings were byte-compared and code paths were checked through disassembly or focused builds. A matching code-body metric alone cannot validate referenced GLSL bytes. In one 18-second emulator startup sample, the `CubeMapping` correction changed observed shader compile failures from 21 to 20 and successful program links from 35 to 36. The captured ARM64 screen still did not establish correct GOF2 rendering. No claim of visual parity, successful device-driver compilation across devices, or complete runtime behavior follows from these reports. Shader-animation smoke results cover a host fixture, not an ARM32 game runtime.

`TextureLightShader::UpdateMeshData` at `0x8dd14` checks the engine field at `+0x32c`: for values at least 2 it uploads the second light's ambient, diffuse and specular vectors; otherwise it uploads zero vectors. The recovered branch order matches ARM, but the method remains non-exact and live lighting is unverified.

`TextureConference::UpdateMeshData` wraps its accumulated 64-bit time only when it is strictly greater than `0xe10`. At the boundary, 3599 maps to 3599, 3600 stays 3600, and 3601 maps to 1. Replacing `>` with `>=` would change the exact-boundary result. The source interface and update method were byte-checked independently of visual/runtime shader behavior.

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

`ARM64_BASIC_SHADER_DISPATCH_2026-10-26.md`, `ARM_GENERIC_SHADER_GLSL_2026-10-28.md`, `ARM_DRAW_FBO_SHADER_GLSL_2026-10-28.md`, `ARM64_TEXTURE_LIGHT_SHADER_2026-10-26.md`, `ARM64_ALPHA_TEST_SHADER_2026-10-26.md`, `ARM64_NO_TEXTURE_SHADERS_2026-10-26.md`, `ARM64_VERTEX_COLOR_SHADER_2026-10-30.md`, `TEXTURE_LIGHT_PLATFORM_ARM_2026-10-30.md` and `TEXTURE_CONFERENCE_ARM_2026-10-30.md`, plus the following reviewed reports: `ARM64_CUBE_NORMAL_MAPPING_SHADER_2026-10-30.md`, `ARM64_CUBEMAPPING_SHADER_LIVE_2026-10-30.md`, `ARM64_SANDBOX_SHADER_2026-10-30.md`, `ARM_DNS_SHADER_RECOVERY_2026-10-28.md`, `ARM_GENERIC_SHADER1_GLSL_2026-10-28.md`, `ARM_GENERIC_SHADER2_GLSL_2026-10-28.md`, `ARM_SHADER_DIRTY_BYTE_ABI_2026-10-28.md`, `ARM_SHADER_RENDER_EFFECT_VTABLE_2026-10-28.md`, `ARM_TEX_ONLY_SHADER_GLSL_2026-10-28.md`, `BUMP_RIM_CUBE_SHADER_NEW_ARM_2026-10-30.md`, `BUMP_RIMCUBE_SHADER_ARM_2026-10-30.md`, `BUMP_SHADER_CLOAK_ARM_2026-10-30.md`, `BUMP_SHADER_MAIN_ARM_2026-10-30.md`, `BUMP_SHADER_PARTICLE_ARM_2026-10-30.md`, `BUMP_SHADER_REFRACT_ARM_2026-10-30.md`, `BUMP_SHADER_VARIANTS_ARM_2026-10-30.md`, `ENGINE_INLINE_SHADER_ARRAYS_ARM_2026-11-03.md`, `ENGINE_SHADER_UPDATE_ARM_2026-11-05.md`, `GREEN_SHADER_ARM_2026-10-30.md`, `MASK_SHADER_CANVAS_ARM_2026-10-30.md`, `PAINTCANVAS_SHADER_ANIM_VALUE_ARM_2026-10-13.md`, `PULSE_SHADER_ARM_2026-10-30.md`, `SIMPLE_REFRACTION_SHADER_ARM_2026-10-30.md`, `SPEC_CUBE_SHADER_SOURCES_ARM_2026-10-30.md`, `SPRITE_CREATE_SHADER_FLAG_ARM_2026-10-16.md`, `TEXTURE_SHADER_PLATFORM_SOURCES_2026-10-30.md`, and `VCAT_SHADER_ARM_2026-10-30.md`.

## Bump mapping and 2D line corrections

For `BumpMapping::Init` at `0x912f4`, the ARM-observed program uses `a_bitangent` (not `a_binormal`) and the bindings `u_WorldMatrix`, `u_lightposmodel`, `s_texture_base` and `s_texture_normal`. The prior reconstruction passed shader filenames where embedded source was expected. `BumpMapping::UpdateMeshData` at `0x913f8` tests its `dirty` byte before clearing it. The embedded source strings were compared with the original library including terminating NULs; this does not establish driver compilation or a bump-mapped live frame.

`NoTexShader::Init` at `0x90654` and `NoTexVtxColorShader::Init` at `0x8dfb8` likewise use embedded programs and observed binding names. `Engine::DrawLine2D` at `0x85e2c` stores its vertex pointer in the ARM32 field at `+0x348`, selects `NoTexShader` with a null mesh, and draws a line or line strip. The previous reconstruction stored the vertex count in that pointer slot and used an uninitialized shader index. The ARM64/native path keeps a full-width pointer in a sidecar while preserving ARM32 field positions. The path was checked against ARM and compiled, but the reports do not establish that it renders correctly in a live scene.

Merged sources: `ARM_BUMP_MAPPING_GLSL_2026-10-28.md` and `ARM_NOTEX_2D_LINE_RECOVERY_2026-10-28.md`. GLSL payloads, binary offsets and package artifacts are omitted.

## EnergyShield and ColorMixAdd interfaces

`EnergyShield::Init` at `0x8a28c` now follows the ARM shader interface: `a_normal` is queried as an attribute and its location feeds vertex-attribute enable/pointer/disable calls. Four previously omitted four-byte layout slots are restored at `+0x40` and `+0x4c`, aligning uniform fields used by `UpdateMeshData`; display dimensions are converted through signed 32-bit integers before floating-point division. Focused ARM comparison reports six of six functions linked-exact after the correction, but does not establish driver compilation or live shield output.

`ColorMixAdd::Init` at `0x921c8` was already linked-exact while the reconstructed program text still used filenames in place of embedded GLSL. The eight queried names and their order were checked against Android ARM references. This is a concrete reminder that code-body equality does not compare the data referenced by relocations. `SetInActive` remains non-exact in instruction shape even though its observed disable calls and behavior match. Runtime shader compilation and rendering were not tested.

Merged sources: `ENERGY_SHIELD_ARM_2026-10-30.md` and `COLOR_MIX_ADD_ARM_2026-10-30.md`. Embedded GLSL, hashes and local report paths are excluded.
