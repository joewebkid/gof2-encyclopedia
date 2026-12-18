**English** · [Русский](ru/medals.md)

# Medal awards and achievement state

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Source-level flow, runtime not established**

The medal path spans achievement thresholds, `ModStation` award checks, a temporary medal list and two different user-interface surfaces. The recovered evidence fixes selected data types, addresses and call contracts. It does not prove that medal notifications, credits or selection work end to end in a running game.

```mermaid
flowchart LR
  P[Player and Status counters] --> C[Achievements::checkForNewMedal]
  V[45 × 3 threshold table] --> C
  C --> M[ModStation::checkMedals]
  M --> R[Credit reward by medal stage]
  M --> L[ModStation medalArray]
  L --> S[StatusWindow grid and requirement hints]
  L --> W[ChoiceWindow medal result]
```

## Threshold evaluation

`Achievements::getValue(int,int)` at Android ARM `0x157018–0x157034` reads a signed 32-bit value from a 45-by-3 table using `table + index × 12 + (tier − 1) × 4`. The 135 entries occupy 540 bytes and include sentinel and threshold values. All entries were compared in order with the original ELF and restored in the recovered source. The table contents are omitted as game data. The accessor has no observed index or tier bounds check.

`Achievements::checkForNewMedal(PlayerEgo*)` uses an ARM branch table for medal IDs 1–44; ID 0 has no case. It compares current `Status` counters and selected equipment, blueprint and player conditions with tier values. The observed comparison operators vary (`>=`, `<=`, and strict `>`); some paths aggregate bytes or use elapsed time. The full condition table and private/raw offsets are not reproduced here. `initCheckEquipmentAndWeapons()` supplies a separate prerequisite path. The current verification checkout contains the recovered switch and consumes the restored shared value table. The body remains nonexact against the original ARM and no integrated medal-state runtime fixture was found, so semantic completeness and live detection are not claimed. Historical shape metrics describe earlier checkpoints.

## ModStation award state and credit path

`ModStation::checkMedals()` at `0x0d8b1c–0x0d8cf0` reads shared `Globals::status` and `Globals::achievements`. Its reward amount comes from a four-entry table indexed by medal stage, with values `0, 5000, 2500, 1000`; no range guard was observed. The same table supplies the displayed reward in `ChoiceWindow::draw`. Malformed stage values are not claimed safe.

The medal list field is `Array<int*>*` at `ModStation +0xbc`, backed by a 12-byte allocation and `Array<int*>` construction. The recovered C++ uses that type directly, and a 32-bit offset assertion preserves the ARM layout. `ModStation::addAchievement(int,int)` also updates the three-element current-achievement array shared with the Android JNI path. One original call occurs while `r0` still contains integer result `1`; the observed callee does not read `this`. The source uses the real station receiver, preserving the ARM call sequence without claiming the original value was an intended valid object pointer.

These are source/ABI findings. The medal-array lifetime and cleanup were not established by the type correction. Neither award notifications nor credit changes were exercised in an integrated game session.

## User-interface handoff

The list and requirement text are described in [StatusWindow](status-window.md). The result dialog, reward presentation and its data dependencies are described in [ChoiceWindow](choice-window.md). Campaign-step mission thresholds and their evidence boundary are summarized in [Campaign](campaign.md). These UI methods were tested only in bounded host fixtures with fixture services; original text assets, actual touch selection, ARM32 rendering and device behavior remain unverified.

## Related entries

- [Status records and wanted movement](status.md)
- [Campaign achievement thresholds](campaign.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`ACHIEVEMENTS_CHECK_ARM_2026-10-04.md`, `ACHIEVEMENTS_CTOR_FLAGS_ARM_2026-10-04.md`, `ACHIEVEMENTS_VALUE_TABLE_ARM_2026-10-04.md`, `MODSTATION_MEDAL_REWARDS_ARM_2026-10-04.md` and `MODSTATION_MEDAL_ARRAY_ABI_ARM_2026-10-04.md`. The related `StatusWindow` and `ChoiceWindow` reports are listed in their respective entries.
