**English** В· [Р СѓСЃСЃРєРёР№](ru/status.md)

# Status records, station routing and wanted movement

**Galaxy on Fire 2 HD В· Android 2.0.16 ARMv7 В· `Status`**

`Status` connects mission ownership, station history, campaign routing, wanted records and difficulty state. This entry gathers verified contracts across those paths. It preserves ARM offsets and formulas where the reports establish them; it does not claim complete world simulation or live gameplay validation.

## Planet arrays and station selection

`Status::getPlanetNames()` at `0x000ac5d4` returns the pointer stored at `Status +0x1a8`; `Status::getPlanetTextures()` at `0x000ac5da` returns the pointer at `+0x1ac`. Their recovered types are `Array<String*>*` and `Array<int>*`, respectively. They are pointer fields, not integer encodings of host addresses. `Status::setStation(Station*)` at `0x0a90b8` obtains the system through the station's system index, calls `FileRead::loadStationsBinary(SolarSystem*)` at `0x0a9110`, then resolves the system's input station IDs against returned `Station` objects by ID (`0x0a9194вЂ“0x0a91c0`). The input order is not assumed to match loader order.

The paired getter instructions were reported linked-exact and byte-exact. The system-specific station loader remains non-exact (94.0% source-shape in the cited comparison). A host asset-backed fixture executed the production `Galaxy`/`Status` selection path at `-O0` and `-O2`, checked selected systems and planet name/texture order against the separately loaded station catalog, and balanced file opens/closes. It did not execute `Status::resetGame`, render an orbit, load a save or enter flight; missing-file and invalid-station paths remain untested. The exact host fixture scope is documented to distinguish this evidence from a complete application runtime.

## Asset-backed new-game startup

The Android `Status::resetGame()` at `0x0ad304` reads options, resets level jump state, uses the `Globals::items` and `Globals::ships` catalogs, puts `Mission::empty` in the second mission slot, clones catalog ship 10 and selects station 78. It clears cargo, equips catalog item indexes 2, 2, 54, 59, 82 and 73, then adds item 36 with amount 6. The address range for station selection and initial setup is `0x0ad7e8вЂ“0x0ad908`. The accompanying recovery report says this replaces earlier null-ship, station-zero and truncated function-pointer behavior. The five reviewed `BluePrint` methods likewise read item templates from `Globals::items`; this does not establish that every other historical `Item::g_items` reader is reconciled.

Asset-backed host fixtures ran extracted production startup and catalog methods at `-O0` and `-O2`, checking the selected ship/station, mission slots, loaded agent and wanted counts, equipment, settings, jump reset and a catalog-derived blueprint calculation. They used local Android catalogs which are not part of this encyclopedia. Explicit fixture boundaries remained for global lifecycle, hints, station destruction and text services. This is not a platform application launch or Android-device test. Missing catalog paths, repeated reset over a populated save and station-to-flight behavior remain open.

## Galaxy pointer contracts and station lifetime

`Galaxy::getSystem(int)` at `0x175e98` returns null for a negative index; otherwise it returns a `SolarSystem*` from the galaxy system array. `Status::getSystem()` at `0x0abd60` returns the pointer in the field at `Status +0x1a4`, which `Status::setStation` assigns. On ARM32 the stored pointer occupies four bytes at that offset. These are pointer contracts, not integer indexes. Native host declarations must preserve the pointer type; widening host fields may change host struct layout, which does not establish safety for consumers that assume raw 32-bit offsets.

`Galaxy::getStation(int)` has a distinct negative-ID path: it returns `playerStation` through `Globals::status` at offset `0x78`. For nonnegative IDs, Android 2.0.16 at `0x175eb0–0x175ede` constructs a heap `FileRead`, calls `loadStation(id)`, destroys the reader and frees its allocation before returning the station pointer. A source-extracted host fixture checked negative ID `-1` with `Status::gStatus` null and positive ID `0`; its mounted-file run balanced 48 opens with 48 closes. This does not establish behavior for all invalid IDs, I/O failures, complete resetGame, or Android gameplay. `FileRead::loadStation` allocation cleanup remains a separate unresolved boundary.

## Galaxy distance and item-catalog consumers

`Galaxy::distance(SolarSystem*, SolarSystem*)` at `0x175f80` uses the initialized `Globals::globals` instance for `sqrt`, computes the 3D Euclidean separation with the source's integer `z / 10` component, then multiplies by `18.85`. A production-body host fixture checked identical systems return zero and different systems match that formula at `-O0` and `-O2`. This calculation check does not validate every mission-generation use of the distance.

`Galaxy::getAsteroidProbabilities` reads the item catalog through `Globals::items`; the recovered path no longer uses the separate `Item::g_items` pointer, which is not initialized by `Globals::init`. The same catalog correction was applied to the plasma-probability path and five inventory/menu readers. A later ARM64 test passed the former null-item-catalog crash site, then exposed a separate null sound-resource call during scene creation. Subsequent startup fixes advanced through the title-to-menu transition, but the screen remained black, so this is not evidence of a playable or visually correct frame.

## Galaxy distance and item-catalog consumers

`Galaxy::distance(SolarSystem*, SolarSystem*)` at `0x175f80` uses the initialized `Globals::globals` instance for `sqrt`, computes the 3D Euclidean separation with the source's integer `z / 10` component, then multiplies by `18.85`. A production-body host fixture checked identical systems return zero and different systems match that formula at `-O0` and `-O2`. This calculation check does not validate every mission-generation use of the distance.

`Galaxy::getAsteroidProbabilities` reads the item catalog through `Globals::items`; the recovered path no longer uses the separate `Item::g_items` pointer, which is not initialized by `Globals::init`. The same catalog correction was applied to the plasma-probability path and five inventory/menu readers. A later ARM64 test passed the former null-item-catalog crash site, then exposed a separate null sound-resource call during scene creation. Subsequent startup fixes advanced through the title-to-menu transition, but the screen remained black, so this is not evidence of a playable or visually correct frame.

`Globals::getItemName` at `0xe4b68` looks up text key `item + 0x4fa` through `Globals::gameText` and returns it through the native `String(const String&, false)` copy constructor. No in-tree direct caller was found in the cited report; live lookup was not run.

`Globals::getRandomStation` at `0xe4af0` draws from `Globals::rnd` with bound 135, loads a station and releases its temporary `FileRead`. `Globals::getRandomSystemForDrinks` at `0xe4b38` uses bound 22 and returns the selected `Galaxy` system. The return paths and RNG owner are ARM-backed; station/system data and live gameplay sampling are excluded.

`Globals::reportLeaderboards` at `0xe4b90` reads kills from `Globals::status` and stores the value in the Android leaderboard score handoff array consumed by the JNI reader/resetter. `ModStation::checkMedals` is the recorded caller. This establishes the native score handoff only; external leaderboard submission was not verified.

## Mission slots and sentinel

`Status::removeMission(Mission*)` at `0xac518` replaces a removed mission-array entry with the global `Mission::empty` value. The original loads that sentinel through the GOT; it is not equivalent to an arbitrary local pointer. `Status::getCampaignMission()` at `0x0a9672` returns the first `Mission*` in the array at `Status +0x198`. The Android ARM ABI returns the pointer in the normal result register; the reconstructed host declaration uses `intptr_t` to avoid truncating it on 64-bit hosts.

The sentinel is shared state. `Status::setCampaignMission(Mission*)` checks for the common `Mission::empty` object before deleting the prior campaign mission. These facts describe pointer ownership and control flow, not every lifetime path of every mission type.

`Status::getAgents()` at `0x0ac7a6вЂ“0x0ac7aa` returns the pointer stored at `Status +0x20` as `Array<Agent*>*`; `Generator::createAgents(Station*)` is its scoped caller. The ARM return remains a normal 32-bit pointer in `r0`. Returning it as `int` and converting through `long` can truncate a host pointer where both types are 32-bit, so the reconstructed host interface uses the pointer type directly. The reported method comparison remains byte-exact, and the scoped ARM corpus showed no exact-set change. This narrow ABI correction does not establish safety of other pointer-to-integer conversions elsewhere.

## Station stack and departure

`Status::isOnStack(Station*)` at `0x0a9070` returns the matching stored `Station*`, not a boolean. `Status::departStation(Station*)` at `0x0a924c` retains that identity across `addStationToStack` and uses it for the hub-copy path.

The ARM departure path initializes the current mission to `Mission::empty`, stops scanning on a matching non-campaign mission type 11 or 13, and uses campaign slot zero to decide whether to reroute. It increments the reroute counter, then compares its previous value with ten; the filtered mission-type mask is `0x8B782B`. The method also uses `Galaxy::getSystem`, clears the transition flag and calls `Ship::refreshValue`.

The record-pointer audit resolves nearby fields: `Status +0x88` is the departure counter, `+0x8c` is the saved previous `Ship*`, and menu-start presets write `6666` to `+0x84`. These offsets are distinct; `+0x8c` must not be used as the integer reroute counter.

A source-extracted host fixture checked selected departure and station-stack behavior at `-O0` and `-O2`. It substituted an explicit test-only `Generator` boundary and stopped if wanted relocation was reached; therefore it does not validate generated station economy, random rerouting, `Level::init` or the station-to-flight runtime path. In particular, the ARM reroute condition appears independent of each candidate system, so its repeated-loop behavior remains a risk rather than a proven gameplay outcome.

## Wanted-system routes

`Status::activateNewWanted()` at `0x000acedc` reads the loaded `systems` array and calls `getRoutes()` on the element selected by each station's system index. The index is not itself a `SolarSystem*`.

`Status::moveWanted()` at `0x0a9684` first checks `Level::programmedStation`. If that station matches a wanted record's current location, the record is not moved. Otherwise, current and destination stations are loaded using the IDs saved in the wanted record. `Globals::getRandomStation` is used only by the reroute branch, through the initialized `Globals::globals` object.

For route eligibility, the ARM body compares the returned path array's **length** against the allowed range 2вЂ“4. The first path element is the starting system ID; it is not the path length. Source-extracted host checks validated selected same-system moves and balanced file lifetimes, but used a controlled pathfinder result and a controlled random boundary. Cross-system pathfinding, repeated transitions and the random distribution remain unverified.

## Standing pointer and route-result contract

`Status::getStanding()` at Android address `0x000ac720` returns the `Standing*` stored at `Status +0x14` directly. Its source return type is a pointer; narrowing it to a 32-bit integer can truncate a native 64-bit pointer. This repairs only the pointer-width contract and does not establish all standing-related gameplay paths.

`SystemPathFinder::getSystemPath(Array<SolarSystem*>*, int, int)` at `0x11b7a8` reads visibility through `Status::getSystemVisibilities(Globals::status)`. Its result is an `Array<int>` where element 0 is the starting system and later elements are successive hops; `Status::moveWanted` uses element 1 as the next system's warp-gate source. A source-extracted host fixture checked a three-system route, distance 2 and invisible-destination exclusion. A later asset-backed host fixture linked production `SystemPathFinder.cpp` and `Node.cpp`, executed a reachable cross-system wanted move, and observed movement to the next system's warp gate. Its deterministic random-station boundary and catalog inputs mean it does not establish random distribution, repeated-query lifetime, live StarMap navigation or flight.

The success tail releases all `Node*` objects and their array after copying route indexes. The original no-route return does not show that cleanup; its scratch-array ownership remains unaudited. Focused comparison remains nonexact, so the tested host route is not proof of the complete ARM search or in-game behavior.

## Orbit classification

`Status::inAlienOrbit()` at `0xa963c` compares station objects through `Station::equals()` at `0xa70ec`. That method returns false for a null argument; otherwise it compares station indices at `Station +0x0c`. Pointer identity is not the comparison rule. The receiver is assumed valid on the observed path; no broader null policy is established.

`Status::inEmptyOrbit()` at `0xabc18` checks station indexes 102вЂ“133 with:

```text
offset = stationIndex - 102
isEmptyOrbit = (1u << offset) & 0xC0000187u
```

The selected indexes are 102, 103, 104, 109, 110, 132 and 133. Index 111 follows a separate campaign-mission condition. A source-extracted gate test covered selected set/unset bits, but this does not establish a complete live orbit scene.

## Difficulty and achievement counters

`Status::hardCoreMode()` at `0xabe40` compares the float at `Globals::options +0x2c` with `1.5f`. The original `Globals` constructor initializes that option to `0.5f`; later menu paths write the setting. The value is read as a float, not an integer or a contrast setting.

`Status::incKills()` at `0xac6c4` increments the counter at `Status +0x1c0`, then calls `Achievements::incKills()` through `Globals::achievements`. `Status::incPirateKills()` at `0xac6ec` increments `Status +0x1d8` and calls the corresponding achievement method through the same global owner. The original calls have no null guard. The traced caller for ordinary kills is `Level::enemyDied`; the pirate-kill call is in `PlayerFighter::update`, whose later source branch remains incomplete. Counter propagation is established; the complete kill-to-medal flow is not.

## Related entries

- [Campaign progression and mission records](campaign.md)
- [Station module lifecycle and input routing](station-lifecycle.md)
- [Open-space world, camera and station data](open-space.md)
- [Class and function catalog](catalog.md)
- [Save files and integrity envelope](save-files.md)
- [StarSystem construction, orbit and lighting](starsystem.md)

## Merged research notes

`STATUS_STANDING_POINTER_ABI_2026-10-09.md`, `SYSTEM_PATH_FINDER_ROUTE_ARM_2026-10-14.md`, `SYSTEM_PATHFINDER_WANTED_ASSET_RUNTIME_2026-10-17.md`, `STATUS_ACTIVATE_WANTED_SYSTEM_LOOKUP_ARM_2026-10-09.md`, `STATUS_ALIEN_ORBIT_EQUALS_ARM_2026-10-31.md`, `STATUS_DEPART_STATION_ARM_HOST_2026-10-17.md`, `STATUS_EMPTY_ORBIT_MASK_ARM_2026-10-24.md`, `STATUS_HARDCORE_OPTIONS_ARM_2026-10-14.md`, `STATUS_KILL_ACHIEVEMENTS_ARM_2026-10-20.md`, `STATUS_MOVE_WANTED_SAVED_ROUTE_ARM_2026-10-17.md`, `STATUS_REMOVE_MISSION_SENTINEL_ARM_2026-11-03.md`, `STATUS_PLANET_ARRAY_STATION_LOADER_ARM_2026-10-09.md`, `STATUS_STARTUP_CATALOG_ASSETS_2026-10-17.md`, `STATUS_RESET_GAME_ASSET_RUNTIME_ARM_2026-10-17.md` and `STATUS_SET_STATION_ASSET_RUNTIME_2026-10-17.md`.

`GALAXY_GET_STATION_LIFETIME_ARM_2026-10-17.md`, `GALAXY_STATION_POINTER_ABI_2026-10-09.md`, `GALAXY_SYSTEM_POINTER_ABI_2026-10-09.md`, `GALAXY_DISTANCE_ARM_RUNTIME_2026-10-17.md` and `GALAXY_ITEM_CATALOG_ARM64_RUNTIME_2026-11-02.md` were merged into this entry. Runtime startup evidence establishes progression past selected null-pointer failures only; it does not establish a correct image or playable session.
