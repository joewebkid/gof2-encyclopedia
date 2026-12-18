**English** · [Русский](ru/trade-cargo.md)

# Cargo, trade and station offers

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Inventory and economy paths**

Cargo and station purchases connect several subsystems: `Ship` owns cargo entries, `Item` combines compatible stacks, `Status` calculates local prices, and `SpaceLounge` formats and confirms offers. The recovered notes establish selected method contracts. They do not establish a complete economy balance or verify every purchase action in live gameplay.

```mermaid
flowchart LR
 I[Item catalog and station systems] --> P[Status::calcCargoPrices]
 P --> O[SpaceLounge offer and affordability]
 O --> C[Confirm offer]
 C --> A[Ship::addCargo]
 A --> M[Combine stacks and update capacity]
```

## Cargo ownership and stack combination

Android ARM `Ship::addCargo(Item*)` at `0x174faa` creates a one-element array and hands it to the array overload at `0x174fe8`. The array overload combines new entries with existing cargo before calling `setCargo`.

The earlier reconstruction called `setCargo` directly from the single-item overload and could replace the existing hold. A production-method host smoke verified that adding ore retains a previously added core, repeated ore combines by item ID, and load/free-space values update. This was an extracted host test, not a live save or device cargo run.

## Cargo prices

`Status::calcCargoPrices` at `0xaca10` obtains the source and upper-price systems through `Item::getMinPriceSystem()` and `Item::getMaxPriceSystem()`, and the current system through `Station::getSystem()`. It seeds a per-station random generator with the station index. After calculating the item price, it applies `Globals::globalPriceRaise` as a percentage when nonzero.

The earlier reconstruction used item and station IDs where system IDs were required, and dereferenced a null pointer for the global modifier. The recovered calls and symbol address `0x2182e8` are documented. The producer of nonzero `globalPriceRaise` remains unresolved. The report says actual prices have not been compared against a live original game or representative captured price fixture.

## Station offer confirmation and shortfall

For accepted offers 2, 3, 4, 8, 9 and 10, the original reads an option byte at `Globals::options+0x38`. It doubles prices for offers 8–10 when that byte is zero, then compares the price with the player's credits. The price branch is source-backed, while the reason behind the policy is unknown.

When the player cannot afford the offer, the shortfall is converted to an integer, inserted into game text 203 at placeholder `#C`, and shown in a `ChoiceWindow` without buttons. The cited method records `choiceVisible`. For affordable offers 2 and 9, the confirmation message begins with game text 868 and replaces `#Q`, `#P` and `#C` with quantity, item name and formatted price. Other affordable confirmation actions remain incomplete in the report. Purchase behavior was not verified at runtime.

For the blueprint offer, `SpaceLounge::OnTouchEnd` resolves the selected blueprint index through `Agent`, obtains the catalog item name and formats the agent sale price. For the system offer, it resolves the selected system through `Globals::galaxy`, formats the system name and applies the same credit-price substitution. Both paths reach the common `ChoiceWindow::set(message, true)` tail and set the chat-active state. The original text/resource IDs and catalog values are omitted; the purchase path remains only partially recovered and was not tested in live gameplay.

`Station::getPirateStationIndex`, `getHiddenBlueprintIndex`, `stationHasPirateBase` and `stationHasHiddenBlueprint` consult two static station-ID tables in the Android build. The lookup methods are source-backed, but the ID values are intentionally excluded as game data. End-to-end discovery and persisted unlock state remain unverified.

## Evidence and remaining work

| Area | Confirmed | Not established |
| --- | --- | --- |
| Cargo addition | ARM call target and stack-combining host behavior. | Full gameplay inventory lifecycle. |
| Price inputs | Source/maximum/local system getters and optional global percentage. | Producer of modifier and actual live price equivalence. |
| Offer affordability | Option-dependent doubling and shortfall formatting. | Why the pricing option exists and full behavior of every offer. |
| Item confirmation | Offer 2/9 formatting path and common chat state. | Other affordable offer actions and live purchase behavior. |

## Related entries

- [Campaign progression](campaign.md)
- [Save files](save-files.md)
- [Flight HUD](flight-hud.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`SHIP_ADD_CARGO_HANDOFF_ARM_2026-10-14.md`, `STATUS_CARGO_PRICE_SOURCES_ARM_2026-11-03.md`, `SPACELOUNGE_TRADE_SHORTFALL_ARM_2026-11-02.md`, `SPACELOUNGE_TRADE_ITEM_CONFIRM_ARM_2026-11-02.md`, `SPACELOUNGE_BLUEPRINT_SYSTEM_CONFIRM_ARM_2026-11-02.md` and `MODSTATION_TYPE0_14_CARGO_ARM_2026-11-03.md`. `STATION_BLUEPRINT_PIRATE_TABLES_ARM_2026-10-11.md` was reviewed; station ID tables are excluded as game data.
