**English** · [Русский](ru/station-lifecycle.md)

# Station module lifecycle and input routing

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `ModStation`**

`ModStation` is registered as application module 5. Its lifecycle methods connect station entry and departure to `Status`, achievements, ship state, sound, options, UI resources and the active application module. Android ARM evidence establishes the calls and state-byte ownership below; it does not establish a complete live station session.

## Module ownership

`ApplicationManager::RegisterApplicationModule` at `0x822d4` invokes `IApplicationModule::SetApplicationManager` at `0x74154`. That setter stores the manager pointer at module offset `+0x08`, then copies the manager's Canvas pointer to module offset `+0x04`. `ModStation::OnUpdate` reads the manager field; `OnRender2D` reads the Canvas field. The `ModStation` constructor does not initialize them: registration supplies the values.

The Android JNI registration path assigns `ModStation` module ID 5. A completed radio interaction in `OnTouchBegin` advances the campaign, clears `Globals::switch_to_target_setting`, then calls `SetCurrentApplicationModule(5)`. The route uses the evidenced `Globals::status`, `Globals::appManager`, `Globals::layout` and `Globals::h` owners.

## Entry and departure

`ModStation::enterStation()` at `0x0d7200` obtains the current station, calls `Status::departStation(Station*)`, records the station visit and applies new medals through `Globals::achievements`. It then queries the ship for equipment sorts 10 and 9 and its ship index. The returned equipment indexes, or `-1` when absent, are stored at `Status +0x150`, `+0x154` and `+0x158`; the function then clears fields `+0x124` and `+0x11c`. These are observed snapshots and stores; wider field meanings are not inferred here. Station light setup is described in [Station lighting](station-lighting.md).

`ModStation::leaveStation()` at `0x0d8e58` applies ordered departure gates:

| Condition | Observed result |
| --- | --- |
| Current cargo load exceeds capacity | Departure is blocked and a choice notice is shown. |
| Campaign step 6, or step 7 with zero firepower or unchanged combined/base hull points | Cargo types 0 and 3 are checked; a notice depends on whether either is present. The ARM path compares the raw `getFirePower()` result as a float. |
| Campaign step 20 at its target station | Departure remains blocked by a mission notice. |
| Campaign step 21 at its target station | Departure is blocked when none of equipment IDs 41, 42 and 43 is present. |
| Campaign step 77 | Departure is blocked when the ship index is not 37. |
| Modal bytes `+0x63`, `+0x69` or `+0x6a` are set | Departure waits for the active choice/dialogue/medal window. |
| Confirmation path | Shows the departure choice, calls `ChoiceWindow::left()`, then sets bytes `+0xb2` and `+0x63`. |

Text payloads and text IDs are omitted. The method is source-backed but not fully matched and was not exercised in a running game; the float representation and modal-flag ownership outside these call paths remain limits.

## Station window state and touch routing

The Android `ModStation` input/update/render methods share a byte-level state map. The rows below identify observed owners; byte `+0x6b` remains a separate state with no assigned window in the reviewed reports.

| `ModStation` byte | Observed owner |
| ---: | --- |
| `+0x60` | Radio/cutscene flow |
| `+0x61` | Main station controls |
| `+0x62` | DLC `MenuTouchWindow` |
| `+0x63` | Primary `ChoiceWindow` |
| `+0x64` | `MissionsWindow` |
| `+0x65` | `SpaceLounge` |
| `+0x66` | `HangarWindow` |
| `+0x67` | `StarMap` |
| `+0x68` | `StatusWindow` |
| `+0x69` | `DialogueWindow` |
| `+0x6a` | Medal `ChoiceWindow` |

The recovered `OnUpdate` priority is radio, dialogue, StarMap, hangar, missions, Space Lounge, then status; the ordinary Choice and DLC menu update afterward. `OnTouchBegin`, `OnTouchMove` and `OnTouchEnd` route to the first open child window, using the active-touch slot and the corresponding state byte. Main controls use `+0x61`; a whole-word test would conflate this route with an open Choice or DLC window. Child callbacks receive both coordinates; the DLC motion route forwards the incoming touch pointer. On touch end, a child state is cleared only after its handler returns nonzero. These are control-flow findings, not a visual or device-input test.

The main station button row is an `Array<TouchButton*>` at `ModStation +0x8c`; it contains five row buttons. The launch and credits buttons are at `+0x90` and `+0x94`. The original row width is `Layout[0xcc] - Layout[0x28] - Layout[0x4c]`; its first Y coordinate is `screenHeight - Layout[0x10] - Layout[0x24] - 5*Layout[0x30] - 4*Layout[0x34]`. Input tests each row button with both X and Y. Release calls `ArrayReleaseClasses<TouchButton*>`, destroys the array, and clears the field. Game-text identifiers and visual assets are omitted.

The station-activation route enables reverb, resets the down-pitch state, handles pending music, marks the station active and advances to state 100. If a button row exists, it copies positions for indexes 0–9 into global submenu coordinate arrays and writes the row's full length to `Globals::sub_menu_button_count`; a null row leaves that count unchanged. This branch's audio and visible layout were not checked in-game.

For mission dialogue, `ModStation +0x9c` owns the dialogue `Mission*`; `+0x54` is the separate radio object. `OnUpdate` writes the mission slot and completion clears it. On a non-campaign type-8 mission, `OnTouchEnd` passes both production-good index and amount to `Ship::removeCargo(int,int)` before refreshing the hangar. The rest of the mission reward continuation remains outside this recovered branch.

## Suspend, resume and release

`OnResume()` at `0xdc29c` checks `Globals::sound`, asks `FModSound` to stop music for background playback, then calls `setVolume(1, value)` using the raw 32-bit float at `Globals::options` offset 0. Treating the word as an integer would change the value. `OnSuspend()` at `0xdc2d0` clears active touch at `ModStation +0x128` and, when available, calls `Globals::recordHandler->saveOptions()`.

`OnRelease()` at `0xd9050` tears down owned windows and helper objects, including the radio-message array, ticker and scroll box, then clears their fields. It conditionally disables reverb, stops sound effects, disables fog, releases UI resources, reloads the global layout and image factory, reinitializes layout tips, and frees FMOD events. These calls use the corresponding `Globals` owners and preserve the original order. The reports include native/ARM builds and static-link checks, but no running APK station teardown, audio, suspend/resume or re-entry test.

## Related entries

- [Status records, station routing and wanted movement](status.md)
- [Campaign progression and mission records](campaign.md)
- [Trade and cargo](trade-cargo.md)
- [Station lighting](station-lighting.md)
- [Audio events and FMOD integration](audio.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`MODSTATION_ENTER_STATION_ARM_2026-10-05.md`, `MODSTATION_LEAVE_STATION_ARM_2026-10-04.md`, `MODSTATION_RELEASE_GLOBALS_ARM_2026-11-03.md`, `MODSTATION_RELEASE_LINK_CLOSURE_ARM_2026-11-04.md`, `MODSTATION_SUSPEND_RESUME_ARM_2026-11-03.md`, `MODSTATION_RESET_LIGHT_ARM_2026-10-05.md`, `MODSTATION_SUBWINDOW_ROUTING_ARM_2026-08-23.md`, `MODSTATION_DIALOGUE_MISSION_SLOT_ARM_2026-11-03.md`, `MODSTATION_ACTIVE_BUTTONS_ARM_2026-11-03.md`, `MODSTATION_BUTTONS_CREATE_ARM_2026-11-03.md`, `MODSTATION_STATION_BUTTONS_ARM_2026-11-03.md`, `MODSTATION_BUTTONROW_ABI_ARM_2026-11-03.md`, `MODSTATION_BUTTONROW_RELEASE_ARM_2026-11-03.md`, `MODSTATION_MODULE_FIELDS_ARM_2026-11-03.md`, `MODSTATION_TOUCH_BEGIN_ARM_2026-11-03.md`, `MODSTATION_TOUCH_MOVE_ARM_2026-11-03.md` and `MODSTATION_TOUCH_END_LAYOUT_ARM_2026-11-03.md`. Purchase handling, visual validation and the remaining `OnTouchEnd` reward continuation are separate open topics.
