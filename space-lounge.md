**English** · [Русский](ru/space-lounge.md) · [Home](README.md) · [Catalog](catalog.md)

# SpaceLounge: station encounters, offers and conversation

`SpaceLounge` is the station encounter interface around an agent: it positions the scene and camera, draws agent panels and offer controls, presents dialogue, and routes keyboard and touch choices into mission, trade, map, and status changes. This entry consolidates 33 ARM32 research notes dated 1–2 November 2026. Repeated reports about the same function are merged; distinct observations and addresses are retained.

## Evidence scope

The primary evidence is instruction and data analysis of one Android `libgof2hdaa.so` ARMv7 build. Function addresses below refer to that image. Native source-shape/fuzzy scores and static builds document a reconstruction effort; they do not prove runtime equivalence. There was no live-device verification in the cited reports. The source notes refer to binary hashes and report artifacts, but this encyclopedia does not reproduce local paths, binaries, assets, or decompiled listings.

## Component map

```mermaid
flowchart TD
  S[SpaceLounge] --> I[init and constructor]
  I --> C[CutScene and camera]
  I --> A[station agents and image arrays]
  S --> V[updateScreenPositions]
  S --> D[draw and drawLounge]
  S --> T[OnTouchBegin / Move / End]
  S --> K[onKeyPress]
  S --> H[startChat]
  T -->|mission / offer| M[Mission and Status]
  K -->|preview / location| X[StarMap or ListItemWindow]
  H -->|dialogue text| G[Globals game text and RNG]
  M --> R[mode, chat, choice and hangar flags]
```

The diagram describes observed call relationships, not a complete or runtime-validated state machine. See [station lifecycle](station-lifecycle.md), [trade and cargo](trade-cargo.md), [campaign](campaign.md), and [ChoiceWindow](choice-window.md) for neighboring systems.

## Lifecycle, layout and scene

| Function | Address / behavior observed in ARM | Evidence limit |
| --- | --- | --- |
| `SpaceLounge::SpaceLounge()` | `0x169ad0`; after `init()`, removes an accepted type-12 offer and calls `init()` again (`0x169b4e–0x169f06`). Initializes a scene and 3,000 ms camera ease between race-specific matrices; positions come from data at `0x206764`, yaw values from `0x1fb8c8`. | Race table values are source-backed; live framing is unverified. |
| `SpaceLounge::init()` | `0x169f80`; obtains station agents, creates per-agent image arrays and two zero vectors when absent, loads default character image parts; builds five buttons with text IDs `860, 861, 776, 804, 807`; applies camera position/yaw data (`0x16a114–0x16a4d4`). | Some BSS descriptor semantics remain unresolved. |
| iPad init path | `0x16a524–0x16a770`; places panel beside the selected agent rectangle, clamps margins, recreates scroll window, and repositions lower buttons with HD/large/other layout padding. Also initializes scene-system light and specular `(0.5, 0.5, 0.5)` for light `0x4000` (`0x16a4e0–0x16a512`). | Scene lighting and layout have not been checked in-game. |
| `~SpaceLounge()` | `0x16a89a`; releases strings, buttons, image parts, per-agent image arrays and vectors before deleting containers (`0x16a8c8–0x16a976`). | This records the recovered ownership path, not an independent runtime memory-safety proof. |
| `updateScreenPositions()` | `0x170478`; projects two world positions per agent; uses half-width `150.0`, raises the second point by `450.0`, aims paired geometry, offsets silhouette `100.0` behind in X/Z, and rotates the main object by `3.1416` radians around Y for race 0 (`0x1704a4–0x1706d2`). | Values are instruction-derived; visual output is unverified. |
| `update(int)` | `0x170738`; caps frame time at 50, advances camera ease, then idle motion. Reported phase step is clamped `0.05–0.12`, amplitude capped at `3.5`; touch rotation is `±0.01` per update. It preserves an otherwise discarded first-idle random draw. | First-idle `headBobSteps` appears read before assignment; runtime significance remains open. |

ARM32 field evidence includes mode at `+0x14`, chat-active at `+0x19`, list-visible at `+0x1c`, `singleOffer` at `+0x36`, the price multiplier option byte at `+0x38`, post-effect state at `+0xb1`, touch-down at `+0xb2`, and touch coordinates at `+0xb4/+0xb8`. Three flags observed at `+0x18` overlay a word-sized area. The word at `+0x10` remains unknown. These are build-specific offsets, not portable C++ layout guarantees.

## Drawing and input dispatch

`draw()` at `0x170c04–0x170d04` has item-list, star-map, and lounge paths. For a 3D ship preview it fills the full canvas black, restores opaque white, then draws list and footer (`0x170c04–0x170c70`). Lounge rendering obtains header text ID `398`, chooses the footer using `(mode & ~1) == 2`, and draws the choice window when chat, popup, or choice is active (`0x170cac–0x170d04`). Map rendering delegates to `starMap->draw()`.

`drawLounge()` at `0x170d38` draws agent panels and images. Hover text uses a projected agent rectangle; known/story agent names are direct, otherwise text ID `406 + race` is used. Mission labels use `354 + mission type`; offer labels include IDs `306`, `305`, and `884` for offers 6, 2, and 7. Mode-2 button counts depend on offer mask `0x60c` or eligibility for an outside mission other than type 12; `singleOffer` and mode 3 use one button. Some final offer-0 behavior remains guarded in the reconstruction because its mission-pointer invariant is not established by available evidence.

Touch begin and move forward through `Globals::layout` after their mode-specific work (`OnTouchBegin` `0x17181c–0x17191c`; `OnTouchMove` `0x171940–0x171a3e`). Touch-end behavior is distributed across branches from `0x171a5e` through `0x173242`; the following table separates recovered paths from explicit gaps.

## Touch actions and state effects

| Touch action | Observed branch and effect | Address / caveat |
| --- | --- | --- |
| Back/help and intro camera | Closes preview or returns to mode 0; clears generic-agent event where applicable. List help is text `643`, general help `627`. Intro release sets race-specific camera matrix from position table `0x206794` and yaw table `0x1fb8d8`, and sets both endpoints of `EaseInOutMatrix::SetRange` to that matrix. | `0x171a5e–0x172ecc`; actual camera behavior unverified. |
| Button 1 | Shows selected agent name with random reply text `845–849`, clears `chatScroll`, sets mode 0, increments `Status+0xe0`. | `0x172092–0x1720f8`; field meaning is not established. |
| Button 3: mission location | Sets `wasAskedForLocation` at agent `+0x25`. Same station: text `805`; other station in current system: `806`; outside system: creates/reuses app module 5 `StarMap` using `(true, mission, false, -1)`, then sets `mapVisible`. | `0x172030–0x1723e4`; module 5 ownership is also supported by `MGame::OnRelease`; live map unverified. |
| Button 4: difficulty | Sets `wasAskedForDifficulty` at agent `+0x24`; text ID is `808 + int((difficulty / 10.0f) * 5.0f)`, in that float-operation order; returns to mode 2, sets `singleOffer`, clears scroll. | `0x171f10–0x171f98`; game display unverified. |
| Offer 1 | Clears mode and returns. | `0x172edc`; bypasses common generic-agent event path. |
| Offer 7 | If affordable, prompt text `885` with full cost and buttons; otherwise text `203` with shortfall, no buttons, `choiceVisible`. | `0x172420–0x17243c`, `0x173114–0x1731b2`; transaction differs in keyboard flow. |
| Offer 6 | Existing non-null wingman-list pointer (count is not checked) yields text `785` and no-button choice. Otherwise test cost; insufficient balance gives text `203` shortfall. If affordable, `gotAllMedals()` selects text `867` or `866`, with `friends + 1` at `#Q` and cost at `#C`. | `0x1724e4–0x172604`; runtime hire behavior unverified. |
| Offers 0 and 5 capacity | Mission type 0 checks `Ship::spaceAvailable(production amount)`; failure uses text `337` with `#Q`. Type 11 compares passenger count with `getMaxPassengers()`; failure uses text `338`. Both show no-button choice and set `choiceVisible`. | `0x17224c–0x172a02`; successful-capacity confirmation is not covered by this slice. |
| Offers 0 and 5 confirmation | Generic agent starts with text `865`, inserts reward + bonus at `#C` and `354 + mission type` at `#M`; hardcore appends text 27 and `(reward + bonus)/10`. Story agent uses text `863`. Existing freelance mission appends text `864`. Opens button choice and `chatActive`. | `0x172a08–0x172c40`; ARM instruction division confirms integer divide by 10. |
| Offers 8 and 10 | Text `871` or `873`, respectively; formats `float(price) × S24-factor` into `#C`, opens button choice and sets `chatActive`. | `0x172840–0x1729d2`; distinct original branches retained. |
| `singleOffer` re-show | Enters mode 2, clears `singleOffer`, shows `Globals::getAgentMissionText()`; if mission nonempty, substitutes reward + bonus and lounge title at `#C`; clears scroll. | `0x172242–0x172248`, `0x172fa8–0x1730bc`; text helper semantics are not fully verified. |
| Remaining touch actions | Source notes identify incomplete button indices 0/2/3 in earlier slices and offer/capacity branches outside the recovered cases. | Reports are incremental; no full `OnTouchEnd()` restoration is claimed. |

Consumed touch actions commonly reach a generic-agent `setEvent(1)` tail, but early-return cases explicitly bypass it. The exact branch matters when interpreting UI state.

## Keyboard navigation and transactions

In mode 2 without a pending confirmation, the original uses 3, 4, or 5 choices: five for a non-null outside mission; four for offers 2, 3, 8, 9, or 10; otherwise three (`0x16e3d0–0x16e8ee`). Key `0x4000` moves to the previous choice with wraparound; `0x8000` moves next; `0x10000` and `0x20000` dispatch the selected option (`0x16e580–0x16e79a`). With active confirmation, left/right route to `ChoiceWindow::left/right`; confirm key `0x10000` enters acceptance (`0x16e4d6–0x16e504`, `0x16e61c`).

| Keyboard action | ARM-backed behavior | Address / boundary |
| --- | --- | --- |
| Option 1 | Random reply `845–849`; clears scroll, enters mode 3 and increments `Status+0xe0`. | `0x16e9c4–0x16ea2a`; status field semantics unknown. |
| Option 2 | Displays `Globals::getAgentMissionText()` under agent name, clears scroll, stays mode 2, increments `Status+0xe4`. | `0x16e8f2–0x16e93e`; helper has low similarity and unverified semantics. |
| Option 4 | Sets `wasAskedForDifficulty`, computes `808 + int((difficulty / 10.0f) * 5.0f)`, displays and stays mode 2. | `0x16e948–0x16e9bc`. |
| Option 3: previews | Offer 2 previews sold item; offer 3 finds owned matching blueprint and previews its item. Sets `listVisible`. Offer 10 saves and disables post effect `0x1400000` before Ship preview. | `0x16ea92–0x16f060`; other offers may be routed to mission location. |
| Option 3: mission location | Marks `wasAskedForLocation`; text `805` for current station, `806` for another station in current system; otherwise reuses/creates module-5 map with `(true, mission, false, -1)`. | `0x16edfc–0x16fcae`. ARM dereferences mission for offers 8–10 despite a separately observed nullable mission field; the reconstruction adds a null guard, so this behavior is not claimed equivalent. |
| Offers 2 and 9 | Common price gate then item confirmation text `868`; substitutes quantity `#Q`, item text `sell index + 1274` at `#P`, price `#C`. Accepted purchase creates indexed item, merges type-1 amounts into matching equipped items, otherwise adds cargo; offer 2 additionally sets flags for item indices 132–153. | `0x16e7de–0x16f014`, acceptance `0x16eb44–0x16f2d8`; ownership of merged temporary item is unresolved. |
| Offer 3 | Text `869`, item name from blueprint index at `#P`, price at `#C`; acceptance unlocks first matching owned blueprint and marks an in-range indexed global agent accepted. | `0x16f86c–0x16f952`, acceptance `0x16ec20–0x16f7b0`. `BluePrint::unlock()` is reported byte-exact. |
| Offer 4 | Text `870`, inserts seller-system name at `#S` and price at `#C`. Acceptance charges, reveals system, sets lounge map-after-reply byte `+0x18` and hangar-update byte `+0x35`, then marks accepted agent(s); mode-3 confirmation opens map. | Prompt `0x16f960–0x16fa44`, acceptance `0x16ec6a–0x16ecba`, map `0x16e486–0x16e608`. |
| Offer 6 | Keyboard gate first tests medals; if incomplete, it checks cost and may reject for insufficient credits; then existing wingman list rejects with text `785`. Acceptance writes wingman data, race, 600,000 timer and image parts. All medals add agent cost; otherwise subtract it. | Prompt `0x16f3e2–0x16f5ae`; transaction `0x16ecc4–0x16ed3e`. Ordering differs from touch gate. |
| Offer 7 | Text `885` and full-cost prompt, or text `203` shortfall. Acceptance calls `Standing::rehabilitate(race)` and subtracts agent cost. | `0x16f4a4–0x16f53a`, `0x16f7ea–0x16f85c`, acceptance `0x16ed4e–0x16ed6e`. |
| Offer 8 | Prompt text `871`; charges price times factor and calls `Ship::addMod(sell mod index)`. Common tail deliberately does not mark offer accepted. | `0x16e7c2–0x16e838`, `0x16ed7e–0x16f1ea`, tail `0x16ff9a`. |
| Offer 10 | Prompt text `873`; factor-adjusted charge, creates one ship at `voidStation` and a second at current station from selected ship prototype; adds both to respective stations and sets hangar update. | `0x16f30e–0x16f352`; runtime purchase/persistence unverified. |
| Offers 8–10 price factor | Single-precision price factor is 2 when options byte `+0x38` is zero, otherwise 1. Offer 4 is factor 1.0; offers 2–3 also use the unmultiplied shared gate. | `0x16e7c2–0x16e838`; preserve float multiplication before integer formatting. |

Common acceptance selects a random reply from texts `850–852`, then often marks the selected agent accepted, shows the reply in mode 3, clears scroll and `chatActive`. This is not universal: offer 8 deliberately skips acceptance marking; offer 2 does not mark the indexed global agent; offers 3/4 do. Offers 6/7 have distinct credit and status effects. The source note for the shared offer-2/3/4 family says the common price debit applies only to offers 2–4; offers 6/7 charge their own cost, while 8–10 use their separate multiplier. Do not infer more from similar prompt text alone.

## Conversation construction

`startChat()` begins at `0x16aaa0`. It positions the iPad panel next to the selected agent, then selects branches by generic status, event, acceptance and offer. The recovered portions include:

| Case | Text and state evidence |
| --- | --- |
| Non-generic event/accepted | Uses text `858` and original mode/sound gates (`0x16adb2–0x16ae5e`, `0x16aeb2–0x16ce2a`). Accepted offer 5 instead uses `857`; offer 6 or mission type 12 uses `859`. |
| Generic trade offer 2 | Greeting `750–755`, introduction `756–757`, offer `768–772`, reply `773–774`; campaign mission 24 at station 10 with item 68 overrides IDs to `193/194`. Expands `#N`, `#Q`, `#P`, `#C`; quantities ≥2 add a unit-price sentence (`0x16ad76–0x16b006`, `0x16b4fc–0x16b53a`). |
| Generic production mission offer 5 | Calls `Generator::createMission(agent, galaxy->getSystems())`, assigns result, uses greeting/introduction/interlude text ranges `750–755`, `756–757`, `758–763`, offer `777/778`, then expands mission fields (`0x16b00e–0x16b026`, `0x16b814–0x16b9d8`). |
| Generic mission offer 0 | Uses mission-type text `786 + type`; types 3/5 append `802`; type 15 resolves item name `1274 + index`, others `813 + index`. Expands `#Q/#S/#N`, selects offer line `764–766`, computes standing bonus; type 12 uses text `798`. A newline precedes the general offer text (`0x16ad76–0x16c802`). |
| Ore request offer 1 | Selects an unvisited entry among 21 flags; race/female cases remap indices 16/13 to text index 4. Stores text `820 + index`, expands `#S/#N/#ORE`, and sets agent event 1 (`0x16b2f2–0x16b4c2`). |
| Wingman offer 6 | Selects `779 + friends` or `782 + friends` according to `gotAllMedals()`; expands `#C` cost and `#W` wingman name index 1 when present (`0x16b9e8–0x16bb02`). |
| Standing offer 7 | Non-enemy uses text `883` and returns mode 3 without shared sound tail. Enemy text is race-specific (`878`, `880`, `881`, `882`); cost formula observed as `abs(standing) / 100 × 16,000`, using Thumb float literals 100.0 and 16,000.0 (`0x16bb10–0x16bf92`). |
| Offers 8/9/10/4 and blueprint | Dedicated text construction exists at `0x16bbb4–0x16d53a`; mod offer values `40, 30, 1, 20` are the second words of entries in a data table. The precise branches and strings remain only partially recovered. |

For known, unaccepted offer-0 missions except types 8 and 12, the reported standing bonus uses a remainder-based rounding formula and is stored on the mission (`0x16c930–0x16ca3c`, `0x16d61e–0x16d740`). Its gameplay effect is not runtime-validated. Generic fallback uses `Globals::getAgentMissionText()`; the helper's exact text semantics remain uncertain.

## Reconstruction measurements and limits

Focused reports repeatedly compare incremental source revisions against the same large functions. Values below are representative final values from the reviewed notes; they are source-shape / strict-fuzzy metrics, not percentages of behavior recovered.

| Function | Reported final comparison | Compiled ARM body vs original | Exactness / verification |
| --- | --- | --- | --- |
| `draw()` | 99.2% source-shape / 95.1% strict fuzzy | 122 / 122 instructions | Not linked-exact or byte-exact; phone runtime deferred. |
| `update()` | 92.1% / 55.7% | — | Not exact; static builds reported. |
| `drawLounge()` | 91.1% / 27.0% | 667 / 727 instructions | Not exact; rendering unverified. |
| `updateScreenPositions()` | 86.5% / 19.7% | 198 / 258 instructions | Not exact; touch/rendering unverified. |
| `SpaceLounge::OnTouchEnd()` | Incremental final note: 86.1% / 28.9% | 2,267 / 2,630 instructions | Not exact; the function still had unreviewed instructions and behavior. |
| `onKeyPress()` | Incremental final note: 75.9% / 30.7% | 2,304 / 3,187 instructions | Not exact; most branches and return ABI remain unresolved. |
| `startChat()` | Incremental final note: 87.0% / 10.0% | 4,159 / 4,856 instructions | Partial; dialogue and mission effects not runtime-checked. |
| `init()` | iPad/light note: 89.2% source-shape / 38.8% strict fuzzy | 683 / 749 instructions | Partial; mission-24 auto-chat and runtime remain open. |

The full-corpus figures vary slightly between dated reports. They range around 4,323 of 4,524 original functions, 96.04–96.18% mean source-shape, 85.81–85.94% strict fuzzy, and 2,727–2,741 linked-exact / 1,091–1,096 byte-exact matches, with 201 missing originals. These are snapshots of evolving comparison inputs, not one single final test. Windows and ARM64 static builds and ARMv7 translation-unit compilation are reported at several checkpoints; none substitutes for a device run.

## Open questions

- Complete and runtime-check the remaining `OnTouchEnd`, keyboard, and `startChat()` branches, including mode-2 keyboard options 0 and 3, successful-capacity mission acceptance, and the recovered-but-partial offer paths.
- Verify ownership of temporary type-1 items after their quantities are merged into equipped items.
- Resolve the nullable mission invariant for keyboard option 3 on offers 8–10 and compare Android behavior with other platform builds.
- Confirm `getAgentMissionText()` output, first-idle camera state, iPad layout, image descriptor, lights, post-effect restoration, credits, ship creation and persistent save effects in a running game.
- Reconcile the different full-corpus snapshots against one fixed revision before presenting an aggregate score.

## Reviewed source notes

The following note files were reviewed and merged into this entry. Duplicate copies in the two native documentation checkouts were byte-identical; each logical report is counted once in the inventory.

<details>
<summary>33 reviewed reports</summary>

- `SPACELOUNGE_AGENT_IMAGES_ARM_2026-11-01.md`
- `SPACELOUNGE_CONSTRUCTOR_ARM_2026-11-01.md`
- `SPACELOUNGE_DRAW_ARM_2026-11-01.md`
- `SPACELOUNGE_DRAW_ARM_2026-11-02.md`
- `SPACELOUNGE_INIT_BINDINGS_ARM_2026-11-01.md`
- `SPACELOUNGE_INIT_LIGHT_IPAD_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_MAP_PREVIEW_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_MISSIONS_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER10_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER2_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER3_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER4_PROMPT_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER6_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER7_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER8_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OFFER9_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OPTION3_ARM_2026-11-02.md`
- `SPACELOUNGE_KEY_OPTIONS_ARM_2026-11-02.md`
- `SPACELOUNGE_MISSION_CONFIRM_ARM_2026-11-02.md`
- `SPACELOUNGE_MISSION_RESHOW_CAPACITY_ARM_2026-11-02.md`
- `SPACELOUNGE_OFFER4_ACCEPT_ARM_2026-11-02.md`
- `SPACELOUNGE_OFFER_8_10_CONFIRM_ARM_2026-11-02.md`
- `SPACELOUNGE_PREVIEW_LAYOUT_ARM_2026-11-02.md`
- `SPACELOUNGE_SCREEN_POSITIONS_ARM_2026-11-01.md`
- `SPACELOUNGE_STARTCHAT_ARM_2026-11-02.md`
- `SPACELOUNGE_TOUCH_ACCEPT_1_7_ARM_2026-11-02.md`
- `SPACELOUNGE_TOUCH_BEGIN_MOVE_ARM_2026-11-02.md`
- `SPACELOUNGE_TOUCH_END_BUTTON1_ARM_2026-11-02.md`
- `SPACELOUNGE_TOUCH_END_BUTTON4_ARM_2026-11-02.md`
- `SPACELOUNGE_TOUCH_END_EARLY_ARM_2026-11-02.md`
- `SPACELOUNGE_TOUCH_LOCATION_ARM_2026-11-02.md`
- `SPACELOUNGE_UPDATE_RANDOM_ARM_2026-11-02.md`
- `SPACELOUNGE_WINGMAN_OFFER_ARM_2026-11-02.md`

</details>

---

[Catalog](catalog.md) · [Sources](sources.md)
