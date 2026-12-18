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

The target-context overlay is noninteractive. The trace reports it outside docking, mining and turret modes when Radar has a relevant locked target; exact image identity, atlas bounds and destination coordinates are excluded. This entry does not reproduce screen geometry or resource tables.

Source: `gof2_hud_android_hd_phone_layout_contract_20260802_ru.md`, including the `MGame::OnTouchEnd`, `MGame::switchCamera` and `Hud` call-path review. Godot bindings, resource identifiers and layout conversion are excluded.

## HUD layout and recovery limits

The Android object layout report fixes `sizeof(Hud) == 0x53c` for ARM and maps packed coordinate storage through `+0x463`, timers, action latches and touch state. That byte layout is useful for ABI recovery. It does not mean every screen coordinate or icon role has been semantically identified.

The whole `Hud::draw` function was only 1.8% source-shape in the cited August cluster report and was still much shorter than the original. Selected setup and event paths have separate recovery notes. Exact visual equivalence of the entire flight HUD is not established by the input work summarized here.

| Area | Evidence | Limit |
| --- | --- | --- |
| Java-to-native touch types and queue route | DEX declaration and ARM call chain | Recovered APK live interaction not demonstrated by the static touch report. |
| Touch key lifecycle | ARM disassembly, typed object layout and focused comparisons | Full visual hit-region coverage is outside this article. |
| Ship response | Android ARM method plus extracted-body host fixture | No live device flight or complete 3D math validation in that fixture. |
| HUD appearance | Selected resource-role and layout reports | Full `Hud::draw` remains incomplete. |

## Related entries

- [Flight controls, manoeuvres and jump drive](flight-controls.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Native ABI and call conventions](native-abi.md)
- [Transforms, geometry and animation](transforms.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`HUD_CONTROL_CLUSTER_2026-08-16.md`, `HUD_TOUCH_KEY_LIFECYCLE_ARM_2026-08-23.md`, `HUD_RUNTIME_TAIL_2026-08-17.md`, `ANDROID_JNI_TOUCH_QUEUE_ARM_2026-10-25.md`, and `PLAYER_EGO_HANDLE_SHIP_ARM_2026-10-14.md` and `gof2_hud_android_hd_phone_layout_contract_20260802_ru.md`.
