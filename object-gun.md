**English** · [Русский](ru/object-gun.md)

# ObjectGun rendering, orientation and mesh replacement

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `ObjectGun` and `Globals::Canvas`**

The reports below recover selected `ObjectGun` render and mesh-replacement contracts from Android ARM instructions and extracted-production host fixtures. They do not establish live GPU output or every branch of `ObjectGun::update` and `render`.

## Canvas routing and mesh replacement

`ObjectGun::render()` begins at `0x15fda8`. The original obtains the canvas through `Globals::Canvas` and reads the `Globals::iPad` byte for its scale gate; the recovered implementation replaces null file-static globals and undeclared free-function shims with typed calls. Turret/muzzle paths read the current camera and its local transform. Orientation and final draw paths call `PaintCanvas::TransformSetLocal`; final submission uses `PaintCanvas::DrawTransform(index, nullptr)`. The code retains the global address and reloads the canvas pointer after calls that may change it.

`ObjectGun::replaceGun(unsigned,int)` at `0x160374` removes the previous mesh with the lower 16 bits of the stored value at `+0x28`, stores the full incoming mesh identifier, then adds the new mesh using the lower 16 bits and a false flag. The calls are `TransformRemoveMesh` followed by `TransformAddMesh`. The canvas pointer is re-read between operations, so a canvas replacement during the first call is observable by the second.

```mermaid
sequenceDiagram
  participant G as ObjectGun
  participant C as Globals::Canvas
  participant P as PaintCanvas
  G->>C: read canvas
  G->>P: TransformRemoveMesh(index, oldID & 0xffff)
  G->>C: reload canvas
  G->>P: TransformAddMesh(index, newID & 0xffff, false)
  G->>P: TransformSetLocal / DrawTransform(index, nullptr)
```

## Render gates and orientation math

The Android constructor initializes gun position X to `50000.0f`. `render()` compares each gun's X against that same sentinel and skips drawing on equality, counting the slot as inactive. A previous `-1000.0f` check incorrectly treated such entries as visible.

| Render path | ARM-observed contract |
| --- | --- |
| Turret-visible rotation | Calls `MatrixSetRotation` with `(0.0f, π, spinAngle)`; the π literal is `0x40490fdb`. |
| Lifetime normalization | Divides lifetime by `1000.0f` in both visible and world-orientation branches. |
| World orientation | Crosses direction at `this +0x50` with normalized side at `this +0x68`, in that order; normalizes the result as up. |
| Mine wobble | Uses `deltaTime * 0.0005f`. |
| Device scaling | `Globals::iPad` nonzero controls the scaling branch. The report's host fixture checks on/off behavior; it does not establish a general screen-scale formula. |

The ABI matters for the matrix operations: ARM returns `Matrix` or `Vector` by value using a hidden output pointer while some calls also take a separate mutable `Matrix&`. The original mutates orientation and camera matrices through `Matrix::operator*=`. Treating the hidden return buffer as the only operand dropped the matrix product. The identity initializer's unusual `m[14] = 1` is retained because that store is present in the original instructions.

## Verification boundary

Extracted production fragments were exercised in host fixtures at `-O0` and `-O2`. They checked iPad-gated behavior, matrix mutation, rotation arguments, lifetime scaling, cross-product order, wobble step, mesh-ID truncation and canvas re-reads. `replaceGun` reached 100% source-shape and strict-fuzzy with a linked-exact match in its scoped comparison; `render` remained non-exact after the reviewed corrections. These checks do not prove the full render loop, live ARM32 behavior, resource ownership or GPU output.

## Related entries

- [Collision, weapons and damage dispatch](combat.md)
- [PaintCanvas transforms and projection](paint-canvas.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`OBJECTGUN_RENDER_BINDINGS_ARM_2026-10-16.md`, `OBJECTGUN_RENDER_MATH_ARM_2026-10-16.md`, `OBJECTGUN_RENDER_SEMANTICS_ARM_2026-10-16.md`, and `OBJECTGUN_REPLACE_MESH_ARM_2026-10-16.md`.
