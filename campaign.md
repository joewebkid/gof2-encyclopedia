**English** · [Русский](ru/campaign.md)

# Campaign progression and mission records

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `Status` and `DialogueWindow`**

Campaign progression is implemented as a large native dispatcher, not a simple incrementing mission number. `Status::nextCampaignMission(bool)` branches through a 162-entry Thumb-2 table for steps 0–161, with a separate out-of-range path. A step may create an ordinary mission, replace the campaign mission, update cargo/equipment/blueprints/visibility, or re-enter an achievement loop. The per-step reports establish selected branches, not yet a unified verified table of every transition.

```mermaid
flowchart TD
 C[Current campaign step] --> T[162-entry ARM branch table]
 T --> B[Step-specific mission and side effects]
 B --> S[Campaign slot and status]
 B --> A[Cargo, equipment, blueprint or visibility]
 S --> D[DialogueWindow briefing/success tables]
 D --> N[Next campaign transition]
```

## Dispatcher and mission ownership

The original dispatcher begins at `0xa9a8c`. Its Thumb-2 branch table is at `0xa9ac6`, with 162 entries for steps 0–161. An out-of-range guard routes values greater than 161 to a separate fallback. Step numbers are dispatch labels and do not always correspond one-to-one with missions visible to the player.

`Status::setCampaignMission(Mission*)` at `0xa9a04` marks the incoming mission as a campaign mission, then deletes the prior slot-zero mission only when it is non-null and is not the shared `Mission::empty` sentinel. `Globals::init` creates this sentinel if it does not exist. This ownership rule prevents replacement from deleting the shared empty mission.

Examples from reviewed ARM branches illustrate the range of effects:

| Campaign step | Confirmed behavior | Evidence scope |
| ---: | --- | --- |
| 0 | Creates `Mission(11,0,78)` and stores it in campaign slot zero. | Original ARM branch plus source-extracted opening-step smoke. |
| 7 | Clears `unsaleable` on equipment/cargo and uses catalog item prices. | Opening transition note; tested at `-O0/-O2`. |
| 9 | Replaces sort-19 ship equipment with catalog item 86 and creates `Mission(11,0,79)`. | ARM instruction order and focused smoke. |
| 87 | Creates ordinary `Mission(11,0,10)` with no cargo or visibility side effects. | Corrected 2026-11-16 branch-table interpretation. |
| 103 | Unlocks blueprint 206, adds item 163 and creates campaign mission 166 with production goods. | ARM branch summary for steps 102–120. |
| 106 | Stores campaign/time state and returns without constructing a mission. | ARM branch summary for steps 102–120. |
| 121 | Removes one cargo item 209 when present, then creates ordinary `Mission(11,0,10)`. | ARM trace for steps 121–161. |
| 128 | Re-enters the achievement loop and checks the next step before dispatch. | ARM trace for steps 121–161. |

These examples are not a complete transition table. The status reports are split across multiple ranges, and some were corrected after an initial linear reading. Branch-table destinations take precedence over interpreting nearby instructions by file order.

## Dialogue tables

`DialogueWindow` uses two 162-entry tables in Android 2.0.16: briefing counts at `0x2037b0` and success counts at `0x203a38`. The original `DialogueWindow::length()` at `0x168044`, `hasBriefingDialogue()` at `0x1671b4`, `hasSuccessDialogue()` at `0x1671d4` and `init()` at `0x166c58` reference these tables.

A source self-check reports all 162 briefing and all 162 success values matched the original ELF. The briefing counts sum to 120 words. The success counts sum to 2,056 words, or 1,028 two-word pages. The later complete success-table report covers the final mission range 124–161 and explicitly says this recovers row data, not every `DialogueWindow` behavior or the whole decompilation.

This encyclopedia describes table structure and verification counts. It does not reproduce the full dialogue text, portrait assets or extracted game resources.

## What remains to reconcile

The public source register tracks individual transition and dialogue notes, but the campaign still needs a complete source-by-source reconciliation of all 162 dispatch entries, achievement loop behavior, mission ownership, side effects and dialogue availability. The large dispatcher remains substantially incomplete according to the cited opening-step report, and an actual campaign playthrough was not verified there.

| Area | Current status |
| --- | --- |
| Branch-table size and bounds | Source-backed for Android 2.0.16. |
| Selected transition steps | Multiple focused ARM reports and source-extracted tests. |
| All 162 transitions in one reviewed catalog | Not yet reconciled. |
| Dialogue row counts | All 162 entries per table checked against the original ELF. |
| Full story text and runtime presentation | Not reproduced or fully verified here. |
| Complete native campaign playthrough | Not established by these reports. |

## Related entries

- [Save files and integrity envelope](save-files.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Flight HUD and ship control](flight-hud.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`STATUS_CAMPAIGN_OPENING_STEPS_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_SENTINEL_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_STEP_87_ARM_2026-11-15.md`, `STATUS_CAMPAIGN_STEPS_91_101_ARM_2026-11-16.md`, `STATUS_CAMPAIGN_STEPS_102_120_ARM_2026-11-16.md`, `STATUS_CAMPAIGN_STEPS_121_161_ARM_2026-11-16.md`, `DIALOGUEWINDOW_CAMPAIGN_COUNTS_ARM_2026-11-01.md`, and `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_COMPLETE_ARM_2026-11-01.md`.
