**English** · [Русский](ru/campaign.md)

# Campaign progression and mission records

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `Status` and `DialogueWindow`**

Campaign progression is implemented as a large native dispatcher, not a simple incrementing mission number. `Status::nextCampaignMission(bool)` branches through a 162-entry Thumb-2 table for steps 0–161, with a separate out-of-range path. A step may create an ordinary mission, replace the campaign mission, update cargo/equipment/blueprints/visibility, or re-enter an achievement loop. Selected corrected branches are consolidated below; this is not yet a complete audited table of all 162 transitions.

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

`Agent::setMissionString(AbyssEngine::String)` at Android ARM `0x177684` constructs a temporary with `String(src, false)`, assigns that temporary to the member at `Agent +0x6c`, and destroys the temporary. This explicit copy path restores the observed call sequence. For non-null input, direct assignment and the constructor path both deep-copy. For a null-backed `String`, however, direct assignment leaves the prior member untouched while the observed temporary construction calls `Set(nullptr)` and yields an empty string. Whether that null input reaches this setter during ordinary gameplay is unproven; string copy/assignment helpers and full runtime exception behavior were outside the reported scope.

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

## Reconciled transition effects (selected steps 10–90)

The Android 2.0.16 reports below compare `Status::nextCampaignMission(bool)` at `0xa9a8c` with the original ARM branch table. They show that a transition is often more than a `(type, amount, station)` tuple: it can place a mission in the campaign slot, mutate an existing mission, or change ship, cargo, blueprint, station stock, visibility, credits, and route state. “Campaign” below means the `setCampaignMission` path; “ordinary” means the separate ordinary mission insertion path. Unnamed `Status` fields remain offsets because their wider meaning is not established by these branches.

| Step(s) | Confirmed original behavior | Evidence boundary |
| ---: | --- | --- |
| 10–16 | All seven missions use the campaign slot: `(11,0,76)`, `(11,0,79)`, `(150,0,0)`, `(4,0,79)`, `(11,0,98)`, `(4,0,98)`, `(11,0,98)`. Step 12 sets status to `missionCount + 1` and hides the new mission. | Original ARM trace; later live progression not exercised. |
| 17–20 | All use the campaign slot. Step 17 sets the current ship race to 0; tuples are `(156,0,56)`, `(156,0,55)`, `(189,0,55)`, `(4,0,55)`. Step 19 sets the created mission status to 6. | Original ARM trace; race/status meanings beyond these writes are not inferred. |
| 21–23 | Campaign missions `(11,0,55)`, `(11,20000,10)`, `(4,0,48)`. Step 22 sets system-visibility byte 6; step 23 writes `9` and `48` to `Status +0x7c/+0x80`. | The paired fields remain offset-named. |
| 24–26 | Campaign missions `(156,0,-1)`, `(4,0,48)`, `(11,0,10)`. Step 24 marks the first cargo item with index `0x83` unsaleable; step 25 writes `-1` to `Status +0x7c/+0x80`. | First matching cargo item only; field semantics unknown. |
| 27–29 | Campaign missions `(4,0,91)`, `(4,0,-1)`, `(156,0,91)`. Step 27 writes `18` and `91` to `Status +0x7c/+0x80`. | Field semantics unknown. |
| 30–32 | Campaign missions `(11,30000,98)`, `(11,0,10)`, `(8,0,10)`. Step 32 configures production goods `(164,50)` on the installed mission. | Original branch/call trace; gameplay result not exercised. |
| 33–38 | Step 33 removes 50 units of cargo index 164, finds the first blueprint index 85, unlocks it and adds item 164 with `(50,10)` when found, then creates campaign `(11,0,30)`. Steps 34–38 assign campaign missions `(11,0,29)`, `(12,0,27)`, `(160,0,27)`, `(4,0,22)`, `(11,0,30)`; step 36 hides the first mission-array entry. | Blueprint effects are conditional on a matching entry; step 36 visibility call is explicit. |
| 39–45 | Campaign missions at steps 39–43 are `(161,0,-1)`, `(4,0,-1)`, `(160,0,-1)`, `(11,0,10)`, `(11,0,10)`. Step 41 writes `-10` to `Status +0x7c/+0x80`. Step 44 writes the same fields, creates a default campaign mission, hides the first mission, and adds 40,000 credits with negative 32-bit results clamped to zero. Step 45 returns without creating a mission. | Credit overflow behavior is 32-bit; live execution not tested. |
| 46–48 | Campaign missions `(11,0,74)`, `(11,0,58)`, `(156,0,58)`. Step 47 saves the current ship, creates ship template 9, sets race 1, equips catalog items 58 and 83 in slots 0 and 1, and clears `Status +0x30`. Step 48 creates template 41, sets race 1, equips item 177 in slots 0–2, then equips items 58, 83 and 52 in those slots. | Object creation/equipment calls are source-backed; visual/gameplay behavior not exercised. |
| 49–53 | Campaign missions `(156,0,62)`, `(156,0,25)`, `(160,0,25)`; step 51 hides the first mission. Step 52 re-enters the achievement loop and checks steps 52 and 53; step 53 creates `(11,200000,74)`. | The double achievement check follows the traced loop; achievement semantics are not inferred here. |
| 54–55 | Step 54 marks visibility index 23, assigns campaign `(11,0,101)`, restores the saved ship and clears its saved pointer. Step 55 saves the current ship, creates template 39, sets race 1, equips items 181, 52, 58 and 83 in slots 0, 0, 1 and 2, then assigns campaign `(4,0,102)`. | The repeated slot 0 writes are preserved as observed. |
| 56–59 | Step 56 creates campaign `(11,150000,101)`. Step 57 creates `(166,0,101)`, sets production goods `(179,10)`, conditionally unlocks the first blueprint 179 and adds catalog item 127 with `(5,101)`, then restores the saved ship and clears its pointer. Step 58 replaces an integer array with `[56,45,22]`, locks every blueprint indexed 179, creates `(163,0,101)`, sets its status to 0 and clears `Status +0x10c`. Step 59 uses `amount = (previousStatus + 1) * 50000` (32-bit ARM `mla`) for `(11,amount,101)` and sets its status to 1 iff the previous status is positive, else 0. | Step 57 blueprint insertion is conditional; step 59 overflow follows 32-bit arithmetic. |
| 61–62, 66–68 | Step 61 sets visibility index 22 then inserts ordinary `(11,0,100)`; step 62 sets index 24 then inserts ordinary `(4,0,103)`. Step 66 creates campaign `(4,0,104)`, status 0, and adds five copies each of catalog items 60, 61 and 62 to station stock. Step 67 creates campaign `(8,0,66)` and sets production goods `(175,1)`. Step 68 removes cargo item 175, then inserts ordinary `(6,0,66)`. | Source reports say adjacent steps 60, 63–65 and 69–70 follow their ordinary constructor paths. |
| 71, 74, 76–77 | Step 71 unlocks every blueprint 183, adds one catalog item 175 to ship cargo, creates campaign `(164,150000,101)` and clears `Status +0x10c`. Step 74 removes station ships before ordinary `(11,0,100)`. Step 76 marks the first equipment of sort 18 unsaleable if present, then inserts ordinary `(11,0,101)`. Step 77 removes that equipment, or cargo item 85 if the equipment is absent; resets every nonempty blueprint for station 101; then inserts ordinary `(4,0,101)`. | The equipment/cargo alternatives and blueprint loop are explicit branch behavior. |
| 83 | Clears the unsaleable flag on equipment of sort 18, or otherwise on cargo item 85 when present; adds one new catalog item 85 to ship cargo; creates an empty ordinary mission. | The `else` branch and item copy are source-backed; runtime state not exercised. |
| 88–90 | Step 88 removes `(104,10)` cargo, sets visibility indices 27 and 28, then inserts ordinary `(4,0,109)`. Step 89 decrements `stationsVisited`, clears visited-station byte 109, then inserts ordinary `(11,0,10)`. Step 90 advances the campaign counter to 91, stores prior time fields, sets visibility 27/28, creates campaign `(184,0,110)`, sets production goods `(0,10)` and status 10 on the first mission, and clears `Status +0x178`. | Step 88/89 are branch-table corrections; step 90 is explicitly a campaign path, not fallback ordinary insertion. |

These are corrected or explicitly traced steps, not a claim that every transition from 0 to 161 has been independently re-audited here. The original-binary reports include source-extracted host smoke checks at `-O0` and `-O2`; these do not establish live in-game progression or a complete native runtime test.

Merged sources: `STATUS_CAMPAIGN_STEPS_10_16_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_STEPS_17_20_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_STEPS_21_23_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_STEPS_24_26_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEPS_27_29_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEPS_30_32_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEP_33_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEPS_34_35_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEP_36_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEPS_37_38_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEPS_39_42_ARM_2026-11-06.md`, `STATUS_CAMPAIGN_STEPS_43_45_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEPS_46_48_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEPS_49_53_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_54_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_55_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEPS_56_57_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_58_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_59_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEPS_61_62_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_66_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEPS_67_68_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_71_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_74_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_76_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_77_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_83_ARM_2026-11-07.md`, `STATUS_CAMPAIGN_STEP_88_ARM_2026-11-15.md` and `STATUS_CAMPAIGN_STEP_90_ARM_2026-11-16.md`.

## Achievement evaluation and threshold-table contract

`Achievements::getValue(int,int)` at Android ARM `0x157018–0x157034` reads a signed 32-bit value from a 45-by-3 table. Its address calculation is `table + index × 12 + (tier − 1) × 4`. The Android binary stores 135 values (540 bytes); the actual thresholds and sentinels are game data and are not reproduced here. The method has no observed index or tier bounds check.

The constructor at `0x1568d0–0x1568f2` allocates two 180-byte medal arrays and clears consecutive flag bytes at object offsets `+0x20`, `+0x21` and `+0x22`. The flags represent the all-medals, all-gold-medals and all-supernova-medals states in the reviewed reconstruction; `gotAllGoldMedals()` is consumed by mission generation and the missions window.

`Achievements::checkForNewMedal(PlayerEgo*)` uses an ARM branch table for medal IDs 1–44; ID 0 has no case. It compares current `Status` counters and equipment/blueprint/player conditions with the tier values returned by `getValue`. Comparisons include both inclusive (`>=`, `<=`) and strict (`>`) branches; some conditions aggregate bytes or use elapsed time. The raw report deliberately leaves many `Status` offsets without game-facing names, so they remain offsets here rather than guessed labels. The helper `initCheckEquipmentAndWeapons()` supplies a separate equipment/weapon prerequisite path.

| Contract | Evidence | Limitation |
| --- | --- | --- |
| Three tier values per medal ID, signed 32-bit lookup | `getValue` ARM body and original read-only table size | Threshold contents are not published; callers' full index range is not proven. |
| Medal cases 1–44 and first qualifying tier selection | `checkForNewMedal` ARM branch-table trace | No integrated runtime/save fixture exercised all 45 paths. |
| Constructor flag initialization at `+0x20..+0x22` | Original constructor stores and focused ARM comparison | Does not establish every consumer or persistence transition. |

The reports captured different intermediate checkpoints. Inspection of the current native verification source shows that `checkForNewMedal` uses the recovered 135-value table and implements the medal-ID switch; `gCFN_req` is not a separate zero-filled table in this source state. The body remains nonexact against ARM and has no integrated medal-state runtime fixture, so the current source is not presented as fully validated gameplay. The three historical reports' scores apply to their named checkpoints, not automatically to every later checkout state. See the [medal-system entry](medals.md) for the combined flow and remaining limits.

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

## MissionsWindow: initialization, map state and input contract

`MissionsWindow` is the station mission screen that multiplexes campaign and freelance scroll panels, the wanted board and a `StarMap`. Its Android ARMv7 entry points include `init()` at `0x14fa68`, `update(int)` at `0x1509b0`, `draw()` at `0x1504dc`, `OnTouchBegin` at `0x150bdc`, `OnTouchMove` at `0x150ca8` and `OnTouchEnd` at `0x150d74`. The corresponding Android ARM64 layout evidence is kept distinct where noted; offsets must not be transferred between ABIs without confirmation.

Initialization selects screen dimensions from `Globals::iPad`, `iPadHD`, `iPadLarge`, `w` and `h`. The recovered ARM branch uses 914 by the integer conversion of 703.12 for iPad HD, 1300×1000 for the large iPad case and 650×500 for the other iPad case. It creates tab controls with text IDs 3219 and 129 through `Globals::layout`, reads post-campaign visibility from `Globals::options[0x35]` and `[0x37]`, and uses the 164-word title table at ELF address `0x20285c`. Mission substitutions are `#Q` for outstanding production quantity, `#*` for the target station and `#C` for freelance reward. Other observed text IDs are 650/670 for completed-campaign variants, 174 for an empty freelance slot, 424 for accept/reject and 423 for the map button. Character images are resolved through `Globals::imageFactory`.

The constructor at ARM64 address `0x14fa10` calls `PaintCanvas::GetTextHeight(Globals::Canvas, Globals::font)` and stores half the result minus one. This is separate from the ARMv7 initialization addresses above. `draw()` sets the canvas to opaque white, renders the header and campaign/freelance panel text IDs 129, 555 and 556, and positions the freelance agent, station and mission-type lines at successive `Layout::field_0x4` vertical steps. `update(dt)` forwards the supplied delta time to an active wanted board or map and, in ordinary mode, to both mission scroll windows. For production mission types 167 and 174 after campaign completion it checks the same two option bytes and replaces `#Q` with the remaining production amount. These contracts are source/disassembly findings; they do not prove the screen's complete runtime behavior.

```mermaid
flowchart TD
  I[init: dimensions, layout and globals] --> P[Campaign / freelance panels]
  I --> M[Map pointer and four state bytes reset]
  U[update(dt)] -->|map active| S[StarMap::update(dt)]
  U -->|wanted board| W[WantedWindow update]
  U -->|ordinary mode| C[Campaign and freelance scroll windows]
  T[OnTouchBegin / Move] --> L[Globals::layout]
  E[OnTouchEnd] -->|map active| R[StarMap::OnTouchEnd]
  E -->|close accepted| X[return 1 to station / parent]
  E -->|other action| Z[return 0; keep window open]
```

At ARMv7 initialization (`0x14fc5a`–`0x14fc5e`), the original clears the map pointer at `+0x08` and four state bytes beginning at `+0x20`: the choice flag, a draw-related flag, map-active flag and hangar-dirty flag. The ARM64 object uses a different observed location: update reads the map-active byte at `+0x3e`, the pointer at `+0x10`, then tail-branches to `StarMap::update` at `0x1dee28`. Its initialization emits a four-byte zero store at `+0x3c` covering that active byte. A station update dispatch at ARM64 `0x168fe0` selects `MissionsWindow::update`; a captured null `StarMap` receiver faulted at `0x230`, and the tail branch explains the missing window frame in that backtrace. This incident and the recovered reset explain a concrete stale-state/null-map failure mode, not general proof of device stability.

Input has an ABI-visible close contract. Android ARMv7 exports both `WantedWindow::OnTouchEnd` (`0x0e22ac`) and `MissionsWindow::OnTouchEnd` (`0x150d74`) as returning `int`, despite a Ghidra high-level `void` inference. A consumed Back/close action returns 1; ordinary interactions return 0. `MenuTouchWindow` state 9 closes only on a nonzero child result. Mission-window touch-begin/move forward to `Globals::layout`; map-end forwards to `StarMap::OnTouchEnd` and restores the observed dimensions afterward. Rejecting a freelance mission restores `Mission::empty` rather than a null slot. In the wanted-board path, selection/list and map actions are non-closing; only the layout's accepted close returns 1. Treat the caller chain as part of the ABI contract.

The reviewed checks include static native/ARM64 builds, ARMv7 translation-unit compilation, function-shape comparisons and, for the later map-state report, an O0/O2 host fixture exercising initialization/update with dirty memory, reopen and map/wanted dispatch. They are bounded checks, not Android device acceptance or a complete operational UI test. Earlier reports specifically record remaining unbound translation-unit pointers in portions of `draw()`/touch code at their respective checkpoints; do not infer that every limitation was eliminated by these focused changes. See [station lifecycle and input routing](station-lifecycle.md), [Status routing](status.md) and [the function catalog](catalog.md).

Merged sources: `MISSIONSWINDOW_DRAW_BINDINGS_ARM_2026-11-01.md`, `MISSIONSWINDOW_FONT_HEIGHT_ARM64_2026-10-26.md`, `MISSIONSWINDOW_GAMETEXT_BINDING_ARM_2026-11-01.md`, `MISSIONSWINDOW_INIT_BINDINGS_ARM_2026-11-01.md`, `MISSIONSWINDOW_MAP_STATE_ARM_2026-11-30.md`, `MISSIONSWINDOW_TOUCH_BINDINGS_ARM_2026-11-01.md`, `MISSIONSWINDOW_TOUCH_END_RETURN_ABI_ARM_2026-08-23.md` and `MISSIONSWINDOW_UPDATE_ARM_2026-11-01.md`.

## Cutscene-skip permission and successful mission transitions

`LevelScript::canSkipCutsceneNow()` at Android `0x145e44` calls `Status::getCurrentCampaignMission()` independently at each reached comparison. It allows skipping mission `0x9a` only in states 1–9, mission `0x9d` only in states 2–4, mission `0x9e` when state is at most 1, and other mission IDs. `MGame` uses the result to show or hide the pause-menu skip button. Restoring three getter call sites improves the original call/control shape; because the getter only reads a field, no changed gameplay result is claimed for a stable mission value. Live pause-menu interaction remains untested.

The Android `MGame::OnTouchEnd` success dispatcher also has bounded mission-completion effects. Instant-action completion sets `switch_to_target_setting = 2`, deactivates `MGame` and selects module 1. Freelance completion clears the freelance slot, displays reward plus bonus and credits that total; campaign completion advances the campaign before checkpoint dispatch. The recovered checkpoint set is `15, 22, 42, 43, 65, 74, 81, 95, 96, 100, 110, 120, 126, 127, 134, 144, 155, 161, 162`; each branch preserves its observed station/departure calls and module/stream-out state. Campaign 42 destroys both objective slots before common cleanup. Completing freelance type 183 installs item 216 × 10 and creates a `Client` follow-up mission. These are source-shape findings from a large, still nonexact dispatcher, not a complete campaign playthrough.

The same touch function handles cargo conversion mode at `MGame+0xca`: confirmation converts item IDs 154–165 in batches of 30, or 100 in hardcore mode; IDs 154–164 map to source ID + 11 and 165 maps to 218. It displays the converted-item result or the empty-result dialog. A separate low byte at `MGame+0x1e4` selects terminal/challenge actions for values 1, 0 and 2; the field's semantic name remains unknown. The complete function remains nonexact and physical device UX was not tested.

## Related entries

- [Mission generation, offers and reward presentation](mission-generation.md)
- [Status records, station routing and wanted movement](status.md)
- [Save files and integrity envelope](save-files.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Flight HUD and ship control](flight-hud.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`STATUS_CAMPAIGN_OPENING_STEPS_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_SENTINEL_ARM_2026-11-03.md`, `STATUS_CAMPAIGN_STEP_87_ARM_2026-11-15.md`, `STATUS_CAMPAIGN_STEPS_91_101_ARM_2026-11-16.md`, `STATUS_CAMPAIGN_STEPS_102_120_ARM_2026-11-16.md`, `STATUS_CAMPAIGN_STEPS_121_161_ARM_2026-11-16.md`, `DIALOGUEWINDOW_CAMPAIGN_COUNTS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_COMPLETE_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_BRIEFING_ROWS_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSION1_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS2TO7_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS8TO13_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS14TO23_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS24TO33_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS34TO53_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS54TO63_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS64TO83_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS84TO103_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS104TO113_ARM_2026-11-01.md`, `DIALOGUEWINDOW_CAMPAIGN_SUCCESS_MISSIONS114TO123_ARM_2026-11-01.md` and `DIALOGUEWINDOW_GENERIC_SUCCESS_SUFFIX_ARM_2026-11-01.md`.

Additional merged sources: `LEVELSCRIPT_SKIP_PERMISSION_ARM_2026-10-24.md`, `MGAME_TOUCH_SUCCESS_CARGO_TRANSITIONS_ARM_2026-08-23.md`.
