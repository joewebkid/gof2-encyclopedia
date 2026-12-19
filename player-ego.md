**English** · [Русский](ru/player-ego.md)

# PlayerEgo flight, docking, survival and adjacent Player runtime systems

**Galaxy on Fire 2 HD · Android ARMv7 · player-ship runtime contracts**

`PlayerEgo` binds the player ship to flight, asteroid mining, navigation-point docking, cloak, emergency protection and death/revival flows. This article consolidates selected Android ARM method contracts. The ARM32 object model is separately asserted as `sizeof(PlayerEgo) == 0x3a0`; host method fixtures do not substitute for a live ARM32 game run.

## Flight and steering

`PlayerEgo::moveToPosition(Vector,bool,float)` at `0x9c6d4` stores its target at `+0xec`, normalizes target displacement, blends it with the current direction using truncated frame time × requested speed / `4096`, and stores the normalized result at `+0x164`. Optional steering tracks five signed angle samples at `+0x290`, returns a clamped turn value using limit `+0x284` and scale `+0x288`, then faces and moves the ship, applies rotated strafe displacement and updates the player position cache. Steering-history constructor state is distinct from the limit; autopilot reset clears the history index, not the limit.

`PlayerEgo::roll(int)` at `0x9bbf8` caps the frame amount at 60. It resets roll state only when the matrix component is positive and the absolute paired component is below `0.015`. Upright bank rates are `0.00025` or `0.00035`, split at magnitude `0.3`; inverted rate is `0.00075`. Direction reversal and autolevel use `0.00035` and `0.0002` respectively. The final rotation angle is `rate * cappedFrameAmount`; an unordered float case is handled by the ARM branch rather than an assumed comparison.

In the autopilot branch of `PlayerEgo::update` (`0x9e1b2–0x9e20c`), bank approaches the signed turn from `moveToPosition` by `handling * dt * 0.012345679`, clamps at the target, and copies the result from `+0x280` to `+0x27c` before composing the player matrix. The vector overload `setPosition(Vector)` at `0x9b948` tail-branches to the three-float overload with `x/y/z` in the argument registers. These are source-backed ARM call/math contracts; no full flight runtime is claimed here.

The update block at `0x9db60–0x9dd18` handles volatile cargo after collision dispatch. It accumulates `Player::flShake` from the maximum absolute change in the two steering components, scaled by `dt * 0.001 * 0.5`; shake at least `1` kills the player unless planet or stream docking is active and starts a type-12 explosion at scale `0.7` when needed. Without volatile goods, shake resets to zero. Depleted gamma hitpoints independently kill the player unless planet docking or the low `docked` byte suppresses the branch; stream docking alone does not. Extracted-method host smokes cover the predicates and effects, but the original-asset gate did not reach a runnable collision frame.

## Level binding and particle-set handles

`PlayerEgo::setLevel` at `0x9b0b8–0x9b148` stores the `Level*` at `PlayerEgo+0x0c`, adds particle set 9 to the first level manager and disables its emission. When the campaign mission is at most 1, it also adds sets 15 and 42 to the second and third managers; returned handles are stored at `+0x2fc`, `+0x300` and `+0x304`. The bounded Pan gate exercised both the normal mission-50 and early-mission paths through the production method, but manager operations were observer services and did not verify particle allocation or rendering.

## Constructor equipment and stored material state

The Android constructor clears the cloak/charge bytes at `+0x1ac`. It selects the integrated cloak path or the first ship equipment of sort 21; when equipment exists it stores the item at `+0x1b0`, initializes charge to `-1` at `+0x208`, reads attributes 35/36 into `+0x210/+0x214`, and registers its associated sound. The integrated path reads the global item table directly; the item-table entry and sound ID are resource data and omitted here. The recharge maximum at `+0x368` is read from `Globals::options +0x2c`; Android ARM selects `5000`, `7000`, `9000` or `12000` at difficulty thresholds `0.0`, `0.6` and `1.1`. These option bytes are read as packed data, so the reconstruction uses `memcpy` rather than aligned or aliased integer access.

The same constructor writes zero to offsets `+0x314/+0x318/+0x31c`, `+0x30c/+0x310` and `+0xac` before `setShip`. The destructor at `0x9a0a4` does not read or release `+0xac`; the active effect is deleted in the expiry branch of `update` at `0x9e716–0x9e748`. Whether an unused effect can be transferred or discarded by another lifecycle is unresolved. The constructor-fragment smoke checks field initialization and absent/equipped/integrated cloak paths, not full construction or live ARM32 behavior.

During `setShip`, the original reads the ship mesh material pointer at `Mesh+0x30`, loads the integer mode at `Material+0x20`, and saves it at `PlayerEgo+0x394` for later cloak restoration. This is a material-mode value, not a material-list pointer. The production-fragment test confirms the stored integer for its supplied material, but does not exercise live rendering.

The constructor also creates a `0x1c`-byte `MovingStars` object and stores its pointer at `PlayerEgo+0xf8` before calling `Player::getCombinedHP`. The camera pointer field at `+0x178` is cleared separately; `+0xf8` is not that camera field. The `PlayerEgo` destructor does not release the `+0xf8` object in the observed body, so ownership beyond that path remains open.

In `PlayerEgo::update`, the tractor beam pointer at `+0x1b4` is updated first when present. The repair-beam array at `+0x1b8` is then traversed and each beam receives the stored frame time at `+0x134`, current Radar, Level at `+0x0c` and HUD. The destructor releases the repair-beam array and its elements; this does not establish ownership of emergency geometry at `+0xac`. A host fixture checked absent/tractor/repair/both cases and argument order, but did not run live beam effects.

The supernova-protection constructor branch is gated by a supernova system/orbit and the matching ship equipment. It initializes the protection flag and sound field, creates a root `AEGeometry` at `+0x34`, then creates and attaches two child geometries in the observed order before destroying their temporary wrappers. The destructor releases that root. Resource and sound identifiers are omitted. An extracted constructor-tail fixture covers ordinary space and both protected sound-selection branches; it is not a full constructor or live ARM32 effect test.

## Level::createPlayer allocation and entry gates

Android 2.0.16 ARM `Level::createPlayer` at `0xaf1bc` allocates `Player` with size `0x114` at `0xaf232`, runs its constructor at `0xaf250`, applies max shield/armor setters at `0xaf262` and `0xaf274`, writes byte `Player+0x69` at `0xaf27a`, then begins allocating `PlayerEgo` (`0x3a0` bytes) at `0xaf282`. The byte remains named `field_69`; its gameplay meaning is not established. ARM class-size assertions preserve the recovered sizes. Host allocation must use host `sizeof` because its pointer-rich types exceed ARM sizes; that host layout accommodation is not a change to the ARM ABI.

The audited continuous gate enters from `Level::init`, passes `createSpace`, then reads the active `Status::ship` and equipment and calls `Ship::getUsedSlots` three times at `0xaf208`, `0xaf214` and `0xaf222`. A later bounded gate crosses the real `Player` constructor, hull/shield/armor writes, sets three empty gun buckets and exercises the Y-axis starting rotation (calculated from `Level+0x138`, with the observed signed fixture values `±1600`). A separate production-method fixture checks weapon damage and fire-rate factors as float bit patterns: ARM moves returned words directly into VFP float registers at `0xaf47c–0xaf480`, `0xaf49a–0xaf49e` and `0xaf4d4–0xaf4dc`; it does not convert integer numeric values to float.

These are staged host/device fixture gates with explicit boundaries. Empty equipment and test services limit them: the full production `PlayerEgo` construction/equipment branch, nonempty gun buckets, original weapon-position loading in this continuous route, return from `createPlayer`, completion of `Level::init` stage 0 and a playable frame are not established by this evidence. See [ship fitting](materials.md) and [ARM layouts and ABI](native-abi.md).

## Asteroid approach and mining handoff

`dockToAsteroid(KIPlayer*,Radar*)` at `0x9f4a0` stores the first argument as the asteroid target at `PlayerEgo+0x1bc`; the second argument is the Radar used to unlock the target during teardown. `approachAsteroid` at `0x9f570` checks the stored target's dying/dead state, updates the mining game, then checks that same target again. Stage-zero approach computes asteroid-minus-ship displacement, truncates its length to an integer, and compares it with `+0x1d8`. Outside the threshold, steering speed is `min(shipHandling + 2.7, 4.0)`. Near the threshold, thrust/exhaust/camera state changes and normalized up/direction vectors are saved; readiness follows the source angle/timer conditions, then mining state 1 begins when the readiness byte is set. The exact asteroid flag name remains unresolved.

For navigation-point docking, `dockToDockingPoint` at `0x9f9f4` builds a world waypoint from the target transform and held `SpacePoint`. It constructs a 3,000 ms ease from the current ship matrix to the translated destination. Dock-point approach uses `min(handling + 2.7, 4.0)` outside the distance gate. State 2 and state 3 glide rates are `0.0006` and `0.0012`; state 3 exits when integer-truncated distance is below `200`. Both docking entry routes reset the three-float vector at `+0x1c8`. Teardown in `PlayerEgo::update` checks whether the stored target is dying/dead and passes the saved Radar into asteroid teardown. The original does not guard every null target/ease branch; a null active asteroid target can dereference during teardown, so it is not safe to infer general null tolerance.

## Cloak charge and active lifecycle

`toggleCloaking` at `0x9a708` consumes the configured cloak amount from cargo and emits the associated HUD charge/activation events. Activation applies the cloak material mode to the hull and optional turret, starts shader animation channels in source order and calls the shared sound service.

During `PlayerEgo::update` at `0x9ce38`, a charging cloak accumulates stored frame time. Activation occurs only when `cloakCharge > cloakDischargeMax` (strictly greater); exact equality does not activate. While cloaked, charge and a 64-bit status counter advance. The first 2,000 time units fade one shader channel and transform alpha, while another channel advances throughout. The child transform hides only above 25% progress and returns below 25% during fade-out. When `cloakCharge > cloakChargeMax`, the cloak flag clears, recharge starts, sound is called, saved material mode is restored and present turret materials are restored. Recharge expiration uses the cloak timer and a separate HUD event; it is not the emergency timer.

## Emergency system and death/revival

`tryToStartEmergencySystem` at `0xa106c` refuses activation when emergency geometry is absent, its timer is nonzero, or player hitpoints exceed one. On activation it sets hitpoints to one, copies configured duration into the timer, clears vulnerability, removes the first ship equipment with sort 27 and invokes the sound service with zero gain. `MGame::gameOverCheck` calls this transition before ordinary game-over handling.

The emergency visual update is later in `PlayerEgo::update`: it requires geometry and a positive timer, advances the timer after repair and before `Player::update`, clears vulnerability, transforms the effect offset by the player matrix, advances mesh animation by `delta * 0.001`, and scales through 5% entry/exit ramps around the configured duration, multiplied by configured size. On expiry it performs the final transform update before deleting the geometry, restoring vulnerability and clearing the status field. Geometry ownership across ship replacement or ego destruction remains unresolved.

`explode()` at `0xa13e0` enables particle emission on every call but does not restart effects if an explosion object already exists. On first entry it deactivates the follow camera and player, creates an `Explosion`, stops the current music and ship/engine sound events, and hides exhaust. `revive()` at `0xa14a4` disables the particle system, destroys and clears an existing explosion, reactivates camera/player, restarts music and ship sound, shows exhaust, restores hull/armor, moves the player to `(0,0,10000)`, restores forward/up vectors and clears the explosion timer. `endExplosion()` resets a non-null `Explosion` object; its direct live caller was not identified in the reviewed reports.

## Evidence boundaries

The cited source-extracted host checks exercise selected branch behavior with substituted game services and simplified matrices. They do not prove live ARM32 flight, mining, sound, shader appearance or a full gameplay transition. Function-shape scores and dated verifier counts are omitted. Confirmed Android addresses and formulas are kept above; unresolved target-name/null-reachability questions remain explicit.

## Adjacent player entities and native layouts

`Player` is the shared Android ARMv7 base object allocated at `0xaf232` by `Level::createPlayer`; this build uses size `0x114`. Selected contracts recovered at `Player::reset` (`0xa2a70`), `damage` (`0xa31c0`), `update` (`0xa4110`), and the EMP path use the original fields and byte widths. The documented recovery clears damage and EMP accumulators and the turned-enemy byte while preserving `spawnedFlag`; EMP elapsed time is a 32-bit field at `+0xe8`, cumulative EMP damage is 32-bit at `+0xdc`, and the disabled flag is byte-sized. `damageGamma` at `0xa2f62` follows the ARM less-or-equal-zero condition, including its NaN branch. These are selected ARM body/layout findings, not proof that all `Player` methods are complete.

The Player family recovery reports source-shape, build and bounded host-body evidence, not a running-game result. Their fixed-family comparison does not imply semantic completeness or byte-exactness of every body. The separate `PlayerTurret` report also leaves large `update`, `pickEnemy`, and `handleRotation` bodies non-exact. ABI corrections establish fields and call targets; scene behavior still requires runtime validation.

`PlayerCreature` is an ARM32 `0x180`-byte `KIPlayer`-derived object. Its corrected tail includes `lastElapsed +0x124`, `raging/hooked/caught +0x128/+0x129/+0x12a`, `rageScale +0x12c`, `maxEndurance +0x134`, and `rageMatrix +0x144`. Two duplicate derived declarations had displaced fields that are inherited as `KIPlayer::crateGeometry +0x78` and `KIPlayer::type +0xac`. Its Android kind table is `{1,1,1,0}`. Construction, reset, update-global routing and selected death effects are statically checked; creature spawning and effects in a running game remain unverified.

`PlayerGasCloud::update` at `0x1769b4` uses shared Globals for canvas, sound, items and campaign hints. Shard life changes by `0.08 × dt`; pickup requires distance `<800`, elapsed time `≥2000`, turret mode and timer `≥−1499`, after which the timer becomes `−1500`. Uncollected shards use the `1500`-time scale and a proximity fade `(distance−800)/2700` below `3500`. Homing uses normalized `(turretPosition−shardPosition)` and equipment attribute `49`. Pickup creates a new item instance with `Item::makeItem(1)` before adding cargo. The associated hint index is `0x2d`, established from the global symbol location. The update has build and focused comparison evidence; save/reload persistence of the hint and real gameplay remain open. The separate explosion behavior is summarized in [combat](combat.md).

`PlayerStaticFar::update(int)` at `0x11c2e0` returns for null geometry, reads the camera through `Globals::Canvas`, and uses signed integer position fields at `+0x124/+0x128/+0x12c`. At distance at most `295001`, it sets unit scale and the integer-derived position. The far path places the object at radius `295000.0f` from the camera and applies a quantized uniform scale using `4096.0f` and `1/4096`. A source-extracted host gate checked both distance branches at `-O0/-O2`; camera/geometry behavior in the live game was not observed.

`PlayerJunk` death handling at `0x15e798` uses shared sound and random services. Its loot gate is `nextInt(100) ≤ 9`; when selected it adds item 99 in quantity `nextInt(10)+1` and creates crate type 3. No drop deactivates the player and clears its Radar reference. The death particle lifetime argument is `-1.0f`. Build and focused comparison passed; actual loot, audio and effects in game remain untested. Exact loot identity is omitted from published resource tables.

`PlayerEgo::setRotation` and `rotate` use `Globals::Canvas` and `TransformGetLocal`, then `AEMath::MatrixSetRotation` at `0xa13bc` / `0xa135e`. `PlayerEgo::draw` uses a full 60-byte `Matrix` for assignment; `setShip` uses typed `Vector` assignment for the emergency vector. These corrections replace uninitialized/null helper routes; focused ARM comparisons are exact for the two rotation calls, while `draw` and `setShip` remain non-exact. Device rotation/emergency behavior is unverified.

## Related entries

- [Flight HUD and ship control](flight-hud.md)
- [Combat and weapons](combat.md)
- [Status and mission records](status.md)
- [ARM layouts and ABI](native-abi.md)
- [Class and function catalog](catalog.md)

## Merged ARM research notes

`PLAYER_EGO_CLOAK_CONSTRUCTOR_ARM_2026-10-15.md`, `PLAYER_EGO_EMERGENCY_CONSTRUCTOR_ARM_2026-10-14.md`, `PLAYER_EGO_SHIP_DEFAULTS_GATE_2026-10-20.md`, `PLAYER_EGO_ORIGINAL_MATERIAL_MODE_ARM_2026-10-14.md`, the selected current offsets from `PLAYER_EGO_ABI_LAYOUT_GAP_ARM_2026-10-14.md`, `PLAYER_EGO_BEAM_UPDATE_ARM_2026-10-14.md`, `PLAYER_EGO_MOVING_STARS_ARM_2026-10-20.md`, `PLAYER_EGO_MOVING_STARS_PREFIX_GATE_2026-10-20.md`, and `PLAYER_EGO_SUPERNOVA_CONSTRUCTOR_ARM_2026-10-14.md`. Synthetic Ship fixture values, resource payloads and superseded intermediate class layouts are excluded.
