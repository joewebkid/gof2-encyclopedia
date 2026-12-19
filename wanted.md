**English** · [Русский](ru/wanted.md)　/　[Home](README.md)

# Wanted board and selection window

**Galaxy on Fire 2 HD · Android ARMv7 · `WantedWindow` lifecycle, list and input**

The native wanted board filters records for the current system, builds localized station/system descriptions, draws a scrollable list and detail pane, and routes map/list input without closing the parent menu. This entry records method contracts; it does not reproduce wanted names, reward values, resource IDs, images or the complete UI layout.

## Initialization and selection

`WantedWindow` construction and `init` use the shared `Globals` services for canvas/font, status, layout, device profile, dimensions and localized text. The Android `init` filter compares each wanted record's system race with the board race. For race zero, entries are admitted only after campaign mission 127; for nonzero races, the gate is mission 162. If the filter returns no records, the original still calls `selectWanted(0)`; whether all callers guarantee a nonempty result is unresolved.

`selectWanted(int)` resolves the selected record's three station locations through the galaxy and formats each as station name followed by its system name in parentheses. Active and inactive non-terminated entries append the localized reward amount with a currency suffix. Terminated entries use placeholder fields. Detail and body text are localized; this is native text construction, not a publication of localized strings or record payload.

## Drawing and scrolling

`WantedWindow::draw` (`0xe1838`) uses `Globals::layout`, canvas, font, game text, image factory and status. Inactive rows use a muted color; the active campaign marker measures the name plus one separating space. The header, location titles, detail text and reward text are separate localized fields. Box regions and list rows use the six-argument `Layout::drawBox` path. The scrollbar is drawn only when its relative height or start is at least `1`.

The relative-scroll start returns zero when `scrollOffset > 0`; relative height returns zero when visible height exceeds content height. `getWantedAtPosition(int,int)` (`0xe1fc0`) uses `Layout` metrics at `+0x0c`, `+0x20`, `+0x5c`, `+0x34` and `+0x70` to identify a row. Its original unsigned bound can wrap for an empty list and return index zero; callers must not index an empty collection. These are source-observed arithmetic behaviors, not recommended validation logic.

## Touch and parent-menu routing

Touch begin/move route through shared `Layout` and child controls. `WantedWindow::OnTouchEnd` returns an `int` on Android ARMv7: accepted layout close/back input returns `1`; ordinary row/list and map actions return `0`. While the board's StarMap is active, touch input remains in that child map until the map itself accepts a close. `MissionsWindow` and `MenuTouchWindow` consume the return value, so the wanted board does not close after every touch.

```mermaid
flowchart LR
  I[init: race and campaign filter] --> S[selectWanted: station/system and localized detail]
  S --> D[draw: list, marker, detail and scrollbar]
  T[Touch input] --> L[Layout / row hit test]
  L -->|map action| M[StarMap handles touch]
  L -->|accepted close| R[return 1]
  L -->|ordinary selection| N[return 0]
  R --> P[MissionsWindow then MenuTouchWindow may close]
  N --> P
```

## Evidence limits

The reported source-extracted host checks cover selected initialization thresholds, active/terminated text construction, row hit-test and scrollbar bounds. They substitute localization, UI and world services. They do not prove live Android rendering, every layout coordinate, valid indices for every real save, or complete screen execution. Function similarity scores and local verifier totals are omitted because they are dated recovery metrics, not game behavior.

## Related entries

- [Wanted record movement](status.md)
- [Campaign windows and close-return ABI](campaign.md)
- [Layout and native text](station-lifecycle.md)
- [Class and function catalog](catalog.md)

Merged reports: `WANTED_INIT_ARM_2026-10-25.md`, `WANTED_SELECT_TEXT_ARM_2026-10-25.md`, `WANTED_DRAW_ARM_2026-10-25.md`, `WANTED_SCROLL_FRACTIONS_ARM_2026-10-25.md`, `WANTED_HIT_LAYOUT_ARM_2026-10-25.md`, `WANTED_TOUCH_END_ARM_2026-10-25.md`, `WANTED_TOUCH_INPUT_ARM_2026-10-25.md`.
