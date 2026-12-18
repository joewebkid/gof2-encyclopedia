**English** · [Русский](ru/post-effects.md)

# Bloom, glow and blur post-effects

**Galaxy on Fire 2 HD · Android 2.0.16 ARM · `BloomShader`, `GlowPPShader`, `BlurShader`**

This entry consolidates the audited off-screen effect paths. It records selected state, projection and render-target contracts without reproducing embedded shader source or assets. Addresses and object offsets refer to the cited Android build.

## Shared first-render and projection state

Both overloads of `BloomShader::RenderEffect` (`0x89820`, `0x89cd8`) read the global `AbyssEngine::firstRender`, whose initial byte is `1`, then clear it, call `InternalInit`, and clear `fboBlack` before using four Bloom FBOs. They read `Engine::switchBloom` (initial value `3`) and write `-0.05f` to `Engine::projMatrix[10]` at engine offset `0x3ac`. In mode 3, the final texture is `fboBlurV` at Bloom object offset `0x6c`.

`GlowPPShader::RenderEffect` at `0x8d120` has a separate `firstRenderGlow` byte, also initially `1`; it initializes its targets once and uses `Engine::switchGlow` (initial value `3`). Its projection coefficient at `projMatrix[10]` is likewise `-0.05f`.

These are observed initial data and method branches. Other switch values have not all been validated in a running scene.

## Glow render targets and modes

The ARM layout places GlowPPShader's copy, horizontal blur, vertical blur and black targets at offsets `0x3c`, `0x58`, `0x74` and `0xa0`. Its two mesh attributes are at `0x90` and `0x98`.

| `switchGlow` mode | Observed input composition |
| ---: | --- |
| 0 | Source, copy and black textures. |
| 1 | Copy and black textures. |
| 2 | Vertical-blur and black textures. |
| 3 | Source and vertical-blur textures. |

`GlowPPShader::Init` loads embedded program sources and queries the original attribute and uniform names. `GlowShader::Init` at `0x91fc4` is a separate, simpler program with position, texture-coordinate, transform and texture bindings. Its verified source identity and interface do not prove that the effect renders correctly on a device.

## Blur projection and matrix

`BlurShader::Init` at `0x8a68c` uses embedded Android program sources and the recovered bindings for position, texture coordinates, world transform, base texture, texel size, radial origin, blur strength and radial brightness. The constructor stores its two strength values at offsets `0x58` and `0x5c`; the original `UpdateMeshData` sends radial-origin values `0.5f` and `0.3f`.

The long `BlurShader::RenderEffect` overload at `0x8a7a8` clears all 16 projection floats at engine offsets `0x384–0x3c0`, then sets `projMatrix[10]` to `-0.05f`. The ARM-observed local world matrix has **15 floats**:

`[1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 1, 1, 1]`

This is the recovered `Matrix` layout, not a 16-float matrix with an extra homogeneous element. The current `SetWorldViewMatrix` path reads the first 12 entries; a visible effect from the last three corrected values has not been demonstrated. Display dimensions are converted to signed integers before floating-point division in the Android path.

## Evidence and limits

| Evidence | What it establishes | What remains open |
| --- | --- | --- |
| ARM disassembly, global initial bytes and class field accesses | First-render gates, selected mode branches, FBO layout, projection coefficient and matrix stores. | All combinations of switches and render state in a live game. |
| Embedded source identity and standalone stage validation | Recovered program strings match the Android binary and pass GLSL syntax checks. | Driver compilation, texture contents, sampling behavior and GPU output. |
| Native/AArch64 builds and ARMv7 checks | The reviewed implementation compiles for the checked targets. | Full semantic equivalence of long `RenderEffect` bodies. |
| Confirmed foreground device observation | A test build reached GOF2 foreground but displayed an almost black screen with a small `BUY` fragment; a later startup/material load crashed. | Correct Bloom/Glow/Blur image and the exact bad material record; the observation does not isolate a post-effect defect. |

The long Blur and Bloom render methods remain nonexact, and their full GL-state behavior is not established by source-shape metrics. A dark frame or a successful standalone shader validation is not treated as proof of correct post-processing.

## Related entries

- [Shader programs and mesh dispatch](shaders.md)
- [Mesh submission and material flow](mesh-render.md)
- [Rendering pipeline](rendering.md)
- [Station lighting](station-lighting.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`ARM_BLOOM_FIRST_RENDER_AND_MODE_2026-10-28.md`, `ARM_BLUR_PROJECTION_2026-10-28.md`, `ARM_BLUR_SHADER_INIT_ABI_2026-10-26.md`, `ARM_GLOW_PP_SHADER_RECOVERY_2026-10-28.md`, `BLUR_PLATFORM_AND_DIMENSIONS_ARM_2026-10-30.md`, `BLUR_RENDEREFFECT_MATRIX_ARM_2026-10-30.md`, and `GLOW_SHADER_ARM_2026-10-30.md`. The separate main-menu/startup findings in `ARM_BLOOM_MENU_STARTUP_RECOVERY_2026-10-28.md` remain pending review.
