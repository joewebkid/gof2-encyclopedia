**English** · [Русский](ru/data-formats.md)　 /　 [Home](README.md)

# World-data and assembly format evidence

**Cross-platform research · Android/iOS HD loader evidence and separate J2ME structures**

This entry records parser shapes and runtime ownership that can be described without publishing the underlying game tables, resources or extracted records. Android ARM evidence remains authoritative for Android behavior. iOS HD and J2ME findings are marked as cross-version evidence and must not be used to infer Android offsets or data values.

## iOS HD loader corroboration

The reviewed iOS HD decompilation identifies loaders for station, system and ship catalogs, collision groups, dock groups, static/wreck collision data and weapon mounts. Its catalog counts are a version-specific loader observation, not an Android resource inventory. The structural shapes below are useful for parser review; the actual records and payloads are excluded.

### Collision groups

The observed group reader consumes a 32-bit group identifier, a 32-bit `count_minus_one`, then `count_minus_one + 1` 32-bit payload words:

```text
u32 group_id
u32 count_minus_one
u32 payload[count_minus_one + 1]
```

The count convention is easy to misread. The report also notes that extracted Android collision groups can be sparse; a parser should key by the group identifier rather than assume row number equals group ID. That Android observation is a cross-check about lookup strategy, not proof that the iOS loader body is identical.

### Dock groups

The iOS dock loader groups entries by station visual group:

```text
u16 station_visual_group_id
u16 dock_count
repeat dock_count:
    u16 dock_kind
    f32 field_0 .. field_8
```

Each dock entry occupies `0x26` bytes (38 bytes). The nine float fields are intentionally left unnamed: this report establishes their count and byte layout, not the semantic meaning of every component. Cross-version use of dock records for launch/docking points requires matching the target platform's loader and coordinate conversion.

### Weapon-mount groups

The iOS reader groups records under a 16-bit group ID and 16-bit count. Each ordinary mount record contains a 16-bit type and three signed 16-bit coordinates. The observed conversion is `x = raw_x`, `y = raw_y`, `z = -raw_z`; mount type 3 carries three additional 32-bit values. The notes do not prove that the same grouping, units, type meanings or sign conversion apply to Android HD. Do not infer a ship hardpoint map from this cross-version structure alone.

## J2ME modular assembly structures

The J2ME assembly audit found explicit data-driven ship and station composition, and traced those records to Java runtime builders. The formats are from the J2ME lineage, not Android HD.

| Record family | Observed shape | Runtime use | Limits |
| --- | --- | --- | --- |
| Ship parts | `u8 group`, `u8 part_count`; each part has `u16 asset`, three `i32` position values, three `i16` rotations and three `i16` scale values | Builder resolves each part and applies position, rotation and scale | Units, coordinate basis and Android correspondence are not established here |
| Station parts | `u8 group`, `u16 base_asset`, `u8 explicit_count`; code adds a base tuple, then each explicit part has `u16 asset`, three `i32` positions and three `i16` rotations | Runtime assembles a station from a base and component records | Explicit record contains no scale fields; special/unused groups exist, and Android correspondence is unproven |

These records demonstrate that the J2ME implementation assembles composite ships and stations at runtime. Asset identifiers, component lists, names, binary contents and material payloads are omitted. The source report's exact runtime routes are summarized at the structure level only.

## Evidence boundary

| Claim type | What this page supports | What it does not support |
| --- | --- | --- |
| iOS HD parsing | Loader grouping and field widths in the examined iOS build | Android ABI, Android field meanings, matching coordinates or complete table recovery |
| J2ME assembly | Composite part records and their runtime application in the Java build | Android mesh tables, Android hardpoints, native C++ behavior or byte matching |
| Cross-version use | A lead for a platform-specific parser or comparison | Copying records or mapping IDs between platforms without independent validation |

## Related entries

- [Cross-version evidence](cross-version.md)
- [File access and loaders](file-access.md)
- [AEM and AEI resource loading](asset-loaders.md)
- [StarSystem](starsystem.md)
- [Combat and weapons](combat.md)

Merged workspace reports: `gof2_ios_decompile_space_findings_ru.md` and `gof2_java_assembly_layer_ru.md`. The J2ME engine audit and deobfuscation checkpoint are used only for the engine-stack and confidence-boundary summary in [Cross-version evidence](cross-version.md); class/resource inventories are not reproduced.
