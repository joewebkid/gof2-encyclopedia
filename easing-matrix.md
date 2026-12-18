**English** · [Русский](ru/easing-matrix.md)

# EaseInOutMatrix: range, easing and ARM behavior

**Abyss Engine · Android 2.0.16 · ARMv7**

`EaseInOutMatrix` stores minimum and maximum transforms, derives a quaternion delta and position delta, then evaluates an eased weight from its phase parameter. The recovered path uses a sine curve and a direct maximum-matrix copy at the terminal phase. This is component arithmetic on quaternions; the evidence does not establish a spherical-interpolation (`slerp`) routine.

```mermaid
flowchart LR
  S[SetRange: min and max matrices] --> D[Derive quaternion and position deltas]
  D --> T[Clamp phase t to 0.75–1.25]
  T --> W[weight = 0.5 + 0.5 sin(2πt)]
  W --> Q[Convert m_q0 + weight · m_q1]
  W --> P[min position + weight · position delta]
  T -->|t = 1.25| M[Copy maximum matrix directly]
```

## State and layout

| Field or value | ARM32 location / value | Meaning established by the reports |
| --- | --- | --- |
| minimum position vector | `this + 0x4c` | Three floats, zeroed by both constructors before `SetRange` |
| position delta vector | `this + 0x68` | Three floats, zeroed by both constructors before `SetRange` |
| phase `m_t` | `this + 0x74` | Easing parameter; `SetRange` starts it at `0.75f` |
| duration | `this + 0xf0` | Integer constructor argument converted to float; default constructor sets zero |
| lower / upper phase | `0.75f` / `1.25f` | Bounds enforced by decrease/increase paths |

The default constructor calls `SetRange` with two identical 15-float identity matrices and then sets duration to zero. The final three matrix elements are each `1.0f`. The parameterized constructor initializes the position vectors, calls `SetRange(min, max)`, then stores the duration as float. The ARM-confirmed member-construction order places those vector initializations before the `SetRange` call.

## Range setup and rotation delta

`SetRange(Matrix, Matrix)` at `0x6e9d0–0x6ea46` stores the endpoint matrices and initializes `m_q0` from the minimum matrix. It converts `m_q0` into a local identity-initialized matrix, constructs `baseRotation` from that matrix, then computes `m_q1` as the maximum quaternion minus `baseRotation`. This round trip is part of the observed data path; directly subtracting `m_q0` would skip it and can change the resulting rotation delta.

The method stores the minimum position and `maxPosition - minPosition`, sets `m_t` to `0.75f`, then updates the current matrix. The parameterized constructor at `0x6eae2–0x6ebb8` takes the two matrices by value and converts its integer duration to float at `+0xf0`. The default constructor begins at `0x6e820–0x6e8b8` and uses the same range path with identical identity endpoints.

## Phase and weight formulas

`UpdateCurrentValue()` at `0x6ec52` uses the float literal `0x40c90fdb`, equal to `6.283185482f` (approximately `2π`):

```text
s = sin(m_t × 2π)
weight = float(double(s) × 0.5 + 0.5)
rotation = convert(m_q0 + m_q1 × weight)
position = minPosition + positionDelta × weight
```

The weight calculation converts the sine result to double for the multiply and addition, then converts it back to float. At `m_t = 0.75f`, the sine term yields a weight near zero; at `m_t = 1.0f`, the weight is `0.5`; at the terminal `m_t = 1.25f`, the method copies `m_max` directly and returns.

`SetToMinValue()` selects `0.75f`; `SetToMaxValue()` selects `1.25f`. Both setters call `UpdateCurrentValue()` after selecting the endpoint. `Increase(dt)` advances by `(dt × 0.5f) / duration` and clamps at `1.25f`. `Decrease(dt)` advances by `(dt × -0.5f) / duration` and clamps at `0.75f`. Both then update the current matrix. The original ARM uses floating-point min/max clamp instructions. Replacing the earlier `std::min`/`std::max` form preserved the bounds but emitted extra stack-protected code under the matching compiler; conditional clamps matched the observed 11-instruction function shapes.

## Function addresses and validation

| Function | Android ARMv7 address | Result of focused comparison |
| --- | --- | --- |
| Default constructor | `0x6e820` | Constructor symbols reached 100% source-shape / strict fuzzy; linked-exact, not byte-exact |
| `SetRange` | `0x6e9d0` | 96.0% source-shape / 40.9% strict fuzzy; nonexact |
| Parameterized constructor | `0x6eae2` | Constructor symbols reached 100% / 100%; linked-exact, not byte-exact |
| `UpdateCurrentValue` | `0x6ec52` | 94.6% / 52.2%; nonexact |
| `Increase` | `0x6ed08` | 100% / 100%; still not linked-exact or byte-exact |
| `Decrease` | `0x6ed34` | 100% / 100%; still not linked-exact or byte-exact |

The reports record focused ARMv7 compilation of 209/209 translation units and successful Windows-native and ARM64 static builds. These are source/build validations, not live animation tests. Matrix motion, camera transitions and the user-visible easing curve remain unverified in a running game.

## Related entries

- [Transforms, geometry and animation](transforms.md)
- [Native ABI and ARM32 call conventions](native-abi.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`EASEINOUTMATRIX_CLAMP_ARM_2026-11-03.md`, `EASEINOUTMATRIX_DEFAULT_CTOR_ARM_2026-11-03.md`, `EASEINOUTMATRIX_PARAMETER_CTOR_ARM_2026-11-03.md`, `EASEINOUTMATRIX_SETRANGE_ROTATION_ARM_2026-11-03.md` and `EASEINOUTMATRIX_UPDATE_PHASE_ARM_2026-11-03.md`.
