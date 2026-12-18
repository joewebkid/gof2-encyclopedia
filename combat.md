**English** · [Русский](ru/combat.md)

# Collision, weapons and damage dispatch

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `PlayerEgo`, `Gun` and collision bounds**

Combat behavior spans frame dispatch, object bounds, weapon projectiles and damage responses. The cited reports establish selected control-flow and numeric contracts from the Android ARM binary, plus isolated host fixtures. They do not prove a complete live combat scene on an Android device.

```mermaid
flowchart TD
 U[PlayerEgo::update] -->|order| L[Landmarks]
 U --> E[Enemies]
 U --> A[Asteroids]
 L --> C[Collision candidates]
 E --> C
 A --> C
 C --> B[Strict axis bounds and hit predicates]
 B --> D[Damage, force, sound and camera effects]
 G[Gun projectile update] --> H[Target/level collision branches]
 H --> D
```

## Frame-to-collision order

`PlayerEgo::update(...)` at Android ARM `0x9ce38` calls `calcCollision` at three sites around `0x9db2e`, `0x9db3c` and `0x9db4a`. When collision is enabled and the player is active, it clears the station flag, then checks landmarks, enemies and asteroids in that order. A station hit in turret mode triggers the turret-view update. The cited method report says the previous recovery left collision dispatch unreachable from the frame loop; the recovered block is source-backed but remains far from instruction-exact.

## Bounds and hit testing

`PlayerAsteroid::collide(float,float,float)` at `0xe3104` first checks hit points, obtains geometry position three times, reads the player radius and requires each axis delta to satisfy the strict open interval `-radius < delta < radius`.

`PlayerStaticFar::collide` at `0x11c460` uses the same open interval but reads signed integer coordinates at `PlayerStatic` offsets `0x124`, `0x128`, `0x12c`, rather than the float positions on `KIPlayer`. Finite points exactly on the radius boundary are outside. Requiring both strict inequalities also makes NaN deltas outside, matching the ARM branches.

A separate `PlayerEgo::calcCollision` report describes three branches:

| Target | ARM-observed response | Important condition |
| --- | --- | --- |
| Wormhole `0x4262` | Pulls geometry toward the hole, updates/stops 3D sound by distance and shakes camera. | Shrinking holes and active mining are excluded; close-entry flag below distance 1,000. |
| Non-stealing obstacle | Projects the current geometry position onto the surface, updates matrix when nonzero and calls camera hit response. | Visibility and first-candidate station flag are checked. |
| Destructible | Applies collision vector and bomb force (`0.2` while boosting, `0.1` otherwise), damages target by 9,999 and player by 20, may increase shake for volatile goods. | Dead/dying targets and active docking target are skipped. |

## Weapon behavior and evidence limits

The fixed Gun-family audit covers constructors, projectile lifetime, firing gates, ammunition, mount offsets, homing, mines, sentry capacity, radial damage, EMP, collision and level-collision stubs. The 26 unique Android bodies averaged 99.8231% unweighted and 99.0491% instruction-weighted source-shape in that fixed metric set. Those scores certify that metric target only. The native game runtime was explicitly unverified.

The audit records `Gun::collision` as the largest weighted residual among the fixed family. Its accepted source form follows raw ARM branches for bounds, NaN handling, mine attraction, particle/EMP/direct damage, scatter and damage falloff. `Gun::calcLevelCollision` is an intentional empty Android body in the cited report, so no speculative level-collision behavior is added here.

## Verification boundary

| Evidence | What it establishes | What remains open |
| --- | --- | --- |
| Android ARM disassembly and method reports | Call order, strict bounds, selected damage and force branches. | Every projectile/target pairing and full combat session. |
| Extracted-production host fixtures | Selected branch, coordinate and state behavior at `-O0/-O2`. | Live Android collision, physics and visual feedback. |
| ARM source-shape metrics | Normalized instruction-shape similarity for fixed scopes. | Semantic completeness and native game playability. |

## Related entries

- [Flight HUD and ship control](flight-hud.md)
- [Transforms, geometry and animation](transforms.md)
- [Mesh submission and material flow](mesh-render.md)
- [Asteroid mining](mining.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`GUN_ARM_RECOVERY_2026-10-02.md`, `PLAYER_EGO_COLLISION_ARM_2026-10-24.md`, `PLAYER_COLLISION_BOUNDS_ARM_2026-10-24.md`, and `PLAYER_EGO_UPDATE_COLLISION_DISPATCH_ARM_2026-10-24.md`.
