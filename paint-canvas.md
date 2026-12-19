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

## Evidence limits and related entries

Focused source-shape and strict-fuzzy metrics improved for the audited methods, but several remain non-exact. Aggregate corpus metrics do not convey the per-method changes. The reports explicitly leave live region drawing, projection appearance, touch picking, camera switching and full ARM32 shared linking unverified. Host orientation fixtures use fixed dimensions and mocked Engine methods; they do not prove Android surface rotation or device-specific projection output.

## Camera selection handoff

`PaintCanvas::CameraSetCurrent` at `0x7b7ec` forwards the selected camera's first three words as the bit patterns of FOV, near plane and far plane to `SetProjectionMatrix3d` at PLT `0x5fd90`. On ARM32 an explicit bridge reconstructs those floats without changing their bits and tail-calls the typed method. The AArch64 route uses a typed call. `CameraSetPerspective` overloads at `0x7b99e` and `0x7ba1e` pass display width/height and reapply the current camera when the updated camera is active. These are call and argument contracts; live camera switching was not tested.

- [Rendering pipeline](rendering.md)
- [Mesh submission and material flow](mesh-render.md)
- [Shader programs and mesh dispatch](shaders.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`PAINTCANVAS_DRAW_REGION_2D_CALLS_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_COORDINATES_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_CROP_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_IDENTITY_FALLBACK_ARM_2026-11-06.md`, `PAINTCANVAS_RESET_PERS_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_SET_PROJECTION_DEPTH_ARM_2026-11-06.md`, `PAINTCANVAS_TRANSFORM_PICK_ARM_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_ARM32_BRIDGES_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_CAMERA_CREATE_ARM_2026-10-15.md`, `PAINTCANVAS_DISPLAY_SIZE_ARM_2026-11-05.md`, `PAINTCANVAS_MATRIX4_LAYOUT_ARM_2026-10-12.md`, `PAINTCANVAS_MATRIX_CONSTRUCTION_ARM64_2026-10-26.md`, `PAINTCANVAS_ORIENTATION_PROJECTION_ARM64_2026-10-26.md`, `PAINTCANVAS_SET_PROJECTION_CALL_ARM_2026-11-05.md`, `PAINTCANVAS_SCENE_GLES_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_CREATE_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_MESH_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_NAME_LOOKUP_ARM_2026-11-05.md`, `PAINTCANVAS_RELEASE_RESOURCES_ARM64_2026-10-26.md`, `PAINTCANVAS_TEXTURE_LIFECYCLE_ARM64_2026-10-26.md`, `PAINTCANVAS_DESTRUCTOR_ARM64_2026-10-26.md`, `PAINTCANVAS_DRAW_DISPATCH_ARM64_2026-10-26.md` and `PAINTCANVAS_DRAWIMAGE2D_CALLS_ARM64_2026-10-26.md`.
