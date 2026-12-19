**English** · [Русский](ru/cross-version.md)　 /　 [Home](README.md)

# Cross-version evidence: J2ME and Android HD

**Galaxy on Fire 2 · J2ME v1.0.4 reference compared with Android 2.0.16 ARM**

The DeepOpen Java/J2ME reconstruction is a cross-version reference for broad intent and ownership. Android ARM instructions and data remain authoritative for native addresses, object layout, bit masks, timing, ABI and machine-code claims. The J2ME source and assets are not copied into this encyclopedia.

## Bounded crosswalk

| Area | Cross-version observation | Android HD boundary |
| --- | --- | --- |
| HUD action menu | J2ME `MGame.handleKeystate` routes menu intent through HUD, while `MGame` owns pause/world effects. | Android touch-mask handling supports a similar ownership split; native masks and pause fields require Android evidence. |
| Autopilot menu | J2ME presents five logical concepts: programmed station, current-system jump gate, station, asteroid waypoint and active route waypoint. | Android mode 3 corroborates the semantic order; Java does not establish Android mask values. |
| `Hud::hudAction` | J2ME uses a keyboard navigation handler. | Android `Hud::hudAction` at `0x16650c` returns zero. This is a platform/input-architecture divergence; do not infer a missing Android implementation from J2ME. |
| Radar and dead cargo | J2ME maintains context/target pairs, considers up to five forward asteroid candidates, resets scan time when the candidate changes and routes dead cargo toward tractor-beam behavior. | Android source independently supports scanner and dead-cargo paths. Java does not prove a native five-element array or a particular Android field mapping. |
| Resource graph | J2ME lazily resolves a mesh, linked texture and cached geometry, then returns a clone after initial load. | This corroborates the broad resource-chain concept; Android material flags, AEI format and resource-record layout need native evidence. |

```mermaid
flowchart LR
  J[J2ME Java v1.0.4] -->|intent/ownership comparison| C[Cross-version corroboration]
  A[Android ARM binary and native reports] -->|addresses, ABI, fields, masks| N[Android-native findings]
  C -. cannot prove .-> N
```

The crosswalk used the DeepOpen repository at commit `d300f93fdb43fc0dd017d53a0d70b3a854345c50` and the source paths `GOF2/Main/MGame.java`, `GOF2/Main/Hud.java`, `GOF2/AutoPilotList.java`, `GOF2/Radar.java` and `AE/AEResourceManager.java`. This external project has no declared repository license in the reviewed note; it is cited as a research reference and is not redistributed here.

Merged source: `DEEPOPEN_J2ME_CROSSWALK_2026-07-20.md`. Cross-version corroboration is not relabeled as Android source recovery.

## J2ME engine stack and mapping confidence

The original audited J2ME build references `MascotCapsule Micro3D v3`; the audit found no `javax.microedition.m3g` references. A separate readable reimplementation, GOF2 Reforged, uses M3G. Its role names can help interpret broad gameplay intent, but its graphics backend is not the original J2ME runtime and neither implementation establishes Android C++ behavior.

The deobfuscation checkpoint classifies most automatic class-name correspondences as uncertain: one high-confidence, two medium-confidence and 45 low-confidence candidates, with 106 unmatched in that dated report. Those totals describe mapping confidence, not missing classes or Android coverage. The main architectural clues place the application lifecycle and canvas/input loop in Java, sound orchestration in a Java manager, a Micro3D wrapper layer around rendering, and substantial gameplay systems in the Java domain layer. Obfuscated-name maps and resource inventories are omitted.

## iOS HD and PC comparison boundaries

iOS HD loader analysis independently exposes structured collision, dock and weapon-mount readers. It also shows an iOS touch bridge that scales screen coordinates before fixed-point dispatch, and a separately filtered accelerometer path. These findings are useful cross-checks for the abstract parsers in [world-data and assembly formats](data-formats.md); their field names, units and coordinate signs remain iOS-specific until matched against Android evidence.

A decoded PC-versus-Android catalog comparison found that shared station records were stable in the examined baseline, while Android adds world/catalog entries and ship/item tables contain version-specific differences. Some item fields moved between schemas, and ship economy values differ. The comparison therefore supports explicit version profiles and schema-aware field mapping; it does not justify copying PC records, prices or recipes into Android. Per-record tables, game names, resource maps and binary inputs are excluded.

## Cross-version evidence rules

| Source family | Useful for | Do not use it to claim |
| --- | --- | --- |
| Original J2ME build | Java lifecycle, Micro3D dependency and broad Java-side subsystem ownership | Android addresses, C++ object layout or Android renderer equivalence |
| Reforged reconstruction | Candidate names and readable algorithm intent, after corroboration | Original J2ME byte identity or Android-native behavior |
| iOS HD decompilation | Platform-specific table parsing and input bridges | Android ABI, units, offsets or exact data values without a separate match |
| PC data comparison | Identifying version/profile differences | Android item values, recipes or price policy |

The structured layouts are summarized in [world-data and assembly formats](data-formats.md). The source reports `gof2_j2me_engine_audit_ru.md`, `gof2_j2me_deobf_checkpoint_ru.md`, `gof2_ios_decompile_space_findings_ru.md` and `gof2_pc_android_bin_table_comparison_20260722_ru.md` were reviewed; their class/resource inventories and record payloads are not reproduced.

## Related entries

- [Flight HUD](flight-hud.md)
- [VirtualInput](virtual-input.md)
- [Asteroid mining and radar behavior](mining.md)
- [AEM and AEI resource loaders](asset-loaders.md)
- [Class and function catalog](catalog.md)
