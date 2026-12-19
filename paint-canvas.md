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

## Transform lookup and picking

For invalid indices, `PaintCanvas::TransformGetLocal` at `0x7b3f6` and `CameraGetLocal` at `0x7b7d2` call `AEMath::MatrixIdentity` using the shared identity matrix at object offset `+0xf8`.

`TransformGet2DPickedTextureRegion` has a recursive-transform overload at `0x7b424` and an index overload at `0x7b590`. The index form copies the 60-byte world matrix, signed-converts `(x,y,z)`, applies `MatrixInverseTransformVector`, then passes all three transformed coordinates and the original `shift` to recursion. Invalid indices return `(-1.0f,-1.0f)`.

The recursive path applies `((x >> shift) >> shift)` and `((z >> shift) >> shift)` before `MeshIntersect`. On a miss it inverse-transforms the unshifted `(x,y,z)` through each child matrix and recurses with the original `shift`. A complete miss also returns `(-1.0f,-1.0f)`. These sentinels and argument flows are source findings; device picking behavior remains untested.

## Evidence limits and related entries

Focused source-shape and strict-fuzzy metrics improved for the audited methods, but several remain non-exact. Aggregate corpus metrics do not convey the per-method changes. The reports explicitly leave live region drawing, projection appearance, touch picking and full ARM32 shared linking unverified.

## Camera selection handoff

`PaintCanvas::CameraSetCurrent` at `0x7b7ec` forwards the selected camera's first three words as the bit patterns of FOV, near plane and far plane to `SetProjectionMatrix3d` at PLT `0x5fd90`. On ARM32 an explicit bridge reconstructs those floats without changing their bits and tail-calls the typed method. The AArch64 route uses a typed call. `CameraSetPerspective` overloads at `0x7b99e` and `0x7ba1e` pass display width/height and reapply the current camera when the updated camera is active. These are call and argument contracts; live camera switching was not tested.

- [Rendering pipeline](rendering.md)
- [Mesh submission and material flow](mesh-render.md)
- [Shader programs and mesh dispatch](shaders.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`PAINTCANVAS_DRAW_REGION_2D_CALLS_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_COORDINATES_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_CROP_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_IDENTITY_FALLBACK_ARM_2026-11-06.md`, `PAINTCANVAS_RESET_PERS_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_SET_PROJECTION_DEPTH_ARM_2026-11-06.md`, and `PAINTCANVAS_TRANSFORM_PICK_ARM_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_ARM32_BRIDGES_2026-11-06.md` and `PAINTCANVAS_CAMERA_FONT_CALLS_ARM64_2026-10-26.md`..
