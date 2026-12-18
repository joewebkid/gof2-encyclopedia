**English** · [Русский](ru/open-space.md)

# Open-space world, camera and station data

**Galaxy on Fire 2 HD · Android native findings with explicit scope limits**

The native evidence connects camera setup, star-system rendering and station docking geometry. A separate workspace report also describes a Godot remake, but remake settings are not treated here as original-game behavior. Exact exterior spawn placement for a station is still unresolved in the cited research.

## Camera framing constants

| Condition | Field of view | Near plane | Far plane | Source boundary |
| --- | ---: | ---: | ---: | --- |
| Main camera, normal orbit | `1.22 rad` (about `69.90°`) | `20.0` | `300000.0` | Native camera setup and ELF float constants. |
| Alien orbit, campaign mission `< 0x50` | `1.22 rad` | `20.0` | `450000.0` | Native branch selects the alternate far value. |
| Alien orbit, campaign mission `>= 0x50` | `1.22 rad` | `20.0` | `300000.0` | Native branch returns to normal far value. |
| Boost | `1.22 + boostPercentage * 0.35` | unchanged by this finding | unchanged by this finding | Player/camera code path. |

`MGame` creates a `LevelScript` and then calls `lookBehind()`. The noted reset target and camera offsets are `(0, 600, -650)` and `(0, 600, -1338)`. `lookBehind()` uses `(0, 0, -950)` and `(0, 600, 2230)`. These are native source-scale values. A different engine or world scale needs an explicit conversion.

## Stream-out position is not station launch placement

The native `Level::initStreamOutPosition` setup selects randomized X/Y magnitudes and a fixed Z offset:

| Condition | Random X/Y magnitude | Z magnitude |
| --- | ---: | ---: |
| `initStreamOutPosition != 0` | `500..999` | `7000` |
| `initStreamOutPosition == 0` | `500..2499` | `9000` |

X/Y signs are randomized. A `moveForward(30000.0)` branch belongs to the special campaign case `mission 158`, station index `111`; it is not the general station launch formula. The source research explicitly concludes that the exact exterior station launch transform is not recovered and that stream-out offsets must not be used as station visual bounds.

## Docking and navigation points

The Android HD native loader opens `data/bin/docks_hd.bin`. The partial decompilation had an obsolete name for this file. The noted data layout is little-endian, with `uint16` group identifier and count followed by 0x26-byte records. Each record contains a `uint16` type and nine 32-bit floats. The analyzed file had 14 groups and 97 records.

For each record, the loader maps position components as `x = raw_a`, `y = raw_c`, `z = -raw_b`. Rotation inputs are reordered and signed before building an XZY rotation matrix. The record index selects a group by `record_index >> 1` when a group filter is requested. `KIPlayer` uses type 1 for navigation points and type 2 for docking points.

The exact game resource file and extracted asset paths are intentionally not distributed with this encyclopedia. Structural details here are summarized from the research notes without including the asset itself.

## Station collision-volume record layout

The Android loaders `FileRead::loadStationCollision` and `FileRead::loadWreckCollision` read a group identifier and a declared payload word count, followed by signed 32-bit record words; the native reader consumes `raw_count + 1` words. `PlayerStation` interprets each record by its leading type tag. The record semantics are source-derived; no resource payloads or per-station geometry values are reproduced here.

| Record tag | Remaining record fields | Native center mapping | Native shape |
| ---: | --- | --- | --- |
| `1` | Negated center X, center Z, center Y, half X, half Z, half Y | `(-word[1], word[3], word[2])` | AABB size `(2×word[4], 2×word[6], 2×word[5])` |
| `0` | Negated center X, center Z, center Y, radius | `(-word[1], word[3], word[2])` | Sphere radius `abs(word[4])` |

The constructor calls establish both the Y/Z reorder and the X sign inversion. AABB construction normalizes negative extents. The reviewed implementation report describes rejecting unknown tags and incomplete trailing records in its parser; that rejection policy belongs to the parser and is not claimed as native runtime behavior. The native format supports station and wreck collision-volume loading, while the actual group contents are intentionally omitted.

Source: `gof2_collision_volume_recovery_20260722_ru.md`; `PlayerStation.c`, `BoundingAAB.cpp`, `FileRead::loadStationCollision` and `FileRead::loadWreckCollision`. The Godot adapter, extracted volume data, resource manifests, group identifiers and dataset totals are excluded.

## StarSystem rendering evidence

The workspace research identifies native `StarSystem` geometry, lens flare and texture-resource mapping as separate investigation areas. It cites Android IDA and native source locations, but the available summary is incomplete here. This entry does not invent the precise mesh layout or texture IDs. Those details should be added only after the underlying source note is fully reviewed and reconciled with the native documentation corpus.

## Evidence boundary

| Statement | Status |
| --- | --- |
| Camera FOV, near/far selection and boost FOV formula | Reported from native code/ELF analysis. |
| Stream-out randomized offsets | Reported from native code; they do not establish station spawn bounds. |
| Dock/navigation file name, record shape and coordinate mapping | Reported from native loader and analysis of the source data. |
| Exact station exterior spawn transform | Not recovered in the cited research. |
| Godot station scale, spawn profile or HUD behavior | Remake implementation details, excluded from claims about the original game. |

## Related entries

- [Transforms, geometry and animation](transforms.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Rendering pipeline](rendering.md)
- [Class and function catalog](catalog.md)

## Workspace research notes

`gof2_open_space_camera_starsystem_findings_ru.md` and `gof2_station_launch_spawn_and_space_points_ru.md`. The broader runtime map and station/HUD report were consulted only to separate native evidence from Godot-specific implementation.
