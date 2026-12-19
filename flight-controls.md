**English** · [Русский](ru/flight-controls.md)

# Flight controls, manoeuvres and jump drive

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `PlayerEgo`**

This entry consolidates selected input, manoeuvre, waypoint, boost and jump-drive findings. Addresses and offsets refer to the cited Android build. Host fixtures test extracted production logic with simplified matrix or audio behavior; they do not establish live flight feel or device runtime.

## Control-rate formulas

The `PlayerEgo::right`, `left`, `up` and `down` ramps use the options record at `Globals::options +0x11`. Depending on the selected branch, the rate is read from `+0x14` or `+0x18`.

| Input path | ARM-backed calculation |
| --- | --- |
| Cursor steering yaw | `min(rate × 25 / 6, 280)` |
| Cursor steering pitch | `rate × frameTime / 12` |
| Non-cursor yaw | `rate × frameTime / ((3.3 − sensitivity) × 20)` |
| Non-cursor pitch down | Same denominator, with `+0x18` sensitivity multiplied by `1.45` |
| Non-cursor pitch up | Same denominator, with `+0x18` sensitivity multiplied by `1.25` |

On right input, ARM stores the negated unadjusted handling value in `yawRamp`. These formulas were checked against Android Thumb branches and constants. A helper smoke exercised both settings paths, pitch directions, cursor mode and the yaw cap; player feel in a live session was not tested.

## Movement and input contracts

The mobile HUD reports a radial-clamped analog vector: each axis is within `[-1, 1]`. `MGame::OnUpdate` at `0x17c8d8` dispatches yaw/pitch input with signed square shaping, `sign(axis) × axis²`; the vertical sign may be inverted by the option. The traced path has no direct analog roll axis. Throttle is separate and is clamped to `[0, 1]` by `PlayerEgo::setThrust` at `0x9b86c` and `changeThrust` at `0xa2214`.

`PlayerEgo` initializes speed to 2 native units/ms and thrust to 1. `handleShip` at `0x9bdf0` translates along forward by `speed × delta_ms × thrust`. Ship handling is stored as an integer, divided by 100 in `Ship::Ship`, then transformed by `PlayerEgo` using `shipHandling × (1 + agility/100) × 20`. For the documented `ship_005` zero-agility fixture, that chain is `125 → 1.25 → 25`. In the ordinary direction branches, the response target is `int(input × 750 × effective_handling) / 63`; cargo reduces handling only in hardcore mode by `0.6 + 0.4 × (1 − load/maxLoad)`. These are native contracts, not Godot unit conversions or universal turn-rate values.

## HUD action routing

Android `MGame::OnTouchEnd(int,int,void*)` at `0x17a144` owns the unpaused action masks built by `Hud::initHudMenu`. `Hud::hudAction` at `0x16650c` is an intentional no-op (`movs r0,#0; bx lr`), not a dispatcher. The recovered routes include:

| Mask | Action |
| ---: | --- |
| `0x1` | Open the pause/MenuTouchWindow flow, pause sound/events and release HUD keys |
| `0x8` | Fire primary weapon slot 1 when the player and current gameplay state allow it |
| `0x80` | Cycle camera outside mining, then release the selected maneuver/free-camera path |
| `0x200/0x400` | Rebuild weapon/wingman quick menus, or rotate hacking left/right while hacking |
| `0x800/0x1000` | Close the menu and activate cloak / Khador drive |
| `0x2000..0x10000` | Select one of four secondary-equipment entries |
| `0x20000..0x100000` | Send wingman commands; one route supplies the locked enemy |
| `0x200000` | Route autopilot to the programmed station |
| `0x400000/0x800000` | Route autopilot to jump gate / station |
| `0x1000000/0x2000000` | Route autopilot to asteroid / player waypoint |
| `0x04000000 << i`, `i=0..5` | Begin docking with one of six target slots and release HUD keys |
| `0x20000000` | Toggle auto-turret unless rocket control owns input |

These are source-backed touch dispatch branches; the handler's paused prefixes and device interaction remain only partly recovered. DeepOpen J2ME independently preserves five conceptual orbit-menu entry kinds, corroborating semantic order only—not Android masks or input flow. The native action map is also connected to [Flight HUD and touch input](flight-hud.md).

## Target-follow camera damping

`TargetFollowCamera::setShipHandling` at `0x15b574` receives `PlayerEgo` handling `h` and sets the two damping coefficients:

```text
A = 0.003 + (1 - h × 0.01) × 0.015
B = 0.001 + h × 0.01 × 0.011
```

The constructor's initial values are `A=0.005`, `B=0.006`; `resetShipHandling` restores those values. Both paths recalculate the coefficient curve. In `update`, the target and camera use separate coefficients and the polynomial factor `(c0 × dt⁴ + c1 × dt³ + c2 × dt² + c3 × dt + c4) / dt` at ARM sites `0x15b128` and `0x15b1e8`. For the documented `ship_005` handling `h=25`, `A=0.01425`, `B=0.00375`; at `dt=16 ms` the corresponding factors are approximately `0.112926743184` and `0.0312852478094`.

This recurrence and coefficient selection are source-backed for Android 2.0.16 ARM. Godot camera scale, offsets and visual matching remain uncalibrated. Source: `gof2_flight_camera_collision_trace_20260721_ru.md`; see also [open-space camera and station data](open-space.md).

## Maneuvers

`PlayerEgo::initManeuver(int)` at `0xa1abc` creates the type-3 strafe target by subtracting the ship direction scaled by exactly `10,000.0f` from the current position. It assigns the target and facing vector; the audited host fixture also checks the one-time gate and a separate volatile-goods roll nudge.

`PlayerEgo::updateManeuver()` at `0x9c1f8–0x9c684` advances its timer using frame time at `+0x134` and stores that timer at `+0x350`:

| Maneuver | Observed behavior and limits |
| --- | --- |
| Types 1 and 2 | Move along the ship's right vector with a 1,200 ms fade; type 2 reverses direction. The path also moves forward and rotates about Y. At 1,200 ms it resets the camera. |
| Type 3 | Initially aims using forward/up vectors scaled by 10,000; after 900 ms it uses the saved target. Calls `moveToPosition` at speed `7.0f`, rotates about Z, and returns the camera to normal mode at 3,000 ms. |

The implementation report's host fixture checks both dodge directions, the type-3 target switch, camera effects, timer boundaries and sway storage at `+0x27c`. Simplified matrix math means it does not verify the live animation.

## Autopilot waypoint

Within `PlayerEgo::update` at `0x9ce38`, the waypoint path stores a virtual target position at `+0xec`, obtains the current position, computes Euclidean `VectorLength`, converts it to a signed integer, and compares it inclusively with `19,999` before setting the approach flag at `+0x330`. The stored target is then passed to `moveToPosition`. This is a length comparison, not a squared-distance comparison. A focused host smoke checks the near-point distinction and both sides of the truncated threshold; live waypoint behavior and the analogous iOS release remain unverified.

## Boost

The constructor derives boost availability from `getBoostDelay() > 0`, initializes the control-gun gate and sound identifier, and `PlayerEgo::boost` checks active state, availability, control-gun state and a nonnegative timer before setting boosted speed. It dispatches the sound through `Globals::sound` with null position/velocity and gain `0.0f`. The ARM report identifies equipment-specific sound IDs, but this encyclopedia does not reproduce resource tables. Extracted-method smoke covered known and unknown item branches and activation gates; real audio playback and flight timing are open.

## Jump drive

Constructor logic at `0x998cc` clears drive state, obtains equipment sort 18 and attribute 37 for maximum charge, and registers charge/activation sounds. If that equipment is absent but the ship has an integrated drive, the maximum comes from global item 85; the equipped path takes precedence.

`startJumpDrive` at `0x9a6c4–0x9a700` returns when the charging flag at `+0x204` is already set. Otherwise it plays the activation sound through `Globals::sound` at zero gain, emits HUD event 25, clears charge at `+0x1fc`, then sets the charging flag.

In `PlayerEgo::update`, flag `+0x204` gates charge accumulation: frame time at `+0x134` is added to `+0x1fc` and compared with maximum at `+0x200`. At threshold the byte at `+0x38` is set to zero and HUD event 26 is emitted. ARM evidence shows only this byte write; its higher-level meaning and pointer safety are unresolved. The charging flag is not reset in this block, so another transition must account for subsequent state. Volatile cargo adds `float(dt) × 0.001 × 0.5` to player shake at `+0x60` in the same audited update region.

These are recovered constructor and update branches plus bounded host fixtures. A complete charge-to-jump flight, real audio and live Android behavior have not been verified.

## ARM64 dispatch and random-dependent branches

Android ARM64 dispatch evidence records `PlayerEgo::stopShooting` selecting the matching `Player::stopShooting` overload. `PlayerEgo::setShip` constructs a `TractorBeam` from ship geometry and equipment-derived kind; the emergency-system path copies a three-float transform vector into `emergencyVec`. These calls are typed on AArch64 while the original ARMv7 call form remains architecture-guarded. Static builds and exact ARMv7 object comparison support ABI preservation, but live firing, tractor-beam and emergency behavior remain unverified.

`Globals::getShipGroup` calls `AERandom::nextInt(Globals::rnd, 4)` for variant 3. `PlayerEgo` steering divides signed values by 63 using the ARM EABI integer-division behavior; docking transitions call `PlayerEgo::PlayEngineSound`. AArch64 uses the typed random generator, native signed division and the existing sound method. Live ship generation, steering and docking audio are not established by those call-target checks.

On ARMv7, `PlayerEgo::right`, `left`, `down` and `up` call `__aeabi_idiv@plt` at `0xa0874`, `0xa0ab8`, `0xa0d32` and `0xa0fa0`, respectively. Each divides a signed integer converted from the preceding float calculation by `63` (`0x3f`). The reconstruction now calls the runtime helper directly on ARM32; the 64-bit path retains ordinary signed division. This preserves the ABI target, not proof that the surrounding movement formulas or live steering are complete.

## Direct call-target audit limits

The 2026-10-15 audit compared direct ARM CALL relocations in 206 reconstructed objects against named callees in original ELF disassembly, only at matching function-relative offsets for functions already classified `linked_equal`. It reported 2,345 named callee matches, 80 different-callee review candidates across 59 function pairs, 647 unresolved parser sites and 3,072 audited direct CALL relocations. Alias/thunk cases and signature differences can be benign or material; a symbol-name difference alone does not establish a defect. The audit does not resolve veneers comprehensively, GOT/data relocations, indirect calls or runtime behavior, and its counts are not the encyclopedia's completion metric.

## Evidence and related entries

- [Flight HUD and touch input](flight-hud.md)
- [Collision, weapons and damage dispatch](combat.md)
- [Transforms, geometry and animation](transforms.md)
- [Class and function catalog](catalog.md)


Merged source: `gof2_flight_physics_hardpoint_evidence_ru.md` and `gof2_flight_camera_collision_trace_20260721_ru.md` (Android 2.0.16 ARM). Resource tables, hardpoint coordinates and Godot-specific conversions are excluded.

## Merged research notes

`PLAYER_EGO_AXIS_RAMP_ARM_2026-10-14.md`, `PLAYER_EGO_MANEUVER_ARM_2026-10-14.md`, `PLAYER_EGO_UPDATE_MANEUVER_ARM_2026-10-14.md`, `PLAYER_EGO_AUTOPILOT_DISTANCE_ARM_2026-10-15.md`, `PLAYER_EGO_BOOST_ARM_2026-10-15.md`, `PLAYER_EGO_JUMP_DRIVE_ARM_2026-10-15.md`, `PLAYER_EGO_DRIVE_CHARGE_ARM_2026-10-15.md`, `PLAYER_EGO_ARM32_DIVISION_TARGET_2026-11-06.md`, `ARM64_PLAYER_EGO_DISPATCH_2026-10-26.md`, `ARM64_PLAYER_EGO_RANDOM_DIVISION_2026-10-26.md` and `ARM_CALL_TARGET_AUDIT_2026-10-15.md`.
