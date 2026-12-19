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

## Generic station item market

Android ARM `Generator::getItemBuyList` at `0x95428` returns a generated item array for ordinary stations after an early-campaign special case. It walks the item catalog and applies station, campaign, technology and item-attribute gates, followed by random gates and distance-dependent quantities. This describes the observed selection stages, not an exact item set or a recovered stochastic distribution.

A bounded host fixture called the production method using catalog-backed station data and a real `AERandom`. It checked stable properties: a nonempty result, catalog-order IDs, distinct clones, positive amounts, preserved catalog prices, and no mutation of the station's startup stock. A separate departure call produced a nonempty market at another catalog-backed station. The fixture used a clock-seeded RNG, so exact output is not stable; it does not establish the original distribution, every station type, full ownership behavior, `Level::init` or native-device runtime. Catalog payload and per-station inventory are excluded.

## Agent mod-offer price percentage

`Agent::getModPricePercentage` at Android ARM `0x177738` uses a four-word table when `sellModIndex` is 0–3 and returns `40` for other indexes. The original table values are `20, 30, 40, 20`; the recovered source restores these words. An earlier all-zero table would make the corresponding offer percentages zero. This is a data-table recovery: instruction-level linked-exact comparison alone could not establish the table contents. The ELF words and generated ARM object's 16-byte constant were checked against one another. Live offers for all four indexes, and whether every agent record supplies only those indexes, remain unverified.

## Station offer confirmation and shortfall

For accepted offers 2, 3, 4, 8, 9 and 10, the original reads an option byte at `Globals::options+0x38`. It doubles prices for offers 8–10 when that byte is zero, then compares the price with the player's credits. The price branch is source-backed, while the reason behind the policy is unknown.

When the player cannot afford the offer, the shortfall is converted to an integer, inserted into game text 203 at placeholder `#C`, and shown in a `ChoiceWindow` without buttons. The cited method records `choiceVisible`. For affordable offers 2 and 9, the confirmation message begins with game text 868 and replaces `#Q`, `#P` and `#C` with quantity, item name and formatted price. Other affordable confirmation actions remain incomplete in the report. Purchase behavior was not verified at runtime.

For the blueprint offer, `SpaceLounge::OnTouchEnd` resolves the selected blueprint index through `Agent`, obtains the catalog item name and formats the agent sale price. For the system offer, it resolves the selected system through `Globals::galaxy`, formats the system name and applies the same credit-price substitution. Both paths reach the common `ChoiceWindow::set(message, true)` tail and set the chat-active state. The original text/resource IDs and catalog values are omitted; the purchase path remains only partially recovered and was not tested in live gameplay.

`Station::getPirateStationIndex`, `getHiddenBlueprintIndex`, `stationHasPirateBase` and `stationHasHiddenBlueprint` consult two static station-ID tables in the Android build. The lookup methods are source-backed, but the ID values are intentionally excluded as game data. End-to-end discovery and persisted unlock state remain unverified.

## Mission cargo, rewards and pending deliveries

`ModStation::OnTouchEnd(int,int,void*)` at `0xd7600` has separate non-campaign cargo branches. Type 8 removes the mission's production-good index and amount through `Ship::removeCargo(int,int)` before refreshing the hangar. Type 11 clears passenger count; for a non-campaign mission it adds the production-good amount to the status word at `Status +0xb8`, then removes the first unsaleable cargo item whose index is `0x74` or `0x75`. Type 0 also removes the first unsaleable item with index `0x74` or `0x75`, then adds the production-good amount to `Status +0x9c` even when the cargo pointer is null or no item matches. Type 14 instead removes the first item with index `0x73` without checking its unsaleable flag, and does not update that status word. The type-0/14 handling is skipped for mission types 3, 5 and 11; all described removals pass the actual `Item*` to `Ship::removeCargo(Item*)`.

The shared non-campaign reward continuation increments `Status::missionCount`, obtains reward and bonus, and displays their sum. The ARM comparison with `1,000,001` is unsigned. A sum below the threshold is credited directly. At or above it, campaign steps 55–61 select these amounts in order: `200000, 6666, 6666, 100000, 6666, 6666, 50000`; other steps use `6666`. The selected amount is passed to `Status::changeCredits`, after which the mission is removed, the dialogue pointer at `ModStation +0x9c` is cleared, an existing SpaceLounge is refreshed, the dialogue flag at `+0x69` is cleared and hints are checked. The threshold branch and values come from the original ARM trace; actual reward presentation and credit changes were not exercised in-game.

`Status::getPendingProducts()` at `0x0a8fd2` returns the pending-product array stored at `Status +0x1c`. `ModStation::checkPendingProducts()` at `0x0daabc` processes entries for the current station. A special campaign-step `0x92` / blueprint `0xd2` case deletes the matching product without showing a delivery notice. Otherwise it creates an item from the catalog template named by the blueprint index and pending quantity, adds it to ship cargo, deletes the completed pending product, clears its array slot and raises the station notice byte at `+0x63`; the accumulated notice is displayed through the `ChoiceWindow` at `+0x70`. The message text and resource IDs are omitted. No live delivery or cargo-ownership test was made.

Purchase-result handling in `ModStation::OnUpdate` at `0x000d9c78` reads distinct fields from `GameData`: byte `+0x42` triggers and clears a notice; byte `+0x41` gates successful purchase processing; pointer `+0x58` must refer to a nonzero first integer; and code `+0x48` must be in 50–54 for the credit-result path. Product lookup uses the separate list at `+0x54`, while a distinct `Array<int>` at `+0x60` supplies the amount. The amount is applied through `Status::changeCredits`, followed by autosave, notice handling, clearing `+0x41` and hiding the hangar message. The Android producer/owner of these arrays and pointer is unresolved, the lookup index has no observed bounds check, and no end-to-end billing or purchase-result smoke was run. Store product identifiers and full message payloads are omitted.

## Evidence and remaining work

| Area | Confirmed | Not established |
| --- | --- | --- |
| Cargo addition | ARM call target and stack-combining host behavior. | Full gameplay inventory lifecycle. |
| Price inputs | Source/maximum/local system getters and optional global percentage. | Producer of modifier and actual live price equivalence. |
| Offer affordability | Option-dependent doubling and shortfall formatting. | Why the pricing option exists and full behavior of every offer. |
| Item confirmation | Offer 2/9 formatting path and common chat state. | Other affordable offer actions and live purchase behavior. |
| Mission cargo/rewards | Type-specific cargo conditions, unsigned reward threshold and campaign override values. | In-game reward/credit result and remaining mission continuations. |
| Pending deliveries and purchase callbacks | Array ownership path, delivery flow and separate purchase data fields. | Live delivery, Android producer of purchase data and end-to-end billing. |

## Related entries

- [Campaign progression](campaign.md)
- [Save files](save-files.md)
- [Flight HUD](flight-hud.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`SHIP_ADD_CARGO_HANDOFF_ARM_2026-10-14.md`, `STATUS_CARGO_PRICE_SOURCES_ARM_2026-11-03.md`, `SPACELOUNGE_TRADE_SHORTFALL_ARM_2026-11-02.md`, `SPACELOUNGE_TRADE_ITEM_CONFIRM_ARM_2026-11-02.md`, `SPACELOUNGE_BLUEPRINT_SYSTEM_CONFIRM_ARM_2026-11-02.md`, `MODSTATION_TYPE0_14_CARGO_ARM_2026-11-03.md`, `MODSTATION_TYPE11_PASSENGER_CARGO_ARM_2026-11-03.md`, `MODSTATION_NONCAMPAIGN_REWARD_ARM_2026-11-03.md`, `MODSTATION_PENDING_PRODUCTS_ARM_2026-10-05.md`, `MODSTATION_PURCHASE_RESULT_ARM_NATIVE_2026-10-11.md` and `GENERATOR_GENERIC_MARKET_ASSET_HOST_2026-10-17.md`. `STATION_BLUEPRINT_PIRATE_TABLES_ARM_2026-10-11.md` was reviewed; station ID tables are excluded as game data.
