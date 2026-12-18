**English** · [Русский](ru/cutscene.md) · [Home](README.md) · [Catalog](catalog.md)

# CutScene: ARM32 layout, camera modes and animated scene objects

This entry consolidates 21 Android ARMv7 research notes on `CutScene`, including its time state, camera setup, per-mode processing, fog, enemy transforms, turret geometry and player-ship replacement. Addresses below refer to the analyzed Android image. The notes report source-fragment host smokes and static builds at particular checkpoints; they do not establish live ARM32 gameplay or GPU output.

## Data flow

```mermaid
flowchart TD
  U[update / update int] --> P[process]
  P --> T[64-bit clock and signed delta]
  P --> M{scene mode}
  M --> M2[mode 2: ships and camera]
  M --> M4[mode 4: race-specific transforms]
  M --> M23[mode 23: transforms and animation]
  P --> F[fog parameters]
  I[initialize] --> C[camera and perspective]
  I --> G[geometry and transform setup]
  R[render3D] --> L[Level update/render]
  R --> O[optional geometries + 0x28..0x34]
  P --> Q[checkForTurret]
  Q --> FR[FileRead weapon positions]
```

The diagram summarizes observed paths, not a fully validated state machine. See [transforms](transforms.md), [bounding volumes](bounding-volumes.md), [AEM/AEI loaders](asset-loaders.md), and [station encounters](space-lounge.md) for connected engine behavior.

## ARM32 object and time layout

`render3D()` at `0x9985c` stores elapsed frame time at `CutScene+0x58`, updates/renders `Level`, then renders optional geometries in `+0x28`, `+0x2c`, `+0x30`, `+0x34` order. Its final geometry-array loop reloads the array size and base on each indexed access; the recovered body matched all 46 instructions in the cited comparison.

| Offset | Observed field/use |
| --- | --- |
| `+0x04` | `cameraRotX`, loaded in the mode-23 process transform path. |
| `+0x28..+0x34` | Four optional geometry pointers, rendered in order; mode-specific processing also uses selected slots. |
| `+0x38` | Geometry array iterated by mode-23 animation logic. |
| `+0x40`, `+0x48` | Copies of full `GetCurrentTimeMillis()` value. |
| `+0x50` | Signed-delta 64-bit time accumulator. |
| `+0x58` | Frame delta used by scene processing and render path. |
| `+0x5c` | `isInitialized` byte. |
| `+0x68` | Optional `TargetFollowCamera*`; `process` calls `update(30)` when present. |
| `+0x6c`, `+0x70`, `+0x74` | Camera IDs used by mode 4, mode 23, and mode 2 respectively. |
| `+0x78` | Mode-23 transform output ID. |
| `+0x7c`, `+0x80` | Mode/race animation timers. |
| `+0x84` | `fogTimer` used by mode-23 animation branch. |
| `+0x88` | End of the asserted ARM32 layout covered by cited notes. |

The original copies full 64-bit time values to `+0x40/+0x48`, accumulates signed deltas at `+0x50`, and writes frame delta at `+0x58`. `initialize` also copies the complete time value into the first two slots. Splitting them into 32-bit words, masking to 16 bits, or clearing high halves was inconsistent with the observed layout. `update(int)` at `0x98e86` and `update()` at `0x99664` are one-instruction tail branches to `process(int)`; the process entry obtains time itself and ignores incoming `r1`.

## Initialization by mode

| Mode | Camera and perspective | Scene setup | Evidence |
| --- | --- | --- | --- |
| 4 | Camera ID output at `+0x6c`; perspective `(1.2f, 200.0f, 48000.0f)` from literals at `0x98a40`, `0x98a14`, `0x98a44`; deletes prior follow camera, selects camera and calls `resetCamera`. | Race 3 creates mesh `0x36d6` and uses geometry transform `+0x0c` for animation state 0. Race 0 creates meshes `0x37c8` and `0x37c7`, attaches latter transform under former and deletes temporary geometry. Other races create neither mesh; original calls `getRace()` again. | `initialize` `0x9868c–0x9870c`, race-0 path `0x9892e–0x98988`. |
| 2 | Camera ID output at `+0x74`; perspective `(0.92f, 200.0f, 200000.0f)`. Copies 60-byte camera matrix, draws `nextInt(20000)` and `nextInt(60000)`, translates `(first − 20000, 0, second + 40000)`, sets `cameraRotX = -0.7853982f` (bits `0xbf490fdb`), rotates Y and submits. | After `getPlayingTime() > 0`, requires enemy list with at least two entries and nonnull penultimate/last players. Uses `nextInt(20000)` as `rx`, `nextInt(60000)` as `ry`; penultimate position `(rx−24000, −30, ry+39500)`, last `(rx−23400, 50, ry+38600)`. Y values have float bits `0xc1f00000`, `0x42480000`. | Camera `0x9870e–0x987b2`; ships `0x987b6–0x9886e`. |
| 23 | Camera ID output at `+0x70`; perspective `(0.8f, 200.0f, 100000.0f)`. Copies 60-byte local matrix, rotates around Y by `0.3926991f` (bits `0x3ec90fdb`), translates `(300,700,3000)`, submits. | Creates transform ID through `+0x78`; obtains first enemy geometry position through `KIPlayer+8`, sets transform translation, attaches camera beneath transform, then calls `resetCamera` and `checkForTurret`. | Camera/setup `0x98870–0x9892c`. |

## Process branches

| Path | Observed operations | Address and caveat |
| --- | --- | --- |
| Optional follow camera | If `CutScene+0x68` is nonnull, calls `TargetFollowCamera::update(30)`. The caller passes literal 30, not frame delta at `+0x58`. | `0x98eea–0x98eee`; active-path damping depends on argument. |
| Mode 2 camera | Reads camera ID `+0x74`, obtains local matrix, copies 60 bytes, rotates the copy by `(0, cameraRotX, 0)`, submits it to the same camera ID. | `0x990c8–0x990f2`; prior source treated integer ID as `Matrix*`. |
| Mode 2 ship motion | With positive playing time and at least two enemies, penultimate and last players use geometry at `KIPlayer+8`. For signed frame delta `d` and 32-bit wrapped negation `−d`, translations are `(0.1d,0,0.001d)` and `(0.1d,0,0)`; rotations are `((-d)·0.0002, d·0.0002, (-d)·0.00018)` and `(d·0.0002, (-d)·0.0005, (-d)·0.0003)`. | `0x990aa–0x9921e`; multiplication by wrapped negative integer converted to float matters at `INT32_MIN`. Zero/negative playing time skips enemy lookup. |
| Mode 23 enemy transform | Reads first enemy geometry, gets transform `+0x0c`, copies local 60-byte matrix, rotates Y by `cameraRotX`, and submits. Then each nonnull enemy primary transform receives sign-extended 32-bit frame delta and `false`. | `0x9950a–0x995aa`; do not pass low delta byte as boolean. |
| Mode 23 animation | Iterates geometry array at `+0x38`, updates primary transform `+0x0c` with sign-extended frame delta and `false`. When `fogTimer84 > 3000`, resets timer; random trials use `nextInt(100) < 20`. If primary transform is not running, sets states 3 then 1 on primary (`+0x0c`) and child (`+0x14`) transforms. | `0x99424–0x99508`; bounds and transform slots come from ARM instructions. |
| Mode 4 common | Loops enemies, skips null entries, updates each primary transform using signed frame delta and `false`. For race 0 separately updates geometry `+0x30` without a null guard in the original branch. | `0x98f08–0x98f58`, race-zero `0x9924c–0x99264`; no guard should be inferred. |
| Mode 4 race 1 | Reads enemy array twice for pointer/count, chooses `count−3`, updates its primary transform. Optional `+0x30/+0x34` transforms update; timers `+0x7c/+0x80` trigger above 20,000/22,000 and run `nextInt(100) < 100` before states 3 then 1. | `0x98faa–0x990aa`; exact array reads and tail call observed. |
| Mode 4 race 2 | Reads array four times to choose `count−2` and `count−1`; updates both primary transforms using signed delta and `false`. | `0x995c2–0x99634`; original has no added bounds/null checks for selected elements. |
| Mode 4 race 3 | Chooses enemy `count−3`, updates its primary transform and optional `+0x28`, mandatory `+0x2c`. Timers trigger above 1,000 and 2,000; random tests are `<40` and `<30`, then animation states 3 and 1 are set. | `0x992ac–0x993d4`; `+0x28` gates first animation. |

For mode 4 race 1 and race 3, the animation state-1 tail uses an interworking veneer to `Transform::SetAnimationState`; the observed branch targets and call order are part of the disassembly evidence. These timer and random branches are not gameplay probabilities tested in a running game.

## Fog and reset camera

For race 1, `CutScene::resetCamera` configures fog for modes 23 and 4: mode `0x2601` (linear), start `0`, density `1.0f`, color `0x011e0cff`, and `FogEnable(true, 1)`. End distance is `30000.0f` for mode 23 and `5000.0f` for mode 4. Perspective uses the mode-specific camera ID and values in the initialization table. Mode 23 also makes a `KIPlayer::getType()` call whose result is unused, confirmed by ARM veneer/PLT flow.

In `process`, the race-1 mode-23 fog parameter call at `0x9941e` uses end `30000.0f` but does not enable fog in that branch. Mode-4 call at `0x98f9a` uses end `5000.0f` and is followed by `FogEnable(true,1)` at `0x98fa6`. Keep this distinction; `resetCamera` and `process` do not have identical fog enable behavior.

## Turrets and ship replacement

`checkForTurret()` at `0x98a68–0x98e0a` uses the main geometry transform at `AEGeometry+0x0c` for detach, optional component attachment and final turret/ship attachment calls. The distinct child transform is at `+0x14`. The weapon-position outer array uses slot 2; both turret geometries receive its first vector, then only the second geometry is translated:

| Item index | Translation `(x,y,z)` |
| --- | --- |
| 47, 49 | `(0,60,0)` |
| 48 | `(0,55,0)` |
| 180 | `(0,84,0)` |
| 181 | `(0,88,-11)` |
| 182 | `(34,88,1.6)` |
| 198 | `(0,80,0)` |
| 199 | `(0,38,0)` |
| 200 | `(0,75,0)` |
| 224 | `(0,82,0)` |
| other | `(0,0,0)` |

Both geometries rotate `(0, 3.1415927f, 0)` only when item index is outside `198..200`. The cleanup returns for a null outer list; otherwise releases each nonnull inner `Array<Vector*>`, destroys/deletes it, clears outer slot, then releases and deletes the outer array (`0x98db0–0x98e06`).

`CutScene::replacePlayerShip(int,int)` at `0x99668–0x99770` keeps both input arguments: both select `Globals::getShipGroup(first, second, false)`, while the first indexes a 64-word signed vertical-offset table. The next five words are item IDs, not more offsets. If old geometry exists, the path detaches its main transform from turret transform, copies the 60-byte matrix to the new ship group, sets player position `(0, offset, 0)` through the `KIPlayer` vector overload, hides exhaust, removes old geometry through `Level+0x00` LOD manager, deletes it and calls `checkForTurret()`. Null enemy list returns without that final call; missing old geometry still calls it. No explicit ship-index bounds check is present in the observed path.

## FileRead lifetime and failure boundary

`checkForTurret()` allocates and constructs a one-byte `FileRead`, obtains the current ship index, calls `loadWeaponPositions(index)`, then destroys/deletes `FileRead` before reading the returned positions (`0x98cfa–0x98d20`). `FileRead::loadWeaponPositions` creates an outer array of four null-initialized slots. Cleanup releases vectors in populated inner arrays and the outer array.

The analyzed loader checks for `data/bin/weapons_hd.bin` and returns null on the missing-file branch. The original caller dereferences the returned array before a later null check. That is an original precondition or crash risk; it does not support inventing a speculative null guard as recovered behavior. No game asset is included here, and asset-backed runtime handling remains an open validation item.

## Validation snapshots and open work

Reported host `-O0/-O2` tests compile/exercise extracted production fragments for time width, camera calls, mode branches, matrices, transforms, timers, turret arrays, cleanup and ship replacement. These tests check bounded call/value flow, not GPU rendering or live game state. Multiple dated full-corpus reports compare about 4,323/4,524 originals, with 201 missing and 123 extras; their scores and exact-pair counts vary by checkpoint, so they should not be combined into one final metric. `render3D` and `isInitialized` had exact comparison outcomes in one report; the large `process`, `initialize`, `resetCamera`, and `checkForTurret` functions remained nonexact in the cited slices.

Open work includes live ARM32/GPU checks, unresolved branches in `initialize` and `process`, robust behavior when weapon-position data is absent, ownership validation across all loader exits, and reconciling source-shape reports against one fixed revision.

## Reviewed source notes

<details>
<summary>21 reviewed reports</summary>

- `CUTSCENE_CAMERA_FIXED_STEP_ARM_2026-10-17.md`
- `CUTSCENE_FILREAD_LIFETIME_ARM_2026-10-17.md`
- `CUTSCENE_INIT_MODE23_CAMERA_ARM_2026-10-17.md`
- `CUTSCENE_INIT_MODE2_CAMERA_ARM_2026-10-17.md`
- `CUTSCENE_INIT_MODE2_SHIPS_ARM_2026-10-17.md`
- `CUTSCENE_INIT_MODE4_SETUP_ARM_2026-10-17.md`
- `CUTSCENE_MODE2_CAMERA_MATRIX_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_FOG_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE23_ANIMATION_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE23_TRANSFORM_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE2_SHIP_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE4_COMMON_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE4_RACE1_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE4_RACE2_ARM_2026-10-17.md`
- `CUTSCENE_PROCESS_MODE4_RACE3_ARM_2026-10-17.md`
- `CUTSCENE_RENDER_TIME_LAYOUT_ARM_2026-10-16.md`
- `CUTSCENE_REPLACE_SHIP_ARM_2026-10-17.md`
- `CUTSCENE_RESET_CAMERA_ARM_2026-10-17.md`
- `CUTSCENE_TURRET_ARM_2026-10-17.md`
- `CUTSCENE_TURRET_CLEANUP_ARM_2026-10-17.md`
- `CUTSCENE_UPDATE_DISPATCH_ARM_2026-10-16.md`

</details>

---

[Catalog](catalog.md) · [Sources](sources.md)
