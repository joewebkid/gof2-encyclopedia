**English** · [Русский](ru/materials.md)

# Materials, ship fitting and ambient lighting

**Galaxy on Fire 2 HD · Android 2.0.16 ARM · `PaintCanvas`, `Material`, `PlayerEgo`**

This entry connects resource-material construction to draw-time ambient handling and the material/equipment branches of ship binding. It omits per-ship resource tables, texture identifiers, original assets and binary data.

## Material creation and ownership boundary

The direct `PaintCanvas::MaterialCreate` overload at `0x7c13c` allocates a `0x74`-byte `Material`, runs its constructor, sets its first texture and blend/material mode, appends the pointer to the material array, and returns the new index through an output reference. Its fourth parameter is unused in the observed Android body.

The resource overload at `0x79e4c` first looks up the resource. If no cached material exists, it creates one and visits up to eight texture slots: `0xffff` slots are skipped; a missing texture resource ends that walk; an unresolved texture handle is created through `TextureCreate`. The method then copies material mode, the resource's 32-bit add-data pointer word and size, and its color vector, appends the object, caches the index on the resource and writes the output. If the material resource itself is absent, the output reference is left untouched. ARM call-flow audits also confirm that a missing texture ends only the texture walk: material fields are still copied and the material itself is registered. This says nothing about whether the resulting incomplete material can render correctly.

A bounded host smoke used production method bodies, real `Material` and array code, and fixtures for resource lookup and texture creation. It covered cache reuse and missing-resource cases. It did not execute the real texture loader, OpenGL or Android gameplay. Nonzero add-data ownership remains unresolved.

## Ambient sentinel and the red-lighting correction

Both `ResourceMaterial` constructors store `-10.0f` in the three-component ambient override's first value. `PaintCanvas::MaterialCreate` copies it to `Material +0x68`; `MaterialDraw` at `0x870b8` compares against the same sentinel and skips the ambient override when equal. Explicit authored values remain eligible for the normal override path.

The Android `Material` default constructor at `0x7c188` stores the same `-10.0f` sentinel at `Material +0x68`. `MaterialDraw` checks `ambientColor.x` there; if it differs, the draw path saves the engine ambient RGB, sets light `0x4000` from the material color, draws the batch and restores the previous RGB. If it equals the sentinel, that override path is skipped. A separate device lighting diagnostic supported restoring the sentinel: neutral grey rocks returned while colored ship details remained. This was not a pixel-identical before/after capture and does not establish parity across every scene.

## Material draw matrices and recursive propagation

In Android 2.0.16 ARM `MaterialDraw` at `0x870b8`, the matrix product uses the per-item values from `Material +0x60` first and `Material +0x30` second, with a 60-byte item stride. The product goes to `PaintCanvas::SetWorldViewMatrix`; the second operand goes to `Engine::SetModelMatrix`; the per-item UV matrix goes to `SetUVMatrix`. This order and destination routing are source-backed. The production-body host smoke checked operand identity/order, matrix routing, packed colors, ambient save/restore and early exits with mocked rendering services; it did not validate those services or a live GL frame.

`PaintCanvas::MeshChangeMaterialIntern(Transform*, Material*)` at `0x7a322` visits meshes and child transforms when both arguments are non-null. The mesh overload at `0x7a372` writes the material pointer at mesh offset `+0x30` and recurses into its animation transform at `+0x34`, passing the same material pointer. Extracted-production-body host checks covered nested meshes and child transforms, but not cyclic transform graphs, live rendering or ARM32 gameplay.

The production constructors and `MaterialDraw` body passed focused checks at `-O0/-O2`; native, ARM64 and ARMv7 builds and strict shared linking passed in the cited report. A live visual sample supports the lighting correction, but does not establish parity for all materials and scenes.

## Ship fitting and material handles

`Level::createPlayer` at `0xaf1bc` constructs `PlayerEgo`, stores it on the level, obtains ship index and race, then calls `PlayerEgo::setShip` at `0xaf2b4` before `setLevel`. A bounded original-asset smoke reached through the ship-binding call at `-O0/-O2` on Windows SwiftShader and Android ARMv7. It did not complete `setLevel` or `Level::init`; the tested equipment/material service used a fixture, and other ship/equipment branches remain open.

The Android constructor initializes the four ship-equipment pointers in the block beginning at `PlayerEgo +0x1b0` (`cloak`, `tractorBeam`, `repairBeams`, `asteroidTarget`). In `setShip`, the tractor-beam path allocates 28 bytes, calls `TractorBeam::TractorBeam(AEGeometry*,int)` and stores the result at `+0x1b4`. The emergency-system path reads attribute 41 from the matching equipment item into `+0x310`.

When a cloak item is present, the audited tail calls `MeshCloneMaterial` with the ship mesh and writes the returned material handle to `PlayerEgo +0x388`, the slot consumed later by `toggleCloaking`. The earlier reconstruction had overwritten this handle with a mesh-local vector. A focused host smoke covered the changed tail, but live equipment ownership and replacement lifecycle are not fully verified.

A later startup observation found an existing mesh whose `materialBlock` was null before `setShip` read `+0x20`; the original ARM path also has no null guard. The material creation path that should populate this block remains unresolved; see [main-menu startup](startup.md).

## Publication boundary for resource tables

Four reviewed ship-table reports contain per-ship mesh/material/texture mappings and checks against original OBB files. Those values and asset-presence results are intentionally excluded from this public reference. Their source rows remain in the inventory with an explicit exclusion reason. This article preserves the general constructor and draw-time behavior without reproducing the tables.

A separate Android ARM pass confirmed texture links for one contiguous group of 14 station material records; the referenced entries were registered as texture resources. Their IDs and payloads are omitted. Other records still carry literal zero texture arguments, but the evidence does not establish that every zero is a defect. This bounded group does not prove complete material coverage for all stations.

A later source review recovered nonzero material and texture arguments for five additional material records whose prior material values were zero placeholders. Those resource identifiers are omitted. After the corrected ARM64 package was installed, the earlier invalid-pointer crash was not observed on the next run; execution instead reached player construction and failed on a null `Globals::gGlobals` sound-resource call. The report treats the old crash explanation as strongly supported by the payload bit pattern and ID-only `FindResource` lookup, but the exact runtime lookup chain was not captured. The corrected records also do not prove that every referenced texture is available at runtime.

## Related entries

- [File access](file-access.md)
- [Shader programs and mesh dispatch](shaders.md)
- [Station lighting](station-lighting.md)
- [Main-menu startup](startup.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`MATERIAL_CREATE_ARM_2026-10-13.md`, `MATERIAL_DEFAULT_AMBIENT_ARM_2026-10-13.md`, `MATERIAL_DRAW_MATRIX_LIGHT_ARM_2026-10-13.md`, `PAINTCANVAS_MATERIAL_PROPAGATION_ARM_2026-10-13.md`, `RESOURCE_MATERIAL_AMBIENT_RED_FIX_2026-11-30.md`, `PLAYER_EGO_SET_SHIP_TAIL_ARM_2026-10-14.md`, `PLAYER_EGO_SET_SHIP_PAN_GATE_2026-10-20.md`, `PLAYER_EGO_CONSTRUCTOR_PAN_GATE_2026-10-20.md`, `PLAYER_SET_SHIP_TRACTOR_ARM_2026-11-06.md`, `LEVEL_CREATE_PLAYER_SET_SHIP_PAN_ARM_2026-10-20.md`, and `ARM_STATION_MATERIAL_TEXTURE_LINKS_2026-10-28.md`. Per-ship source-table reports were reviewed but omitted by publication scope. The missing-texture registration behavior is cross-checked in `ARM_SHIP_000_012_DUMMY_MATERIALS_2026-11-02.md` and `ARM_SHIP_042_063_BLEND8_MATERIALS_2026-11-02.md`.
