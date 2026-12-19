**English** · [Русский](ru/radar.md)　 /　 [Home](README.md)

# Radar, target lock and HUD feedback

**Galaxy on Fire 2 HD · Android ARM behavior, with explicit recovery limits**

`Radar::draw(Player*, Hud*, int)` is both a marker renderer and a dispatcher for lock progress, scanner feedback and ambient/combat music state. Its large body delegates work across several target families. The algorithmic routes below are supported by the Android decompilation reports; the complete function is not byte-matched and has not been validated in a running native game.

```mermaid
flowchart TD
  D[Radar::draw] --> W[Waypoint]
  W --> L[Landmarks]
  L --> P[Planets and stations]
  P --> E[Enemy ships and lock progress]
  E --> G[Gas clouds and sparks]
  G --> A[Asteroids and ore quality]
  A --> M[Ambient/combat music state]
  E --> H[HP and EMP bars]
  E --> C[Cargo preview after scan lock]
```

## Marker and target families

The reviewed Android route processes waypoint, landmark, planet/station, enemy, gas-cloud and asteroid targets. On-screen objects receive their target marker or state detail; off-screen objects can receive directional indicators when the relevant scanner or cargo conditions allow it. Planet and station lock candidates can be blocked by nearer asteroid/gas intersections. The order and target-family distinction come from the recovered `Radar::draw` route; they should not be collapsed into one generic target rule.

| Target family | Recovered behavior | Evidence boundary |
| --- | --- | --- |
| Waypoint | Shows projected position and distance; an off-screen direction cue depends on scanner availability | No route-data or image payload included |
| Landmark / station | Applies campaign visibility gates; crosshair overlap may nominate a station candidate | Specific mission content and marker records omitted |
| Planet / orbit station | Shows name/position, supports off-screen direction and can become a lock target | Exact device layout and live docking were not tested |
| Enemy | Tracks lock progress, handles scanner cargo preview, and draws HP/EMP feedback when visible | `Radar::draw` remains nonexact; no live combat capture |
| Gas cloud | Scanner capability gates visible and off-screen information; separate timer promotes a candidate to locked target | Spark/render output not checked on device |
| Asteroid | Tracks an independent lock timer; a center-range, highest-quality ore state gets a distinct indicator | Ore data and UI assets excluded |

## Lock timing

Lock progress is maintained independently for enemy, gas-cloud and asteroid candidates. For ordinary enemies, the threshold is read from the installed scanner's attribute 29 (stored in the Radar working field at `+0x1b8` in the audited Android layout); the report describes common values in the 1–2 second range. Dead-cargo targets and a special target flag use a separate fast threshold at `+0x1b4`, reported as 500 ms. The candidate timer for enemies is at `+0x198`.

Asteroid lock uses the scanner threshold minus 200 ms. Gas-cloud lock has its own accumulator. When a timer reaches its threshold, the corresponding target becomes locked and the lock feedback path runs. These are Android ARM observations; port-side frame timing and input projection remain separate implementation choices.

## Scanner cargo preview

After an enemy is locked, a scanner capability check gates a bounded cargo preview. The target position must be within a strict 24,000-unit bound on each world axis from the player. If the target cargo contains a positive amount, `Hud::catchCargo` is called in preview mode; this does not transfer the items. An empty or missing cargo collection routes a HUD notification. The report does not establish a complete cargo-scan gameplay session.

## HP and EMP bars

For visible enemies, the Radar HUD draws background bars and fills them using `Player::getDamageRate()` and `Player::getEmpDamageRate()`. The integer fill width is proportional to the relevant percentage and lock-panel width:

```text
fill_width = integer(rate_percent / 100 * panel_width)
```

The sources confirm a visual feedback route, not a live-device pixel match. UI image identifiers and texture/atlas mappings are intentionally excluded.

## Asteroid quality and off-screen cargo

When center-range display is enabled and `PlayerAsteroid::getQualityFrameIndex()` returns frame zero, the recovered path overlays the quality indicator on the asteroid. For dead cargo beyond the viewport, the examined source reads four directional clipping fields at `Radar+0x11d..+0x120` to choose an arrow offset of 11 pixels. The reviewed source audit did not find a confirmed writer for those fields. Preserve that as an unresolved state-production gap; the report's Godot suggestion to derive direction from projected coordinates is a port strategy, not proof of an original writer.

## Ambient and combat music

The Radar update counts active aggressive enemies of the audited type and uses that threat state to select calm-space or combat music behavior. It preserves some currently playing tracks through category/state masks and routes to a race/mission-specific ambient family when threats clear. Exact event IDs and track tables are omitted. This is native call-flow evidence; live audio switching and every threat variant were not exercised in a gameplay session.

## ABI, verifier and runtime limits

`Radar::update(KIPlayer*)` also contains an ARM32 hidden-result call to the virtual position getter. The documented slot at vtable offset `+40` and stack result buffer describe an ARM calling convention. The Godot port should use its own vector interface; it does not need to reproduce this ABI scratch area. Cross-architecture `Radar` field offsets are build-specific and are cataloged in [combat and weapons](combat.md).

The source-shape verification report includes dated measurements for individual functions; `Radar::draw` remained nonexact while smaller helpers reached exact comparisons. Scores differ between report snapshots and are not total coverage or semantic correctness percentages. No Radar report establishes a playable Android session, full-frame visual parity or complete writes to the off-screen direction fields.

## Related entries

- [Combat and weapons](combat.md)
- [Asteroid mining](mining.md)
- [Audio events](audio.md)
- [Flight HUD](flight-hud.md)
- [Evidence guide](evidence.md)

Merged workspace reports: `gof2_radar_hud_godot_evidence_ru.md`, `gof2_radar_arm_source_shape_verification_20260706_ru.md` and `gof2_source_backing_audit_20260703_ru.md`. UI resource maps, Godot scripts/implementation suggestions and full symbol tables are excluded.
