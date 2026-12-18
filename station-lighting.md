**English** · [Русский](ru/station-lighting.md)

# StarSystem lighting and station surface response

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Lighting evidence**

The native exterior uses a sun-following light direction, ambient contribution, specular response and environment reflection. The cited Android flight shader path does not show a station shadow-map pass or station-occlusion sample. This matters when interpreting a bright or dim region on a station model: dark-side appearance alone is not evidence that the game computes station shadows.

## Recovered light setup

| Property | ARM evidence | Recovered value/behavior |
| --- | --- | --- |
| Primary light direction | `StarSystem::initLight`, `0x134990–0x13499e` | Follows the sun direction. |
| Secondary light | `0x134ad8` | Light `0x4001` receives direction `(0,0,-1)`. |
| Material shininess | `0x134986`, literal at `0x134cd0` | `20.0f`. |
| Global scene ambient alpha | `Engine::LightSetGlobalSceneColorAmbient` at `0x85830` | Alpha word `0x3f800000`, interpreted as float `1.0f`. |

A previous reconstruction used shininess `0.7f` and secondary direction `(0,0,+1)`. The later ARM review records both as mismatches. The shader material uses diffuse, normal/specular and cubemap inputs, adding ambient, specular and environment reflection to direct lighting.

The scene ambient setter was tested through a continuous Pan fixture at the boundary after orbit planets and engine light setup. A bounded GLES1 compatibility service checked call arguments on Windows SwiftShader and Android ARMv7/Adreno at `-O0/-O2`. This did not exercise the shader-enabled branch or establish all lighting setters.

## Station shadows

The cited `MGame::OnRender3D` Android path at `0x180dcc` draws the background and ordinary scene. The reviewed exterior shader path samples diffuse, normal/specular and cubemap textures. Neither path contains a station shadow-map pass or station-occlusion sample in the report. The dark side can still receive ambient and fill light. Named shadow resources in the original ELF were attributed to hangars and bars.

This finding has a defined scope: absence in the reviewed paths, not proof that no other build or scene can use another shadow technique.

## Verification limits

`StarSystem::initLight` remains nonexact in the cited comparison at 82.8% source-shape and 49.7% strict fuzzy. Those scores are independent of the direct literal checks. The lighting review does not confirm every shader variant, every station material, a complete scene render or an end-to-end live frame.

## Related entries

- [StarSystem orbit and lighting](starsystem.md)
- [Mesh submission and material flow](mesh-render.md)
- [Rendering pipeline](rendering.md)
- [Open-space camera and station data](open-space.md)

## Source note

Lighting findings from `STARSYSTEM_ORBIT_GEOMETRY_ARM_2026-11-30.md` and the ambient setter findings in `ENGINE_SCENE_AMBIENT_ARM_2026-10-20.md`.
