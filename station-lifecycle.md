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


## Station keyboard actions and window dispatch

The Android ARMv7 station keyboard handler `ModStation::OnKeyPress(long long,long long)` begins at `0xd92a4`. It checks level-up state before dispatching selected buttons. The five main actions map to Hangar, SpaceLounge, StarMap, MissionsWindow and StatusWindow. Campaign gates are branch-specific: Hangar is unavailable before step 5 and at steps 48, 49 and 56; Lounge is unavailable before step 13 and at step 49; the map is unavailable before step 9 and at steps 48/49; the Missions window is locked through step 8. Additional map gates cover excess ship load and a step-77 ship restriction. Text identifiers and dialogue payloads are omitted.

| Action | Source-backed route | State / side effect |
| --- | --- | --- |
| Hangar | Creates or reinitializes `HangarWindow`; pending lounge refresh takes priority over pending mission-window refresh. Station 4 with a pirate base takes a dialogue route. | Window flag `+0x66`; one-time help; records cargo baseline from item indices 132–153. |
| SpaceLounge | Creates or reinitializes the lounge; station 88 with a pirate base uses an agent dialogue branch. | Flag `+0x65`; sound/music update and one-time help. |
| StarMap | Creates/reinitializes `StarMap(false, nullptr, false, -1)`; jump-map mode depends on equipment 85 or integrated drive. | Flag `+0x67`; load and campaign-step checks occur first. |
| MissionsWindow | Creates/reinitializes the mission window after its campaign gate. | Flag `+0x64`; music parameter and one-time help are updated. |
| StatusWindow | Creates/reinitializes status details. | Flag `+0x68`; music parameter changes and non-iPad help can show once. |

When medal choice state `+0x6a` is active, confirm calls `ModStation::checkMedals()`. The station Back key calls `leaveStation()`. With DLC menu state `+0x62` set, the secondary-menu Back key does not toggle the main station state `+0x61`. Out-of-range selected-button indices return through the original switch default. A one-time help marker represented in the reconstruction by a file-static boolean has uncertain original symbol ownership; treat that storage mapping as a model, not recovered object layout.

## DLC and station-window lifecycle

`ModStation::showDlcMenu()` at `0xdc1bc` creates or reuses `MenuTouchWindow(2)` at `ModStation +0x50`, sets flag `+0x62`, copies up to ten button positions to `Globals::sub_menu_buttons_x/y`, stores the full button count, clears Hangar flag `+0x66`, then calls `MenuTouchWindow::callDlcMenu()` at `0xdc264`. On opening DLC from the station layout, `OnTouchEnd` creates/reuses that same window after the layout accepts the touch and checks for a level-up. It reads positions from the window's button array. When the menu accepts close, the state flag clears and the station refreshes positions from its station `buttonRow`. Both paths cap coordinate writes at ten entries, even if the row has more buttons; the total count remains the full row length.

The keyboard window routes preserve dirty-state order and typed child ownership. The DLC and Hangar/Lounge close routes were checked separately from the whole `OnTouchEnd` method, which remains a large nonexact function. These branches' host smokes exercise argument forwarding, accepted/rejected closes, limits and selected side effects; they do not prove a running station UI.

When Hangar accepts close, the original sums cargo quantities for catalog indices 132 through 153 and credits only the positive difference above the baseline at `ModStation +0xd0` to `Status +0xa8` (the broader meaning of the field remains unnamed). It clears sell mode, resets idle camera and Hangar state, and if the ship changed calls `CutScene::replacePlayerShip(index, race)` then checks turrets when a cutscene exists. Its sound sequence is `stop(0x5f)`, `play(0x7a, nullptr, nullptr, 0.0f)`, then music parameter 0 to zero. Accepted Lounge close clears `+0x65`, resets camera and light, fades the current music event, stops `0x6c`, plays `0x7a`, and checks turrets. If the lounge requests a Hangar refresh, the existing Hangar is destroyed and `+0x78` cleared.

## Station rendering and ticker setup

`ModStation::OnRender2D` at `0xdb810` first dispatches open child windows according to their state bytes. It draws Hangar (`+0x78`), SpaceLounge (`+0x74`), MissionsWindow (`+0x80`), StarMap (`+0x10`), StatusWindow (`+0x7c`) or DLC MenuTouchWindow (`+0x50`); medal ChoiceWindow `+0x88` takes precedence over primary ChoiceWindow `+0x70`, followed by DialogueWindow `+0x84`. The 3D continuation calls Hangar `render3D` and Lounge `draw3DShip` when allowed by the layout help state.

The base screen calls `Layout::drawFooterStation`, draws the station name, then conditionally draws a style-2 system-information box when main-control flag `+0x61` is set. Owner/faction image rendering is conditional on system ownership. If the combined system label exceeds the available width, the original falls back to the system name alone; technology level and a race-dependent row follow. The five main buttons, launch button and credits button draw in that order. The ticker skips station indices 101/108 and system index 25, and is omitted when its pointer is null. A timer at `+0x30` clears badge byte `+0xb0` after 2999; the visible text then depends on that byte. Exact localized strings and graphics are not reproduced, and this station main-screen route has not been validated visually in game.

During `ModStation::OnInitialize` at `0xd5708`, the state-60 branch creates a `NewsTicker` at `+0x1c`. Its X coordinate is station `+0xa8`; Y is screen height minus `Layout +0x10` minus font text height; width is screen width minus X. It receives the current system race and campaign mission. This confirms `+0xa8` as a signed horizontal coordinate in that branch, not a geometry pointer. Other initialization states still have unresolved helper paths in the cited report.

`ModStation::showCBSMessage()` at `0xdc0fe`–`0xdc17a` constructs a modal `ChoiceWindow` for a regional code-unlock/in-app-purchase prompt using title text ID 390, then updates observed station bytes `+0xdd` and `+0x63`. No caller was found in the cited source review and the flow was not run. The prompt's text and images are omitted.

## Hangar ARM32 layout and touch contracts

Android allocates `HangarWindow` as `0x134` bytes. Its verified ARM32 member map includes: `viewMode +0x58`, selected item `+0x68`, hold/repeat timers `+0x6c/+0x70`, scroll offset/last Y `+0xb4/+0xb8`, scroll delta/damping `+0xc0/+0xc4`, velocity `+0xc8`, touch-start Y `+0xcc`, dragging `+0xd0`, sell-confirm flag `+0xd2`, content/visible heights `+0xd4/+0xd8`, auto-equip flag/index `+0xf8/+0xfc`, and copied row-layout metrics at `+0x100`. These asserts describe the 32-bit target; host pointer layout differs.

`OnTouchMove` at `0x14be98` forwards motion to `Layout`, routes active offers/dialogs or detail view, and in ordinary list mode updates scroll delta/damping and offset. A six-pixel gesture threshold resets repeat/selection/sale state and forwards the move to action buttons; tab movement is forwarded only on the ordinary list path. The recovered signature returns `int`, and the ordinary path returns zero.

`OnTouchBegin` at `0x14b740` first resets hold/repeat state and retains the integer result from `Layout::OnTouchBegin`. It routes the dialog before ordinary actions, otherwise initializes the scroll gesture and delegates detail mode to `ListItemWindow`. The ship-upgrade store route commits the mixed item list after selecting a ship row. An unfinished remote blueprint opens a prompt and sets dialog/purchase/touch-end-suppression flags. The method returns zero on every confirmed path.

`OnTouchEnd` at `0x14c740` returns zero for internal hangar handling, including list/detail, dialog, transaction and tab actions. It returns one to the station owner only for an accepted top-level Layout close when no detail view owns it and the active tab is neither blueprint (`4`) nor store-specific (`3`); before that return it exits sell mode and resets the selection/list index. A station-launched paid-credit dialog is a separate owner-close case; internal credit screens return zero. `ModStation` consumes the nonzero result to close the child window. The full touch-end body remains a mixed recovery and is not certified instruction-exact.

The verified 32-symbol `HangarWindow` family report records an unweighted mean of 99.00625% source-shape and 87.775% strict/fuzzy similarity, with 13 linked-exact and 6 byte-exact functions. A separate frozen unique-body measurement reports 99.34% unweighted and 98.007046% weighted source-shape for its 30 unique bodies. These are distinct metrics/scopes, not binary identity or proof of a functioning hangar session. Large `render` and `OnTouchEnd` bodies remain nonexact.

## Hangar text placement contracts

The Android HD Hangar reports expose several native text anchors without requiring an image or resource payload. `Layout::drawHeader(String,bool)` at `0xd4100` places the header origin at `windowX + Layout+0x28 + Layout+0x44`, `windowY + Layout+0x18`. `Layout::drawBox` at `0xd4384` vertically centers style 1 using `Layout+0x5c`, style 6 using the box's actual height, and applies the `Layout+0x28` X offset to style 7; `flags & 2` selects right alignment. `ListItemWindow::draw` at `0x133104` computes `textHalfHeight = GetTextHeight(Globals::font)/2 - 1`, then places the row value at `rowY + Layout+0x1c/2 - textHalfHeight` and right-aligns it using `GetTextWidth`.

`Layout::drawFooter(bool,bool)` at `0xd3c3c` centers mass across the full window width; in the ordinary mode, the credits text ends at `windowX + windowWidth - 10`. These formulas are source-backed method contracts. The report's Android HD reference image is not a pixel-golden and its Godot calibration is not native evidence; complete Hangar rendering and device output remain unverified. Text/image payloads and private reference locations are excluded. See [Native font loading and text rendering](fonts.md).

`Layout::tagString(String)` at `0xd31b0` is an instance method with the ARM32 hidden-result ABI; it wraps input as `<c:-8388353>input<c:>`. `ListItem` string-copy constructors pass `false` to `String(const String&, bool)`. `ListItem::init` leaves `lines` untouched: the array constructor assigns it after initialization, while the string-and-flag constructor writes `text` without assigning `lines`. `getNumLines` reads `lines` only when `text` is set; no direct cross-reference to that getter was found, so indirect use and runtime behavior are unknown. See [String storage and operations](strings.md) for the shared tag grammar and copy semantics.

For `OnTouchEnd`, ordinary list action slots open detail, select items, transact, trigger sale or open a credit dialog; the action walk continues through native common cleanup instead of returning immediately. Help text uses explicit per-tab branches and short-lived `String` temporaries. Blueprint cancellation restores pending state, while only the confirmed success route spends the purchase amount and resets selection. Ship-swap logic distinguishes the active/current ship from the station-returned hull and transfers cargo/equipment/mods according to the observed route. Specific item/credit tables and UI text payloads are omitted.

These are source-backed field/branch and ABI conclusions. Reported host builds and ARM comparisons do not prove touch behavior on device or full shop transactions in a running game.

`HANGAR_ARM32_LAYOUT_TOUCH_MOVE_2026-08-24.md`, `HANGAR_TOUCH_BEGIN_SOURCE_SHAPE_ARM_2026-08-24.md`, `HANGAR_TOUCH_END_ECONOMY_SHIP_SWAP_2026-08-24.md`, `HANGAR_TOUCH_END_LIST_DIALOG_SOURCE_SHAPE_2026-08-24.md`, `HANGAR_TOUCH_RETURN_ABI_ARM_2026-08-23.md`, `HANGARWINDOW_ARM_SOURCE_SHAPE_2026-09-25.md`, `HANGARWINDOW_UNIQUE_ARM_98_2026-10-08.md`, `gof2_hangar_text_render_contract_20260723_ru.md`, `LAYOUT_TAG_STRING_ARM_2026-10-14.md` and `LISTITEM_STRING_CONSTRUCTORS_ARM_2026-10-31.md`.

## Level station creation and stream-out landmarks

Android 2.0.16 `Level::createSpace` at `0x0ae5b8` allocates four landmarks and normally creates a `PlayerStation` in slot 0. An empty non-alien orbit still constructs that station for indexes 27, 110 and 111; alien empty-orbit handling follows another branch. The station root is registered with `LODManager`. After DLC 1 completion, the constructed object's name is replaced from a separately loaded station 101, which is then destroyed. A source-extracted host smoke exercised ordinary, empty, exceptional, alien and DLC-renaming branches with test doubles; it did not run the full production function. Later Android ARM recovery and bounded branch gates cover both jumpgate landmarks, the conditional wormhole, skybox setup and ordinary/mission-1 entry positions; see [open-space scene build](open-space.md). The earlier station-only gate itself did not cover those branches, and full `Level::init` through a playable armed frame remains unverified.

`Level::createSpace` constructs `StarSystem` after its mode-dependent landmark branch for all reported modes. Its common tail copies the system RGB values, or fallback `(10, 136, 10)`, and converts divided-by-three minima to signed integers as observed in ARM. `Level::init` uses the landmarks for stream-out entry. When the station stack has a previous station at slot 1 and the current system has no warp gate, it searches the current system's station list. A match places the player at four times the matching `StarSystem` planet position (planet position `i+1` for station-list position `i`); no match uses `(0,0,100000)`, facing the origin. With a warp gate, no prior station, or no system, it uses landmark 2. The ordinary `(10,10,10000)` entry and mission-1 override remain separate. The host implementation adds a stack-length safety guard not observed in the original direct ARM slot read.

## Station constructor, collision and orbit flags

The default Android `Station` constructor at `0x0a6978` initializes an empty name; the parameterized constructor at `0x0a692c` default-constructs its string then assigns the by-value name. Both write the index, system index, technology level, texture index, visit/attack flags and collection pointers in the observed order. The original constructor does not write byte `Station+0x14`; its producer and runtime use remain unknown. `Station::isPlanet()` at `0x0a6c08` returns that byte directly in `r0`, so the recovered ABI type is `uint8_t`, not `bool` (which would normalize nonzero values). The value's runtime meaning is not established.

`PlayerStation` evidence records several distinct collision branches: the missing-collision fallback excludes station indexes 109 and 110; station 111 has a mission-93 branch, with a separate late threshold `>94` (mission 94 is in neither special branch); late special stations use collision record 2002. The collision center remap is `(-x, z, y)` with zero offsets. Box extents use the remapped values, factor `1.0` or `0.9`, then doubled dimensions; sphere extents use absolute values and factor `0.5` or `0.4`. The station constructor also sets LOD distance 70000, rotates by π about Y and computes a broad radius as mesh bound plus 5000. These are method-level source observations, not visual measurements. One byte at `+0x71` is set to 1, but its semantic name remains unknown.

A continuous native asset gate reaches the real `PlayerStation` constructor, constructs both jumpgates and enters `StarSystem`/`LensFlare`, then stops at the first unresolved image creation boundary. This is partial execution only: it does not finish `StarSystem`, return from `Level::init`, create the player or establish a playable level. Other focused station-loop gates validate selected parsed-record cleanup and typed target/planet/position arrays, but stop before planet placement. Test doubles, trapped unresolved dependencies and excluded game assets limit these results; they are not whole-game runtime proof.

## Child-window touch returns and typed system getters

Android gives `StatusWindow::OnTouchEnd(int,int)` at `0x15a1c4` and `SpaceLounge::OnTouchEnd(int,int)` at `0x171a48` integer results. `ModStation::OnTouchEnd` at `0x0d7600` closes its owner only when a child returns nonzero. `StatusWindow` returns 1 when `Layout::OnTouchEnd(x,y)` closes the top-level window; tabs, scrolling, help and other touches return 0. `SpaceLounge` returns 1 only when the top-level layout closes and no list/agent/detail mode owns the close; selection, chat, list/detail close and help paths return 0. `ModStation` clears owner bytes `+0x68` and `+0x65` only on the corresponding nonzero result. `HangarWindow` has a larger independent return protocol and is outside this simplification. Focused methods remain nonexact and device interaction was not exercised.

A separate AArch64 link-path audit confirms direct typed calls to `Status::getStation`, `Station::getIndex`, `Station::getSystem`, `Status::getSystem` and `SolarSystem::getRace` from the station module, hangar camera, save loading, cutscene, mining and `MGame` routes. Five source units replaced eight unresolved global helper shims with those existing typed methods; the original repeated station fetch remains. Static `gof2` and AArch64 archive builds pass, but strict JNI link still reports unresolved bridge calls and the result is not a game `.so` or APK. Changed station paths have no live-device confirmation.

## Evidence boundaries and related entries

These findings come from Android 2.0.16 ARM disassembly, with separate static builds, code-shape reports and bounded host fixtures. They establish selected branches and field/call behavior, not all station modes, all helper behavior, physical-device UX, sound quality or the completeness of the reconstructed module. The main-screen render remains incomplete at the examined checkpoint. The later ARM64 glass/overlay redesign and authored bitmap/blur assets are design/port work, not evidence for original GOF2 behavior; they are screened out in the source register.

- [Station radio scene and timing](station-radio.md)
- [MissionsWindow and campaign mission flow](campaign.md)
- [Mission generation and station reward presentation](mission-generation.md)
- [Class and function catalog](catalog.md)
- [Status records, station routing and wanted movement](status.md)
- [Trade and cargo](trade-cargo.md)
- [Station lighting](station-lighting.md)
- [Audio events and FMOD integration](audio.md)

### Additional reviewed sources

`MODSTATION_CBS_MESSAGE_ARM_2026-11-04.md`, `MODSTATION_DLC_CLOSE_ARM_2026-11-03.md`, `MODSTATION_DLC_OPEN_ARM_2026-11-03.md`, `MODSTATION_HANGAR_CLOSE_ARM_2026-11-03.md`, `MODSTATION_KEY_HANGAR_ARM_2026-11-02.md`, `MODSTATION_KEY_LOUNGE_MAP_ARM_2026-11-02.md`, `MODSTATION_KEY_WINDOWS_ARM_2026-11-02.md`, `MODSTATION_LOUNGE_CLOSE_ARM_2026-11-03.md`, `MODSTATION_MAIN_RENDER_ARM_2026-11-03.md`, `MODSTATION_SHOW_DLC_MENU_ARM_2026-10-11.md`, `MODSTATION_TICKER_CONSTRUCTION_ARM_2026-10-11.md` and `MODSTATION_WINDOW_RENDER_ARM_2026-11-03.md`.

## Suspend, resume and release

`OnResume()` at `0xdc29c` checks `Globals::sound`, asks `FModSound` to stop music for background playback, then calls `setVolume(1, value)` using the raw 32-bit float at `Globals::options` offset 0. Treating the word as an integer would change the value. `OnSuspend()` at `0xdc2d0` clears active touch at `ModStation +0x128` and, when available, calls `Globals::recordHandler->saveOptions()`.

`OnRelease()` at `0xd9050` tears down owned windows and helper objects, including the radio-message array, ticker and scroll box, then clears their fields. It conditionally disables reverb, stops sound effects, disables fog, releases UI resources, reloads the global layout and image factory, reinitializes layout tips, and frees FMOD events. These calls use the corresponding `Globals` owners and preserve the original order. The reports include native/ARM builds and static-link checks, but no running APK station teardown, audio, suspend/resume or re-entry test.


## Merged research notes

`MODSTATION_ENTER_STATION_ARM_2026-10-05.md`, `MODSTATION_LEAVE_STATION_ARM_2026-10-04.md`, `MODSTATION_RELEASE_GLOBALS_ARM_2026-11-03.md`, `MODSTATION_RELEASE_LINK_CLOSURE_ARM_2026-11-04.md`, `MODSTATION_SUSPEND_RESUME_ARM_2026-11-03.md`, `MODSTATION_RESET_LIGHT_ARM_2026-10-05.md`, `MODSTATION_SUBWINDOW_ROUTING_ARM_2026-08-23.md`, `MODSTATION_DIALOGUE_MISSION_SLOT_ARM_2026-11-03.md`, `MODSTATION_ACTIVE_BUTTONS_ARM_2026-11-03.md`, `MODSTATION_BUTTONS_CREATE_ARM_2026-11-03.md`, `MODSTATION_STATION_BUTTONS_ARM_2026-11-03.md`, `MODSTATION_BUTTONROW_ABI_ARM_2026-11-03.md`, `MODSTATION_BUTTONROW_RELEASE_ARM_2026-11-03.md`, `MODSTATION_MODULE_FIELDS_ARM_2026-11-03.md`, `MODSTATION_TOUCH_BEGIN_ARM_2026-11-03.md`, `MODSTATION_TOUCH_MOVE_ARM_2026-11-03.md` and `MODSTATION_TOUCH_END_LAYOUT_ARM_2026-11-03.md`. Purchase handling, visual validation and the remaining `OnTouchEnd` reward continuation are separate open topics. `LEVEL_CREATE_SPACE_STATION_ARM_2026-10-17.md`, `LEVEL_ENTRY_STARSYSTEM_ARM_2026-10-17.md`, `LEVEL_STATION_ENTRY_2026-10-19.md`, `STATION_BINARY_STAR_PREFIX_ARM_2026-10-19.md`, `STATION_CONSTRUCTORS_ARM_2026-11-03.md`, `STATION_ISPLANET_BYTE_ABI_ARM_2026-11-03.md`, `STATION_LOOP_ARRAYS_ARM_2026-10-20.md`. `STATION_SUBWINDOW_TOUCH_RETURN_ABI_ARM_2026-08-23.md`, `STATION_GETTER_CALLS_ARM64_2026-10-26.md`.
