**English** · [Русский](ru/player-ego.md)

# PlayerEgo flight, docking and survival systems

**Galaxy on Fire 2 HD · Android ARMv7 · player-ship runtime contracts**

`PlayerEgo` binds the player ship to flight, asteroid mining, navigation-point docking, cloak, emergency protection and death/revival flows. This article consolidates selected Android ARM method contracts. The ARM32 object model is separately asserted as `sizeof(PlayerEgo) == 0x3a0`; host method fixtures do not substitute for a live ARM32 game run.

## Flight and steering

`PlayerEgo::moveToPosition(Vector,bool,float)` at `0x9c6d4` stores its target at `+0xec`, normalizes target displacement, blends it with the current direction using truncated frame time × requested speed / `4096`, and stores the normalized result at `+0x164`. Optional steering tracks five signed angle samples at `+0x290`, returns a clamped turn value using limit `+0x284` and scale `+0x288`, then faces and moves the ship, applies rotated strafe displacement and updates the player position cache. Steering-history constructor state is distinct from the limit; autopilot reset clears the history index, not the limit.

`PlayerEgo::roll(int)` at `0x9bbf8` caps the frame amount at 60. It resets roll state only when the matrix component is positive and the absolute paired component is below `0.015`. Upright bank rates are `0.00025` or `0.00035`, split at magnitude `0.3`; inverted rate is `0.00075`. Direction reversal and autolevel use `0.00035` and `0.0002` respectively. The final rotation angle is `rate * cappedFrameAmount`; an unordered float case is handled by the ARM branch rather than an assumed comparison.

In the autopilot branch of `PlayerEgo::update` (`0x9e1b2–0x9e20c`), bank approaches the signed turn from `moveToPosition` by `handling * dt * 0.012345679`, clamps at the target, and copies the result from `+0x280` to `+0x27c` before composing the player matrix. The vector overload `setPosition(Vector)` at `0x9b948` tail-branches to the three-float overload with `x/y/z` in the argument registers. These are source-backed ARM call/math contracts; no full flight runtime is claimed here.

The update block at `0x9db60–0x9dd18` handles volatile cargo after collision dispatch. It accumulates `Player::flShake` from the maximum absolute change in the two steering components, scaled by `dt * 0.001 * 0.5`; shake at least `1` kills the player unless planet or stream docking is active and starts a type-12 explosion at scale `0.7` when needed. Without volatile goods, shake resets to zero. Depleted gamma hitpoints independently kill the player unless planet docking or the low `docked` byte suppresses the branch; stream docking alone does not. Extracted-method host smokes cover the predicates and effects, but the original-asset gate did not reach a runnable collision frame.

## Level binding and particle-set handles

`PlayerEgo::setLevel` at `0x9b0b8–0x9b148` stores the `Level*` at `PlayerEgo+0x0c`, adds particle set 9 to the first level manager and disables its emission. When the campaign mission is at most 1, it also adds sets 15 and 42 to the second and third managers; returned handles are stored at `+0x2fc`, `+0x300` and `+0x304`. The bounded Pan gate exercised both the normal mission-50 and early-mission paths through the production method, but manager operations were observer services and did not verify particle allocation or rendering.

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

## Related entries

- [Flight HUD and ship control](flight-hud.md)
- [Combat and weapons](combat.md)
- [Status and mission records](status.md)
- [ARM layouts and ABI](native-abi.md)
- [Class and function catalog](catalog.md)
