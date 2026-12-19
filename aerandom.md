**English** · [Русский](ru/aerandom.md)

# AERandom pseudo-random generator

**Abyss Engine · Android ARMv7 · Algorithm and verification history**

`AERandom` maintains a 48-bit state and provides bit extraction and bounded integer generation. The original Android implementation is the primary behavioral reference. Two later host checks compare the recovered C++ implementation to an independently translated ARM operation model. Those checks support the tested inputs, but they do not constitute an ARM32 device run.

## Method map

| Method | Android address | Observed behavior | Evidence status |
| --- | --- | --- | --- |
| Default constructor | `0x719e0` | Initializes state from time-derived input. | ARM body compared; deterministic host tests do not cover time or `reset`. |
| `next(int bits)` | `0x71a54` | Advances a 48-bit linear congruential generator and extracts high bits. | ARM operation model checked across bit widths 1, 2, 16, 17, 31 and 32. |
| `nextInt()` | `0x71aa4` | Advances once and returns 31 high bits. | 16/16 normalized instructions in the 2026-09-27 comparison. |
| `nextInt(int bound)` | `0x71ad0` | Uses a multiply path for power-of-two bounds. Other bounds use division and rejection sampling. | 96.4% source-shape in later reports; remaining differences are material. |
| `setSeed(long long)` | — | Splits/mixes the provided 64-bit seed into the internal state. | Seed layout checked by deterministic host tests. |

## State transition

The common generator is the 48-bit linear congruential recurrence

`state = (state × multiplier + increment) mod 2^48`.

The reports verify the 48-bit recurrence in Android instructions. This article intentionally does not claim guessed symbolic multiplier or increment constants without an independently presented constant-level derivation.

For a power-of-two bound, Android advances once and scales the generated high bits. For other positive bounds it obtains a remainder and may reject a value to avoid an uneven distribution. The accepted seed is committed after the retry loop. This accounts for why the bounded method can make multiple internal draws while `nextInt()` makes one.

## Verification milestones

| Date and scope | Result | What it establishes |
| --- | --- | --- |
| 2026-09-27 class pass | 11 symbols averaged 99.7% source-shape; `nextInt()` was 100%, bounded method 96.4%. | Similarity of the recovered source shape to the stated Android ARM comparison. |
| 2026-10-15 operation oracle | 2,304 draws and 112 rejected candidates across six seeds and selected bit widths/bounds. | Return values and both 32-bit state limbs matched the independent ARM-operation model after every draw. |
| 2026-10-16 bounded-edge check | 2,560 calls across four seeds and ten bounds, including `INT_MIN`. | The bounded path's tested results and state matched the independent model. |

The 2026-10-15 work replaced overflowing signed arithmetic in the rejection expression with defined unsigned 32-bit arithmetic and tested it with a trapping host build. The 2026-10-16 work likewise made the power-of-two test's negation unsigned, preserving ARM wraparound for `INT_MIN`. The report says no known gameplay caller in that audit passes `INT_MIN`; this is an edge-case implementation check, not evidence that gameplay depends on that input.

## Random planet-name selection

Android 2.0.16 `Globals::getRandomPlanetName()` at `0xe4a8c` obtains `nextInt(100)` from the initialized `Globals::rnd`, loads the selected station and copies its name. An earlier reconstruction used a translation-unit-local null placeholder for the random generator; the ARM call sequence and `Globals::init` initialization evidence identify the live global pointer as the intended source. No claim is made here about the exact generated-name distribution or live file behavior. Native build and focused comparison results are evidence about source recovery, not an Android runtime observation.

## Limits

- The bounded method remains below exact source-shape and strict comparison scores.
- Host operation models are separate from the production method and do not replace execution on original ARM32 hardware.
- Time-based initialization and `reset()` are outside the deterministic sequence checks described above.
- Class-level scores do not imply that the whole Abyss Engine is complete. A reported 1,009-comparison namespace average remained below its 99.9% target.

## Related reading

- [How evidence is graded](evidence.md)
- [Rendering pipeline](rendering.md)
- [Source register](sources.md)

## Research notes merged into this entry

`ABYSSENGINE_AERANDOM_SOURCE_SHAPE_2026-09-27.md`, `AERANDOM_ARM_ORACLE_2026-10-15.md`, and `AERANDOM_BOUND_ARM_2026-10-16.md` and `GLOBALS_RANDOM_PLANET_RNG_ARM_2026-10-11.md` in the native research corpus.
