**English** · [Русский](ru/status.md)

# Status records, station routing and wanted movement

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `Status`**

`Status` connects mission ownership, station history, campaign routing, wanted records and difficulty state. This entry gathers verified contracts across those paths. It preserves ARM offsets and formulas where the reports establish them; it does not claim complete world simulation or live gameplay validation.

## Mission slots and sentinel

`Status::removeMission(Mission*)` at `0xac518` replaces a removed mission-array entry with the global `Mission::empty` value. The original loads that sentinel through the GOT; it is not equivalent to an arbitrary local pointer. `Status::getCampaignMission()` at `0x0a9672` returns the first `Mission*` in the array at `Status +0x198`. The Android ARM ABI returns the pointer in the normal result register; the reconstructed host declaration uses `intptr_t` to avoid truncating it on 64-bit hosts.

The sentinel is shared state. `Status::setCampaignMission(Mission*)` checks for the common `Mission::empty` object before deleting the prior campaign mission. These facts describe pointer ownership and control flow, not every lifetime path of every mission type.

## Station stack and departure

`Status::isOnStack(Station*)` at `0x0a9070` returns the matching stored `Station*`, not a boolean. `Status::departStation(Station*)` at `0x0a924c` retains that identity across `addStationToStack` and uses it for the hub-copy path.

The ARM departure path initializes the current mission to `Mission::empty`, stops scanning on a matching non-campaign mission type 11 or 13, and uses campaign slot zero to decide whether to reroute. It increments the reroute counter, then compares its previous value with ten; the filtered mission-type mask is `0x8B782B`. The method also uses `Galaxy::getSystem`, clears the transition flag and calls `Ship::refreshValue`.

The record-pointer audit resolves nearby fields: `Status +0x88` is the departure counter, `+0x8c` is the saved previous `Ship*`, and menu-start presets write `6666` to `+0x84`. These offsets are distinct; `+0x8c` must not be used as the integer reroute counter.

A source-extracted host fixture checked selected departure and station-stack behavior at `-O0` and `-O2`. It substituted an explicit test-only `Generator` boundary and stopped if wanted relocation was reached; therefore it does not validate generated station economy, random rerouting, `Level::init` or the station-to-flight runtime path. In particular, the ARM reroute condition appears independent of each candidate system, so its repeated-loop behavior remains a risk rather than a proven gameplay outcome.

## Wanted-system routes

`Status::activateNewWanted()` at `0x000acedc` reads the loaded `systems` array and calls `getRoutes()` on the element selected by each station's system index. The index is not itself a `SolarSystem*`.

`Status::moveWanted()` at `0x0a9684` first checks `Level::programmedStation`. If that station matches a wanted record's current location, the record is not moved. Otherwise, current and destination stations are loaded using the IDs saved in the wanted record. `Globals::getRandomStation` is used only by the reroute branch, through the initialized `Globals::globals` object.

For route eligibility, the ARM body compares the returned path array's **length** against the allowed range 2–4. The first path element is the starting system ID; it is not the path length. Source-extracted host checks validated selected same-system moves and balanced file lifetimes, but used a controlled pathfinder result and a controlled random boundary. Cross-system pathfinding, repeated transitions and the random distribution remain unverified.

## Orbit classification

`Status::inAlienOrbit()` at `0xa963c` compares station objects through `Station::equals()` at `0xa70ec`. That method returns false for a null argument; otherwise it compares station indices at `Station +0x0c`. Pointer identity is not the comparison rule. The receiver is assumed valid on the observed path; no broader null policy is established.

`Status::inEmptyOrbit()` at `0xabc18` checks station indexes 102–133 with:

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

## Merged research notes

`STATUS_ACTIVATE_WANTED_SYSTEM_LOOKUP_ARM_2026-10-09.md`, `STATUS_ALIEN_ORBIT_EQUALS_ARM_2026-10-31.md`, `STATUS_DEPART_STATION_ARM_HOST_2026-10-17.md`, `STATUS_EMPTY_ORBIT_MASK_ARM_2026-10-24.md`, `STATUS_HARDCORE_OPTIONS_ARM_2026-10-14.md`, `STATUS_KILL_ACHIEVEMENTS_ARM_2026-10-20.md`, `STATUS_MOVE_WANTED_SAVED_ROUTE_ARM_2026-10-17.md` and `STATUS_REMOVE_MISSION_SENTINEL_ARM_2026-11-03.md`.
