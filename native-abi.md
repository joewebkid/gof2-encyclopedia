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

## `AbyssEngine::String` object layout

The Android ARM32 `String` is reported as a 12-byte polymorphic object: vtable pointer at `+0x00`, UTF-16 data pointer at `+0x04`, and code-unit length at `+0x08` (excluding the terminator). The local `AEString.h` declaration agrees with the data/length order and virtual destructor. The referenced Android entries are constructor `0x72398`, `operator[]` `0x72378`, `Set(char const*)` `0x724b4`, complete destructor `0x72594` and deleting destructor `0x725b8`; the reported vtable base is `0x21cc8c`.

This establishes the documented object shape and selected entry points, not byte-exact recovery of every String overload or every allocation/lifetime path. Other ABIs may use different object sizes and calling conventions. See [String storage and operations](strings.md) for method behavior and [Native font loading and text rendering](fonts.md) for UTF-16 consumers.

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
| `PlayerEgo` | `0x3a0` | camera `+0x88`; last HP snapshot `+0x130`; handling `+0x154`; asteroid target `+0x1bc`; docking state `+0x1c0`; HUD `+0x220`; turret offset `+0x224`; roll Matrix `+0x2ac`; explosion timer `+0x2f8`; saved material mode `+0x394`; volatile-cargo flag `+0x398` |
| `PlayerTurret` | `0x168` | `isSentryGun +0x125`; `turretHost +0x154`; `turretRange +0x164` |
| `TargetFollowCamera` | `0x178` | `rumbleStrength +0x120`; `rollAngle +0x130`; `fixed +0x138`; `localMatrix +0x13c` |

For `PlayerEgo`, the recovered ARM32 record size matches the original allocation size, but this alone does not establish full ABI equivalence. The cited offset work confirms selected fields and leaves unidentified byte ranges; intermediate C++ layouts differed during recovery. Use the field anchors above only for Android ARMv7, and do not infer missing member names from padding.

The report compares selected upstream differences with a more complete local reconstruction and includes an NDK ARM32 layout probe. Its function source-shape percentages and transfer history are not ABI or runtime correctness scores, so they are not reproduced here. See [combat and turret behavior](combat.md) and [camera damping](flight-controls.md).

## Selected class-tail and lifecycle contracts

The ARM32 trace records a small set of native state transitions and field consumers. They complement the class-layout assertions above; none establishes whole-class recovery or live gameplay behavior.

| Method | Android ARM observation | Boundary |
| --- | --- | --- |
| `PlayerTurret::reset` at `0x157432` | Calls `KIPlayer::reset`, sets state to zero, then calls `KIPlayer::setActive(true)`. | The method sequence does not establish a complete turret respawn scenario. |
| `PlayerTurret::revive` at `0x157c08` | Clears the field at `+0xd8`, then activates the object through `KIPlayer::setActive(true)`. | Other revive-state ownership is outside the trace. |
| `PlayerTurret::setScaling` at `0x1573f0` | Calls the three-float scaling overload with the same value for each axis. | No visual equivalence test is implied. |
| `TargetFollowCamera::setFixed` at `0x15b350` | Writes the fixed-state field at `+0x138`. | Field effect on a live camera was not tested. |
| `TargetFollowCamera::setRoll` at `0x15b644` | Writes the roll field at `+0x130`. | Exact rendered camera output was not tested. |
| `TargetFollowCamera::getLocal` at `0x15b3d4` | Copies `0x3c` bytes from the local matrix at `+0x13c`. | This is a field/copy contract only. |
| `TargetFollowCamera::hit` at `0x15b5ec` | Stores the literal `6` at `+0x120`. | The value is recorded without assigning an unverified semantic label. |

`CameraCreate` allocates `0x5c` bytes for the native `Camera` object. `CameraSetPerspective` at `0x7130c` writes perspective fields through `+0x58`; the documented ARM32 size is therefore `0x5c`. `Camera::Camera` at `0x7b724` invokes the `Matrix` constructor once before setting perspective. These facts do not describe the separate Godot camera object.

The native `Gun` destructor at `0x152134` releases the owned `Array<Vector*>`, then destroys four embedded `Array<Vector>` members at offsets `+0x2c`, `+0x20`, `+0x14` and `+0x08`. This supports ownership and member-order documentation; it does not prove all `Gun` methods or callers.

## Symbol accounting is not a runtime score

A focused symbol audit reported 44 local or compiler-generated extra symbols absent by exact name from the Android function table. They include file-local helpers, lambda operators, virtual destructor variants and a String copy-constructor alias. An exact-name difference alone does not make these symbols incorrect. The base `AbstractGun` and `IApplicationModule` vtables are not exported in the original table, while derived module and gun vtables are present.

The probe supports the tested destructors and ownership paths. It does not prove that every Android String call site has identical copy behavior or that the recovered game is safe across all native inputs.

## Section-aware alias accounting and scope audit

The Android verifier originally keyed disassembly labels only by address and accepted only `.text`, which collapsed constructor/destructor aliases in distinct `.text.*` COMDAT sections. The corrected comparison key is `(section, address)` and includes `.text.*`; a synthetic two-section regression case checks that equal addresses do not merge unrelated functions. This is a verifier-accounting correction, not a change to engine behavior.

At the dated whole-corpus checkpoint, the corrected report compared 4,626 functions and found zero wrong-type names. A scope filter classified all 242 exact-name misses as C++ ABI/runtime or third-party compression, archive and crypto/probe symbols; it reported zero in-scope absent and zero in-scope wrong-type names. It also listed 44 local/compiler-generated extras. These are counts from a specific verifier snapshot, not current coverage percentages or runtime proof. The classification is by symbol name and does not establish that substitute libraries are behaviorally identical.

The same audit records one `Array<bool>` destructor difference: a local null check before `operator delete[]` is absent from the target. Its instruction match is not exact, and ownership equivalence was not established. The report's focused `ParticleSettings` assignment recovery and compile-time layout assertions are corroborating checkpoints; neither validates all container lifetimes. Avoid broad destructor edits without a separate ARM/runtime ownership investigation.

Merged evidence: `gof2_fionera_selective_transfer_20260920_ru.md` and `gof2_fionera_targeted_comparison_20260915_ru.md`; upstream history, private paths and comparative metrics are excluded.

Verifier audit summarized: `MISSING_SYMBOLS_ABI_AUDIT_2026-09-27.md`; raw symbol dumps and generated reports are excluded.

## Related entries

- [Save files and integrity envelope](save-files.md)
- [Transforms, geometry and animation](transforms.md)
- [Evidence guide](evidence.md)
- [Class and function catalog](catalog.md)

## Research note

The Android String layout and entry points were cross-checked from the local class declaration against `gof2_kaamo_fionera_decomp_evidence_20260721_ru.md`; third-party discussion and unverified claims in that intake are excluded.

`ABI_RUNTIME_GATE_2026-09-27.md`, including the 2026-10-15 ARM32 device follow-up, in the native research corpus.

## Android ARM64 port evidence and runtime boundary

The ARM64 work is a sequence of distinct gates. An NDK 28.2/API 28 build first produced a static AArch64 archive; that result alone was not a game library. Subsequent dependency work built Android ARM64 libzip 0.9.3 and the SHA-256/`CRYPTO_memcmp` subset needed by record integrity. A device-side libzip test read three entries from the original installed package and OBB, and a separate crypto test verified the SHA-256 digest of `abc`, `SHA256_CTX` size 112 bytes (`0x70`), and equal/unequal comparisons. These are dependency tests: they did not execute recovered `AEFile` or `RecordHandler` end to end.

| Gate | Observed result | Boundary |
| --- | --- | --- |
| ARM64 static build | Android NDK built the game/engine translation units into an ELF64/AArch64 static archive. | Not a shared game library, APK or runtime result. |
| Dependency probes | ARM64 libzip read real package archives; the ARM64 crypto probe passed the stated digest/context/comparison checks. | Does not establish archive loading through game code or save/record round trips. |
| Strict shared-library link | A later `--whole-archive --no-undefined` link reported zero unresolved symbols and retained 53 JNI exports. | Link closure is not execution; section garbage collection can omit paths, and focused review still found a null-root defect. |
| Test package/device | A signed ARM64 package reached the game foreground in later iterations, but startup and rendering evidence remained mixed; a recorded run reached `MTitle`, while other iterations crashed or showed an almost-black screen. | No stable, visually verified playable session is established by these reports. Sound was disabled in the silent compatibility build. |

One rendering-side ARM64 correction obtains `PlayerEgo`'s transform through the typed canvas matrix provider and replaces an undersized turret matrix temporary with the existing 60-byte matrix product. Native/AArch64 static builds and the 209/209 ARMv7 translation-unit check passed; focused live aiming/rendering behavior remained unverified. These port findings must not be used as evidence that ARMv7 calling conventions or object layouts can be copied unchanged to AArch64.

See [file and archive access](file-access.md), [save files and integrity envelope](save-files.md), [rendering pipeline](rendering.md), and [Android lifecycle](android-lifecycle.md).

Merged sources: `ARM64_BUILD_PROBE_2026-10-25.md`, `ARM64_LIBZIP_REAL_ARCHIVES_2026-10-26.md`, `ARM64_LINK_GAPS_2026-11-04.md`, `ARM64_MATRIX_DISPATCH_2026-10-26.md`, `ARM64_SHA256_RECORD_DEPENDENCY_2026-10-26.md`, and `ARM64_SILENT_APK_STARTUP_2026-10-26.md`. Build paths, package names, hashes, proprietary assets and full source listings are excluded.
