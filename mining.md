**English** · [Русский](ru/mining.md)

# Asteroid mining and result handoff

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · MiningGame and PlayerEgo**

Mining consists of a layer mini-game and a result handoff back to the ship. `MiningGame` tracks drill motion, ore, layer membership and win/loss state. `PlayerEgo::stopMining()` then converts the result into cargo and status updates, restores the ship and ends the session. These method contracts are recovered from Android ARM and checked with isolated host fixtures. No complete interactive ARM32 mining session is established by the cited reports.

```mermaid
flowchart TD
 S[MiningGame session] --> L[Check layer membership]
 L -->|inside| U[Update drill, ore and progress]
 L -->|outside| X[Loss timer]
 U -->|core layer goal| W[Set completion byte]
 X -->|timeout| F[Failure state]
 W --> H[PlayerEgo::stopMining]
 F --> H
 H --> C[Grant capped core and ore cargo]
 C --> R[Restore ship, undock and audio]
```

## Layers and movement

The exported Android `MiningGame::LAYER_SPEEDS` table at `0x215d48` contains seven float values: `5, 8, 12, 17, 23, 30, 38`. `MiningGame::update(int)` at `0x11ec00` uses the layer speed and updates ore/progress and sound state. Successful completion writes one byte at `Status+0x128`.

`MiningGame::isInCurrentLayer()` at `0x11f0a0` computes squared distance from the mining center, selects a diameter from the 7×7 `LAYER_DIAMETERS` table exported at `0x215d64`, scales the radius with `Layout+0xe8`, and compares against half the integer diameter. The table contains 49 32-bit values. The reported host fixture checked table boundaries, distance thresholds and multiple scale values.

## Win and loss outcomes

The outside-layer branch caps the loss timer at 2500, clears ore and `Status+0x124`, sets a loss byte, then returns zero. The report's host fixture checks the 2500/2501 boundary. A completed layer increments `Status+0x124` when the medal is not already owned, emits HUD events at qualifying 10% thresholds beginning at 30%, and sets only the byte at `Status+0x128` when the goal is reached.

The `MiningGame` destructor destroys and deallocates its drill `Sprite` and nulls the pointer. The cited report does not prove ownership of the three `MarqueeImage` objects made by the constructor.

## Ore/core cargo handoff

`PlayerEgo::stopMining()` at `0xa17b4` reads the asteroid item ID and the session's ore amount. A failed hardcore run halves the ore. Grants are capped by current ship free space. For core runs, the core item is added first, status and discovery fields are updated, and ore is capped again to remaining capacity. Positive ore is then granted and its status/discovery fields are updated. The special mapping from item 217 to core 218 skips both discovery arrays.

The method emits different full-hold HUD events depending on whether the ship was already full before collection or became full during collection. Its terminal path restores exhaust, clears the low byte at asteroid offset `+0x4c`, resets player hitpoints, decrements `Status+0xd8`, deletes the mining session, undocks and restores audio.

A production-method host fixture checked ordinary ore, core plus ore under a capacity cap, core filling the last slot, hardcore failed-run halving, a hold already full, and the 217/218 special case. Dependencies were doubled, so this is not a full gameplay runtime test.

## Asteroid loot boundary

A separate Android-shaped `PlayerAsteroid::update` trace reports a two-word loot record before crate creation. The item ID uses a quality-7 remap (`0xd9` to `0xda`, otherwise `item + 0xb`). Quantity is one for quality 7, otherwise `AERandom::nextInt(..., 3) + 1`. The crate type depends on whether the asteroid index is `0xa4`. The exact native crate pickup endpoint and its distance/touch/tractor condition remain unresolved in that workspace note. Its Godot cargo bridge and one-good/one-unit policy are remake implementation details, not original-game rules.

## Evidence boundaries

| Area | Evidence | Limitation |
| --- | --- | --- |
| Layer speed and membership | Original ARM tables and method bodies; extracted host boundary tests. | Constructor and `render2D` dependencies had separate unresolved work in earlier checkpoints. |
| Win/loss state | ARM branch analysis and source-extracted host checks. | Not a full session with live input and collision. |
| Cargo/status result | ARM plus production-method host fixture over six cases. | Dependent methods are doubled; no live Android session. |
| Overall mini-game flow | Method-level assembly and separate focused tests. | Full interactive ARM32/device behavior remains unverified. |

## Related entries

- [Trade and cargo](trade-cargo.md)
- [Flight HUD and ship control](flight-hud.md)
- [Campaign progression](campaign.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`MINING_UPDATE_ARM_2026-10-14.md`, `MINING_LAYER_MEMBERSHIP_ARM_2026-10-14.md`, `MINING_OUTCOMES_TEARDOWN_ARM_2026-10-14.md`, and `PLAYER_EGO_STOP_MINING_ARM_2026-10-14.md`.
