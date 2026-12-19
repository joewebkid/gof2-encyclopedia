**English** · [Русский](ru/mission-generation.md)

# Mission generation, offers and reward presentation

**Galaxy on Fire 2 HD · Android 2.0.16 · Native mission and station UI paths**

Mission generation spans the `Level` world builder, `Mission` records, agent offer text and a station reward banner. The evidence below distinguishes original-binary control flow, recovered-source checkpoints, bounded runtime fixtures and behavior that remains unverified. It does not reproduce game dialogue, data tables, resources or decompiled function bodies.

## Stage-one dispatch and mission creation

`Level::init` begins at Android ARM address `0xadf94`; `Level::createMission` begins at `0xaffd8`. In the reviewed stage-one path, `Level::init` creates gas clouds, reads the current mission and, when mode 3 is active and that mission is empty, dispatches to `createMission` at `0xae314`. A test boundary at the entry to `createMission` proves dispatch for its fixture, not successful mission creation.

At `createMission` entry, the original obtains the current mission and the player's geometry position, then tests alien orbit. On the non-alien empty-mission branch, it checks `Mission::isEmpty`, resets `AERandom`, sets mission mode to zero and calls `Level::createScene` (`0xb01d2`). The original instructions show that if the saved mission pointer is null, one branch calls `Status::setMission(Mission::empty)` and then appears to pass the previously saved pointer to `Mission::isEmpty`. `Mission::isEmpty` dereferences its receiver. This is a source-derived null-pointer concern, not a reproduced crash; the recovered implementation may reload the pointer and therefore behave differently.

The broader `createMission` body routes through ordinary population counts and conditional mission overrides. Reviewed source work describes pirate-base, hidden-blueprint, alien-attack, wanted-target and attacked-friend checks; a ninja chance; freelance/attacked-friend cases; a four-friend fallback when ordinary counts are zero; special station and campaign-step branches; and black-market and pirate-loot overrides. Later paths create routes, docking targets, objectives, formations, ambient populations, ships and static objects. These findings do not constitute a complete audited decision table for every mode or every randomized outcome.

```mermaid
flowchart TD
  A[Level::init] --> B{Mode 3 and empty mission?}
  B -->|yes| C[Level::createMission]
  C --> D{Alien orbit?}
  D -->|non-alien empty branch| E[Reset AERandom and mission mode]
  E --> F[Level::createScene]
  D -->|other branches| G[Counts, routes, overrides and population]
  G --> H[Mission and world objects]
  H --> I[Agent offers and station presentation]
```

A 2026 source-reconstruction report records four bodies—`createMission`, `createCampaignMission`, `createRadioMessages(int)` and `createStaticObject(Waypoint*, int, bool)`—as separate work items. It reports source-shape comparisons, not semantic equivalence, and explicitly leaves native gameplay and 64-bit ABI limits open. Android literal data and instruction order were used for placement/RNG work; iOS was corroborating evidence and its differing constants were not substituted for Android values.

| Observation | Evidence | Boundary |
| --- | --- | --- |
| `Level::init` selects the empty mission path and dispatches to `createMission` | Android ARM instructions at `0xadf94` and `0xae2bc`–`0xae314` | A dispatch gate stops at `createMission` entry. |
| Empty non-alien path resets RNG and calls `createScene` | `createMission` instructions at `0xb01b4`–`0xb01d2` | The runtime gate executes a source-extracted slice and stops at `createScene` entry; the full production body is not executed. |
| Ordinary counts and overrides precede some station/object creation | Original branch ranges through `0xb0a2a` and source-derived gate reports | The tested Pan path does not exercise every override or the later full spawn sequence. |
| Static-object and placement behavior | Android instructions and literal records; iOS control-flow corroboration | Unsupported/static IDs and a complete playable stage remain unresolved. |

A noted edge case is special mission 184 referencing static identifier 18830, for which the reviewed static factory reconstruction has no source-known branch. The report treats the existing null-object path as an unresolved runtime risk; this encyclopedia does not invent an object implementation.

## Stage-one population and staged spawn gates

Android ARM `Level::createMission` at `0xaffd8` builds the first scene population through ordered count, route and spawn branches. In the reviewed hostile-route slice, it restores mission mode 3 after the mode-zero `createScene` call, reads the current system/station, checks freelance and pirate-base conditions, constructs a three-point `Route` and stores it at `Level+0x180`; it then selects an enemy race and derives initial hostile/friend counts with difficulty, campaign and system gates. Exact counts vary by branch and RNG; this is not a full decision table.

The first ordinary-friend path asks `Globals::getRandomEnemyFighter(race)`, obtains a waypoint from the ambient route, calls `Level::createShip(race, 0, type, waypoint, true, false)` and stores the result in the enemy array. The bounded sequence later checks the source-extracted Fighter constructor, route clone, loot list, explosion/fire-streak setup, ship group/level assignment and array insertion. `KIPlayer::setDead` at `0xa6208` sets state 4 and calls `KIPlayer::setActive(false)`; the base `KIPlayer::route` at `+0x6c` is the route clone, distinct from `PlayerFighter::route` at `+0x144`.

The ordinary class-one freighter count is drawn with `nextInt(5)`, so the source range is zero through four. Its `Level::createShip` branch at `0xc032c` uses HP multiplier 5 (25 for type 14), triples EMP points and sets EMP duration to 45000. In the bounded Pan example, type 15 at mission 50 and difficulty 1.0 produced 2025 HP. After `createMission` stores a freighter, it calls `PlayerFixedObject::setMoving(true)` and relocates it; `setPosition` at `0x153eec` updates its float/integer coordinates, geometry/player transform and collision bounds. Fixture replay shares the reconstructed `AERandom` implementation and is not an independent validation of RNG itself.

Small and large outpost reports cover selected faction-one branches, turret-loop placement and an alternate large-carrier branch. A separate selected-small-outpost fixture used faction 1, mission 141 and seeds for which the source predicate `roll <= 29` selected that path. Other outpost gates forced flags only after preserving RNG selection draws. Turret positions came from fixed six-float records, but those records, resource IDs, text keys, asset mappings and payloads are intentionally omitted. These tests demonstrate bounded construction paths under their fixture conditions, not natural campaign frequency, combat, teardown, full stage-one return or a playable scene.

`Level::createScene` mode zero releases the allocated enemy array and clears its pointer before returning to the caller, which restores mission mode 3. The cited gate tested an empty array; populated-object destruction is outside its boundary. Overall, stage one remains a collection of recovered slices and fixtures rather than an end-to-end verified mission.

## Procedural route distance bounds

`Level::createRoute(int)` at Android ARM `0xc0ce0` uses `AERandom::nextInt(30000)` for the first waypoint's Z and for each subsequent relative Z increment. The first Z is therefore `50000..79999`; each later Z adds another `50000..79999` to the prior Z. X/Y generation and draw order are unchanged by this finding. The two reviewed callers are procedural player-route branches for mission cases 4 and 12. An exception during `Route` construction deletes the allocated route; coordinates and full runtime mission outcomes were not tested.

## Freelance templates and station agent offers

A mixed-version freelance-mission survey contains both GOF2 generator notes and a much larger GOF1 adapter/variant study. Only its GOF2 findings belong here; GOF1 template names, port code, extracted resources and design proposals are outside this encyclopedia. In the standalone GOF2 path, the selector draws from 0–14, skips 8 and applies a race-based limit to 10. It tracks used types and performs subsequent replacements to avoid repeats. Before campaign index 16, the available set is narrowed to `{0, 7, 4, 12, 11}`. Reported difficulty is usually 1–2 and later 1–9. These are source-derived generator rules; they do not prove which offers a player sees in every station/runtime state.

| GOF2 mission type | Source-backed template behavior in the reviewed survey |
| --- | --- |
| 0 | Cargo mission; chooses an item and amount by difficulty. |
| 1, 4 | Includes fallback variants where type 13 has no route; type 4 is also used by the adapter for combat/special routes. |
| 2 | Quantity range 2–5. |
| 3, 5 | Uses defined goods; quantity depends on difficulty. |
| 6, 7 | Used by the adapter for bounty and debris-clearing roles. |
| 8 | Selects goods with exclusions; 5–19 units and tech-level difficulty. |
| 9, 10, 11 | Adapter roles include escort, interception and passengers; type 11 passenger count depends on difficulty. |
| 12, 13, 14 | Type 12 is in the early pool; 13 considers routes/race; 14 lies in the draw range. Exact player-facing names are not established. |
| 15 | Selects a resource by station asteroid probabilities, 30–119 units; it is outside the stated 0–14 draw. |

A separate bounded host fixture links production `Generator::createAgents`, `createAgent` and `createMission` bodies. A station transition with real stock produced three agents and three mission offers under its seeded boundary; a station with six existing catalog agents retained their pointers and refreshed seller state. Across 31 seeds, ordinary stock produced 3–5 offers and at most one wingman offer. File operations balanced in the tested cases. The fixture does not establish wall-clock RNG continuity, every mission type, exceptional cleanup, Android-device behavior or the full station-to-flight transition. Reported focused function matches are nonexact.

A narrower agent-creation fixture separately executed production `Generator::createAgent`, `Globals::getRandomName`, `FileRead::loadNamesBinary` and the portrait-description method. In that package, `Generator::createAgents` was substituted in the station transition; agent totals, retained story agents and mission offers were therefore outside its evidence. One nonempty-name mode supplied supplementary name-list binaries from a Java reference set whose byte identity with Android 2.0.16 was not established. This fixture supports selected source-call integration only, not name-resource parity or a complete station transition.

## Mission targets and agent text

On Android ARM, `Mission::setTargetName(String)` at `0x15bcc2` assigns the string member at object offset `+0x1c`; `Mission::setTargetSystemName(const String&)` at `0x15bbac` assigns the member at `+0x4c`. Both original bodies tail-branch to `String::operator=(const String&)` and return its result register. The recovered declarations therefore return `String&`, though the reported Clang 7 `-Oz` build emits a call and epilogue instead of reproducing the two-instruction tail branch. No compiler-specific assembly workaround was reported, and live mission text was not validated.

`Globals::getAgentMissionText(Agent*)` begins at `0xe5ee4`. A null agent returns an empty string. Generic agents dispatch offer IDs 0, 1, 2, 5, 6 and 7. These paths format mission/reward, station/planet, item or production, wingman, and rehabilitation information. Offer 0 includes mission description, goods, quantity, destination/target, a stored random line, standing bonus and reward; mission type 12 selects a reward template, while an unavailable mission selects a separate fallback. Offer 1 seeds and resets the random source around token replacement. Offers 2 and 5 format item/production prices; offer 5 can create a missing mission. Offer 6 formats wingman count/cost/name, and offer 7 selects a standing-dependent price or a fixed fallback for a non-enemy race.

For non-generic agents, an already-seen event or accepted offer uses text ID 858. Fresh offers increment status field `+0xd0`; an already-installed modification uses the same text and reverses that increment. Offers 8–10 format prices, with offer 8 deriving its price from ship price and `Agent::getModPricePercentage`; other branches substitute item, ship, system or blueprint names. Fresh-offer text appends a random choice from IDs 841–843. These are recovered branches and IDs, not reproduced dialogue content. Static builds and ARM function comparisons passed in the cited report, but the body remained nonexact and rendered text, temporary-string lifetime and all ownership paths were not verified on device.

## Mission reward banner

`Layout::showMissionRewardMessage(int,bool)` is at Android ARM `0xd4d40`; `Layout::drawMissionRewardMessage(bool)` is at `0xd4d74`. A zero reward returns without changing banner state or playing sound. A nonzero reward stores the active flag, timer and amount, then plays sound `0x24` through `Globals::sound`.

The draw path uses `Globals::Canvas`, screen width, font and localized strings. It selects text ID 216 or 3206 by the alternate flag, formats the amount with a `"+ "` prefix, and draws a centered icon using the full integer Y coordinate and alignment bytes `0x11, 0x14`. When the transition flag is set, it calls the six-argument `Layout::drawBox` overload twice, for styles 2 and 8. The banner fades in over timer values 0–1999, holds through 5000 and fades out from 5001–7000 using the reported `255/2000` scale and color adjustment. This is the recovered integer/color behavior; a rendered Android screen was not confirmed.

The production-method host smoke report covers zero/nonzero reward state, sound selection, both text IDs, amount formatting, icon position/alignment, transition boxes, color restoration and fade boundaries. It explicitly does not establish ARM32 runtime behavior or visual output with the original assets. No game asset is included here.

## Validation and open questions

| Checkpoint | What it establishes | What it does not establish |
| --- | --- | --- |
| Dispatch gate on Windows SwiftShader and physical Android ARMv7 at O0/O2 | The bounded `Level::init` path reaches the `createMission` entry for its supplied non-null empty mission. | The `createMission` body, its null-saved-mission path or a playable stage. |
| Empty-prefix gate on Windows SwiftShader and physical Android ARMv7 at O0/O2 | A source-extracted non-alien empty path resets RNG/state and reaches the `createScene` call boundary for that fixture. | The complete production body, `createScene`, mission return or stage completion. |
| Later stage-one override gate on Windows SwiftShader at O0/O2 | The bounded Pan path reaches the ordinary enemy-array allocation before ship spawning with the listed fixture assertions. | Physical Android acceptance of the added override gate, station-108/guarded-freighter branches, remaining population or a playable frame. |
| Reward-banner host smoke and static builds | Focused state, formatting and timer-boundary behavior in the fixture; compilation for the named targets. | Real ARM32 rendering, original assets, audio playback or device UX. |

The tested slices are intentionally bounded because the remaining production branches depend on many gameplay services. The reports reject broad substitute traps that would imply unsupported integration. The unresolved null-mission concern, static ID 18830, unsupported mission modes, Android override-gate acceptance and end-to-end campaign/offer/reward experience remain open. See [campaign progression](campaign.md), [station lifecycle and input routing](station-lifecycle.md), [trade and cargo](trade-cargo.md) and [the class/function catalog](catalog.md).

## Merged research notes

`GLOBALS_AGENT_MISSION_TEXT_ARM_2026-11-02.md`, `LAYOUT_MISSION_REWARD_ARM_2026-10-14.md`, `LEVEL_MISSION_GENERATION_ARM_2026-10-01.md`, `LEVEL_STAGE1_EMPTY_MISSION_PREFIX_ARM_2026-10-20.md`, `LEVEL_STAGE1_MISSION_DISPATCH_ARM_2026-10-20.md`, `LEVEL_STAGE1_MISSION_OVERRIDES_ARM_2026-10-24.md` and `MISSION_TARGET_SETTERS_ARM_2026-11-06.md`.

Additional merged sources: `FREELANCE_MISSIONS_RU_2026-12-17.md`, `GENERATOR_AGENT_STOCK_MISSIONS_ASSET_HOST_2026-10-17.md`, `GENERATOR_AGENT_CREATION_ASSET_HOST_2026-10-17.md`.

Stage-one spawn research notes: `LEVEL_STAGE1_HOSTILE_ROUTE_ARM_2026-10-20.md`, `LEVEL_STAGE1_SCENE_ZERO_ARM_2026-10-20.md`, `LEVEL_STAGE1_FIRST_FRIEND_DISPATCH_ARM_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FRIEND_PLAYER_ARM_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FRIEND_ROUTE_CLONE_ARM_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FRIEND_LOOT_ARM_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FRIEND_FIGHTER_CTOR_ARM_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FRIEND_SHIP_RETURN_HOST_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FREIGHTER_PLAYER_CTOR_HOST_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FREIGHTER_SHIP_RETURN_HOST_2026-10-24.md`, `LEVEL_STAGE1_FIRST_FREIGHTER_MOTION_HOST_2026-10-24.md`, `LEVEL_STAGE1_FOUR_ORDINARY_FREIGHTERS_HOST_2026-10-24.md`, `LEVEL_STAGE1_ORDINARY_FRIEND_LOOP_HOST_2026-10-24.md`, `LEVEL_STAGE1_PREDEAD_FIGHTER_SETDEAD_ARM_HOST_2026-10-24.md`, `LEVEL_STAGE1_SMALL_OUTPOST_ARM_HOST_2026-10-24.md`, `LEVEL_STAGE1_SELECTED_SMALL_OUTPOST_HOST_2026-10-24.md`, `LEVEL_STAGE1_LARGE_OUTPOST_TURRETS_HOST_2026-10-24.md`, `LEVEL_STAGE1_ALTERNATE_LARGE_OUTPOST_ARM_HOST_2026-10-24.md`, `LEVEL_STAGE1_SECOND_FRIEND_SHIP_HOST_2026-10-24.md`.

Procedural route source: `LEVEL_CREATE_ROUTE_ARM_2026-10-24.md`.
