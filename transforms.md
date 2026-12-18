**English** · [Русский](ru/transforms.md)

# Transforms, geometry and animation

**Abyss Engine · Android ARMv7 · Source-backed behavior**

The recovered scene path combines local matrices, geometry-facing helpers, animated bounds and camera-facing draw dispatch. The entries below keep these contracts distinct so that evidence for one method is not mistaken for proof of the complete 3D renderer.

```mermaid
flowchart TD
  A[AEGeometry setters] -->|local matrix| T[Transform]
  T -->|animation and bounds update| B[Mesh and child bounds]
  T -->|visible transform| P[PaintCanvas::DrawTransform]
  P -->|camera/frustum and world matrix| R[Recursive transform draw]
```

## Geometry operations

| Method | Android ARM address | Recovered contract | Verification boundary |
| --- | --- | --- | --- |
| `AEGeometry::setDirection` | `0xa4688` | Forms right from `cross(up, direction)`, then new up from `cross(direction, right)`. Stores axes by matrix column and reapplies geometry scale. | Source and host fixture check orientation, scale and preserved translation. No live ARM32/GL test. |
| `AEGeometry::setRotation` | `0xa4784` | Reads local transform twice and invokes `MatrixSetRotation` with the supplied rotation order. | Call destinations link; formula itself was not changed in that work. |
| `AEGeometry::setScaling` | `0xa4800` | Reads local matrix and applies the three scale components. | Typed call contract checked. |
| `AEGeometry::rotate` | `0xa4880` | Uses the same local-transform and rotation-matrix helper sequence, then updates rotation state. | Call-contract coverage, not a separate numeric formula proof. |
| `AEGeometry::translate` | `0xa492c` | Adds `x`, `y`, `z` to translation entries `m[3]`, `m[7]`, `m[11]`, then writes the matrix back. | ARM arguments and host fixture cover unequal coordinates. |

For `setDirection`, the stored basis is `right` in `m[0,4,8]`, new up in `m[1,5,9]`, and direction in `m[2,6,10]`. This column layout preserves translation at `m[3]`, `m[7]` and `m[11]`. The reported fix corrected reversed cross-product operands and an earlier consecutive write that overwrote translation.

## AEGeometry canvas calls and position contract

The Android 2.0.16 ARM bodies route geometry operations through the `PaintCanvas` transform API. The observed calls constrain the object/index arguments without proving the guessed decompiler return types or the full transform subsystem.

| Method | ARM address | Observed contract |
| --- | ---: | --- |
| Canvas-only `AEGeometry` constructor | `0xa4468` | Creates `baseTransform` through `PaintCanvas::TransformCreate`. |
| Mesh `AEGeometry` constructor | `0xa4398` | Creates the base transform, creates and attaches the mesh, then reads the reference matrix from that created transform. |
| `setMatrix` | `0xa4624` | Passes the current transform and supplied matrix to `TransformSetLocal`. |
| `setPosition(x,y,z)` | `0xa4640` | Reads the current local matrix and calls `MatrixSetTranslation` with the three supplied components; it does not call `TransformSetLocal`. The `Vector` overload delegates to this method. |
| `getPosition` | `0xa4592` | Reads the local matrix from the canvas at geometry offset `+0x2c` and transform index `+0x0c`. |
| `getParentPosition` | `0xa4572` | Uses `altTransform` unless its value is `0xffffffff`; otherwise it uses the current transform, then obtains the local matrix. |
| `addChild` | `0xa453a` | Passes the geometry transform and child to `TransformAddChild`. |

The constructor's reference matrix comes from its newly created base transform, not transform index zero. These contracts are supported by original ARM call sites and recording host fixtures. They do not prove numerical correctness of every `PaintCanvas` transform implementation or live GL output.

## LOD selection and transform-time transfer

`AEGeometry::updateLod(Vector const&, float)` at `0xa4d80–0xa4f82` copies the current transform's 60-byte matrix. For position it selects `altTransform` when valid, otherwise the current handle, then stores `MatrixGetPosition(...) − camPos` in `cameraDelta`. It compares squared distance against `lastVisibleDistSq`; the invisible path sets `currentLod = -1` before any transform lookup.

The active transform's `currentTime` at `+0x110` determines the detail factor: `0.5` through `0.33`, `0.75` through `0.66`, and `1.0` above `0.66`. The second comparison uses ARM `HI`; consequently NaN follows the branch that is not `<= 0.33`.

When a different LOD handle is selected, the method writes the saved matrix to that target handle, updates `transform`, transfers saved animation time to the chosen and base transforms, updates `currentLod` and `referenceMatrix`, then notifies the optional merger. If no child threshold selects a LOD, it writes the saved matrix to `baseTransform`, restores that handle and LOD zero, and notifies the merger; this fallback does not reset animation time. The exact allocation and merger implementations are outside these method contracts.

A focused host fixture records transform/canvas calls and checks alternate/fallback handles, the signed camera delta, threshold boundaries, NaN, visibility culling, selected matrix destination, animation-time transfer and merger notification. It does not exercise live ARM32 animation or rendering. `updateLod` is not linked-exact or byte-exact in the cited comparison; matching call destinations and logic boundaries do not establish end-to-end equivalence.

Sources: `AEGEOMETRY_CANVAS_CALLS_ARM_2026-10-16.md`, `AEGEOMETRY_CTOR_LOD_CALLS_ARM_2026-10-16.md`, `AEGEOMETRY_SET_POSITION_ARM_2026-10-16.md` and `AEGEOMETRY_UPDATE_LOD_ARM_2026-10-16.md`.

## Transform animation and bounds

`Transform::SetAnimationState` at `0x74c3c` clears animation for mode 0. Mode 3 enables animation and copies `rangeStart` into `currentTime`. Other modes store the requested state at offset `+0x58`.

`Transform::Update` at `0x74cc8` advances animation time, clamps or wraps it, calls `InternUpdate`, and can rebuild bounds from animated mesh and child spheres. In looping mode 2, the ARM body calls a signed 64-bit division/remainder helper and adds the remainder to `rangeStart`. A zero `rangeEnd` bypasses division. Animated mesh bounds are updated before their center is rotated by the local rotation matrix. Child bounds follow the same update, rotate and merge sequence.

The reconstructed code retains a null-mesh guard even though the original null branch appears to dereference it. The report calls this a deliberate runtime guard. `Update` is not linked-exact or byte-exact. Its source-shape score was 93.2%, while strict fuzzy was 37.7%, illustrating that metrics can move differently.

## Camera draw dispatch

The `PaintCanvas::DrawTransform(index, viewMatrix)` wrapper at `0x796a0` rejects an invalid index or a transform with its visibility byte clear at `+0xec`. It begins with identity matrices. With a camera, it performs the frustum check, builds or selects the view/world matrix according to camera initialization and orientation, updates eye position, then calls the typed recursive transform draw. Without a current camera, it dispatches using identity matrices.

A host smoke covered guards, selected matrix cases, culling and draw argument order. Its matrix fixture is simplified and nested drawing is stubbed. Arbitrary 3D composition, recursive rendering of real assets and ARM32 device behavior remain unverified.

## Related entries

- [Rendering pipeline](rendering.md)
- [AERandom](aerandom.md)
- [Class and function catalog](catalog.md)
- [Evidence guide](evidence.md)

## Merged research notes

`ABYSSENGINE_TRANSFORM_SOURCE_SHAPE_2026-09-29.md`, the `AEGEOMETRY_*_ARM_2026-10-16.md` operation notes and the four AEGeometry canvas/LOD reports summarized above, and `PAINTCANVAS_DRAW_TRANSFORM_ARM_2026-10-13.md` in the native research corpus.

## ARM32 vibration and frustum ABI

`ApplicationManager::VibrateSupported` at `0x822bc` loads the engine at offset `+0xa8` and reaches `Engine::HasVibration` through the ARM/Thumb veneer. It returns that capability as a boolean; an earlier reconstruction used a void declaration and a nonexistent `Engine::VibrateSupported` target. `Transform::InCameraVF` at `0x77538–0x7758c` calls the four-argument `CameraIsSphereinViewFrustum(const Vector&, float, Matrix*, Camera*)`; the ARM32 call passes a null matrix pointer. The evidence corrects names and ABI arguments, but the focused methods are not exact and device behavior was not tested. The inventory of undefined object symbols is a candidate list, not a linker-failure count; external libraries and discarded code contribute.
