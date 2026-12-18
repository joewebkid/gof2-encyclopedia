**English** · [Русский](ru/bounding-volumes.md)

# Bounding volumes: layout, collision dispatch and projection

**Abyss Engine · Android 2.0.16 · ARMv7**

The collision-volume family combines a five-slot virtual interface, child-volume traversal, sphere and box geometry, Level-record construction, and a separate camera-frustum gate. These paths share vector fields and ARM ABI details, but their host fixtures and instruction-shape matches do not establish complete in-game collision or culling behavior.

```mermaid
flowchart TD
  L[Level collision record] --> K{shape kind}
  K -->|box| A[scale size vector × 1.2; construct BoundingAAB]
  K -->|sphere| S[scale radius vector × 0.6; construct BoundingSphere]
  A --> V[BoundingVolume virtual interface]
  S --> V
  V --> C[child update / collide traversal]
  V --> P[normal, surface and aggregate projection]
  P --> F[optional camera-frustum test gated by Engine::vfc]
```

## Base layout and virtual ABI

`BoundingVolume` stores its center vector at `+0x08` and extents vector at `+0x14` (`+20` decimal). The original ARM32 vtables are `BoundingVolume` at `0x20dd8c`, `BoundingSphere` at `0x20de68` and `BoundingAAB` at `0x20d834`; each is 28 bytes: two header words followed by five method slots in this order:

| Slot | Method |
| ---: | --- |
| 0 | `getCollisionNormal` |
| 1 | `update` |
| 2 | `collide` |
| 3 | `outerCollide` |
| 4 | `projectCollisionOnSurface` |

The base projection method is pure virtual. The original exports complete/base destructor aliases but no deleting-destructor slot; the base destructor is nonvirtual. This layout is an ARM32 ABI fact, not a recommendation to change class virtual semantics on another platform.

### Child traversal and ownership

`BoundingVolume::update(float,float,float)` at `0x11f7e4` visits children through virtual slot `+4`, then reloads the child array and count after each call. It assigns the new center into the three floats beginning at `+0x08` through `Vector::operator=`. `collide(float,float,float)` at `0x11f870` ignores its incoming coordinates and sends this volume's center to each child's `collide` slot at `+8`; after a child returns false, it reloads the array and count before advancing. A child that mutates its parent's array can therefore affect the subsequent traversal.

`BoundingVolume::~BoundingVolume` at `0x11f718` releases a present child array through `ArrayReleaseClasses<BoundingVolume*>`, then destroys and deletes the array object and clears the child pointer. The original `ArrayReleaseClasses` helper body is at `0xdc8bc–0xdc90a`; it deletes non-null entries up to the array capacity and releases its storage. Because the base destructor is nonvirtual, deletion through a base pointer does not dispatch a derived destructor; this matches the recovered ABI, while nested derived-volume destruction remains a host-language ownership concern and has not been exercised on an Android device.

## Projection and collision geometry

`getProjectionVector(point)` at `0x11f788–0x11f7d2` forms the vector from the volume center to the point, normalizes it, then assigns that result to the returned `Vector`. The ARM body passes the center fields at `+0x08` directly to vector subtraction rather than first copying them into a temporary.

The aggregate helper recovered at `0x11f8b0` is exposed in the current C++ source as `staticProjectCollisionOnSurface(point, volumes)`. It returns a `Vector`, preserves the input, returns an unchanged copy when the array is null, and makes two passes over the volume list. Each loop test rereads the array size; the helper invokes `outerCollide` and the virtual surface-projection method. This aggregate helper is distinct from the single-volume virtual `projectCollisionOnSurface(point)` in vtable slot 4.

### BoundingSphere

The ARM32 `BoundingSphere` allocation is `0x48` bytes. Its radius is at `+0x38`; the constructor begins at `0x151d28`. Opaque padding preserves unassigned gaps rather than guessing field meanings. The center and extents remain the base fields at `+0x08` and `+0x14`.

At `0x151da0`, `outerCollide` uses `Vector::operator+` for center plus extents, subtracts the queried point and compares squared distance with squared radius. `getCollisionNormal` at `0x151e10` follows the same vector-addition path before subtraction and normalization. `projectCollisionOnSurface` at `0x151e74` recomputes the center after the radius check; its inside-radius path scales through `float * Vector`. The radius condition and zero-vector result are preserved by the recovered body. These reports do not establish collision behavior for every edge case or a live physics session.

### BoundingAAB

`BoundingAAB::projectCollisionOnSurface` at `0x98280` forms six face-offset candidates, calls `AEMath::Absf(float)` for each candidate distance, selects the smallest, and subtracts that offset from the queried point. The six ARM calls resolve to the engine helper; replacing them with `std::fabs` can change intermediate signed-zero and NaN handling. No final-coordinate difference for those edge cases was established, so this is a call/ABI recovery rather than a claim of observed gameplay divergence.

## Level shape records and camera culling

`Level::getBoundingVolume(int, AEGeometry*)` at `0xc3e48` selects station collision records below ID `2000` and static records otherwise. For boxes, the three-float size vector is multiplied by `1.2f` through `Vector::operator*=` before each component is doubled for `BoundingAAB`. For spheres, the radius vector is multiplied by `0.6f` and by `-1.0f` when negative. Keeping these vector operations and their order preserves the original rounding path; simplifying to a scalar factor is not the same instruction/data flow. An unknown record kind advances one word and leaves its zero-initialized output slot untouched. The record loop uses a signed bound.

`AbyssEngine::CameraIsPointinViewFrustum` at `0x7144c` and `CameraIsSphereinViewFrustum` at `0x715cc` read the `Engine::vfc` byte. When the flag is false, point culling returns visible; sphere culling also returns visible when radius is zero. The 2026-10-16 source audit could not establish the original path that enables this flag. The later recovered source contains `PaintCanvas::BeginBG` save/clear and `EndBG` restore logic, but that recovered write sequence is not by itself proof of the corresponding original ARM producer. Frustum-plane math is a separate layer from the bounding-volume tests above.

## Validation and evidence limits

| Recovered area | Focused ARM result | Evidence limit |
| --- | --- | --- |
| `BoundingVolume::collide` | 100% source-shape / strict fuzzy; linked-exact and byte-exact | Child-array mutation behavior was not run in the original game |
| `BoundingVolume::update` | 100% / 93.9%; nonexact | Array-reload behavior is instruction-backed, not live-tested |
| `getProjectionVector` | 100% / 100%; linked-exact, not byte-exact | No device projection session |
| Sphere methods | `outerCollide` 100% / 88.1%; normal 97.8% / 81.1%; projection 99.0% / 65.6%; none exact | Finite-input host cases do not cover all physics edge cases |
| AAB projection | 95.2% / 58.6%; nonexact | Signed-zero/NaN propagation through the complete chain is unknown |
| Core point/sphere culling | 82.3% / 54.0% and 82.4% / 46.3%; neither exact | The wrapper smoke substitutes core geometry and does not test the original device renderer |
| Level shape construction | `getBoundingVolume` 94.2% / 59.6%; sphere constructor aliases linked-exact | Host parser checks are not a live Android scene |

Focused host checks exercised 44 station volumes at `-O0` and `-O2`, plus parser fixtures with 12 station and 26 static shapes. They also checked a shifted sphere center/extents, a nonzero box center, and representative projection/normal paths. Focused ARMv7 reports compiled 209/209 translation units. Several adjacent reports pass native and ARM64 static builds. These results validate narrow fixtures and code shape; they do not prove complete collision, destruction, rendering or culling behavior in the game.

## Related entries

- [Transforms, geometry and animation](transforms.md)
- [Collision, weapons and damage dispatch](combat.md)
- [Open-space camera and station data](open-space.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`BOUNDING_AAB_PROJECTION_ABSF_ARM_2026-10-24.md`, `BOUNDING_SPHERE_VECTOR_ARM_2026-10-30.md`, `BOUNDING_SPHERE_VECTOR_MATH_ARM_2026-10-24.md`, `BOUNDING_VOLUME_COLLIDE_ARM_2026-10-30.md`, `BOUNDING_VOLUME_DESTRUCTOR_ARM_2026-10-30.md`, `BOUNDING_VOLUME_PROJECTION_ARM_2026-10-30.md`, `BOUNDING_VOLUME_UPDATE_ARM_2026-10-30.md`, `BOUNDING_VOLUME_VTABLE_ARM_2026-10-09.md`, `CAMERA_VFC_FLAG_ARM_2026-10-16.md` and `LEVEL_BOUNDING_VOLUME_SPHERE_ABI_ARM_2026-10-24.md`.
