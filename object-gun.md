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

## Construction, update and ownership

The C1 constructor starts at `0x15f700`; C2 aliases it. It reads `Globals::Canvas` and `Globals::iPad`, creates a transform and attaches a mesh through typed Canvas methods. The constructor, `update` at `0x15f964` and the player-geometry branch share one verified 232-entry signed identifier table. Its contents are not reproduced here. The constructor's two canvas operations use the low 16 bits where the ARM call expects an `unsigned short`; no out-of-range behavior is inferred.

During `update`, the original retrieves transforms through the current `Globals::Canvas`, updates the gun and geometry transforms, and, for an inactive delay, sets animation modes `0`, `3`, then `1`, each with a null second argument. It re-reads Canvas between operations. The non-turret camera branch reads the current camera and its local transform.

The owner-geometry branch takes `Gun::offset` from `+0x7c..+0x84`, adds `-100.0f` to Z, rotates by the player matrix and adds the result to position. Turret placement selects a Z offset by item index:

| Item index | Z offset |
| ---: | ---: |
| Default | 205 |
| `0x2f` | 260 |
| `0xb5` | 190 |
| `0x31` | 200 |
| `0xb4` | 172 |
| `0x30` | 170 |
| `0xe0` | 147 |
| `0xb6` | 150 |

The `0xe0` and `0xb6` branches select their specific values even where a preceding literal differs. X-offset enablement reads only the byte at `Gun +0xa4`: item `0xb5` uses ±35; item `0x30` uses `20 - offset.x` or `offset.x - 20`; other items use ±45 instead of 20. The Y branch reads the byte at `+0xa5`; enabled values include ±13 for item `0xe0` and ±16.5 for `0xb5`. These are item-specific ARM branches, not a universal gun-placement rule.

`ObjectGun::~ObjectGun()` D1/D2 aliases begin at `0x15f904`. Destruction deletes the owned geometry pointer at `+0x18`, calls `ArrayReleaseClasses<Explosion*>` on the array at `+0x2c`, then destroys and deletes the array, deletes the byte array at `+0x30`, and clears stored pointers. There is no `ArrayRemoveAll` between releasing elements and deleting the array: in the reviewed implementation that extra call would allocate a fresh buffer just before destruction. This ordering is specific to these members.

`ObjectGun::setEnemies(Array<Player*>*)` at `0x15f95c` forwards the `Gun*` field at `+0x08` and the array pointer unchanged, including null. `setEnemy(Player*)` at `0x15f962` and `translate(const Vector&)` at `0x160358` are intentional empty ARM bodies. `setScaling(int,int,int)` at `0x16035a` converts and stores only X and Y at `+0x3c` and `+0x40`; Z is ignored.

## Verification boundary

Extracted production fragments were exercised in host fixtures at `-O0` and `-O2`. They checked iPad-gated behavior, matrix mutation, rotation arguments, lifetime scaling, cross-product order, wobble step, mesh-ID truncation, Canvas re-reads, update offsets, null enemy forwarding and destructor call sequence. `replaceGun`, `setEnemies` and both destructor aliases reached linked-exact in their scoped comparisons; the two empty methods and `setScaling` were byte-exact in their cited reports. The large `render` and `update` methods remain non-exact. These checks do not prove the full render loop, live ARM32 behavior, allocator failure handling, resource ownership beyond the listed calls or GPU output.

## Related entries

- [Collision, weapons and damage dispatch](combat.md)
- [PaintCanvas transforms and projection](paint-canvas.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`OBJECTGUN_CONSTRUCTOR_BINDINGS_ARM_2026-10-16.md`, `OBJECTGUN_DESTRUCTOR_ARM_2026-10-16.md`, `OBJECTGUN_ENEMY_DELEGATION_ARM_2026-10-16.md`, `OBJECTGUN_RENDER_BINDINGS_ARM_2026-10-16.md`, `OBJECTGUN_RENDER_MATH_ARM_2026-10-16.md`, `OBJECTGUN_RENDER_SEMANTICS_ARM_2026-10-16.md`, `OBJECTGUN_REPLACE_MESH_ARM_2026-10-16.md`, `OBJECTGUN_UPDATE_BINDINGS_ARM_2026-10-16.md`, and `OBJECTGUN_UPDATE_OFFSETS_ARM_2026-10-16.md`.
