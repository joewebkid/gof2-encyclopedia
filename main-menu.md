**English** · [Русский](ru/main-menu.md)

# ModMainMenu: lifecycle, logo rendering and touch routing

**Galaxy on Fire 2 HD · Android 2.0.16 · ARMv7**

`ModMainMenu` reads shared `Globals` services for initialization, update, rendering, audio and persistence. Its touch paths either dismiss the logo or forward the original touch pointer to `MenuTouchWindow`. The related menu receiver uses stored touch IDs to route movement to steering or firing. This entry describes recovered native call paths; it does not establish a running-device UI result.

```mermaid
sequenceDiagram
  participant A as ApplicationManager
  participant M as ModMainMenu
  participant G as Globals services
  participant W as MenuTouchWindow
  A->>M: OnInitialize
  M->>G: options, recordHandler, Canvas, logo flag
  loop frame
    A->>M: OnUpdate / OnRender2D
    M->>G: layout update, sound update, dimensions and text
  end
  A->>M: OnSuspend / OnRelease
  M->>G: save options and release resources
  A->>M: OnResume
  M->>G: stop background music and restore volume bits
  A->>M: touch events
  M->>W: forward original touch pointer
  W->>G: update steer or fire coordinates for matching touch ID
```

## Global service map

| Method | Recovered shared state or call | Evidence boundary |
| --- | --- | --- |
| `OnInitialize` | `Globals::options`, `recordHandler`, `switch_to_target_setting`, `Canvas`, `logoIsShown` | ARM GOT relocations identify the global roots; wider options layout still needs review |
| `OnUpdate` | `Globals::layout` → two `Layout::update` calls; `Globals::sound` → `FModSound::updateAll` | Call sequence recovered; live frame behavior not tested |
| `OnRelease` | `Canvas`, `globals`, `layout`, `imageFactory`, `sound` | Resource and optional service cleanup order recovered |
| `OnSuspend` | `recordHandler` saves options when present | Save lifecycle not tested in a device run |
| `OnResume` | `sound`, `options` | Volume uses raw option bits under the original soft-float ABI |
| `OnRender2D` | canvas, application manager, font, game text, screen width/height | Draw order and arguments recovered; visual output not observed |

`OnInitialize` at `0x175844` reads the first-run preview flag from `Globals::options + 0x48`, reads preview/save options through `Globals::recordHandler`, conditionally changes music through the existing `Globals::globals` call based on `Globals::switch_to_target_setting`, then resets that value to `-1`, creates the logo image through `Globals::Canvas`, then sets `Globals::logoIsShown` to `1`. The reconstructed C++ `OptionsRecord::firstRunPreviewChecked` member lies at `0x4e` after alignment, so the recovered function explicitly addresses the original byte offset `0x48`. The broader `OptionsRecord` layout is not thereby proven correct.

`OnUpdate` at `0x175b78` performs two observed layout updates and calls `FModSound::updateAll` through the global sound pointer. `OnSuspend` at `0x17582c` asks the global record handler to save options when it exists. `OnRelease` at `0x175aec` releases canvas resources and font, conditionally reloads layout and image-factory data and initializes tips, then performs optional sound-event cleanup. This order is source-level evidence, not proof that each external resource service succeeds at runtime.

`OnResume` at `0x1757f8` checks the global sound object, calls `tryToStopMusicForBGMusic()`, then calls `FModSound::setVolume` for category `1`. It loads the first 32-bit word of `Globals::options` into the integer argument register used for the float parameter. The original soft-float ABI passes those bits as a float; it does not numerically convert the integer value. The reconstruction preserves the word with `memcpy` before the typed call.

## Logo and text rendering

`OnRender2D` at `0x175c00` sets the member canvas color to `0xffffffff`, renders the cutscene, then draws either the touch window or the logo. In the logo branch it sets the calculated fade color on the member canvas and invokes `DrawImage2D` through `Globals::Canvas` with the logo and placement flags `0x44`.

For the pulsing text, the original reads system time and calls `Sinf` twice. It compares the first sine result with zero, chooses the positive or negative second result accordingly, multiplies by `255`, and uses the result as the alpha byte in `SetColor(255, 255, 255, alpha)`. It calls `GameText::getText(0xc7)` twice, measures the second result with `Globals::font`, and draws the first result at:

```text
x = (screenWidth / 2) - (textWidth / 2)
y = (screenHeight / 2) + (logoHeight / 2) + 10
```

The final `DrawString` boolean is false. These recovered draw arguments and the verifier's instruction shape do not establish pixel-perfect output or timing on a device.

## Touch forwarding and menu gesture state

At `0x175a98`, `ModMainMenu::OnTouchMove(int, int, void*)` forwards the incoming touch pointer to `MenuTouchWindow::OnTouchMove`; the original leaves the pointer in `r3`. `OnTouchBegin` already forwards it. On touch end, the logo-dismissal branch at `0x175ab4` writes zero to `Globals::logoIsShown`. The non-logo branch at `0x175ad0` forwards the original pointer to `MenuTouchWindow::OnTouchEnd` without replacing it. The receiver compares this pointer against stored cinematic touch IDs, so substituting null can change gesture routing.

`MenuTouchWindow::OnTouchMove` at `0x12a33c` checks the stored IDs at `+0x08` and `+0x0c`. In the cited state branch, the first match routes to steering and the second to firing; unmatched IDs do not update either control. The selected path uses the prior `GameSettings` anchor plus current-minus-previous touch coordinates, calls `Globals::setCoordsSteer` or `Globals::setCoordsFire`, and stores the updated anchor at `+0x90` or `+0x94`. The branch also adjusts two touch buttons according to `Globals::iPad` and `Globals::iPadAssetsWithLowerRes`. These rules are recovered from ARM control flow, not from an observed gameplay session.

## ABI and verifier limits

The main-menu reports identify `Globals::Canvas`, `options`, `recordHandler`, `layout`, `sound`, `globals`, `imageFactory`, `logoIsShown`, `appManager`, `font`, `gameText`, `w` and `h` from ARM GOT relocations. They replace unwritten placeholder pointer holders; this does not prove all `Globals` producers run in the correct order on a device.

One accompanying verifier snapshot classified 201 entries in its `missing.txt` as dependency symbols: 57 C++ ABI/runtime, 23 OpenSSL/ARM crypto, 47 zlib and 74 libzip. That list is not a count of unresolved references introduced by the reconstructed ARM32 objects and should not be read as 201 missing game methods. The same touch audit found one unresolved `_mtw_steerFromTouchId` helper at that revision; the related `MenuTouchWindow` recovery removed that symbol from its rebuilt object, while seven other `_mtw_` helper references still remained. Complete ARM32 shared linking was not established by these reports.

Focused ARMv7 reports compiled 209/209 translation units. `OnRelease` and `OnSuspend` reached linked-exact status; `OnTouchEnd` did as well after pointer forwarding. `OnInitialize`, `OnUpdate`, `OnResume`, `OnRender2D`, `OnTouchMove` and the `MenuTouchWindow` movement path remained nonexact, despite improved source-shape metrics. Windows-native and ARM64 static builds passed; several reports also recorded strict ARM64 shared linking with zero unresolved symbols and 53 JNI exports. No live device rendering, touch, persistence or audio run is established here.

## Related entries

- [Main-menu startup and global service calls](startup.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Audio events and FMOD integration](audio.md)
- [Class and function catalog](catalog.md)

## Merged research notes

## ARM64 menu dispatch contracts

The Android ARM call map shows `MenuTouchWindow::render3D` (`0x12cfe4`) dispatching to `MissionsWindow::render3D` when menu state is 9 and the window exists. The AArch64 implementation uses that typed method, the existing background-music stop check, `AEMath::Sinf` for pulse calculations, and typed application-data/leaderboard routes. These architecture-guarded changes leave the audited ARMv7 objects byte-identical; they establish call routing, not live menu output.

`MenuTouchWindow::OnTouchMove` reads sliders 1–3, obtains their values and calls `FModSound::setVolume` with category IDs 1, 2 and 3. It first checks whether background music should stop before changing category 1. The Missions map branch delegates to `StarMap::OnTouchEnd`. The typed AArch64 path replaces raw pointer arithmetic and supplies the category argument; live slider and map input remain unverified.

`MenuTouchWindow::startGOF2` (`0x12cf84`) resets game state, copies the option fade value to the global fade field, stops the current music event, plays event `0x8f` with null position/velocity and zero pitch, then selects application module 2. The fade source is `OptionsRecord::fadeValue`; using `Status::fadeValue` was a wrong-field reconstruction. Other menu sounds pass a null velocity argument to the typed `FModSound::play`. The silent adapter does not produce audio, and transition into gameplay was not tested.

These records report static builds and unchanged ARMv7 object hashes, alongside reduced JNI-initialize unresolved-name diagnostics. They do not claim a linked game `.so`, APK or device interaction.

`ARM64_MENU_DISPATCH_2026-10-26.md`, `ARM64_MENU_SLIDERS_STARMAP_2026-10-26.md` and `ARM64_MENU_START_DISPATCH_2026-10-26.md`.

## Touch dispatch, cinematic controls and DLC handoff

The original `MenuTouchWindow::OnTouchBegin` (`0x139bd4`) and `OnTouchMove` (`0x13a33c`) pass both incoming coordinates to the selected `TouchButton`, `TouchSlider`, `ChoiceWindow`, `Layout`, `ScrollTouchWindow` or `MissionsWindow` method. The AArch64 recovery replaced wrappers that forwarded only the first coordinate and removed an unresolved integer-division wrapper. This establishes argument routing, not device interaction.

For `callDlcMenu` (`0x12d064`), the source reads `Globals::appManager` twice, obtains application data, updates two flag bytes, reads the choice window, sets its message flags, retrieves two text entries and calls `ChoiceWindow::set`. The repeated global reads match the original sequence; the reconstruction does not assume the pointer is stable across an external call. The Java store side and meaning of one application-data byte remain unknown, and a live DLC/store route was not tested.

In cinematic state `0xb`, touch begin checks the iPad/layout flags before considering the two controls. The steer slot is assigned only for a non-null touch ID, empty slot, first coordinate at most `0xd1`, distinct second slot and second coordinate strictly inside the steer-anchor interval; the branch sets state `1`. If that test fails, the fire slot is assigned only for a non-null ID distinct from the first slot, an empty second slot and coordinates strictly inside fire-anchor bounds; it sets state `0x100`. Otherwise state becomes zero without assigning a slot. The anchor fields correspond to `GameSettings::steerAnchorX` and `fireAnchorX` at `+0x54` and `+0x58`.

At `OnTouchEnd` entry, `pendingActivate` and `dragging` are cleared before the choice-window route and menu-state dispatch. In cinematic state `0xb`, iPad/layout guards precede touch-ID comparison; a non-null ID clears either matching slot, and the cinematic state halfword is cleared even for a null ID. This order differs from an earlier reconstruction that cleared all cinematic fields before the early-return/layout guards. Device gesture behavior remains unverified.

The Valkyrie and Supernova preset functions select distinct campaign starts, ships and initial state using typed Status/Ship/Item/Galaxy/sound/achievement/record/application calls. Repeated ship and credit operations and equipment-slot writes are preserved as observed call order. Specific equipment/resource index tables are omitted here; a source regression test and static ARM comparison do not prove a full station-to-flight runtime.

Android ARM `MenuTouchWindow::draw` starts at `0x12629c`. It stores the current state in `Globals::topMenuIndex`, selects the normal button array except states `0xc` and `0xe`, updates up to ten exported submenu coordinates, conditionally draws a background, dispatches the state-specific content, and finishes with the common footer tail. The recovered dispatch includes: `0` main menu; `1/2` load/save; `3` options tabs; `4` scroll view A; `7` audio options; `8` key configuration; `9` Missions; `0xb` cinematic controls; `0xc` and `0xe` alternate button arrays; `0xd` store; `0xf/0x10` scroll view B; and `0x11` the remaining button-array route. This is native call routing, not a claim that every screen has been visually recovered. The earlier helper-search state list is partial and revision-bounded; it omitted states present in the later body review.

## MenuTouchWindow state map

The reviewed Android menu report places `menuState` at `+0x16c`. The following is the set of states documented in that report; it is not asserted to enumerate every value used by all versions.

| State | Screen / role | Main draw and input route |
| ---: | --- | --- |
| 0 | Main menu | Campaign, load, options, store and exit controls |
| 1 | Load game | Save-slot list and selected-record loading |
| 2 | Save game | Slot selection and overwrite confirmation |
| 3 | Options tabs | Audio, graphics and controls sub-tabs |
| 4 | Credits / information | Scroll view for credits and legal/information pages |
| 7 | Audio options | Volume sliders and mute controls |
| 8 | Key configuration | Sensitivity and accelerometer calibration |
| 9 | Missions / help | Delegates input and rendering to `MissionsWindow` |
| 11 (`0xb`) | Cinematic HUD configuration | Drag and persist steering/fire anchors |
| 13 | DLC store | DLC purchase-choice route |
| 16 | DLC list | Campaign selection and scroll view |

Load/save follow-up notes report that `loadPreviewRecords`, `createRecordButtons(bool)`, `saveGame(int)` and `loadGame(int)` were connected to typed `RecordHandler`, `GameRecord`, `GameText`, `Status`, `ApplicationManager` and `ModStation` methods. `_mtw_draw_loadSaveList` draws the background and header (text IDs 29 or 30) before the slot list. A later source update replaces placeholder globals and computes the selected row using `rowHeight + listRowGap`. The cited validation was a native static-library build; ARM byte matching and device save/load interaction were not established by that task.

Audio sliders 1–3 call `FModSound::setVolume` for category IDs 1–3 in the reviewed touch path; the options logic also routes accelerometer calibration through `Engine::GetAccelValue()[2]` and stores control presets in `GameSettings`. This describes native call destinations, not the Godot bus architecture recommended in the port note. See [audio events](audio.md), [configuration parsing](configuration.md) and [save files](save-files.md).

The workspace also contains an audio stack-overflow regression task for Godot. Its own text says the cause had not been confirmed and requests reproduction and a stack trace. It supplies no confirmed decompilation finding and is not used as evidence that the native audio engine recurses.

Merged workspace reports: `gof2_menutouchwindow_full_recovery_and_godot_port_notes_ru.md`, `gof2_menutouchwindow_draw_load_save_recovery_task_ru.md` and `gof2_audio_stack_overflow_regression_task_ru.md` (unconfirmed Godot issue excluded from native claims).

`MENU_TOUCH_DISPATCH_ARM64_2026-10-26.md`, `MENUTOUCH_CALL_DLC_MENU_ARM_2026-10-11.md`, `MENUTOUCH_CINEMATIC_BEGIN_ARM_2026-11-05.md`, `MENUTOUCH_CINEMATIC_END_ARM_2026-11-05.md` and `MENUTOUCH_DLC_PRESETS_ARM_2026-10-17.md`.

`MODMAINMENU_INIT_GLOBALS_ARM_2026-11-04.md`, `MODMAINMENU_INPUT_UPDATE_GLOBALS_ARM_2026-11-05.md`, `MODMAINMENU_RELEASE_SUSPEND_GLOBALS_ARM_2026-11-05.md`, `MODMAINMENU_RENDER2D_ARM_2026-11-05.md`, `MODMAINMENU_RESUME_VOLUME_ARM_2026-11-05.md`, `MODMAINMENU_TOUCH_FORWARD_AND_MISSING_AUDIT_2026-11-05.md` and `MENUTOUCH_CINEMATIC_MOVE_ARM_2026-11-05.md`.
