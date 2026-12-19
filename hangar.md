**English** · [Русский](ru/hangar.md)　 /　 [Home](README.md)

# Hangar windows, item cards and transactions

**Galaxy on Fire 2 HD · Android ARM evidence, with Godot port findings kept separate**

The station Hangar is split across `HangarWindow`, `HangarList` and `ListItemWindow`. The evidence below describes recovered Android contracts and separately labels a Godot implementation as a consumer of those contracts. It does not claim that the Godot port reproduces the full native UI or that every recovered body is byte exact.

## Native object and list contract

Android allocates `HangarWindow` as `0x134` bytes. Its button array at `+0x20` has 24 slots. `HangarList` stores its tab array at `+0x00`, active tab at `+0x04`, and current row index at `+0x08`; that last field is an integer row index, not a `ListItem*`. `getCurrentItem()` resolves it through `getCurrentItemAt(currentItemIndex)`. The route is:

```mermaid
flowchart LR
  Station[ModStation] --> HW[HangarWindow]
  HW --> HL[HangarList]
  HL --> Rows[Selected ListItem]
  HW --> LIW[ListItemWindow]
  LIW -->|selected ship preview| Render3D[3D preview]
  Scene[Level::createScene 23] -->|separate assembly| Hangar[Hangar geometry and parked actors]
```

`HangarWindow::render3D` delegates the selected row to `ListItemWindow::render`; the architectural Hangar scene is created separately by `Level::createScene(23)`. `ListItemWindow::set` enables the 3D preview only for ships. Items, blueprints and pending products use a 2D icon and attributes; they are not miniature ship previews.

Inspection is a separate button action: button index 0 sets the selected `ListItemWindow`, switches `viewMode` to 1 and plays the inspection sound. Selecting a row alone does not open the detail screen. The ordinary Android HD 1280×720 branch lays out the detail view full screen: a 624×278 ship preview on the right, or a full-height item description in the right column; the list title and rows use the left column. These values follow the named `Layout` branch and formulas in `ListItemWindow::set`, not a Godot screenshot fit. The recovered ship-preview data includes three 64-entry tables (primary mesh, optional secondary mesh and scale); the Godot pass binds these to converted model metadata but retains engine-specific camera, matrix, material and clipping differences.

| Object / field | Android observation | Boundary |
| --- | --- | --- |
| `HangarWindow` | size `0x134`; button array at `+0x20` | ARM32 layout only |
| `HangarList+0x08` | active row index | Not a pointer |
| `HangarWindow+0x100..+0x118` | copied row gap, action width, action Y and icon Y metrics | Selected offsets, not full class recovery |
| `ListItemWindow::set/draw/update/render` | Entries at `0x131658`, `0x133104`, `0x133868`, `0x1339c8` | Individual recovered bodies; large paths may remain nonexact |

## Action routing

`HangarWindow+0x20` owns 24 `TouchButton*` slots. Recovered actions include selecting ships/items/blueprints, moving cargo, buying/selling, transaction amount buttons, credit routes, and blueprint completion. Slots 12–16 route paid-credit products; social/free-credit actions occupy 17–22; slot 23 requests blueprint auto-completion with confirmation text ID `195`. The native menu's current actions and ownership paths do not imply that Godot labels or transaction grouping are identical.

For selected-row actions the native placement uses the row origin plus copied metrics. In the ordinary Android non-iPad retina branch, the list-entry action width is 340, row action Y offset is -2, and icon Y offset is 2. These values belong to the named branch, not every device. `TouchButton::setText` uses a requested positive width or measures text and adds left/right caps; `setPosition` flag `0x02` makes X the right edge. UI image identifiers and resource payloads are intentionally omitted.

## Item-card contract

Only ships enter the 3D preview path. Item, equipment, cargo and blueprint cards use an Image2D icon, attributes and a scrollable description. The Android row builder has 62 attribute text IDs and unit suffixes, omits selected indices, handles boolean attributes, and applies field-specific calculations. Confirmed examples include range from attributes 12/13, speed as attribute 13 multiplied by 250, and half-value as attribute 14 multiplied by 0.5. Attribute 13 has an exception for item IDs 9–11 and 228. These formulas are tied to the recovered Android row builder and are not generalized to other versions.

Native text lookup uses title `GameText[1274 + itemId]`, description `GameText[1041 + itemId]`, and price label `GameText[132]`. Text payloads and item tables are excluded. [Localization and GameText](localization.md) documents the reader contract.

## Scene, text and asset-chain boundaries

`Level::createScene(23)` assembles the station Hangar architecture and parked actors independently of the Hangar window's selected-item preview. The reviewed native path selects an archetype from system race, with special station overrides, and uses per-ship vertical offsets and parking-seat tables. Godot converts native placement axes/scales and uses deterministic parked-ship identities in cases where the original chooses random fighters or station inventory. That port reconstruction does not provide pixel-accurate camera or material output; resource payloads and mesh IDs are omitted.

The Hangar reports trace UI images through `Image2D` payloads to texture resources and AEI regions. A separate inventory records 129 UI chains. That proves a data relationship for the audited records, not that every region or device branch is visually correct; decoded atlas maps and payloads are excluded. A prior Hangar-shell note was corrected: an ordered item strip belongs to a Java/Reforged ordering and must not be indexed with Android HD item IDs. Android thumbnails use the Android `ImageFactory`/resource-builder/AEI route. Chrome bindings were still open in that report.

Android `ImageFontDrawString` receives integer coordinates, offsets glyph vertices by `y + fontYOffset - 2`, and batches up to 100 glyphs on the shader path. It applies the current engine RGBA; the examined body does not add a shadow, gamma adjustment, alpha change or kerning. The Hangar render call sites set colors for ordinary, muted, affordable, unaffordable and active-blueprint text. Godot's prior generic black text shadow was therefore removed for those source-backed routes. Filtering and final raster snapping remain Godot choices; no same-state Android/Godot pixel match is established.

The Android render audit names ten direct semantic string routes plus four delegated routes. The repeated list title uses `x = listTextX + Layout+0x28 + windowX`, `y = rowY + 2`; the price uses the same X and `rowY + Layout+0x70 / 2 + 1`. In the ordinary 1280×720 branch, those layout fields are 10 and 60. Several members and `listTextX` were not yet typed in the cited report, so the Godot rectangles remained reference-calibrated. A later font pass identified no native font-scale multiplier and a default line height of 32 px for its specific English retina font setup; it fixed port scale/baseline handling but did not prove full pixel parity.

The earlier Godot visual-regression note explicitly describes its region coordinates as reference-calibrated and records that Hangar chrome bindings and original captures for multiple states were missing at that time. A later resource-chain pass resolved relationships for 129 audited UI images, while exact per-device branch selection, several destination rectangles, sampler configuration and same-savegame pixel comparison remained open in the cited snapshots. Treat those reports as dated evidence: resource-chain recovery narrows the uncertainty but does not automatically close the remaining visual checks.

## Identity and cross-version data

A Godot stage catalog used a different logical item numbering scheme from the Android icon namespace. A name-to-native-ID bridge reconciled 206 of 233 ordinary entries; 27 medal/achievement entries were excluded from ordinary cargo and equipment. This is cross-version/name corroboration for the Godot adapter, not proof of a complete Android item table.

A separate PC semantic profile transferred only unique exact English-name matches: 169 matched, 64 unmatched and zero ambiguous in that snapshot. It populated visible semantic fields from PC records while retaining Godot logical IDs and Android icon identity. This is a labeled PC adaptation; it must not be presented as native Android item semantics. All underlying item inventories and resource maps are excluded.

## Blueprint and transaction boundary

The Android `HangarWindow::setSellMode(bool)` body at `0x14bff0` informed a Godot blueprint job model with an item ID, production station, and partial ingredient contributions. The project implements local completion and queues a pending product when the user is at another station. Exact auto-completion cost remains unrecovered; the Godot policy of 200 credits per missing ingredient unit is an adapter. Route availability is incomplete, so an unknown route state does not invent a native rejection. These are port behaviors, not claims about Android runtime execution.

The Android action-routing evidence also shows amount controls call `transaction(false/true)` and that type-1 item purchases queue auto-equip. Exact ownership, market history and full billing flows remain outside the focused evidence. [Trade and cargo](trade-cargo.md) covers station market behavior; [station lifecycle](station-lifecycle.md) covers the parent module routes.

## Runtime evidence and limits

A Godot headless vertical slice exercised station-to-Hangar purchase, mount, launch, docking and return while retaining in-memory credits/loadout. It reached `GOF2 vertical slice runtime: OK`, but used Godot scenes and a synthetic docking trigger. A separate native smoke covered selected `String`, `Array`, `Vector` and vtable paths, not a complete GOF2 ARM32 game entrypoint. The reports also note headless `RID`/`ObjectDB` cleanup warnings. Neither gate proves original visual parity, Android runtime ABI safety, full flight geometry, or real-money purchase behavior.

## Related entries

- [Station module lifecycle and input routing](station-lifecycle.md)
- [Trade and cargo](trade-cargo.md)
- [Localization and GameText](localization.md)
- [Native ABI and runtime limits](native-abi.md)

Merged workspace reports: `gof2_hangar_action_button_routing_20260730.md`, `gof2_hangar_blueprint_station_runtime_20260824_ru.md`, `gof2_hangar_font_gpu_pass_20260723.md`, `gof2_hangar_font_scale_baseline_fix_20260728_ru.md`, `gof2_hangar_godot_native_runtime_20260721_ru.md`, `gof2_hangar_item_card_contract_20260721_ru.md`, `gof2_hangar_item_identity_reconciliation_20260721_ru.md`, `gof2_hangar_native_contract_recovery_20260720_ru.md`, `gof2_hangar_pc_name_matched_semantics_20260722_ru.md`, `gof2_hangar_render_text_routes_20260723.md`, `gof2_hangar_scene_assembly_20260720_ru.md`, `gof2_hangar_ship_cargo_runtime_20260824_ru.md`, `gof2_hangar_ui_image2d_resource_chain_20260722_ru.md`, `gof2_hangar_visual_regression_20260721_ru.md`, `gof2_hangar_visual_shell_20260721_ru.md`, `gof2_listitemwindow_android_hd_godot_pass_20260728.md` and `gof2_executable_vertical_slice_runtime_20260927_ru.md`.
