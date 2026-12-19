**English** · [Русский](ru/paint-canvas.md)

# PaintCanvas transforms, 2D regions and projection

**Abyss Engine · Android 2.0.16 ARMv7 · static ARM evidence**

This entry records the recovered call, coordinate, matrix, projection and picking contracts for selected `PaintCanvas` methods. The evidence comes from ARM disassembly and focused native/ARM builds. It does not establish live rendering or touch behavior on a device.

## 2D region drawing

Two overloads were inspected: the float-angle overload at `0x78818` and the ten-argument cropped-region overload at `0x78538`.

```mermaid
flowchart LR
  A[DrawRegion2D arguments] --> B[Optional RestoreImage2D]
  B --> C[SetTexture slot 0xffffffff]
  C --> D[Build rotation, pivot, position and scale matrices]
  D --> E[SetWorldViewMatrix]
  E --> F[Disable state, MeshDraw, restore state]
```

For the float-angle overload, the complete argument order is `imageID, angle, pivotX, pivotY, x, y, scaleX, scaleY`; after the image identifier, the angle is passed unchanged to `AEMath::Sinf` and `Cosf`. Integer values are converted to float with signed conversions before the pivot-scale arithmetic. The two translation vectors are distinct:

| Matrix role | Translation |
| --- | --- |
| Local pivot | `(-pivotX * scaleX, -pivotY * scaleY)` |
| Screen position | `(x + pivotX * scaleX, y + pivotY * scaleY)` |

The original builds rotation, translation and scale matrices and combines them through `AEMath::operator*`. The confirmed sequence is rotation × local-pivot translation; screen-position translation × that result; then the resulting matrix × a scaled identity. The final matrix is passed to `SetWorldViewMatrix`. The prior reconstruction both swapped translation roles and multiplied the pivot matrix a second time, omitting the intended scale.

The cropped overload writes all twelve position floats for its four vertices; the final float at mesh offset `+44` is explicitly zero. Its matrix products are `rotation * unpivot`, then `position * (rotation * unpivot)`. Source UV calculations retain the original unsigned region dimensions and signed-short conversion of `srcX` in the upper U coordinate.

The call-target report also identifies `RestoreImage2D`, `SetTexture`, `AEMath::Sinf/Cosf`, `glDisable`, `MeshDraw` and `glEnable`. Six signed integer inputs are converted to float with VFP signed conversions. These recovered call sites replace unresolved helper placeholders; the float-angle overload remains non-exact in instruction comparison.

## Screen-position projection and visibility

The matrix overload `PaintCanvas::GetScreenPosition(const Matrix&, Vector&)` at `0x7bfb4` copies the matrix translation to the output, selects the active camera and projects the point. Its boolean result checks camera depth, the horizontal projection divisor, nonnegative Y, `X < screenWidth` and `Y < screenHeight`. In the recovered order, negative X is not rejected and the vertical projection divisor is not checked for zero; NaN/unordered behavior follows the ARM branches. This is the recovered visibility predicate, including its omissions.

The world-vector overload at `0x7bd58` transforms the supplied world point by its matrix, inverse-transforms by the camera when present, and applies the initialized canvas-orientation rotation. That rotation uses the second gravity double multiplied by `1.57079637`, with sign selected by landscape orientation. Its visibility return checks depth, horizontal divisor, X and upper Y; it likewise does not reject zero vertical divisor or negative Y. The two-vector wrapper at `0x7bce8` uses an identity matrix.

A focused host smoke checks selected camera/world transforms, absent camera, depth and horizontal-divisor failures, negative-coordinate behavior and both orientation signs using fixture services. It is not a real camera/render test and does not establish device projection output.

## Projection matrix arithmetic

`PaintCanvas::ResetPersMatrix` at `0x7d0b4` uses the real `i_fov`, `i_zFar` and `i_zNear` globals, signed display-size conversions and `AEMath::Sinf/Cosf`. It writes `-1.0f` (`0xbf800000`) to matrix element 11. For element 14, the far-plane sum and multiplication are performed in double precision; the `near - far` difference is first formed as float and then promoted:

```text
element14 = float(((double(far) + double(far)) * double(near)) / double(float(near - far)))
```

When `Engine::enableShader` is set, the path calls `Engine::SetPerspMatrix`. Otherwise it sets up the GL texture/projection matrices, scales Y by `-1.0f` and calls `glLoadIdentity`.

`PaintCanvas::SetProjectionMatrix3d` at `0x7b808` uses the same precision boundary for element 14; element 10 remains float arithmetic. The evidence distinguishes the float subtraction from subsequent double operations, which matters when reproducing the ARM result.

## Canvas matrix layout

The ARM32 Canvas contains three 16-float matrix blocks at `+0x38`, `+0x78` and `+0xb8`, followed by the 15-float `AEMath::Matrix identityMatrix` at `+0xf8`. Resource and image arrays begin later at `+0x134` and `+0x14c/+0x150`. The first three blocks are not 15-float `AEMath::Matrix` objects; their `m[15]` element is inside the declared field. The `PaintCanvas` constructor invokes the `identityMatrix` member constructor once; the extra constructor-body call found in an earlier AArch64 recovery was a duplicate.

`SetProjOrthoMatrix` at `0x7c9f0` calls `SetProjectionMatrix3d(float,float,float)` through PLT `0x5fd90`. Both it and `ResetPersMatrix` obtain display dimensions through the `Engine*` stored at Canvas `+0x34`, using `GetDisplayWidth` then `GetDisplayHeight`. `ResetPersMatrix` converts these signed integer dimensions before its float calculations.

## Camera creation and orientation

`CameraCreate` at `0x7b6a8` allocates `0x5c` bytes, reads width before height, and constructs the camera with `(8000.0f, 256.0f, 16384.0f, float(width), float(height))`. The camera's 60-byte projection matrix begins at camera `+0x0c`. For a valid index, `CameraGetLocal` at `0x7b7a4` returns this matrix; for an invalid index it returns the Canvas identity matrix at `+0xf8`. `CameraSetLocal` at `0x7b780` assigns the matrix at camera `+0x0c`.

`Initialize` at `0x7e6bc`, `SetGameOrientation` at `0x7e3fc` and `SetProjectionMatrix3d` use the existing Engine dimension/orientation calls and `AEMath::Sinf/Cosf`. The source-backed constants include orthographic `m[10] = -0.05`, orthographic `m[12] = -1`, and perspective `m[11] = -1`. Four screen-orientation branches write rotation matrices; the recovery also restores missing `-1` rotation/translation entries and clears stale translation when switching to landscape. The active camera is refreshed after relevant projection updates.

## Scene-state GLES calls

`BeginBG` at `0x7e1e1`, `Begin3d` at `0x7ce45` and `Begin2d` at `0x7e2a1` set GLES state and matrices. The inspected call sequence includes `glDisable`/`glDepthMask`, `Engine::SetColor`, `glLoadIdentity`, `glScalef`, `glLoadMatrixf`, `glTexEnvi`, `glMatrixMode` and `glMultMatrixf`. ARM veneers route perspective setup to `Engine::SetPerspMatrix` and the final identity reset to `glLoadIdentity`. The recovered targets and order support these call contracts; they are not a live-scene rendering proof.

## Transform lookup and picking

For invalid indices, `PaintCanvas::TransformGetLocal` at `0x7b3f6` and `CameraGetLocal` at `0x7b7d2` call `AEMath::MatrixIdentity` using the shared identity matrix at object offset `+0xf8`.

`TransformGet2DPickedTextureRegion` has a recursive-transform overload at `0x7b424` and an index overload at `0x7b590`. The index form copies the 60-byte world matrix, signed-converts `(x,y,z)`, applies `MatrixInverseTransformVector`, then passes all three transformed coordinates and the original `shift` to recursion. Invalid indices return `(-1.0f,-1.0f)`.

The recursive path applies `((x >> shift) >> shift)` and `((z >> shift) >> shift)` before `MeshIntersect`. On a miss it inverse-transforms the unshifted `(x,y,z)` through each child matrix and recurses with the original `shift`. A complete miss also returns `(-1.0f,-1.0f)`. These sentinels and argument flows are source findings; device picking behavior remains untested.

## Resource lifecycle and draw dispatch

The ARMv7 constructor at `0x77674` creates the line and quad meshes through `AbyssEngine::MeshCreate`; its line-index literal is `0x20000, 1, 0x20003`. The two `PaintCanvas::MeshCreate` overloads and two `SpriteSystemCreate` overloads route to typed engine methods. The sprite-system mesh member is a `Mesh*`, so the material path preserves pointer width on AArch64. Resource-name lookup in `GetMeshResourceId` (`0x78030`) and `GetTextureResourceId` (`0x7807c`) uses `String::Compare(const char*)`.

Mesh material/resource changes use `FindResource` and `MeshChangeMaterialIntern`. `TransformRemoveMesh` (`0x7b178`) resolves a resource and delegates to `TransformRemoveMeshId`; child removal (`0x7b34c`) unlinks the child and refreshes the parent's animation data. This documents the recovered call/ownership flow, not every resource table entry or live scene result.

| Method | Address | Confirmed behavior | Evidence boundary |
| --- | ---: | --- | --- |
| `ReleaseAllResources` | `0x77c84` | Invalidates loaded handles, deletes loaded GL textures, adjusts image/texture-byte and VBO counters, and releases fonts, images, meshes, transforms, cameras, materials and sprite systems. | Host smoke checks exercise the extracted body; live GLES ownership on device is unverified. |
| `Suspend` | `0x7e7c8` | Deletes each loaded texture ID and writes `-1`. | Context-loss lifecycle on device is unverified. |
| `Resume` | `0x7e828` | Recreates textures from saved name and scale, stores the returned ID, then rebinds the selected cube map. | No live GL context restoration was tested. |
| `ReloadTextures` | `0x7e8e4` | Recreates entries whose ID is `-1`. | Texture payloads and rendered output are outside this article. |
| `ChangeCubeTexture` | `0x7c288` | Uses the loaded texture's `isCube` byte before cube binding. | Full frame behavior is not established. |
| `~PaintCanvas` | `0x77a70` | Releases resources, canvas meshes and cube-texture records; array storage is freed without treating unsigned glow colors as pointers. | Local ownership is source-backed; live GLES release is unverified. |

The audited `DrawImage2D` overloads restore the image, bind its texture, set the world/view matrix and submit the quad mesh; overloads with GL state changes disable and restore the relevant state. The original calls include `RestoreImage2D`, `GetWidth`/`GetHeight`, `SetTexture`, `SetWorldViewMatrix`, `MeshDraw`, `glDisable` and `glEnable`. `Begin2d` sets white engine color; `End2d` applies the world/view matrix and draws the quad mesh. The inspected call targets and order are confirmed from ARM code, while visual output is not.

Focused source comparisons, native/AArch64 static builds and extracted 64-bit host smoke checks are documented in the source reports. They do not prove a linked game shared library, APK startup, device rendering or full resource ownership across the game.

## Sprite, mesh and transform resource builders

The audited `SpriteSystemCreate` overloads append the created system to the first empty slot of the canvas array (or append at its end). The material overload stores the created material index in the sprite-system node. `MeshCreate` has separate dynamic and resource overloads: the dynamic overload forwards the original vertex count, triangle count and mesh type; the material overload binds the created material to `Mesh+0x30`.

The resource mesh overload at `0x79d5c` caches its handle at resource offset `+0x08`, creates the payload material and loads the file through the typed engine loader. On VBO-capable engines it sets the native VBO flag and calls `MeshConvertToVBO`. Cached meshes are cloned only for an animation transform or explicit `forceClone`; output and cache fields are written after successful creation. The native `materialIndex <= materials.count` check is retained as an observed condition, not presented as a recommended bounds-check pattern. See [AEM and AEI resource loaders](asset-loaders.md) for format and copy semantics.

`TransformCreate(resId, out)` (`0x7af64`) preserves resource hierarchy by attaching each created mesh to `Transform::meshes` and recursively attaching child transforms to `Transform::children`. The no-resource overload allocates a transform and appends it to the canvas array. These relationships are confirmed by the Android body and host/source inspection; live scene rendering and GPU behavior are not established. The associated focused ARM source-shape metrics are not byte-match claims.

Sources: `GOF2_AEM_AEI_NATIVE_LOADER_SPEC.md`, `gof2_aem_mesh_loader_vbo_audit_20260825_ru.md`, `gof2_paintcanvas_particle_resource_builder_audit_20260825_ru.md` and `gof2_paintcanvas_resource_mesh_clone_audit_20260826_ru.md`.

## Scene traversal, sprites and render state

`DrawTransform(Transform*, const Matrix&, Matrix&)` at `0x798e4` returns for a null or invisible transform. Otherwise it composes parent and local world matrices, includes the rotation matrix when keyframes exist, and submits each mesh with the combined world matrix, incoming view matrix, transform ID and local UV matrix. Children are frustum-tested against the combined parent transform when a current camera is valid; rejected children and children with no valid camera increment `culledCount`. The indexed wrapper owns the parent-level culling gate.

`DrawMesh(Mesh*, Matrix&, Matrix&, unsigned, Matrix&)` at `0x7e978` composes animation position, pivot, rotation and inverse pivot, transforms mesh bounds for frustum testing, and either draws a visible material-less mesh immediately or queues a material-backed mesh. Animated child meshes are visited in reverse order. The immediate path uses `view * world` as world-view while retaining `world` as model, sets the UV matrix, draws, then resets UV. The host fixture exercises selected branches with reduced affine matrices and stub rendering; arbitrary 3D math and ARM32 runtime are not proven by it.

The three `DrawSpriteSystem` overloads preserve distinct source behavior. The index-only form at `0x7aa70` draws with identity matrices when no camera is selected; otherwise it inverts the camera matrix and, in the initialized orientation branch, composes a gravity-derived rotation with angle scale `1.57079637` and a landscape-dependent sign. The one-matrix overload at `0x7ac20` rotates by the second gravity value times `1.57079637`, flips sign unless `gameOrientation == 1`, then inverts the composed input. The two-matrix overload at `0x7adb0` uses `-1.57079637`, converts the angle to integer before `Sinf`/`Cosf`, and applies the rotation to both matrices before dispatch. That truncation is an observed difference, not a smoothed float rotation. `ParticleSystemSprite::render` calls the two-matrix overload. Fixtures simplify matrix products and do not establish device GL output.

| Method | Address | Source-backed contract |
| --- | ---: | --- |
| `SetBlendMode` | `0x7cb48`–`0x7cb49` | Uses `Engine::enableShader` to select shader/fixed-function handling; engine light calls and GLES blend, depth-write, alpha-test and texture-combine state vary by mode. Inspected targets include `glTexEnvi`, `glDisable`, `glEnable`, `glBlendFunc`, `glDepthMask` and `glAlphaFunc`. |
| `ClearBuffer` | `0x7ca84` | Enables depth testing and writes, then clears color and depth through `Engine::ClearBuffer`. |
| `ClearDepth` | `0x7caa6` | Calls `glClear(0x100)` for depth only. |
| `EnableClip` | `0x7cab0` | Enables scissor testing; orientation 0 maps `(y,x,h,w)`, orientation 2 maps `(x, GetHeight()-(y+h), w, h)`. Other orientation branches have separate transforms. |
| `DisableClip` | `0x7cb36` | Disables scissor test with `glDisable(0x0c11)`. |
| `FillRectangle` | `0x79289` | Sets world/view matrix, enables the expected engine state, and submits the mesh. |
| `StopDraw2FBO` | `0x7d08e` | Calls `DeactivateRender2TextureFBO`, `SetBlendMode(0)`, `DoPostEffect`, then tail-branches to `ActivateViewBuffer`. |
| `End3d` | `0x7d53c` | Shuts down the scene pass through fog/light/material modes, shader toggles, glow capture/restoration, refraction and final glow work. Exact GPU output remains unverified. |
| `FogSetParameter` | `0x7cf28`–`0x7d068` | Branches on `Engine::enableShader`; normalizes packed color bytes by 255. Fixed-function fog sends four high-to-low channels; shader fog writes start/end at Engine `+0x3e8/+0x3ec` and three high-to-low channels at `+0x3f0` (low byte unused). |

Resource-name lookup with a 16-bit mesh resource ID calls `String::Compare(const char*)` at `0x77fdc`; `MeshChangeResourceMaterial` and `MeshChangeMaterial` tail-branch to `MeshChangeMaterialIntern` through the observed veneer. The material path retains the original external call shape to preserve linked-exact membership. `GetGravValue` (`0x7e7bc`) and `GetAccelValue` (`0x7e7c2`) forward through the Engine pointer at Canvas `+0x34`; both return the Engine-provided `double*`, inferred from the target and preserved return register. `ReleaseSpriteSystemResource` (`0x7c7f4`) bounds-checks the slot then delegates to `SpriteSystemRelease`, which frees CPU arrays and mesh, deletes the system and clears its slot; the mesh-release stub in the host fixture means mesh ownership there remains untested.

The mesh triangle-count paths at `0x7a5cc`, `0x7a5f2` and `0x7b690` use `indexCount / 3` and recursively include animation meshes and child transforms; null inputs and invalid indexed transforms contribute zero. Cyclic malformed graphs were not tested. Sprite UV/RGBA wrappers check system and sprite bounds, plus the 16-bit sprite sub-index where applicable, then call the typed helpers without changing float argument order.

These records establish selected ARM call targets, branch conditions and data flow. Static builds, normalized instruction matches and host smokes are not equivalent to a working game library, original ARM runtime or visible render result.

## Evidence limits and related entries

Focused source-shape and strict-fuzzy metrics improved for the audited methods, but several remain non-exact. Aggregate corpus metrics do not convey the per-method changes. The reports explicitly leave live region drawing, projection appearance, touch picking, camera switching and full ARM32 shared linking unverified. Host orientation fixtures use fixed dimensions and mocked Engine methods; they do not prove Android surface rotation or device-specific projection output.

## Camera selection handoff

`PaintCanvas::CameraSetCurrent` at `0x7b7ec` forwards the selected camera's first three words as the bit patterns of FOV, near plane and far plane to `SetProjectionMatrix3d` at PLT `0x5fd90`. On ARM32 an explicit bridge reconstructs those floats without changing their bits and tail-calls the typed method. The AArch64 route uses a typed call. `CameraSetPerspective` overloads at `0x7b99e` and `0x7ba1e` pass display width/height and reapply the current camera when the updated camera is active. These are call and argument contracts; live camera switching was not tested.

- [Rendering pipeline](rendering.md)
- [Mesh submission and material flow](mesh-render.md)
- [Shader programs and mesh dispatch](shaders.md)
- [Class and function catalog](catalog.md)

Additional projection notes: `GET_SCREEN_POSITION_MATRIX_ARM_2026-10-13.md` and `GET_SCREEN_POSITION_WORLD_ARM_2026-10-13.md`.

## Merged research notes

`PAINTCANVAS_DRAW_REGION_2D_CALLS_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_COORDINATES_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_CROP_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_IDENTITY_FALLBACK_ARM_2026-11-06.md`, `PAINTCANVAS_RESET_PERS_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_SET_PROJECTION_DEPTH_ARM_2026-11-06.md`, `PAINTCANVAS_TRANSFORM_PICK_ARM_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_ARM32_BRIDGES_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_CAMERA_CREATE_ARM_2026-10-15.md`, `PAINTCANVAS_DISPLAY_SIZE_ARM_2026-11-05.md`, `PAINTCANVAS_MATRIX4_LAYOUT_ARM_2026-10-12.md`, `PAINTCANVAS_MATRIX_CONSTRUCTION_ARM64_2026-10-26.md`, `PAINTCANVAS_ORIENTATION_PROJECTION_ARM64_2026-10-26.md`, `PAINTCANVAS_SET_PROJECTION_CALL_ARM_2026-11-05.md`, `PAINTCANVAS_SCENE_GLES_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_CREATE_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_MESH_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_NAME_LOOKUP_ARM_2026-11-05.md`, `PAINTCANVAS_RELEASE_RESOURCES_ARM64_2026-10-26.md`, `PAINTCANVAS_TEXTURE_LIFECYCLE_ARM64_2026-10-26.md`, `PAINTCANVAS_DESTRUCTOR_ARM64_2026-10-26.md`, `PAINTCANVAS_DRAW_DISPATCH_ARM64_2026-10-26.md`, `PAINTCANVAS_DRAWIMAGE2D_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_BLEND_GLES_ARM64_2026-10-26.md`, `PAINTCANVAS_BLEND_MODE_ARM64_2026-10-26.md`, `PAINTCANVAS_CLEAR_CLIP_ARM64_2026-10-26.md`, `PAINTCANVAS_END3D_ARM64_2026-10-26.md`, `PAINTCANVAS_FILLRECT_CALL_TARGETS_2026-10-26.md`, `PAINTCANVAS_FOG_PARAMETER_ARM_2026-10-19.md`, `PAINTCANVAS_MESH_DRAW_ARM_2026-10-13.md`, `PAINTCANVAS_NAME_MATERIAL_ARM_2026-11-05.md`, `PAINTCANVAS_RECURSIVE_DRAW_TRANSFORM_ARM_2026-10-13.md`, `PAINTCANVAS_REGION_TRANSFORM_ARM_2026-10-12.md`, `PAINTCANVAS_SENSOR_FORWARD_ARM_2026-11-05.md`, `PAINTCANVAS_SPRITE_CALLS_ARM_2026-10-16.md`, `PAINTCANVAS_SPRITE_DRAW_CAMERA_ARM_2026-10-13.md`, `PAINTCANVAS_SPRITE_DRAW_ONE_MATRIX_ARM_2026-10-13.md`, `PAINTCANVAS_SPRITE_DRAW_TWO_MATRIX_ARM_2026-10-13.md`, `PAINTCANVAS_SPRITE_RELEASE_ARM_2026-10-13.md`, `PAINTCANVAS_STOP_FBO_CALL_ARM_2026-10-15.md` and `PAINTCANVAS_TRI_COUNT_ARM_2026-10-13.md`.
