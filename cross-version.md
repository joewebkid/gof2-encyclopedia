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

## Related entries

- [Flight HUD](flight-hud.md)
- [VirtualInput](virtual-input.md)
- [Asteroid mining and radar behavior](mining.md)
- [AEM and AEI resource loaders](asset-loaders.md)
- [Class and function catalog](catalog.md)
