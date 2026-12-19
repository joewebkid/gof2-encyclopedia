**English** · [Русский](ru/combat.md)

# Collision, weapons and damage dispatch

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `PlayerEgo`, `Gun` and collision bounds**

## Native wreck-collision geometry

`Globals::getWreckCollision` at `0xe4bb8` parses variable-length geometry records. Type 0 consumes five integers and creates a sphere; type 1 consumes seven and creates an axis-aligned box. Unknown types consume one integer and retain a null output slot. Coordinates map as `(-record[1], record[3], record[2])`, and box sizes as `(record[4], record[6], record[5])`. The base position passed to shape constructors is zero. Kind 0 applies a `2.0` scale; sphere radius and box components use `0.6` and `1.1`, respectively, with box sizes doubled. This is ARM disassembly evidence, not live collision validation.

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

Wreck collision geometry is loaded by `Globals::getWreckCollision` at `0xe4bb8`. Record kind 0 consumes five integers and produces a sphere; kind 1 consumes seven and produces an axis-aligned box. Unknown kinds consume one integer and leave the corresponding output slot null. Coordinates map as `(-record[1], record[3], record[2])`; box extents map as `(record[4], record[6], record[5])`. The constructor base position is zero. Kind 0 applies a `2.0` scale, sphere radius uses `0.6`, and box size uses `1.1` then doubles each component. These are loader/constructor contracts from ARM disassembly, not a live wreck-collision test.

`PlayerStaticFar::collide` at `0x11c460` uses the same open interval but reads signed integer coordinates at `PlayerStatic` offsets `0x124`, `0x128`, `0x12c`, rather than the float positions on `KIPlayer`. Finite points exactly on the radius boundary are outside. Requiring both strict inequalities also makes NaN deltas outside, matching the ARM branches.

A separate `PlayerEgo::calcCollision` report describes three branches:

| Target | ARM-observed response | Important condition |
| --- | --- | --- |
| Wormhole `0x4262` | Pulls geometry toward the hole, updates/stops 3D sound by distance and shakes camera. | Shrinking holes and active mining are excluded; close-entry flag below distance 1,000. |
| Non-stealing obstacle | Projects the current geometry position onto the surface, updates matrix when nonzero and calls camera hit response. | Visibility and first-candidate station flag are checked. |
| Destructible | Applies collision vector and bomb force (`0.2` while boosting, `0.1` otherwise), damages target by 9,999 and player by 20, may increase shake for volatile goods. | Dead/dying targets and active docking target are skipped. |

## Weapon behavior and evidence limits

The fixed Gun-family audit covers constructors, projectile lifetime, firing gates, ammunition, mount offsets, homing, mines, sentry capacity, radial damage, EMP, collision and level-collision stubs. The 26 unique Android bodies averaged 99.8231% unweighted and 99.0491% instruction-weighted source-shape in that fixed metric set. Those scores certify that metric target only. The native game runtime was explicitly unverified.

`Globals::getRandomEnemyFighter` at `0xe49dc` uses `Globals::status` for its DLC branch and `Globals::rnd` for bounded draws with limits 100 and 37. The default branch filters a 37-entry race table against the requested race while retaining special handling for races 1, 9 and 10. The table contents and fighter resource mapping are excluded; the branch contract is source-backed, while live enemy spawning was not run.

## Explosion globals, math calls and first-asteroid gate

Android ARM `Explosion::Explosion(int)` at `0xa7af4` reads the canvas from `Globals::Canvas`; `Explosion::setScaling(float)` reads the random generator from `Globals::rnd`. Earlier local static placeholders had no writer, and one host canvas slot used an integer type that could truncate a pointer. The recovered accessors use the shared globals. This affects methods using those accessors, but does not prove every explosion effect.

The original `Explosion::start(Vector,Vector)` at `0xa83b0`, `start(Matrix)` at `0xa853c`, camera-aware `update` at `0xa8668`, and `render` at `0xa891c` call the existing `AEMath` matrix/vector methods. For explosion types 8–10, `render` applies the stored rotation with `cameraLocal *= rotation`; a prior replacement computed a separate product and discarded it. These call/operand contracts were checked against Android ARM and rebuilt, but the edited functions remain nonexact and live animation, camera rumble and audio were not verified.

A bounded first-asteroid `Level::init` fixture continued through production asteroid and Explosion construction/reset/scaling, insertion, and level/asteroid-center handoff on Windows SwiftShader and Android ARMv7. It stopped after the first object; remaining asteroid generation, collision/update/render behavior and a playable frame are outside the evidence. Resource and geometry identifiers are omitted.

Merged sources: `EXPLOSION_GLOBALS_FIRST_ASTEROID_ARM_2026-10-20.md` and `EXPLOSION_MATRIX_CALLS_ARM64_2026-10-26.md`.

## Fire streaks and PlayerGasCloud explosion

Android ARM maps `Explosion::addFireStreaks` to `0xa811c`; `PlayerFighter::PlayerFighter` at `0xdc2f8` calls `Explosion(0)` and then this method after route/loot setup. A bounded first-friend fixture ran the production `Explosion(0)` and `addFireStreaks` bodies in one process after Player/EMP/route checks, testing repeat-call idempotence and selected generated-state properties. It did not execute the linked `PlayerFighter` constructor, loot generation, enemy insertion, rendering or Explosion destruction; the allocated object survived until process exit. Asset/resource identities are omitted.

`PlayerGasCloud` constructor (`0x1763cc`) and render (`0x176e18`) use `Globals::Canvas`; its explosion method (`0x176660`) also reads `Globals::items` and `Globals::rnd`. The ARM call at `0x176698` deactivates the player before marking the cloud exploded. It reads item attribute 56 and uses bounded random calls with limits 10,000 (three times), 200 and 14,000. Recovered constants `130.0`, `100.0`, `5000.0` and `200.0` control shard count, attribute scaling, position spread and lifetime. This recovery applies to the explosion path only: `PlayerGasCloud::update` and cargo handling remain incomplete, and running-game effects were not tested.

Merged sources: `LEVEL_STAGE1_FIRST_FRIEND_EXPLOSION_ARM_2026-10-24.md` and `PLAYER_GAS_CLOUD_EXPLOSION_ARM_2026-10-11.md`.

### Player weapon-position consumers

Android 2.0.16 `FileRead::loadWeaponPositions(int)` reads raw 16-bit record fields and three raw 16-bit coordinates per weapon-position entry; type `3` adds three raw 32-bit floats. The consumer path in `Level::createPlayer()` at `0xaf360–0xaf36c` loads four nullable position lists, destroys the `FileRead` object, then continues using the returned lists. Slot `3` is a position/scale pair list: pair index `k` uses vector `k` for position and `k+1` for scale, and appends one geometry per pair in file order.

For equipment types `0` and `1`, `Ship::getSlotPos(Item*)` selects the corresponding mount vector; equipment order is not itself the mount index. Type `2` takes the first vector of slot `2` directly at `0xaf5c8–0xaf5ec`; that path does not call `getSlotPos`. `Gun::setOffset(Vector*)` copies the value to `this+0x7c` and adds literal `100.0f` to Z. `PlayerEgo::setTurretPosition(Vector)` copies its by-value argument to `this+0x224`. These setters do not retain loader-vector pointers. Focused production-body fixtures validate bounded consumer contracts; they are not a full stage-0 or runtime test. Resource payloads, per-ship tables, and absent-ID behavior are not reproduced here.

A separate continuous host fixture exercised the original player-creation route through weapon-position decoding, file close and four production geometry position/scale operations, then returned from `Level::createPlayer` to its caller. The recorded fixture stopped before `Level::init` completed. It supplies bounded integration evidence for this route, not a running-game startup or a full equipment-bearing player scenario; ship-specific resource contents are omitted.

The audit records `Gun::collision` as the largest weighted residual among the fixed family. Its accepted source form follows raw ARM branches for bounds, NaN handling, mine attraction, particle/EMP/direct damage, scatter and damage falloff. `Gun::calcLevelCollision` is an intentional empty Android body in the cited report, so no speculative level-collision behavior is added here.

### Kirito variant cross-check: projectile spawn offset

A separate Kirito ARMv7 validation snapshot reports `Level::createGun` writing a forward Z offset of `400` for its EMP/nuclear/ionizing projectile branch near `0xbd38e`. This is a build-specific cross-check, not an Android 2.0.16 constant claim, and the weapon table is omitted.

### Projectile speed and character collision

For the fixed player-gun path, `Level::createGun` at `0xbdea4` loads the projectile speed factor from item attribute 13 into `Gun+0x50`. `Gun::shootAt` at `0x152428` rotates the local shot offset, adds it to the matrix position, normalizes the matrix direction and multiplies that direction by the stored factor. `Gun::update` at `0x153754` advances position by `velocity × delta_ms`. Thus the factor is in native distance units per millisecond. For Android item 0, the observed factor is 20, or 20,000 native units per second. No world-to-Godot scale is implied here.

The audited fixed player-gun creation path starts with zero stored projectile velocity, and `shootAt` does not read `PlayerEgo` linear velocity. Inheritance of ship velocity is therefore absent from this path. This statement does not cover every weapon family or every firing route.

`Gun::update` calls `Gun::calcCharacterCollision` at `0x152f90`. In the ordinary item-0 fixture, active/live player targets are checked using a strict per-axis bound equivalent to `abs(target_axis − projectile_axis + projectile_velocity_axis) < hit_radius`. This branch does not multiply the projectile velocity by frame delta in that predicate and is not a swept segment-sphere test. The normal and hardcore `PlayerFighter` radii observed in the Level spawner are 1,000 and 650 native units, respectively. Those fighter values are not universal; radius selection varies by target and weapon state, and special `KIPlayer` callbacks can alter the route; `Gun::calcLevelCollision` at `0x153750` is an empty body in the audited Android build.

The radius is normally read from `Player::radius` at `+0x40`. If `Gun::useCustomRadius` at `+0x68` is set, the predicate instead reads `Gun::customRadius` at `+0x104`; item 0 does not encode one universal collision radius. Android allocation traces provide these bounded fixtures: `PlayerEgo` 1,200, normal `PlayerFighter` 1,000, hardcore `PlayerFighter` 650, `PlayerStatic` 2,000, and a newly created `PlayerAsteroid` 1,500 native units before its runtime mesh-scale update. Do not treat the asteroid's initial value as its final runtime radius or generalize the values to unlisted target classes.

| Claim | Evidence scope | Limit |
| --- | --- | --- |
| Attribute 13 supplies the fixed-gun speed factor; item 0 uses 20 native units/ms. | Android 2.0.16 ARM call/data trace; `Level::createGun`, `Gun::shootAt`, `Gun::update`. | No Godot unit conversion is established. |
| The fixed player-gun route does not inherit player linear velocity. | Player gun initialization plus `shootAt` field reads. | Not generalized to all weapons or firing paths. |
| The ordinary item-0 collision branch uses strict axis checks and Player radius. | `Gun::calcCharacterCollision` trace and bounded PlayerFighter fixture. | Special callbacks/sorts and other target classes remain distinct or unverified. |

## Trigger dispatch and projectile presentation

`PlayerEgo::shoot(int,int)` at `0x9b198` has separate turret, secondary and ordinary-weapon paths. In turret mode it multiplies the player and turret geometry matrices and calls the three-argument `Player::shoot` overload for slot 2. Outside turret mode it first tries the secondary-weapon overload for slot 1; if that call fails, it resets the stored secondary index at object offset `+0x10c` to `-1`. The ordinary path then calls the distinct three-argument overload with the selected type and sign-extended weapon value. The recovered call targets and arguments match the cited ARM call sites, but live firing and turret placement remain unverified.

The nearby `ObjectGun` reports constrain projectile visuals and scatter explosions:

| Method or path | ARM observation | Evidence boundary |
| --- | --- | --- |
| `ObjectGun::update(int)` at `0x15f964` | Rotates local direction vectors; in non-turret mode, direction comes from the player matrix while up comes from the camera matrix. Turret mode multiplies the player and turret matrices in observed order. | Extracted production fragments passed host `-O0/-O2`; live ARM32 rendering is unverified. |
| Scatter explosion path at `0x15fc8c–0x15fd3a` | For weapon type 25, flagged hit slots start and update explosions; completion clears the hit/ignition flags, marks the slot ready and resets the effect. | The fixture checks this call/flag sequence, not effect timing or presentation. |
| Visible-gun path at `0x15ff7e–0x15ffb6` | Copies camera matrix entries 0, 1, 4, 5, 8 and 9 into the corresponding orientation entries; remaining direction entries are negated muzzle components. | Isolated assignment fixture passes; full-frame camera-facing output is unverified. |

`Level::createGun` at `0xbdea4` chooses beam/object/rocket/bomb/mine/sentry construction routes from weapon data and associated resource/sound tables. The article intentionally omits the table contents. A source-extracted host fixture checked the table mapping and selected constructor routes; it did not run real asset-backed constructors, FMOD or an Android shot.

## PlayerEgo Liberator shutdown

`PlayerEgo::killLiberator` at `0xa1a18–0xa1aae` returns integer 0 when the gun array is absent, the relevant bank is empty, or the secondary item's category does not match the shutdown branch. Once that branch is entered it returns 1 even if no gun matches inside the bank. For each matching gun, ARM writes `-1` through the lifetime pointer at `+0x3c`, assigns `(50000.0f, 50000.0f, 50000.0f)` to its first position through `+0x0c`, and clears the active byte at `+0x4c`. This is a timed-deactivation/offscreen placement contract, not proof of a visible removal effect. Item identifiers and payloads are omitted. An extracted host fixture checks early returns, matched/nonmatched guns and field updates; live LevelScript behavior remains unverified.

## PlayerFighter route, movement and death blocks

`PlayerFighter::initPush(const Vector&,int)` at `0xdfc88` computes `int((1 - min(distance / radius, 1)) * 5000)` for timer/duration, normalizes `position - target`, then builds spin from three `Globals::rnd->nextInt(200) - 100` draws, normalizes it and scales it by `0.2`. This is the recovered push initializer contract; it does not establish a live collision/push event.

Selected `PlayerFighter::update` branches cover route management, target validation, trail movement, dispatch and death. For a non-wingman without a base `routeClone`, the route branch clones the fighter route; trail updates use the current render position and previous working position once the timer reaches 201 ms, then copy current to previous and reset. In the null-enemy branch, a route updates toward its waypoint and stores its coordinates in `resetVecB`; without a route, state 5 is selected. The later AI/combat body remains incomplete.

The target-search prefix at `0xdd3c6–0xdd620` clears target pointer `+0x148` when an enemy list is present. Below maneuver timer 5,001, and when `+0x12e` is clear, it scans in order, skipping null/inactive/dead Players and selects the first turned-enemy target for a non-group-8 Fighter or the first target strictly inside the cube with half-width `+0x128`. At or above 5,001 it may toggle maneuver byte `+0x12d` using `nextInt(100) < 20`, resets the timer, then makes a separate random draw; values `<= 29` and a list of at least two candidates trigger up to five random candidate attempts. The random source in these branches is `Globals::rnd`. The report does not prove that the later target-validation branch retains index zero.

After random search, a wingman with command 3 gives its existing target priority. A dead wingman target receives command 1 with a null target. A matching list entry replaces the selected index only when active and not always-friend; the indexed target is then rechecked for active/dead state and strict cube bounds. An inactive/dead target clears `+0x12e` and sets index `-1`; a live but distant target sets index `-1` without clearing `+0x12e`. At the shared join, zero enemy flags and zero index clear `+0x12e` and set index 1. This differs from the ordinary ordered scan and is reported as a separate branch.

Candidate rescan skips command-3 wingmen and indices below 1; otherwise it resets the index to `-1` and scans from 1. A null KIPlayer with Player byte `+0x69` clear is disqualified. For wingmen, nonzero enemy flags or the current wingman target qualify; other candidate pairs use the observed group relations 8/9/10 as opposing groups plus directed pairs 0→1 and 2→3. The first match sets `+0x12e` and index `+0x38`. The broader meaning of Player byte `+0x69` is not established by this path.

Before shooting dispatch in state 1/7, when a target is present and route-motion flag `+0x12c` is clear, the world direction at `+0x170` is checked against a strict component-wise cube with half-width 8,000. A marked target expands it to 12,000 only when the Level Player exists and is docked. Inside the cube the Fighter geometry's right vector replaces the direction. The result is normalized, transformed by the inverse Player matrix, and its local Y is negated; Fighter byte `+0x24` copies Player byte `+0x68`. This common prelude runs even when the branch then enters shooting. A method fixture checked strict boundaries and matrix/reflection order, not a complete target-following frame.

During the contiguous update prelude, groups 8/9 set Player allegiance bytes `+0x5c/+0x5d` to enemy/friend values; wingmen set the opposite pair, while other ships use `Standing::isEnemy/isFriend`. An alternate branch sets enemy only when player-caused damage exceeds `getMaxHitpoints()/20`. A separate allegiance/timer block can toggle word `+0x140` after a timer strictly exceeds 20,000 when a gun slot is available. If the Ego Radar locks the Fighter and suppression flag `+0x43` is clear, it also sets always-enemy and uncovers the wanted state; group-8 allegiance bytes in a qualifying black-market system are then overridden first by turned-enemy and finally by always-friend status. These static/fixture-backed branches do not establish live wanted UI presentation.

For route handoff, an index of `-1` with a route enters route processing directly. A missing waypoint or inactive body resets the index to zero when an enemy exists. A non-docking waypoint copies integer coordinates to `resetVecB` and sets `+0x12c`; a docking waypoint changes state 1 to 7. A wingman command-2 route updates from geometry position and uses the same waypoint vector; a missing/completed command route is destroyed and command 1 selected. A selected-target jumper outside states 3/4 accumulates `dt` at `+0xf0`; at 20,000 it enters state 6 and clears timer/selection. Most subsequent route movement remains covered only by the specific state branches described below.

A guarded wingman-route rebuild requires `wingmanFlag`, state other than 4, a `routeClone`, and `+0xe4 == 1`. Command 0 offsets the target by the negative Ego right vector times 4,000; command 1 uses the positive right vector; command 2 adds the up vector times 2,000. Commands 0/1 then subtract the normalized direction times 3,000; other commands retain the copied Ego position. The chosen side/up scratch vector is kept at `+0x9c`. Routes with fewer than two points receive `setNewCoords(targetPos)`; longer routes are destroyed and replaced by a three-coordinate integer route, with float coordinates truncated to integers. Both paths loop the route. Fixtures checked commands, route replacement and truncation; this does not validate the visual wingman formation in a full frame.

When a `boundingVolumes` array exists, the frame block updates every entry with the Fighter's current `renderPosition`; it does not null-check individual elements. Damage-particle state at `+0x1fc` switches off both emitters at or above 33% of maximum hitpoints. Below that threshold, an unset byte enters the low-health branch: with particle quality `Globals::options +0x28 > 0`, emitters are enabled only when the KIPlayer is not docked; while docked they are explicitly disabled. The byte is set even when quality is zero or negative, and repeated frames without a threshold crossing preserve the current state. The production fixture checks the 33% boundary, quality gate, docked state and repeat-frame behavior; complete frame rendering is unverified.

The freelance-death side branch runs only at nonpositive hitpoints and outside states 3/4. It obtains the freelance mission and requires type 13, current station equal to the mission target, and Status byte `+0xf1` clear. A name match against one game-text entry sets Status byte `+0xf0`; otherwise the code writes little-endian halfword `0x0100` at `+0xf0` (clearing `+0xf0` and setting `+0xf1`). The text-entry identity is omitted. Fixture cases cover missing/mismatched mission, station, health and state plus matching/nonmatching names; wanted rewards and complete death effects remain unresolved.

`PlayerFighter::roll(int)` at `0xdf860` uses ship-matrix floats `+0x10/+0x14`, caps the frame amount at 60, and updates bytes `+0x100/+0x254/+0x255`. Its ARM literal pool contains level threshold `0.015` and signed rates `0.0002`, `0.00025`, `0.00035`, `0.00075`. The recovered path builds a Z-only rotation (`rate * angle`) with zero X/Y, preserving direction reversals, autoleveling, threshold comparisons and NaN checks. On maneuver bypass, `+0x12d` clears sample index `+0x2b0`, target roll `+0x20c` and filled byte `+0x2b4`, skipping ordinary heading/target calculation. Active roll approaches its target by `float(dt) * 1.25f / 3.9f`, clamps on overshoot and decrements inherited signed timer `+0xfc`; when target equals smoothed roll, a positive timer is decremented twice in that frame. Otherwise it resets to 750. These method fixtures pass at `-O0/-O2`, but no full frame or camera effect was observed.

The follow-camera override at `0xddb98–0xddd76` requires the low enemy flag, state 5 or wingman command 1, and radius `+0x128 >= 1`. Rocket control targets the camera geometry; otherwise the target is the Ego Player position. It writes `targetPos` and `resetVecC`, then checks strict X/Y bounds `(-25000,25000)` but only an upper Z bound. Success enters state 1, shows secondary geometry when present (otherwise primary geometry) and activates the body. `PlayerEgo::setTargetFollowCamera` at `0xa21f2` stores the camera pointer at `+0x88`, read by `getTargetFollowCamera` at `0xa2202`. These boundary quirks are directly observed in ARM; complete target-following behavior remains untested.

At the state-dispatch tail, state 0 writes state 1 and returns, state 2 returns directly, and states above 9 also return; states 1 and 7 enter their recovered movement branches. This verifies the dispatch tail only, not the transitions that lead into it. On death, wanted/reward and enemy/friend notifications occur before a one-time state-3 transition. That transition creates a 1.5–2.999 s timer, copies direction, creates drift with magnitude factor `0.05`, emits particles, enables the engine trail, disables three render emitters and hides exhaust. The non-group-8/9 loot branch contains an ARM-observed `nextInt(100) < 0` predicate; since the normal bounded result is 0–99, its intended behavior is unresolved. Fighter fixtures and ARM object builds passed, but no complete game frame or live death sequence was verified.

## Auto-turret targeting and fighter firing gate

`PlayerEgo::handleAutoTurret(int)` at `0x9ca78` selects an eligible enemy when its accumulated timer exceeds 3,000 ms. It computes distance from the ego position to each candidate's virtual position, truncates the length to an integer, and retains the nearest candidate strictly inside the initial 60,000-unit limit. Dead, inactive, friendly and blocked candidates are filtered in the audited path. The no-target/timeout branch stops weapon slot 2.

After selection, the target matrix direction predicts a point 1,500 units ahead; that point is stored at `PlayerEgo +0xec` and transformed into ship/turret-local direction. Horizontal error beyond ±0.05 rotates roll and turret geometry; vertical error beyond ±0.05 adjusts the look accumulator and turret geometry. The report identifies a 200-unit divisor, literal `0.000244140625f` and `6.2831855f`, vertical limits `-500/70`, and a 500 ms fire-stop threshold. These are recovered constants and control-flow details, not a claim of accurate live aiming. A focused host smoke simplified matrix math.

`PlayerFighter::update(int)` has a distinct automatic firing gate. With fighter `+0x12e` set, `+0x12c` clear, a target at Player `+0x148`, and no `doesNeverAttack` restriction, local direction X/Y must be strictly within ±`shootError` (`+0x1a8`) and the target-position delta must be strictly within ±35,000 on each axis. Additional target active/dead state, fighter byte `+0x25`, and a docked-height exception select firing or stopping. The fighter's `shootingFlag` at `+0x2b5` records whether a later invalid-target transition must stop shooting. `dt` is passed as the low/high words of the long-long shoot parameter; the `shoot` return value is ignored. The initial value of `+0x2b5` outside observed transitions remains unknown.

These paths are separately reconstructed and tested with host fixtures; the reports do not establish live auto-aim accuracy, full fighter-frame behavior or device runtime.

## PlayerFighter steering, matrix movement and reactions

The Android `PlayerFighter` constructor at `0xdc2f8` writes rotate `2.0f` at `+0x1a4` and `shootError = 0.00762939f` at `+0x1a8`. It also stores bit patterns `0x443b8000` and `0x41723ace` at `+0x294/+0x298`, interpreted as `750.0f` and `15.139357f` by the steering path. Those two values are statically established; the constructor store alone did not establish their meaning. `setShootError(int)` at `0xdccf4` converts the input to float and writes `+0x1a8`.

For state 1/7 normal steering, `update(int)` at `0xded6e` moves the current direction toward the normalized world target by `float(dt * 48) / 65536`, normalizes the result and snaps to the target when the summed component-wise absolute error is below `0.0625`. A five-float angle history at `+0x29c..+0x2ac` feeds the turn estimate. The current angle uses `ACosf` only when the direction dot product is strictly inside `(-1,1)`; a right-vector test against `1.5707964f` determines sign. The averaged angle is scaled by `+0x294` and `+0x298`, then clamped to ±750 for target roll `+0x20c`. Before the five entries are filled, the implementation averages prior entries, so the partial-buffer result lags by one update.

The normal path rebuilds an orthogonal basis with `right = normalize(cross(oldUp, direction))` and `up = normalize(cross(direction, right))`. After the shared roll smoothing join at `0xdf042`, the code builds a Z bank matrix from `smoothRoll / 4096 * π`. If Player byte `+0x68` is clear, displacement uses the direction column times `float(int(currentSpeed * float(dt)))`; an active roll also applies the roll matrix. The resulting local matrix is written through Canvas, copied to Player `+0x04`, and composed with optional subgeometry at Fighter `+0x0c`. When `+0x68` is set, that movement update is skipped. Three particle handles at `+0x130/+0x134/+0x138` are toggled from that byte in either case. The byte's wider meaning is not inferred here.

After reference-matrix update, byte `+0x13e` gates landmark then enemy reaction passes. Each pass skips null entries, rejected `outerCollide` results and zero projection vectors. Its first eligible candidate steers using `(projection - direction) * (currentSpeed * 0.03f)`, normalizes the result into `+0x9c`, updates geometry direction and advances position by `currentSpeed * float(dt)`; the enemy pass can still run after a landmark response. Virtual `push(dt)` is called at the end of the branch. These method-level host fixtures cover the listed branches at `-O0/-O2`, but do not validate a complete original game frame; some other `update` state paths remain unrecovered.

## PlayerFighter state dispatch and docking

The following branches are recovered from Android 2.0.16 `PlayerFighter::update(int)`. They describe separate method fixtures and assembly ranges, not a fully validated AI or game frame.

| State/path | Confirmed behavior | Boundary |
| --- | --- | --- |
| 3 → 4 | During the timer, rotates drift and translates by the direction vector times `dt * currentSpeed`. At expiry starts an explosion, stops emitters, sets bomb force to `50 + nextInt(50) * 0.01`, generates a normalized three-axis impulse from `nextInt(200)-100`, releases an occupied point and transitions to state 4. A cargo branch calls `createCrate(4)` for group 9 and `createCrate(0)` otherwise; the group-9 argument is present in ARM even though the current callee treats it as the default. | Controlled host fixture; visual explosion and real crate contents unverified. |
| 4 | Advances the timer; while active, repeats drift/movement and updates the explosion with the target-follow camera. A crate-force gate requires cargo, an active Player, `dt >= 1` and crate geometry. Force decays by `0.98f` and is floored to zero below `0.05f`; crate rotation retains integer truncation in `float(int(float(dt >> 1) * 2^-16 * 2π))`. After 60,000 ms and explosion completion it detaches Radar, handles mission-crate loss and releases geometry. | Method fixture covers gate/cleanup; ownership and complete frame are not proven. |
| 5 | May hide main or subgeometry after campaign mission 2. Reactivation requires a target and each `resetVecC` component strictly inside ±the integer radius at `+0x128`; equality does not reactivate. Success sets state 1, shows geometry and activates Player. Fighter byte `+0x12f` can also trigger `pirateStationAction(true)`. | `Player +0x5e` semantics remain unknown. |
| 6 | Multiplies current speed by `1.1f`, moves by the integer-truncated product of speed and `dt`, and calls `setDead()` only above `100.0f`. | Controlled fixture; no full frame. |
| 8 | State 1/7 docking setup picks the nearest navigation point; a changed point releases the old lease. Integer distance `< 2000` enters docking approach, otherwise the navigation point is stored at `+0x164`. The near path creates a 3,000 ms `EaseInOutMatrix`. Arrival compares integer distance against a ship-kind table at `0x1fe130` (same 64 entries as the Level hangar-offset table); strict less-than enters state 9. The far path advances easing by `dt` and applies `(objectPosition - getPosition()) * dt * 0.0006f`. | Point selection and easing are mocked; physical docking and upstream null preconditions unverified. |
| 9 | Accumulates dock time at `+0x2bc`. For mission type 184 at docking type 1, a derived count uses elapsed time divided by `1500.0f`, or `200.0f` when Fighter `+0x7c` is 51. Mission 94 has a ship-capacity gate. Equality with route docking time waits; only strictly greater time restores exhaust, advances the waypoint, returns to state 1, enables damage emitters when gated and releases the occupied point. | Mission/route lifecycle is mocked; field `+0x2c0` is a derived count in this branch, not a confirmed passenger field. |

For state 1/7, accumulated damage strictly above 40% of maximum HP sets a 10,000 ms response timer. Once the timer exceeds 5,000 ms, a pending damage response or an RNG draw strictly below `boostProb` starts `5000 + nextInt(3000)` ms of speed response. Target speed is `5.5f`, target rotation `1.3f`; speed changes by `1.05f` toward a higher target or `0.95f` toward a lower one. These thresholds are source-backed; the method fixture uses mock RNG and route services, and the later unresolved shooting/orientation tail still prevents a complete movement claim.

`PlayerFighter::push(int)` at `0xdfdc8` reads timer/duration at `+0x104/+0x108`, rotation at `+0x118/+0x120`, vector at `+0x10c`, and signed 64-bit `dt` at `+0x1d0`. The translated vector is scaled by `dt`, current speed and `(2 - fraction) * 3 * (duration / 5000)`. The geometry matrix is multiplied by the identity-based rotation only for positive `dt`; the implementation retains the one-last-update behavior at timer expiry. Production-method fixtures checked signed/64-bit delta and transform order at `-O0/-O2`, not visible motion in a game frame.

`PlayerFighter::setPosition(float,float,float)` at `0xdcbb8` stores XYZ at `+0x58/+0x5c/+0x60`, updates geometry and the working vector, conditionally resets the trail, then assigns the geometry matrix to the associated Player transform. The `Vector` overload delegates to it. A production-method host smoke checks both trail branches, call order, three coordinates and all 15 matrix elements; it does not exercise a complete LevelScript playthrough.

The constructor at `0xdc2f8` uses bounded `Globals::rnd->nextInt` draws to build a four-waypoint route without duplicate waypoint indices, then constructs a copying `Route` and releases its temporary coordinate array. It also initializes a shared looping station route only when that shared pointer is null. The static route's coordinate payload is omitted. `PlayerFighter::setLevel` at `0xdca30` calls the base setter, obtains the geometry reference matrix, registers five particle sets across Level managers at `+0x74/+0x78/+0x84/+0x8c`, stores the returned handles at `+0x1a0/+0x80/+0x84/+0x134/+0x138`, and disables emission after registration. Particle-set identifiers and resource payloads are omitted. Focused method fixtures check the calls and handles; these are not live level-transition observations.

The mission-crate setter at `0xdcb18` writes the flag at `+0xd0`, clears the loot-list pointer at `+0x50` before allocation, then obtains the mission through `Globals::status`. Mission type 5 selects one fixed loot entry and other mission types select a different fixed entry; quantity is one. Item identifiers and payload data are omitted. The method smoke covers both flag values and type branches; a full mission-ship creation run and null-mission behavior are unverified.

## PlayerFighter reset, cloak and revive

`reset` at `0xdc934` assigns zero vectors to `+0x90`, `+0x164` and `+0x170`, clears mission-crate flags `+0x68/+0x69`, crate-lost byte `+0x6a`, and cloak timer/duration `+0x2c8/+0x2cc`. It does not clear `+0x2c0` in the observed body. `setCloakingPossible` at `0xdcd9c` sets the timer to duration plus one. `cloak(int,bool)` at `0xdcd58` writes active, duration and bool at `+0x2d0`, `+0x2cc` and `+0x2d9`; for a nonpositive duration it uses `Globals::rnd->nextInt(5000)` before adding 5,000 and 4,000. The separate `handleCloaking` method at `0xdcdbc` restores the saved material mode at expiry and calls `cloak(-1,false)` for either bounded random activation. This is recovered call/state behavior, not proof of the rendered effect in a full frame.

`revive()` at `0xdff5c` preserves the turned-enemy result across `Player::reset()`, reapplies enemy status when needed, assigns an empty string to the fighter name, and calls `KIPlayer::setActive(true)` after clearing the death timer. It then resets the remaining state and selects the ship/loot branch. A production-method fixture with controlled dependencies checked call order, state and both loot branches; real loot content and a full post-revival frame remain unverified.

## Radar ARM64 layout boundary

A separate cross-platform ABI pass replaced 14 ARMv7 raw-offset reads with typed member accesses across `Radar::draw`, `Radar::drawCurrentLock` and `Radar::stationLocked`. The audited field-offset pairs for ARMv7 → AArch64 are `0x4c → 0x70`, `0x1b0 → 0x21c`, `0x42 → 0x66`, `0x71 → 0xa9`, and `0x128 → 0x17c`; the report preserves byte-width reads for the four flag fields and does not infer extra semantics from these offsets. One station-flag byte differs by binary: `+0x71` in Android 2.0.16 and `+0x6d` in a separate build.

The same audit restored seven radar layout metrics at `Layout+0xb0..+0xc8` and eight HUD metrics at `Layout+0x218..+0x234`. It checked 15 production-constructor values per profile for ordinary, Retina, iPad HD and N9 layouts, plus 136 function comparisons with no skipped functions. This validates those scoped fields and build comparisons, not complete per-profile ARMv7 layout parity or live rendering.

## Turret equipment, host placement and camera

Auto-turret updates have an earlier gate in `PlayerEgo::update` at `0x9ce38`: equipment must be present at `+0x180`, auto-turret enabled at `+0x355`, and, when market-system byte `+0x354` is set, the signed 64-bit script time at `LevelScript +0x08` must reach 10,000. The audited ARM path does not null-check the script pointer. This is a recovered branch condition, not a recommendation to reproduce unsafe assumptions in other code.

`PlayerEgo::checkForTurret` (`0x9b340–0x9b778`) builds the base, yaw and root geometry, attaches child transforms, assigns animation state and updates the retained extra node's visibility. The recovered ARM layout stores base/yaw/root/extra pointers at `+0xdc/+0x28/+0x2c/+0x30`; cloak materials are placed at `+0x38c/+0x390`. These field offsets correct earlier aliases in the reconstruction.

`Level::createFighterTurrets` (`0xbc2dc`) recognizes host kinds `0x2d` and `0x33`, makes the turret invulnerable, copies maximum hitpoints from its host, and provides a host-relative offset to `PlayerTurret::setHost`:

| Host kind | Offset `(x, y, z)` | Group |
| --- | ---: | ---: |
| `0x2d` | `(0, 172.25, -460.7)` | 8 |
| `0x33` | `(0, 470, -83)` | 0 |

`PlayerTurret::update` rotates this offset by the host matrix before placing turret geometry. The source-backed values have not been exercised in a live Android scene.

`PlayerEgo::handleTurretView(int)` at `0x9b96c` composes ship, camera-node and camera-mid matrices, then updates the camera at PlayerEgo `+0x174`. Forward movement is gated by both autopilot/stream and docking-point state. Hit shake uses three `nextInt(12)` samples scaled by `0.001` and clears after 1,000 ms; boost clamps strength at `+0xc8` to 2–8 and uses three `nextInt(2 * strength)` samples scaled by boost percentage and `0.0015`. The path clears angle accumulators at `+0x100/+0x104`, calls roll and assigns the resulting player transform. A deterministic host fixture checked call order, gates and bounds, not live camera feel or device execution.

## Rocket targeting, call contracts and sentry setup

Android 2.0.16 `RocketGun::update` starts at `0x15ecd8`; `seekEnemy` starts at `0x15f44c`. The recovered call map uses typed matrix rotation, direction extraction, vector cross/normalize, assignment and scalar multiply operations. In `seekEnemy`, normalization calls are distinct `AEMath::VectorNormalize` operations; the older reconstruction routed several sites through one unrelated rotation helper. `update` also passes the transform's actual local matrix as the mutable input to `MatrixSetTranslation`, with the returned matrix held separately. This preserves the observed input/output contract. Host/native and ARM builds passed in the cited report, while live missile steering and Android rendering remain unverified.

A separate Android-layout audit identifies the homing target index in `KIPlayer +0x38`; cached XYZ occupy `+0x2c..+0x37`, so `+0x34` is cached Z, not an enemy-list index. The index is read by `RocketGun::seekEnemy`. This offset is build-specific: the cited Kirito build uses a different layout. A bounded native probe confirmed the corrected target field with positive and negative cached Z, but its mission services were fixtures and it was not a natural playthrough. Only the Android layout fact is included here; GOF1 campaign outcomes are excluded.

`Level::createSentryGuns` at `0xbc1f4` creates nine sentry objects when equipment sort `0x27` is present, assigns radius/friendship/health state, sets their position to `(50000.0f, 50000.0f, 50000.0f)`, deactivates each one and then appends it to the enemy collection. The order and coordinate literal are established by Android ARM; no live sentry spawn or activation was tested.

## BombGun, rocket companions, mines and sentry pool

A separate workspace evidence pass describes native weapon construction and update behavior alongside later Godot adaptations. Only the original Android behavior below is included; mesh/resource maps, source asset names and Godot scales/material policies are omitted.

| Family | Android-observed native behavior | Boundary |
| --- | --- | --- |
| `BombGun` | `Level::createGun` sets `simpleMesh` from item attribute 15. When false, `BombGun::BombGun` (`0x1475cc`) takes the composite path and attaches a secondary `AEGeometry`; the constructor bypasses that path for the `simpleMesh` case, item index 232, or native type 34. | The workspace report audits a bounded set of bomb items; it does not recover their explosion/damage/timing behavior. |
| `RocketGun` | `RocketGun::RocketGun` at `0x15e8f8` has explosive/EMP branches that create a companion `AEGeometry` and attach its transform under the primary rocket transform. | Establishes construction topology only; final companion material, animation, GPU state and appearance remain unverified. |
| `MineGun` | Constructor `0x156478` creates one `Explosion` slot and ready flag per `Gun::count`; explosion type is `7` when `gun->damage == 0`, otherwise `0`. `update` at `0x1566ec` starts an explosion for a hit flag and computes rumble percentage as `1 − min(distance, 30000) / 30000`. Rumble frequency is `50`, the timer caps at 2,000 ms and fades linearly. When an explosion ends, ignition is cleared and the pool slot is reset. | Method behavior is recovered from Android code and bounded test reports; live gameplay/render timing is not claimed. |
| `SentryGun` | Constructor `0x15c380`; update `0x15c3d2`. Its pool start is `gun->itemIndex * 3 − 633`. After `gun->hitSmall`, it scans its three-entry window, revives the first non-dying inactive/dead actor, moves it to the firing position, activates it and increments the level counter. `SentryGun::render` is empty. | This is native pool/update behavior; a Godot deployable-sentry implementation is outside this reference. |

The `MineGun` rumble formula is distinct from later Godot distance/radius conversions. No Godot scale, screen-displacement or imported-animation policy is presented as an Abyss Engine formula. Resource-table identifiers for all four families were deliberately left out.

## Verification boundary

## Gamma-ray damage rate and floating-point ABI

`Status::getGammaRayDamagePerSecond(int,int)` at Android ARM `0x0acdc0` returns `float`. The table paths produce floating-point values, and the Android softfp convention returns the float bits in `r0`. The recovered declaration, definition, tables and six scoped callers use `float` directly; this replaces an integer declaration with local union reinterpretations. IDA's function declaration and caller-side `COERCE_FLOAT` support the float type, while a jump wrapper at `0x623dc` was inferred as integer, so wrapper typing must not override the body/caller evidence. The prior integer-and-union route reproduced the expected bits at those six call sites; this type correction is not evidence that the game previously applied incorrect gamma damage. Actual gamma behavior has not been tested in-game.

The focused ARM build compiled 209/209 translation units. Source-shape similarity for this function decreased from 80.1% to 75.9% and strict fuzzy similarity from 71.4% to 71.2%; the new source emitted 28 instructions against 31 original. The full cited comparison retained the exact-match set. Similarity scores measure instruction-shape resemblance, not semantic correctness, and the more explicit float interface scores lower in this case.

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
- [Radar, target lock and HUD feedback](radar.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`GUN_ARM_RECOVERY_2026-10-02.md`, the three `PLAYER_EGO`/collision dispatch reports from 2026-10-24, `PLAYER_EGO_SHOOT_ARM_2026-11-06.md`, `OBJECTGUN_UPDATE_MATH_ARM_2026-10-16.md`, `OBJECTGUN_VISIBLE_ORIENTATION_ARM_2026-10-16.md`, `OBJECTGUN_EXPLOSION_FLOW_ARM_2026-10-16.md`, and `LEVEL_CREATE_GUN_RESOURCE_TABLE_ARM_2026-10-24.md`, `PLAYER_EGO_STOP_SHOOTING_ARM_2026-11-06.md`, `PLAYER_FIGHTER_SHOOTING_ARM_2026-10-23.md`, `PLAYER_EGO_AUTO_TURRET_AIM_ARM_2026-10-14.md`, and `PLAYER_EGO_AUTO_TURRET_SELECTION_ARM_2026-10-14.md`, `LEVEL_FIGHTER_TURRETS_ARM_2026-10-24.md`, `PLAYER_EGO_TURRET_CONSTRUCTION_ARM_2026-10-14.md`, `PLAYER_EGO_TURRET_VIEW_ARM_2026-10-14.md`, and `PLAYER_AUTOTURRET_SCRIPT_TIME_ARM_2026-11-06.md`, `ROCKET_GUN_MATH_CALL_ABI_ARM64_2026-10-26.md`, `NATIVE_ROCKET_TARGET_FIELD_2026-12-01.md`, and `LEVEL_SENTRY_GUNS_ARM_2026-10-24.md`, `gof2_bombgun_fx_recovery_20260720.md`, `gof2_diol_rocket_fx_recovery_20260720.md`, `gof2_secondary_rocket_fx_recovery_20260720.md`, `gof2_minegun_fx_recovery_20260720.md`, and `gof2_minegun_sentrygun_runtime_recovery_20260721.md`, `gof2_flight_physics_hardpoint_evidence_ru.md`, `gof2_weapon_shooting_physics_findings_ru.md` and `gof2_flight_camera_collision_trace_20260721_ru.md`. `NEON_RADAR_HUD_ABI_PASS.md` supplies the bounded cross-architecture Radar offset review. The flight-physics and shooting reports support the bounded projectile-speed summary above; the camera/collision trace supplies the class-specific radius evidence. Godot conversions, asset tables and hardpoint coordinates are excluded; the asteroid runtime-scaled radius remains unresolved.

Additional merged sources: `CREATEPLAYER_WEAPON_CONSUMERS_ARM_2026-10-20.md`, `LEVEL_CREATE_PLAYER_WEAPON_FILE_PAN_ARM_2026-10-20.md`, `WEAPON_FILE_STACK_ASSET_MOUNT_2026-10-17.md`, `PLAYER_FIGHTER_INITIAL_VALUES_ARM_2026-10-15.md`, `PLAYER_FIGHTER_NORMAL_STEERING_ARM_2026-10-23.md`, `PLAYER_FIGHTER_MATRIX_MOVEMENT_ARM_2026-10-23.md`, `PLAYER_FIGHTER_REACTION_ARM_2026-10-23.md`, `PLAYER_FIGHTER_REVIVE_ARM_2026-10-24.md`, `PLAYER_FIGHTER_CLOAK_EFFECT_ARM_2026-10-20.md`, `PLAYER_FIGHTER_CLOAK_RESET_ARM_2026-10-15.md`, `PLAYER_FIGHTER_STATE3_ARM_2026-10-22.md`, `PLAYER_FIGHTER_STATE4_ARM_MAP_2026-10-22.md`, `PLAYER_FIGHTER_STATE5_ARM_2026-10-22.md`, `PLAYER_FIGHTER_STATE6_ARM_2026-10-22.md`, `PLAYER_FIGHTER_STATE8_NEAR_DOCK_ARM_2026-10-22.md`, `PLAYER_FIGHTER_STATE8_FAR_DOCK_ARM_2026-10-23.md`, `PLAYER_FIGHTER_STATE9_DOCK_WAIT_ARM_2026-10-23.md`, `PLAYER_FIGHTER_DOCKING_SETUP_ARM_2026-10-23.md`, `PLAYER_FIGHTER_SPEED_RESPONSE_ARM_2026-10-23.md`, `PLAYER_FIGHTER_PUSH_ARM_2026-10-20.md`, `PLAYER_FIGHTER_MISSION_CRATE_ABI_ARM_2026-10-21.md`, `PLAYER_FIGHTER_UPDATE_ALLEGIANCE_ARM_2026-10-21.md`, `PLAYER_FIGHTER_TARGET_SEARCH_ARM_2026-10-21.md`, `PLAYER_FIGHTER_WINGMAN_TARGET_VALIDATION_ARM_2026-10-21.md`, `PLAYER_FIGHTER_WINGMAN_ROUTE_ARM_2026-10-21.md`, `PLAYER_FIGHTER_ROUTE_ARM_2026-10-15.md`, `PLAYER_FIGHTER_ROUTE_HANDOFF_ARM_2026-10-21.md`, `PLAYER_FIGHTER_POST_TARGET_COMMAND_ROUTE_ARM_2026-10-21.md`, `PLAYER_FIGHTER_UPDATE_PRELUDE_ARM_2026-10-15.md`, `PLAYER_FIGHTER_FOLLOW_CAMERA_POINTER_ARM_2026-10-21.md`, `PLAYER_FIGHTER_SET_POSITION_ABI_ARM_2026-10-20.md`, `PLAYER_FIGHTER_SET_LEVEL_ABI_ARM_2026-10-15.md`, `PLAYER_FIGHTER_DAMAGE_PARTICLES_ARM_2026-10-21.md`, `PLAYER_FIGHTER_FREELANCE_DEATH_ARM_2026-10-21.md`, `PLAYER_FIGHTER_ROLL_ARM_2026-10-20.md`, and `PLAYER_FIGHTER_ROLL_BYPASS_ARM_2026-10-23.md` and `PLAYER_EGO_KILL_LIBERATOR_ARM_2026-10-24.md`.
