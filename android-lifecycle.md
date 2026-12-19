**English** · [Русский](ru/android-lifecycle.md)

# Android startup and frame lifecycle

**Galaxy on Fire 2 HD · Android 2.0.16 · JNI and ARMv7 control flow**

The Java renderer enters native code through `ToJNI`, which initializes the engine, sends frame timestamps and forwards resize and touch input. The native bridge owns one `gEngine` pointer and calls the application manager once per frame. The recovered call paths are supported by Android DEX and ARM analysis. They do not prove that a recovered APK completes a live OpenGL game session.

```mermaid
sequenceDiagram
 participant J as Java GL renderer
 participant N as ToJNI / JNI bridge
 participant E as Engine and gEngine
 participant A as ApplicationManager
 participant T as Touch queue
 J->>N: initialize(apk, obb, width, height)
 N->>E: InitGL, set app root, Initialize
 J->>N: renderstep(timestamp: long)
 N->>E: ndk23_newrender(timestamp halves)
 E->>T: consume queued screen touches
 E->>A: OnUpdate(timestamp)
 A->>A: render 3D, render 2D, update module
 A->>E: SwapBuffer
 J->>N: resize(width, height)
```

## JNI entry points

| Java method | ARM JNI address | Native handoff | Evidence |
| --- | ---: | --- | --- |
| `initialize(II)V` | `0x6b810` | `ndk23_InitWithZip(apk, obb, width, height, 1.0f)`, then display dimensions | DEX declaration and ARM export/veneer analysis. |
| `renderstep(J)V` | `0x6b848` | `ndk23_newrender` with both halves of Java `long` | Java GL renderer supplies `System.currentTimeMillis()`. |
| `resize(II)V` | `0x6b874` | `ndk23_resize(width, height)` | ARM JNI export. |
| `handleTouchEvent(IIII)V` | `0x6b87c` | Screen event to `ndk23_handleTouchScreenEvent`, then `AddTouch` | Java integer argument types and ARM call chain. |

Both `ndk23_Init` variants call `Engine::InitGL(true,width,height)` after engine construction and version setup, before `AEFile::SetAppRootDir` and `Engine::Initialize`. The source notes report the fifth `InitWithZip` float as accepted even though the original callee does not visibly use it.

The `jlong` timestamp must remain a 64-bit Java value at the wrapper boundary. An earlier declaration split it as unrelated integer arguments. Correct destination matters even when linked-exact metrics mask branch relocation targets.

## Engine ownership and callbacks

Android exports the singleton pointer `gEngine` at `0x217b24`; the JNI bridge accesses it through GOT entry `0x210134`. `GetEngine`, initialization, destruction, rendering, pause/resume and DLC checks use that same pointer. Initialization stores the constructed engine through `gEngine`; `ndk23_ndkDone` releases and clears it.

In `ndk23_newrender` at `0x9412c`, the engine is reloaded across callbacks. After `ApplicationManager::OnUpdate`, the bridge transfers an application-data flag to a second field and clears the first. The notes trace a later consumer in `MenuTouchWindow::update`, but the complete store/billing side is outside this frame lifecycle.

## Touch queue contract

Java scales `MotionEvent` coordinates by display scale, converts them to integers and calls `handleTouchEvent(IIII)V`. ARM forwards the four integer arguments to `ndk23_handleTouchScreenEvent`, which branches to `AddTouch(int,int,int,int)`. `AddTouch` queues the event. The render loop obtains queued touches and removes them after the frame.

This path differs from the direct touchpad handler. Treating the Java integers as floats would reinterpret integer bit patterns and would bypass the queue consumed by the frame. The static analysis establishes the corrected source/ABI route; it does not demonstrate live touch behavior in a recovered game.

## Frame states and known gaps

The original Android `ndk23_newrender` calls `ApplicationManager::OnUpdate(long long)` once per callback. The state-5 path performs post-effect setup when active, selects the refraction buffer, renders 3D and 2D, clears draw counters, stops the post-effect buffer, updates the application module unless resume consumes the frame, and swaps buffers in the common tail.

The source comparison found additional startup states. State 0 can decrement `SwapCounter`, clear and swap before module initialization. State 1 reloads the counter. State 6 calls `PaintCanvas::WarmUpTexture` and proceeds if it succeeds. State 7 incrementally loads one texture and up to ten mesh VBOs per frame. The recovered `OnUpdate` lacks state-6 and state-7 branches in the cited report. The reports also state that the tested launch does not prove these states are entered.

| State/path | Observed original behavior | Scope caveat |
| --- | --- | --- |
| JNI initialization | Construct engine, initialize GL, set root directory, initialize engine | Recovered APK live GL path remains unverified. |
| State 0/1 | Swap delay and counter handoff before normal module initialization | Full title-launch sequence not established. |
| State 5 | Effects, refraction buffer, module render/update and buffer swap | The large recovered update method remains far from instruction-exact. |
| State 6 | Warm up textures, then enter state 5 on success | Source note says helper returns true and is byte-exact; state entry not observed live. |
| State 7 | Load one pending texture and up to ten mesh VBOs incrementally | Branch absent in recovered method in the cited report. |

## Cheat callback registration

Android `OnCreateApplication` at `0xd0738` registers the no-op callback at `0xd0d14` with the just-created `MGame` object as its context. The recovered source previously declared the callback without a definition and registered a null context; the scoped correction supplies the observed no-op `OnCheatActivated` body and passes the game pointer. It preserves the original lack of effects for the registered cheat actions. Focused native/ARM builds and symbol-set comparisons are reported, but the callback was not exercised in a running game and the enclosing startup function remains nonexact.

## Language handoff and integer-return JNI flags

`ndk23_setCountryCode` at `0x943a8–0x943ba` clamps unsigned values 16 and above to zero, then writes `AbyssEngine::Engine::countryCode`. During `OnCreateApplication`, the same field is read as a signed halfword and passed to `GameText::setLanguage(short,int)` with a count of 3401. The Java language-selection bridge maps selected locales to compact codes: English/default 0, German 1, French 2, Italian 3, Spanish 4, Russian 5, Polish 6, Portuguese 7, Korean 14 and Japanese 15; unsupported language codes fall back to zero. The Java country argument is unused by the observed setter.

An extracted host gate confirmed that code 5 selects the Russian text table, an unsupported code falls back to English, and out-of-range values clamp to zero. It used a host archive adapter, not Android's JNI/libzip runtime. The application calls `setContentView` before setting the locale, while renderer initialization may occur on the GL thread; the reports do not prove a happens-before ordering that rules out a first-frame language race.

The DEX declares `getExitFlag`, `getScreenshotFlag`, `getLogoShown`, `isInMainMenu` and five DLC-state getters as `()I`. Their JNI wrappers therefore return `jint`, not normalized `jboolean`. The logo/menu helpers expose full 32-bit flags; the DLC getters return the raw unsigned option bytes at `Globals::options +0x35..+0x39`, or zero when `gEngine` is absent. The screenshot native helper always returns zero. This ABI evidence is static; non-boolean flag values and live Java calls were not exercised.

## GameData application-data layout

Android ARM `OnCreateApplication` at `0xd0738` allocates `0xc8` bytes for `GameData`. The JNI/frame bridge, menu, Hangar and `MGame` share this object; older code accessed it through short values, padded byte shadows and literal ARM offsets. On 64-bit hosts, wider pointers and virtual `String` objects made that shadow layout overlap.

ARM stores confirm request/result fields at `+0x3c` and `+0x40`, purchase-related fields at `+0x48` and `+0x4c`, plus a packed late-field group at `+0x6d`, `+0x71`, `+0x75` and `+0x77`. `ndk23_newrender` converts request byte `+0x3d` into ready byte `+0x40` and clears the first pending flag in the observed set `+0x3c/+0x3e/+0x3f/+0xa0..+0xa3`. A separate `ModStation::OnUpdate` path observes `+0x54/+0x58/+0x60`; it is not inferred from the frame bridge.

The recovered native interface uses typed byte aliases and a packed late-field group; ARM32 assertions check size `0xc8` and selected offsets, while a host assertion checks that the request byte lies after wider String storage. This establishes layout compatibility for the checked fields, not complete store/billing behavior. Several application-data fragment getters and end-to-end request flows remain outside the cited gate.

## Evidence boundary

These findings combine APK DEX signatures, original Android ARM exports, direct call destinations and focused source comparisons. They explain the native contract and known code gaps. No recovered APK executing this entire JNI and OpenGL lifecycle is confirmed by these reports.

## Related entries

- [Native ABI and call conventions](native-abi.md)
- [Rendering pipeline](rendering.md)
- [Save files and integrity envelope](save-files.md)
- [Class and function catalog](catalog.md)
- [Language tables and text lookup](localization.md)

Merged source: `GAME_DATA_APPDATA_LAYOUT_ARM_NATIVE_2026-10-11.md`.

## Merged research notes

`ANDROID_JNI_FRAME_STARTUP_ARM_2026-10-25.md`, `ANDROID_ENGINE_SINGLETON_DLC_HANDOFF_ARM_2026-10-11.md`, `ANDROID_JNI_TOUCH_QUEUE_ARM_2026-10-25.md`, `ANDROID_CHEAT_CALLBACK_ARM64_2026-10-26.md`, `JNI_COUNTRY_LANGUAGE_HANDOFF_ARM_2026-10-24.md`, `JNI_INTEGER_FLAG_RETURNS_ARM_2026-10-24.md` and `STARTUP_FRAME_GAPS_REA_2026-11-04.md`.
