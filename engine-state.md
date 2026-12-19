**English** · [Русский](ru/engine-state.md)　 /　 [Home](README.md)

# Engine state defaults and matrix calls

**Abyss Engine · Android 2.0.16 ARMv7 · `Engine`**

This entry records selected constructor values and fixed-function/render-state call contracts recovered from Android ARM instructions. It does not claim that every field or the live rendered result is understood.

## Constructor defaults

`Engine::Engine()` at `0x83eec–0x840be` initializes selected fields used by post-effects, fog and statistics. The temporary vector at `+0x3cc` is `(0.5f, 0.0f, 0.3f)`. The float at `+0xcc` has bit pattern `0x3f333333` (`0.7f`). Fog minimum at `+0x3e8` is zero and maximum at `+0x3ec` is `50000.0f` (`0x47435000`).

The constructor clears the statistics state at `+0x4a4` and stores halfword `0x0100` starting at `+0xfd`. In little-endian layout this yields bytes `+0xfd=0`, `+0xfe=1`, `+0xff=0`; interpreting the field as an aligned 16-bit value at `+0xfd` would shift the meaning. Other complete light, effect, viewport, eye-position and accelerometer/gravimeter groups are cleared, with ARM offset assertions for selected fields. These facts cover observed stores, not every constructor field or their complete gameplay semantics.

## Light reset and legacy capability gate

`Engine::ResetLightParam` at `0x84348` writes material diffuse `(0.8,0.8,0.8,1)`, ambient `(0.2,0.2,0.2,1)`, specular `(0,0,0,1)` and shininess zero. Primary diffuse/specular light are `(1,1,1,1)`; primary ambient and several adjacent RGBA slots are `(0,0,0,1)`. It also initializes selected scene-ambient and shader-side vectors. Some unnamed slots are directly observed but retain no invented semantic field names. In the non-shader route, fixed-function GL setters run after the stores.

`Engine::GlEnable` at `0x84df0–0x84e0a` in the legacy non-shader path shifts the requested capability right by 20 and returns when the result exceeds `0x10`. It maps `0x1000000` to GL alpha-test capability `0xbc0` before calling `glEnable`/`glDisable`. This range gate prevents internal shader-state values from being forwarded as OpenGL capabilities. The shader-state bit mapping is unchanged.

## Projection and world-view multiplication

`Engine::SetOrthoMatrix` at `0x854e8` calls `AbyssEngine::esMatrixMultiply` at `0x855a8` with `(output projection, copied view, input projection)`. `Engine::SetWorldViewMatrix` at `0x853b0` calls it at `0x8542c` with `(output world-view-projection, local world-view, input projection)`; the callee is at `0x84618`.

```mermaid
flowchart LR
  V[View matrix] --> M[esMatrixMultiply]
  P[Projection matrix] --> M
  M --> O[Projection or world-view-projection output]
  F[Legacy capability request] --> G[GlEnable range gate]
  G -->|mapped GL capability| GL[glEnable / glDisable]
  G -->|internal shader-state value| R[Return without GL call]
```

The recovered C++ uses the namespaced `ESMatrix` signature and ARM-confirmed argument order. A host test with noncommutative matrices checked operand order and in-place output at `-O0` and `-O2`. This is a focused host test, not a live GL projection or visual rendering test. The cited constructor, light and legacy-capability checks also remained non-exact in machine-code shape.

Merged sources: `ENGINE_CONSTRUCTOR_DEFAULTS_ARM_2026-11-03.md`, `ENGINE_RESET_LIGHT_PARAM_ARM_2026-11-03.md`, `ENGINE_PROJECTION_MATRIX_CALL_ARM64_2026-10-25.md` and `ENGINE_GL_ENABLE_LEGACY_CAP_GATE_ARM_2026-10-31.md`.

## Full-screen quad UV row order in the Kirito variant

A Kirito ARMv7 validation report identifies `Engine::DrawQuad` loading the fullscreen quad's two vertical UV rows from separate read-only tables near `0x81900` and `0x81910`. This records row order and call evidence only; it does not reproduce the table payload or claim that this variant is byte-identical to Android 2.0.16.

## Related entries

- [Rendering pipeline](rendering.md)
- [Shader programs](shaders.md)
- [Native ABI](native-abi.md)
- [Evidence guide](evidence.md)
