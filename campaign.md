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

## Achievement evaluation and threshold-table contract

`Achievements::getValue(int,int)` at Android ARM `0x157018–0x157034` reads a signed 32-bit value from a 45-by-3 table. Its address calculation is `table + index × 12 + (tier − 1) × 4`. The Android binary stores 135 values (540 bytes); the actual thresholds and sentinels are game data and are not reproduced here. The method has no observed index or tier bounds check.

The constructor at `0x1568d0–0x1568f2` allocates two 180-byte medal arrays and clears consecutive flag bytes at object offsets `+0x20`, `+0x21` and `+0x22`. The flags represent the all-medals, all-gold-medals and all-supernova-medals states in the reviewed reconstruction; `gotAllGoldMedals()` is consumed by mission generation and the missions window.

`Achievements::checkForNewMedal(PlayerEgo*)` uses an ARM branch table for medal IDs 1–44; ID 0 has no case. It compares current `Status` counters and equipment/blueprint/player conditions with the tier values returned by `getValue`. Comparisons include both inclusive (`>=`, `<=`) and strict (`>`) branches; some conditions aggregate bytes or use elapsed time. The raw report deliberately leaves many `Status` offsets without game-facing names, so they remain offsets here rather than guessed labels. The helper `initCheckEquipmentAndWeapons()` supplies a separate equipment/weapon prerequisite path.

| Contract | Evidence | Limitation |
| --- | --- | --- |
| Three tier values per medal ID, signed 32-bit lookup | `getValue` ARM body and original read-only table size | Threshold contents are not published; callers' full index range is not proven. |
| Medal cases 1–44 and first qualifying tier selection | `checkForNewMedal` ARM branch-table trace | No integrated runtime/save fixture exercised all 45 paths. |
| Constructor flag initialization at `+0x20..+0x22` | Original constructor stores and focused ARM comparison | Does not establish every consumer or persistence transition. |

The three 2026-10-04 reports disagree about the state of `checkForNewMedal` at their respective checkpoints: one describes a recovered body, while the value-table report still describes the body and its requirement table as stubs. The notes do not establish which snapshot is authoritative for the current checkout, so this article records the Android method contract without claiming a unified current implementation or runtime result. Function-shape metrics and local build totals are not treated as game behavior.

Merged sources: `ACHIEVEMENTS_CHECK_ARM_2026-10-04.md`, `ACHIEVEMENTS_CTOR_FLAGS_ARM_2026-10-04.md` and `ACHIEVEMENTS_VALUE_TABLE_ARM_2026-10-04.md`. The threshold table itself and local verifier reports are excluded.

## Blueprint state and ownership

The Android ARM `BluePrint` methods add several precise object contracts to the campaign state:

| Method | Android ARM address | Observed contract | Limit |
| --- | ---: | --- | --- |
| `BluePrint::~BluePrint` | `0x176fdc` | Releases the owned `Array<int>` payload before deleting the array object, clears the field, then destroys `stationName`. | Static lifetime path; native gameplay was not exercised. |
| `BluePrint::addItem()` | `0x177008` | On the local-station branch, calls `Status::getStation()` once for the index comparison and again before reading the station name. | The implication of a station change between calls is untested. |
| `BluePrint::isUnlocked()` | `0x17735a` | Returns the unsigned byte at `BluePrint +0x08` directly as an integer. | The name alone does not establish the byte's truth polarity; callers and naming remain potentially confusing. |
| `BluePrint::getStationName()` | `0x177348` | Returns through `String(const String&, false)` on the observed ARM path. | The ordinary copy result matches, but the call ABI differs. |

The separate `lock` and `unlock` methods store `1` at `+0x08`; that store is confirmed, but the reviewed notes do not resolve whether other code treats the byte as a lock flag or an unlock result. Do not normalize the byte to `bool` or infer polarity solely from `isUnlocked`'s name. The destructor explicitly releases the array contents; a plain object delete would omit that ownership step.

Merged sources: `BLUEPRINT_ADDITEM_STATION_RELOAD_ARM_2026-10-02.md`, `BLUEPRINT_DESTRUCTOR_ARM_2026-10-02.md`, `BLUEPRINT_ISUNLOCKED_ARM_2026-10-02.md` and `BLUEPRINT_STATION_NAME_COPY_ARM_2026-10-02.md`. Build/source-shape reports and unrelated station/item tables are not reproduced.

## Dialogue tables

`DialogueWindow` uses two 162-entry tables in Android 2.0.16: briefing counts at `0x2037b0` and success counts at `0x203a38`. The original `DialogueWindow::length()` at `0x168044`, `hasBriefingDialogue()` at `0x1671b4`, `hasSuccessDialogue()` at `0x1671d4` and `init()` at `0x166c58` reference these tables.

For a selected page, both paths index a portrait/text pair as `offsets[campaignMission] + page * 2`; the briefing pair table starts at `0x203cc0`, and the success pair table at `0x203ea0`. The success counts sum to 2,056 words, or 1,028 pages; the briefing pair data has 120 words, or 60 pages. These are row/offset counts only—the word values and full dialogue payload are omitted. Portrait pointer slot zero references `.bss`, so its initial image descriptor does not establish its runtime state.

A source self-check reports all 162 briefing and all 162 success values matched the original ELF. The briefing counts sum to 120 words. The success counts sum to 2,056 words, or 1,028 two-word pages. The later complete success-table report covers the final mission range 124–161 and explicitly says this recovers row data, not every `DialogueWindow` behavior or the whole decompilation.

This encyclopedia describes table structure and verification counts. It does not reproduce the full dialogue text, portrait assets or extracted game resources.

## Dialogue rendering and page advance

The Android ARM `DialogueWindow::loadContent()` entry is `0x1671f4`. In a non-campaign mission-type-12 failure branch, the body substitutes `Level::killCountB` at `Level +0x24` into `#Q1`, then `Level::killCountA` at `+0x20` into `#Q2`; it bypasses ordinary random text selection. The underlying text/resource ID is omitted.

For campaign dialogue kinds other than 0 and 1, the native path uses a dedicated narration portrait, composes the body from shared text fragments, conditionally inserts an extra fragment for campaign missions 38, 40 and 41, and sets the dialogue sound-selection text ID to `-1`. The indices and text payloads are not reproduced. On a selected subset of briefing entries, `loadContent()` calls `Globals::replaceKeyBindingTokens`; the inspected helper returns a copy of the input, while `Globals::getKeyActionName()` returns an empty string. Therefore these call sites do not establish visible key-name substitution.

`DialogueWindow::update(int)` at `0x167f94` reads the saved auto-advance option byte `Globals::options[0x0e]`. The enabled path checks `Globals::sound` through `FModSound::getPlayingProgress` and `isPlaying` before advancing a page. The native method body confirms the option and audio gates; live voice playback and timing remain unverified.

On the generic campaign-success path, the selector uses German text only when the language is German and an agent exists. It appends two newlines followed by either a story-agent station-name fragment or the ordinary generic suffix; special mission-type branches are handled separately. Text IDs and strings are not reproduced.

Several selected success pages have additional source-backed branches: one stops the current music event and starts two events in a fixed order; another checks `Mission::getStatusValue() == 1`, subtracts 2 from the selected text ID and reloads the body before sound lookup. A localized special case can use a zero portrait/name while retaining the body and sound selection. Selected special text paths call the key-token helper, which currently returns its input unchanged. The relevant ARM branch ranges are `0x167522`–`0x16754a`, `0x1677b0`–`0x1677c2`, `0x1677dc`–`0x1677f6` and `0x167b0e`–`0x167b1c`; text/event identifiers and portrait payloads are omitted.

| Behavior | Source-backed detail | Limit |
| --- | --- | --- |
| Failure quantities | `#Q1 ← killCountB`, then `#Q2 ← killCountA` | Live UI rendering and actual mission values not exercised. |
| Campaign narration | Shared-fragment composition; optional branch for missions 38, 40 and 41; sound lookup disabled with `-1` | Text and portrait payloads are omitted; rendering and voice are unverified. |
| Generic campaign success | Language/agent gate, then station-name or generic suffix appended after a blank-line separator | Exact text payload and presentation are omitted. |
| Special success branches | Ordered music/event calls; status gate may apply `textId -= 2` and reload body; selected helper paths are identity copies | Event/text IDs are omitted; live audio and localization are unverified. |
| Automatic page advance | Option byte `+0x0e` and sound-progress/is-playing checks | No live audio/touch timing test. |
| Key-binding token helper | Current helper returns a string copy; key-action-name helper is empty | No visible substitution is established by these calls. |

Merged sources: `DIALOGUEWINDOW_AUTO_ADVANCE_ARM_2026-10-31.md`, `DIALOGUEWINDOW_CAMPAIGN_BINDING_CALL_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_NARRATION_ARM_2026-11-01.md` and `DIALOGUEWINDOW_FAILURE_QUANTITY_ARM_2026-11-01.md`.

## Ordinary and mission-specific dialogue paths

`DialogueWindow(String*, String*, int*)` at `0x166fa0`, `init()` at `0x166c58` and `draw()` at `0x168198` use shared `Globals` owners for layout, game text, image factory and canvas. Initialization also reads the briefing/success count tables; drawing uses the global dialogue/choice visibility state and the original six-argument `Layout::drawBox` route. Live rendering remains unverified.

For ordinary non-German dialogue, kinds 0, 1 and 2 each choose from their own five-entry table through `Globals::rnd`; the selected text also feeds sound lookup. The German picker at `0x1680e0` chooses one of two variants: the male offset is `base + race * 8 + variant * 4`, while the female offset is `base + 72 + variant * 4`. The observed clamped race value can read across the apparent segment boundary; design intent is unknown. The actual table values are game text IDs and are omitted.

| Branch | Confirmed selection/format behavior | Boundary |
| --- | --- | --- |
| Intro mission types 12 and 7 | Fixed text selection precedes the generic random branch and bypasses the special-station override. | Text identifiers omitted. |
| Special-station dialogue | A station-specific route selects one of two portrait/text pair tables according to `Globals::status +0x114`; it bypasses generic random selection. | Pair contents, station identifiers and portrait assets omitted. |
| Non-campaign station success | Mission types 3 and 5 use the target station name; after standing is awarded, a successful-station override can replace the body. | Text and station identifiers omitted. |
| Type-12 success | Story-agent suffix includes the target station name; `#Q1` receives `killCountB`, then `#Q2` receives `killCountA`. | Text payload and actual counts not exercised. |
| Type-183 success | Selects one of five ordinary choices, appends a blank-line separator, a label and `killCountB`; selected text remains the sound-lookup key. | Text IDs/strings and visible output omitted. |
| Non-campaign type-12 failure for campaign mission 42 | Uses the campaign-failure presentation path; portrait selection also chooses between standard and alien font handles. | Font asset contents and body text omitted. |

`loadContent()` also selects the font handle from the active portrait class before passing the text to `ScrollTouchWindow::setText`. These branches are Android ARM source findings; the live text, portrait, font and sound presentation has not been validated.

Merged sources: `DIALOGUEWINDOW_DRAW_CTOR_GLOBALS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_GENERIC_TEXT_IDS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_GERMAN_TEXT_ARM_2026-11-01.md`, `DIALOGUEWINDOW_INIT_GLOBALS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_INTRO_MISSION_TYPES_ARM_2026-11-01.md`, `DIALOGUEWINDOW_LOAD_GLOBALS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_LOADCONTENT_FONT_CAMPAIGN42_ARM_2026-11-01.md`, `DIALOGUEWINDOW_SPECIAL_STATION_ARM_2026-11-01.md`, `DIALOGUEWINDOW_SUCCESS_STATION_ARM_2026-11-01.md`, `DIALOGUEWINDOW_SUCCESS_TYPE12_ARM_2026-11-01.md` and `DIALOGUEWINDOW_SUCCESS_TYPE183_ARM_2026-11-01.md`.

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

`STATUS_CAMPAIGN_OPENING_STEPS_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_SENTINEL_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_STEP_87_ARM_2026-11-15.md`, `STATUS_CAMPAIGN_STEPS_91_101_ARM_2026-11-16.md`, `STATUS_CAMPAIGN_STEPS_102_120_ARM_2026-11-16.md`, `STATUS_CAMPAIGN_STEPS_121_161_ARM_2026-11-16.md`, `DIALOGUEWINDOW_CAMPAIGN_COUNTS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_COMPLETE_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_BRIEFING_ROWS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSION1_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS2TO7_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS8TO13_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS14TO23_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS24TO33_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS34TO53_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS54TO63_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS64TO83_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS84TO103_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS104TO113_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS114TO123_ARM_2026-11-01.md` and `DIALOGUEWINDOW_GENERIC_SUCCESS_SUFFIX_ARM_2026-11-01.md`.
