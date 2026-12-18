**English** · [Русский](ru/native-abi.md)

# Native ABI, ownership and call conventions

**Abyss Engine · Android ARMv7 · Focused native probe evidence**

The native reconstruction must preserve the Android 32-bit calling convention even when it is built and tested on a 64-bit host. This entry gathers the documented vtable order, C++ return conventions and lifetime checks. The evidence supports a focused isolated probe. It does not show that the full recovered game runs.

## Application module vtable

Relocations in the original Android `.data.rel.ro` place `MGame` at `0x20e4f0` and `ModStation` at `0x20d9e4`, each using address point `+8`. The recovered slot order is:

| Slot offset | Method |
| ---: | --- |
| `+0x08` | `OnInitialize` |
| `+0x30` | `OnUpdate` |
| `+0x34` | `OnRender3D` |
| `+0x38` | `OnRender2D` |
| `+0x44` | `ShowLoadingScreen` |

A native probe calls these slots and checks virtual destruction through base pointers. The focused `ApplicationManager::OnUpdate` instruction comparison remains low, so corrected dispatch slots do not imply that the entire method matches.

## Hidden return storage on ARM32

For nontrivial or multiword returns, the ARM caller may pass a hidden destination pointer. The original `String::SubString` at `0x72ed8` receives that destination in `r0`, `this` in `r1`, and bounds in `r2/r3`. `AEGeometry::getPosition` similarly receives a caller-provided Vector result slot in `r0`; its `this` is in `r1`. The 12-byte `Vector` result is written through that slot.

These contracts were cross-checked against the local ARM probe's disassembly and the original instruction bodies. They are ARM32 calling-convention facts for those methods, not a general claim that every class return follows the same lowering.

## Lifetime probe and device result

The isolated `gof2_abi_runtime_smoke` compiles production `String.cpp`, `IApplicationModule.cpp`, `AbstractGun.cpp` and `Array.h`. It repeats 100 rounds covering `Array<bool>` growth/copy/assignment/removal, owned `Array<String*>` release, String construction/copy/assignment/substring/destruction, Vector return, module vtable calls and virtual destruction.

The smoke was compiled with Android NDK r18b for `armeabi-v7a`. ADB identified an Android 12 device supporting that ABI. The isolated executable ran five times and reported `GOF2 native ABI/lifetime smoke: OK` on each run.

| Evidence | What it establishes | What it does not establish |
| --- | --- | --- |
| Original ARM relocations and instructions | Slot order and hidden-result argument placement for the named methods. | Correctness of all native methods or all class layouts. |
| UCRT64 host smoke | Repeated tested lifetime and call behaviors on the host. | ARM hardware behavior. |
| ARM32 probe executed five times | The isolated reconstructed ABI probe ran on the named ABI and OS generation. | Execution of the original game, full native engine, sanitizer coverage or complete runtime safety. |

The Android run concerns the reconstructed isolated probe only. It is not a playable GOF2 test. The original game binary was not executed as part of this gate.

## Focused ARM32 class-layout assertions

A selective native source comparison records post-change ARM32 assertions for two classes whose tail fields are used by combat and camera paths. These layout checks support only the named size and offsets; they do not prove that the full classes or all their methods are recovered.

| Class | `sizeof` | Verified fields |
| --- | ---: | --- |
| `PlayerTurret` | `0x168` | `isSentryGun +0x125`; `turretHost +0x154`; `turretRange +0x164` |
| `TargetFollowCamera` | `0x178` | `rumbleStrength +0x120`; `rollAngle +0x130`; `fixed +0x138`; `localMatrix +0x13c` |

The report compares selected upstream differences with a more complete local reconstruction and includes an NDK ARM32 layout probe. Its function source-shape percentages and transfer history are not ABI or runtime correctness scores, so they are not reproduced here. See [combat and turret behavior](combat.md) and [camera damping](flight-controls.md).

## Symbol accounting is not a runtime score

A focused symbol audit reported 44 local or compiler-generated extra symbols absent by exact name from the Android function table. They include file-local helpers, lambda operators, virtual destructor variants and a String copy-constructor alias. An exact-name difference alone does not make these symbols incorrect. The base `AbstractGun` and `IApplicationModule` vtables are not exported in the original table, while derived module and gun vtables are present.

The probe supports the tested destructors and ownership paths. It does not prove that every Android String call site has identical copy behavior or that the recovered game is safe across all native inputs.

Merged evidence: `gof2_fionera_selective_transfer_20260920_ru.md`; merge history and comparative metrics are excluded.

## Related entries

- [Save files and integrity envelope](save-files.md)
- [Transforms, geometry and animation](transforms.md)
- [Evidence guide](evidence.md)
- [Class and function catalog](catalog.md)

## Research note

`ABI_RUNTIME_GATE_2026-09-27.md`, including the 2026-10-15 ARM32 device follow-up, in the native research corpus.
