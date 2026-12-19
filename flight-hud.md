**English** · [Русский](ru/flight-hud.md)

# Flight HUD and ship control

**Galaxy on Fire 2 HD · Android ARMv7 · Touch-to-flight path**

Flight input is a chain of state updates. Java screen events enter the native touch queue, HUD touch handlers maintain pressed-key and analog state, `Hud::getAnalogX/Y` exposes control values, and `PlayerEgo::handleShip` applies ship and camera motion. The work notes establish these boundaries, but the complete HUD drawing function remains substantially unrecovered.

```mermaid
flowchart LR
 J[Java MotionEvent] --> N[JNI integer touch bridge]
 N --> Q[AddTouch queue]
 Q --> H[Hud touch lifecycle]
 H --> A[Hud::getAnalogX/Y]
 A --> P[PlayerEgo control input]
 P --> S[PlayerEgo::handleShip]
 S --> C[Ship transform and follow camera]
```

## Touch and HUD state

The Java handler scales screen coordinates by display scale, converts them to integers and calls `ToJNI.handleTouchEvent(IIII)V`. Android ARM moves those four integers into `ndk23_handleTouchScreenEvent`, which calls `AddTouch(int,int,int,int)`. The frame consumes queued events and removes touches afterward.

Within `Hud`, the live lifecycle is `touchBegin`, `touchMove`, `touchEnd` and `closeHudMenu`. The reviewed Android implementation uses 25 key slots and a bit mask at `Hud+0x284`. A moved pointer with no current owner is acquired using its original `(x,y)` coordinates. Ending a touch clears the corresponding key, element and aggregate mask. Menu close releases the owned `TouchButton` array and clears its open state.

The steering widget and action controls are image-backed elements. The source notes map roles such as fire, secondary fire, boost, steering, dock/orbit, auto-turret, quick menu and camera buttons to fields and resource identifiers. This encyclopedia documents behavior and field contracts without distributing images or game resource files.

## Analog values and ship handling

`Hud::getAnalogX()` and `Hud::getAnalogY()` are part of the recovered control boundary. The runtime notes report improvements in their ARM comparisons, but the short summary available for this entry does not include their full instruction-level formula. This article therefore does not assert a specific center/radius normalization formula.

`PlayerEgo::handleShip(int)` at `0x9bdf0–0x9c12c` applies pitch/yaw input to the ship transform, composes optional roll, advances along the forward vector, rebuilds normalized basis vectors, applies and decays strafe displacement, translates the follow camera, writes the local transform and resets ramp/angle accumulators before assigning the body transform to the player.

A production-body host fixture checked selected branches including rotations, transform composition, forward/strafe movement, camera translation and state resets. Its matrix fixture is simplified. It does not establish live ship motion, audio, camera feel or ARM32 execution. `handleShip` improved to 92.1% source-shape and 60.4% strict fuzzy in the cited report, and remains nonexact.

## Camera, auto-turret and quick-menu touch routes

The Android phone-layout trace resolves three touch actions through `MGame::OnTouchEnd` and `MGame::switchCamera`. Their state transitions are native behavior; the associated atlas identifiers and screen rectangles are omitted.

```mermaid
stateDiagram-v2
    [*] --> Orbit: camera action
    Orbit --> Turret: if turret mode is available
    Orbit --> LookBehind: otherwise
    Turret --> LookBehind: camera action
    LookBehind --> Orbit: camera action
    note right of Orbit: first-person mode is skipped by this touch cycle
```

| Action | Native gate and state effect |
| --- | --- |
| Camera cycle | Ignored while mining. From mode 0, selects turret mode 1 when that mode is available; otherwise selects mode 3. Then cycles `1 → 3 → 0`. First-person mode 2 is skipped by this touch route. |
| Auto-turret toggle | The control is available only when `PlayerEgo::hasAutoTurret` is true. It toggles through `PlayerEgo::setAutoTurret`; HUD event 32 follows disabling and event 33 follows enabling. |
| Quick Menu | Ignored while mining and available only when the menu is nonempty. Opens `Hud::initHudMenu(0)` when closed and closes the active HUD menu when open. Menu entries depend on equipment/state availability. |

The Android upstream delta check confirms that `Hud::resetAnalogStick` restores both steering-knob coordinates from their matching reticle centers: `steeringKnobX = steeringCenterX` and `steeringKnobY = steeringCenterY`. The recovered decomp body was missing the Y assignment; an independent upstream body comparison supplied the cross-check. This is native state-reset behavior, not a visual HUD claim. The same report identifies touch-mask bit `4` as Quick Menu (hidden when the menu is empty); image IDs and the profile-specific hit rectangle are deliberately omitted. `Image2D 0x0536` is described as a noninteractive target-lock context overlay, but its atlas data and screen geometry are excluded here.

The target-context overlay is noninteractive. The trace reports it outside docking, mining and turret modes when Radar has a relevant locked target; exact image identity, atlas bounds and destination coordinates are excluded. This entry does not reproduce screen geometry or resource tables.

Source: `gof2_hud_android_hd_phone_layout_contract_20260802_ru.md`, including the `MGame::OnTouchEnd`, `MGame::switchCamera` and `Hud` call-path review. Godot bindings, resource identifiers and layout conversion are excluded.

## Mission, cargo and gamma panels

`Hud::draw` dispatches mission information by mission and cargo state. Android reports agree on the special kill-counter label `killCountB + " : " + killCountA`, passenger cargo capacity, production goods and remaining production amount, ordinary cargo load/capacity with a `t` suffix, and a timed mission string. Mission type `184` uses passenger capacity; campaign/station combinations `(102, 113)` and `(139, 131)` select the ordinary cargo presentation outside alien orbit. Mission type `174` shows production amount against `amount + free cargo space`, then `productionGoodAmount - statusValue`. The kill-counter path is mission type `12`. The exact join condition around remaining-time and campaign step `42` is described differently across summary reports, so this entry does not infer a single exhaustive Boolean condition; the listed specialized branches and Android body evidence are retained.

At the call site, the second 64-bit time argument to `Hud::draw` is computed as `LevelScript+0x00 - *(int64_t *)(LevelScript+0x08)`. `MGame::OnRender2D` passes this value to the HUD; `Radio::draw` continues to receive the original `LevelScript+0x08` time. This distinction is supported by the Android call path and prevents treating both consumers as using one system-time value.

Ordinary cargo displays current load over maximum load followed by `t`; at load `>=101`, its text shifts left by twice the line-height field at `Layout+0x2c`. The volatile-goods overlay is checked independently in the cargo-like paths. Its crop width is `min(PlayerEgo::getVolatileForce(), 1.0) * imageWidth`; when the first force value is not greater than `1.0f`, the source path queries it again for the crop. This ordered comparison also sends an unordered float through the second-query path. The image payload and resource identifiers are omitted.

`Hud::catchCargo` substitutes mission placeholders `#N` and `#Q`, builds cargo labels with the native temporary-string sequence, and preserves cargo-full messaging, aggregate replacement and `ListItem` flags. The `Hud::drawOrbitInformation` trace confirms source-order canvas/font acquisition, station/system-name lifetimes, a 12-byte security-color stride and campaign/system overrides. These are source-shape observations, not proof of complete live HUD behavior.

### Health and gamma indicators

Shield, hull and armor-regeneration fill width uses the Android operation order `int((float(rate) * 0.01f) * float(Hud+0x446))`; precomputing `0.01f * width` changes single-precision rounding. Gamma fill width uses `Player::getGammaHP() / 100.0f * nativeFillWidth`; the gamma row is shown only when the station/campaign lookup returns a positive rate. `Hud::draw` places divider destinations using `Layout+0x1e8`. Gamma frame/fill Y coordinates use `2 * Hud+0x444 - Hud+0x442` and `2 * Hud+0x448 - Hud+0x44a`.

For station indexes `0x6d–0x71`, the recovered Android table is:

| Campaign state | Damage per second by station index order `0x6d`…`0x71` |
| --- | --- |
| Argument `<=0x69` | `0.7, 0.4, 0.4, 0.3, 0.2` |
| Argument `>0x69` and `Status+0x1e8 <=0x9d` | `3.0, 2.0, 1.0, 0.5, 0.3` |
| Later state | `1.0` at `0x6d`; `0.0` at the other listed stations |

`Status::getGammaRayDamagePerSecond(int,int)` at `0x0acdc0` is declared as `int` because this Android soft-float ABI returns the IEEE-754 payload in `r0`. Callers reinterpret those bits as `float`; a numeric integer-to-float conversion is not equivalent. `Level::update` applies the rate as `rate * elapsedMs / 1000.0f` and multiplies the protection attribute into it. These contracts are source-backed; actual in-game indicator output and damage behavior remain unverified.

`PlayerEgo::draw` uses the same static `crosshairPos` for all four plasma-reticle draw branches: locked, unlocked, blinking and ordinary. It converts the first two floats to integer image coordinates. The renderer obtains the canvas through `Globals::Canvas`; the earlier reconstruction used separate null coordinate holders. This establishes coordinate-source routing, not the reticle resource identity, screen calibration or live visual output.

## HUD layout and recovery limits

For one Android phone profile with the explicit 1280×720 and non-tablet assumptions, `OnCreateApplication` at `0xd0738` selects `retinaDisplay = true`, `n9 = false` (the latter is set only at exactly 864×480), and Android initialization sets `iPadHD = false`. Under the ordinary-phone branch, the recovered `Layout::Layout` constructor at `0xd1028` gives `footerTextInset +0x14 = 50`, `headerTitleY +0x18 = 14`, `buttonInsetX +0x28 = 10`, extra title inset `+0x44 = 10`, row content height `+0x5c = 60`, and row pitch `+0x70 = 60`. Therefore the source formulas yield header `(x,y) = (buttonInsetX + +0x44, +0x18) = (20,14)` and footer cargo baseline `720 - +0x14 = 670`. These are static constructor/formula results; the `iPadLarge` flag remains an assumption and no original-device capture or pixel parity is established. The profile metrics are not universal coordinates.

The Android object layout report fixes `sizeof(Hud) == 0x53c` for ARM and maps packed coordinate storage through `+0x463`, timers, action latches and touch state. That byte layout is useful for ABI recovery. It does not mean every screen coordinate or icon role has been semantically identified.

The whole `Hud::draw` function was only 1.8% source-shape in the cited August cluster report and was still much shorter than the original. Selected setup and event paths have separate recovery notes. Exact visual equivalence of the entire flight HUD is not established by the input work summarized here.

| Area | Evidence | Limit |
| --- | --- | --- |
| Java-to-native touch types and queue route | DEX declaration and ARM call chain | Recovered APK live interaction not demonstrated by the static touch report. |
| Touch key lifecycle | ARM disassembly, typed object layout and focused comparisons | Full visual hit-region coverage is outside this article. |
| Ship response | Android ARM method plus extracted-body host fixture | No live device flight or complete 3D math validation in that fixture. |
| HUD appearance | Selected resource-role and layout reports | Full `Hud::draw` remains incomplete. |

## HUD event queue and presentation

The event queue reserves slot zero; `addToEventQueue` scans from slot one and fills the first empty entry, then marks the queue dirty. `updateQueue` accumulates time, enables fading after 2,000 ms, removes and destroys the first item after 4,000 ms, shifts later entries and clears the dirty flag when the next slot is empty. Duplicate suppression searches recent entries; the aggregate lookup returns the matching queue index or `-1`. Important event kinds use mask `0x100019` indexed from event 27; the fixed queue is allocated with 20 entries. These are native queue contracts, not rendered-output proof.

Presentation uses the banner timer for alpha: `rawAlpha = (eventQueueTimer / 2000.0f) * 255.0f`. Above 255 the original keeps a low-byte reflection based on `0xfe - rawAlpha`. Text slides by `-Layout+0x1e0` while a target is visible and `-2 * Layout+0x1e0` otherwise. Event kinds 2, 1 and 3 use RGB `(0,237,0)`, `(255,42,0)` and `(255,128,0)`; other kinds are white. The event label is centered against `Globals::w`. Wrapped and ordinary strings use separate horizontal anchors and both draw at `eventLineY - 1`. During the final 3,000 ms of the challenge multiplier timer, `timer % 100 < 50` hides the entire multiplier row, including its icon.

The post-fire progress overlay reports additional native state. Docking transfer requires an active transfer event, a docked player and a living ship; the bar uses `transferred / total`, inverted for unloading, and a 1,000 ms fade. Jump progress takes precedence over cloak progress; both apply `min(rate * 1.05, 1.0)` and share a 1,000 ms fade. The mining tutorial pulse is gated by campaign state and script time, then follows a 2,000 ms triangular alpha cycle. Asset slot identifiers and localized text payloads are omitted. These are selected Android code paths; the complete HUD renderer and live device frame remain unverified.

## Quick-menu initialization, challenge and orbit displays

`Hud::initHudMenu(int, Level*)` at `0x1615c8` constructs four menu modes: equipment actions, installed secondary-equipment choices, pause/status commands and orbit/docking targets. The native action masks and ordering are preserved in the inspected source; proprietary image/resource tables are omitted. Each menu stores its resulting image handle in the HUD menu field, and `drawMenu` consumes that field. This source chain does not publish the atlas payload or claim a live rendered menu.

The ARM32 layout audit distinguishes `Hud+0x3d8` (`menuBaseY`) from the later translation fields `+0x4cc/+0x4d0`. Eight metrics copied from `Layout+0x12c..+0x148` occupy `Hud+0x4d4..+0x4f0`. `GameSettings+0x54` and `+0x58` hold the steer/fire anchor inputs. The iPad fire-anchor branch subtracts `112.5f` for HD, `160.0f` for Large or `80.0f` for other iPad layouts, clamps a negative result to zero before integer conversion, then applies mode-specific horizontal/vertical packing. Up to ten translated button positions are exported to the global submenu coordinate arrays. These are source-observed values, not generalized screen-layout recommendations.

Across the four menu modes, `Layout+0x1dc` (button height) is loaded before the iPad branch and retained, while `Layout+0x30` (row gap) is reloaded when advancing rows. The recurrence is `nextY = currentY + Layout+0x30 + cached(Layout+0x1dc)`. The iPad final packing and phone orbit compaction have separate load/reuse rules. Reports document substantial remaining compiler frame/lifetime differences; source-shape progress is not byte identity.

`Hud::drawChallengeModeScore` restores seven-digit padding, cyan digits, bonus flicker and timer-driven multiplier scaling. Challenge state is read from `Status+0x180/+0x184/+0x18c` as multiplier timer, score and multiplier. `drawOrbitInformation` follows direct station/system text lifetimes and a 12-byte RGB-table stride. `setCurrentSecondaryWeapon` stores the item and tail-calls its string update. `hudEvent` and `hudEventMedal` use the global text/status owners; the medal text form is `GameText[id + 0x5e3] + ":" + percent + "%"`, with a 100-percent clamp and priority 3 queue item. No localized text payload is reproduced.

In `Hud::draw`, the secondary-weapon label is built from the item label and an amount in parentheses as a nested temporary-String expression; intermediate objects are destroyed before width measurement/draw, while the final string stays alive through color restoration. The recovered path reads the initialized `Level*` from `PlayerEgo+0x0c` without a null guard; that is the observed branch contract, not a general safety recommendation.

Cargo-loss events 30 and 47 build the amount as `"-" + value + "t " + localizedSuffix`. Android keeps the full seven-object expression alive through assignment, then destroys temporaries in reverse order before clearing the HUD queue. The dock-transfer state is a 16-bit field at `Hud+0x278`: low byte enables progress, high byte selects reverse direction.

| Event | Mission markers | Packed state |
| ---: | ---: | ---: |
| 35 | 1 | `0x0001` |
| 37 | 1 | `0x0101` |
| 39 | 0 | `0x0001` |
| 41 | 0 | `0x0101` |

Event 41 continues to the queue tail while the other listed start events return immediately. These String-lifetime and packed-state findings come from Android body/disassembly comparisons; they do not establish rendered event output or a running-game HUD.

`Hud::hudEvent` at `0x1627a0` also has an Android event switch from 1 through 47. Events 25/26 toggle jump progress; 28/29 toggle cloak progress; transfer starts 35/37/39 return after state setup, while 41 continues to the common queue tail; 36/38/40/42 stop transfer and enqueue the stop label. Cargo-loss events 30 and 47 clear the previous queue before adding an important event. The important-event mask `0x100019` is indexed by `eventId - 27`, selecting 27, 30, 31 and 47. iOS text-table IDs differ and are not substituted into this Android entry. The full localized message table and sound/resource identifiers are omitted. The dispatch body is source-backed, not byte-matched: one cited comparison is 9.7% fuzzy with 1088 target versus 885 local instructions.

The cited focused reports use different snapshots and comparison scopes; one late 48-function HUD snapshot reports 26 linked-exact and 19 byte-exact functions, while `initHudMenu` remains nonexact. Earlier ARM passes compiled 201/204 units because of three unrelated SolarSystem type errors. None of these source-shape/build checks proves HUD behavior in a running Android game.

### ARM32 object and recovery boundaries

The Android 2.0.16 constructor and `MGame` allocation establish a `Hud` size of `0x53c` bytes. The fixed-width ABI audit maps 20 consecutive 12-byte `AbyssEngine::String` objects at `+0x01c..+0x10b`, a 71-handle `Image2D` span at `+0x298..+0x3b3`, 66 packed 16-bit coordinates at `+0x3e0..+0x463`, and timer/camera state through the final handle at `+0x538`. Confirmed event and progress fields include the queue at `+0x264`, docking/jump/cloak transfer state at `+0x274..+0x27f`, and charge/transfer/hit timers at `+0x464/+0x468/+0x46c`. Unknown bytes remain unknown; adjacency alone does not establish a field's meaning.

`Hud::init` at `0x1604e4` is source-backed but not byte-exact. The focused August 23 comparison reports 81.1% instruction similarity and an exact 188-byte ARM stack reservation; remaining differences include register allocation, copy instruction spelling, literal-pool placement and tail scheduling. A separate `Hud::draw` pass at `0x163b90` reports 33.4% fuzzy similarity after restoring selected coordinate, String and dock-progress lifetimes; its 3,002 generated instructions remain below the 3,223-instruction target. These are compiler comparison results, not proof of complete behavior or visual equivalence. The reports also caution that a large-function fuzzy score is not a reliable local truth oracle.

A later 48-symbol Hud-family audit introduces an explicitly non-byte-exact source-shape metric. For that snapshot, the family mean is 99.24% source shape, 98.75% instruction-shape inventory, 99.35% opcode inventory, 99.21% ordered control flow, 99.65% instruction-count agreement and 95.61% strict ordered fuzzy similarity. Counts are 32 linked-exact and 20 raw-byte-exact; the individual large methods remain nonexact. The source-shape metric ignores exact registers and local stack-slot numbers but retains calls, control-flow order/kind, constants and member offsets. It is a useful structural comparison, not ABI execution or byte equivalence. This August 31 snapshot differs from earlier 81.1%/33.4% reports and must not be combined with them.

| Evidence item | Confirmed result | Boundary |
| --- | --- | --- |
| Android allocation and constructor/destructor | `sizeof(Hud) = 0x53c`; 20 leading String members and later String regions are constructed/destroyed | Does not assign semantics to every gap or byte |
| `Hud::init` coordinate pass | Ordered layout copy and iPad steer/fire call-frame lifetimes; 81.1% focused similarity | Not byte-exact; no visual runtime validation |
| `Hud::draw` stack/lifetime pass | Selected coordinate, steering, secondary-label and dock-progress temporary lifetimes | 33.4% fuzzy score; whole renderer remains incomplete |
| Runtime event/progress migration report | State and offsets documented through image-span boundary; constructor later reached linked-exact in a follow-up | Report snapshots differ; do not combine percentages as one run |

### Draw ownership, control remapping and progress branches

The reviewed `Hud::draw` body updates and draws the event queue only when the player is not mining, the queue-enabled field at `Hud+0x26c` is set, and hacking is inactive (`Hud+0x528 == 0`). The function restores the saved canvas color on both the rocket-control early return and ordinary exit. Orbit information, quick menu and pause rendering belong to the outer `MGame::OnRender2D` orchestration; appending them to `Hud::draw` would duplicate layers. iPad control remapping compares cached anchors at `Hud+0x10/+0x14` with persisted `GameSettings+0x54/+0x58`; on mismatch, it recalculates steer and fire positions and caches the adjusted values. The observed quality presets initialize those settings, but they are mutable persisted layout state rather than fixed resolution dimensions.

Dock-transfer rendering separates the image used to measure progress geometry (`Hud+0x37c`) from the fill passed to `DrawRegion2D` (`Hud+0x38c`). The active path requires the transfer state at `Hud+0x278`, docking to a point and positive ship hitpoints. Jump (`Hud+0x277`) and cloak (`Hud+0x276`) share a progress body: each rate is multiplied by `1.05` and capped at `1.0`, with the 1,000 ms fade timer at `Hud+0x464`. The mining tutorial tail checks hint byte `Globals::hints[0x11]`, current mining state, campaign 2, signed 64-bit `LevelScript+0x08 >= 12001`, and both asteroid-docking conditions. Its pulse spans 0–2,000 ms and mirrors alpha in the second half. These are source-observed branch contracts; no game resource identifiers or localized text payloads are needed to describe them.

The recovery reports disagree in scope and snapshot, so their similarity figures are kept separate: the August 17 opening pass reports `16.4%` for `Hud::draw`; the August 18 dock/lifetime pass reports `29.0%`; the August 19 mining-control-flow pass reports `45.7%` and `3027/3223` instructions. The latter records an exact 224-byte stack reservation and matching `d8-d11` save set, but explicitly does not claim byte identity. Each value describes its own source revision and comparison run.

### Hit indicators and action state

`PlayerEgo+0x20` supplies hit-direction bits. Left, right, top and bottom directions reload independent `Hud` timers at `+0x4ac/+0x4b0/+0x4b4/+0x4b8` to 300 ms; each visible pulse uses `255 * timer / 300` alpha and subtracts the frame delta after drawing. Source statement order is left, right, bottom, top, while draw order is left, right, top, bottom. The armor versus shield variant is selected from `PlayerEgo::getShieldDamageRate() < 1`. Placement uses live screen-center and `Radar+0x4c/+0x50` dimensions. The complete renderer and combat runtime remain unverified.

The steering cluster uses touch state and gameplay gates rather than the event letterbox byte. Touch bit `0x20` selects the pressed knob coordinates at `Hud+0x41e/+0x420`; the idle path restores `Hud+0x424/+0x426`. Steering controls fade when touch steering is unavailable, autopilot is active, the player is docked to an asteroid/docking point, or hacking is active while the player is not in a turret. Hit and action reports also correct field interpretation: `Hud+0x1ec` is event wrapping state; the tutorial-fire latch is `Hud+0x4a5`, distinct from autofire at `+0x4a0`; and auto-turret uses bit `0x20000000` in the full 32-bit touch field, not a separate adjacent byte.

The action behavior additionally records a 500 ms shield-hit window, edge-triggered boost readiness, and secondary-action visibility while the delayed-secondary byte at `Level+0x69` is set. The boost draw path derives alpha from the current rate (full/zero special states or `int(rate * 75) + 55`), reads the rate again on the fractional path, and keeps touch, idle and flash-pulse branches separate. Producers/consumer notes connect that byte to EMP, nuke and ionizing-missile paths, with `Gun::ignite` clearing it at delayed detonation; this lifecycle does not establish every weapon-specific use. The prior action pass reports `Hud::firePressed` linked- and byte-exact, while `Hud::draw` itself remained far from exact. ARM64 classic-graphics notes describe a separate port path; their live combat fragment harness is not evidence of Redmi runtime behavior.

### Touch lifecycle, hit testing and outer draw layers

The 32-bit mask at `Hud+0x284` also has a byte view for button paths such as pause. `Hud::drawPauseButton` sets opaque white, tests bit 0 of that low byte, chooses pressed/idle state and draws at the stored unsigned 16-bit coordinates. The full mask must remain 32-bit because other routes use higher bits. `touchBegin` clears an occupied slot's prior element bit only when the new element differs, then ORs the new bit and replaces the slot. `touchMove` preserves the input Y coordinate and, if no slot owns analog element `0x20`, acquires the moved pointer using its original `(x,y)`; the former `-1` Y behavior was contradicted by Android evidence. `touchEnd` clears the key, element and aggregate mask. `closeHudMenu` releases its `TouchButton` array once through the native release specialization and clears the menu pointer/open byte.

The touch audit reports 87.0% for `touchBegin`, 97.1% for `touchMove`, 97.8% for `touchEnd`, and linked-exact `closeHudMenu` at 15 instructions. The separate pause pass reports 92.7% linked similarity for `drawPauseButton`; it is not raw-byte exact. These are comparison results from distinct reports, not a combined runtime test.

The hit-test and cargo follow-up restores the asymmetric secondary-action hitbox (`x - extent/2` through `x + extent`) and distinct steering, quick-menu and hacking regions. It also documents mission placeholder replacement (`#N`, `#Q`), ordinary cargo amount labels, aggregate-event replacement, full-width event Y coordinates, and the secondary-label center coordinate at `Hud+0x3c0`. Those are source-level contracts; hitbox behavior on hardware and all localized payloads remain out of scope. For outer rendering, `MGame::OnRender2D` owns the pause/orbit/menu layers while `Hud::draw` owns its inner control/progress body; see [Android lifecycle](android-lifecycle.md) for the frame/render boundary.

### Mission panels, reticle and camera actions

The reviewed Android mission-panel dispatch prioritizes kill-count mission type `12`, then passenger mission `184`, production mission `174`, ordinary cargo, or the countdown panel. The kill label orders `Level+0x24` before `Level+0x20`; passenger count is `Status+0x178 / Ship::getMaxPassengers()`; production shows `current / (current + free cargo space)` and then `productionGoodAmount - statusValue`; ordinary cargo shows `current load / maximum load` with a `t` suffix. At load `>=101`, its text shifts by `2 * Layout+0x2c`. The remaining-time branch uses the 64-bit draw argument. Mission `184` has two campaign/station exceptions (102/113 and 139/131) that use the ordinary cargo panel outside alien orbit. When remaining time is below one or campaign step is 42, passenger/production/cargo selection is used; otherwise the countdown panel is drawn.

Volatile goods are tested independently in each cargo-like branch. The crop width is `min(force, 1.0) * imageWidth`; Android's ordered comparison repeats `getVolatileForce()` whenever the first value is not strictly greater than 1.0, including an unordered float. The recovered Image2D width/height getters return signed `int` to match `vcvt.f32.s32`; the older unsigned-short declaration caused an instruction mismatch despite reading 16-bit image dimensions. Both getters are linked- and byte-exact in their cited verification.

The reticle is placed from stored iPad coordinates or anchored to the phone screen corner. Dock action visibility is gated by alien orbit/mission state, campaign progress and mission type; autopilot or an active docking procedure can substitute the pressed state while the ship is neither fully docked nor landing/taking off. Camera mode uses four-entry idle/pressed image arrays and a mode-specific transient label. When no auto-turret is installed, that area is reused for the camera banner; its alpha rises over 2,000 ms, mirrors after 255, and the label timer resets at 4,000 ms. These are selection/state contracts; the proprietary image and text tables are intentionally omitted.

`HUD_CHALLENGE_ORBIT_MENU_ABI_ARM_2026-08-19.md`, `HUD_INIT_MENU_EVENT_ARM_2026-08-20.md`, `HUD_INIT_MENU_FRAME_LIFETIME_ARM_2026-08-23.md`, `HUD_INIT_MENU_LAYOUT_RECURRENCE_ARM_2026-08-22.md`, `HUD_INIT_MENU_RESOURCE_CHAIN_ARM_2026-08-22.md`, `HUD_INIT_MENU_SOURCE_SHAPE_ARM_2026-08-21.md`, `HUD_EVENT_DISPATCH_STRING_LIFETIME_ARM_2026-08-23.md`, `HUD_STRING_HIDDEN_RETURN_CLEANUP_ARM_2026-08-21.md`, `HUD_EVENT_ROUTING_2026-08-16.md`, `HUD_EVENT_QUEUE_ARM_2026-08-20.md`, `HUD_EVENT_PRESENTATION_ARM_2026-08-20.md`, `HUD_POST_FIRE_PROGRESS_2026-08-16.md`, `HUD_ARM32_ABI_LAYOUT_2026-08-16.md`, `HUD_RUNTIME_EVENT_PROGRESS_2026-08-17.md`, `HUD_DRAW_STACK_LIFETIME_ARM_2026-08-18.md`, `HUD_INIT_COORDINATE_CALL_FRAME_ARM_2026-08-23.md`, `HUD_RUNTIME_PREFIX_2026-08-16.md`, `HUD_RUNTIME_IMAGE_SPAN_2026-08-17.md`, `HUD_DRAW_PRELUDE_IPAD_QUEUE_2026-08-17.md`, `HUD_PROGRESS_MINING_TAIL_ARM_2026-08-18.md`, `HUD_PROGRESS_MINING_CONTROL_FLOW_ARM_2026-08-19.md`, `HUD_INIT_ARM_2026-08-20.md`, `HUD_HIT_DIRECTION_STEERING_ARM_2026-08-17.md`, `HUD_ACTION_CLUSTER_ARM_2026-08-17.md`, `HUD_QUICK_SECONDARY_FIRE_ARM_2026-08-18.md`, `HUD_RUNTIME_TAIL_2026-08-17.md`, `HUD_PAUSE_BUTTON_ARM_2026-08-17.md`, `HUD_TOUCH_KEY_LIFECYCLE_ARM_2026-08-23.md`, `HUD_TOUCH_MENU_CARGO_ARM_2026-08-19.md`, `HUD_CHALLENGE_ORBIT_LIFETIME_ARM_2026-08-20.md`, `HUD_CHALLENGE_ORBIT_PRESENTATION_SHAPE_ARM_2026-08-23.md`, `HUD_CARGO_MISSION_PANELS_ARM_2026-08-17.md`, `HUD_IMAGE_METRIC_MISSION_OVERLAY_ARM_2026-08-22.md` and `HUD_RETICLE_DOCK_CAMERA_ARM_2026-08-18.md`.

## Related entries

- [Flight controls, manoeuvres and jump drive](flight-controls.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Native ABI and call conventions](native-abi.md)
- [Transforms, geometry and animation](transforms.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`HUD_CONTROL_CLUSTER_2026-08-16.md`, `HUD_TOUCH_KEY_LIFECYCLE_ARM_2026-08-23.md`, `HUD_RUNTIME_TAIL_2026-08-17.md`, `ANDROID_JNI_TOUCH_QUEUE_ARM_2026-10-25.md`, `PLAYER_EGO_HANDLE_SHIP_ARM_2026-10-14.md`, `gof2_hud_android_hd_phone_layout_contract_20260802_ru.md`, `HUD_CHALLENGE_ORBIT_MENU_ABI_ARM_2026-08-19.md`, `HUD_INIT_MENU_EVENT_ARM_2026-08-20.md`, `HUD_INIT_MENU_FRAME_LIFETIME_ARM_2026-08-23.md`, `HUD_INIT_MENU_LAYOUT_RECURRENCE_ARM_2026-08-22.md`, `HUD_INIT_MENU_RESOURCE_CHAIN_ARM_2026-08-22.md` and `HUD_INIT_MENU_SOURCE_SHAPE_ARM_2026-08-21.md`.

## Research notes merged into this entry

HUD_CARGO_MENU_TOUCH_ORBIT_ARM_2026-08-20.md`, `HUD_CARGO_MISSION_PANELS_ARM_2026-08-17.md`, `HUD_IMAGE_METRIC_MISSION_OVERLAY_ARM_2026-08-22.md`, `HUD_MISSION_CARGO_LIFETIME_ARM_2026-08-19.md`, `HUD_STATUS_GAMMA_BAR_2026-08-16.md` in the native research corpus.
