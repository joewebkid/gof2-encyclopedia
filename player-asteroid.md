**English** · [Русский](ru/player-asteroid.md)

# PlayerAsteroid state, projection and force

**Galaxy on Fire 2 HD · Android ARMv7 · asteroid actor contract**

`PlayerAsteroid` extends the actor/collision path with mining quality, loot state, projection, push and explosion response. This entry records native method behavior and ARM32 layout assertions without publishing asteroid asset maps, loot records or game resources.

## Layout and construction

The Android ARM32 object size is `0x170`. Recovered fields include asteroid flag `+0x124`, index `+0x128`, explosion `+0x12c`, last frame delta `+0x134`, scale `+0x138`, minable byte `+0x13c`, spin `+0x140`, rotation enabled `+0x14c`, quality `+0x150`, last hitpoints `+0x158`, hit-flash amount `+0x15c` and timer `+0x160`. Two otherwise missing four-byte fields at `+0x130` and `+0x154` preserve later offsets.

The constructor calls the base actor with group `-1` and inactive state, sets radius to `0.7 * scaledBoundingRadius`, seeds a three-component random vector with `(nextInt(0x2000)-0x1000)/4096`, and scales random spin by `1 - min(1, max(0.9, scaling))`. It initializes the byte at base offset `0x3c` and resets static `emitTime`. Update includes a byte-sized loot-captured flag at derived offset `+0x4c`; it is read and written as one byte, not as the full four-byte base union.

## Quality and center range

`getQualityString()` at `0xe2a00` returns `C/B/A` for qualities `5/6/7`, `D` for quality `4`, and `E` otherwise. The method uses the native `String(const char*, bool)` constructor. `setAsteroidCenter()` stores the vector, computes its length, converts it to signed `int` by truncation, and stores the integer distance in static `asteroidDistance`; it is not a float field.

## Projection and push

`getProjectionVector()` at `0xe3084` copies the input to return storage, stores the geometry position in static `pos`, subtracts the copied input in place from `pos`, normalizes the difference, and copies that direction into the result. The mutation of static `pos` is observable; if the input aliases `pos`, the order of copies matters.

`initPush` computes force as `(1 - min(distance / duration, 1)) * 5000`. `push(int)` uses `duration / 5000` for progress and multiplies the current geometry matrix on the left by a temporary rotation matrix. The 15-float rotation matrix is initialized to the recovered identity values. For an exploding asteroid with positive bomb force, scale is clamped to `[0.6,1.0]`; displacement strength is `float(int(bombForce * 1024 * (1 + clampedScale / -100)))`. The scaled vector is stored in inherited `targetPos`, then the asteroid's virtual `translate` is called; directly translating `KIPlayer` could also alter a route.

## Update and global dependencies

The constructor/update path uses `Globals::Canvas` for transforms, `Globals::rnd` for random draws, the instance `level` for `asteroidDied`, and `Globals::status` for the destroyed-asteroid counter. `setAsteroidCenter` writes the class statics `asteroidCenter` and integer `asteroidDistance`; an earlier report's float declaration was corrected by the later ARM `vcvt.s32.f32` evidence above. Update also contains the inactive-state transition, hit-flash increase/decay (`0.1` and `0.001`), bomb-force decay `0.98` with a `0.05` cutoff, and constructor hit-flash timer `0.0001`. These values are source-backed; live asteroid lifecycle and visual output remain untested.

## Evidence boundaries

These contracts come from Android ARM bodies, field-offset assertions and extracted-method host checks. The checks do not prove live asteroid spawn, collision, loot, explosion, mining physics or Android rendering. `PlayerAsteroid::update` loot choices are covered separately in [asteroid mining and result handoff](mining.md); collision bounds and radar quality indicator are covered in [combat](combat.md) and [Radar](radar.md).

## Related entries

- [Asteroid mining and result handoff](mining.md)
- [Combat and weapons](combat.md)
- [Radar, target lock and HUD indicators](radar.md)
- [Native ABI layouts](native-abi.md)
