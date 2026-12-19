**English** · [Русский](ru/status-window.md)

# StatusWindow: medal grid and requirement hints

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Focused draw and text recovery**

The reviewed `StatusWindow` paths draw the medal grid and selected-medal detail pane, then build localized requirement hints from shared game-text and status services. Evidence comes from original Android ARM control flow plus extracted production-method host smokes. It does not establish a complete interactive status-screen runtime.

## Medal grid and selected detail pane

`StatusWindow::draw()` at `0x15831c` uses the scrolled top position for the iPad medal header. Medal buttons are repositioned through the two-argument `TouchButton::setPosition(int,int)` overload, which preserves existing button flags; the reviewed source previously chose a three-argument overload and overwrote them. The selected-medal text starts at:

```text
screenH - layout[0x10] - layout[0x24] - layout[0x2c] - lineHeight * lineCount
```

It is sent through the five-argument `Globals::drawLines` path with centering disabled. This preserves the full screen-height argument; an earlier four-argument path narrowed it to a byte. A host smoke checked phone and iPad medal positions, culling, the iPad header, selected panels and the draw call using fixture services. It did not use original text assets, render a complete frame or run on ARM32/device.

## Requirement hints

`StatusWindow::getMedalHintText(int)` at `0x159ba4` uses `Globals::gameText`, `Globals::achievements` and `Globals::status`. The reviewed source previously dereferenced an unassigned local `GameText**` for nonempty branches. Five medal-index branches use distinct game-text entries; those resource identifiers and strings are intentionally omitted. Android formats the detail header with two leading newlines and each missing requirement with `"\n- "`. Locked and not-yet-produced blueprint checks preserve their observed behavior.

A source-extracted host smoke exercised all five branches, no-medal/bronze cases, separators and selected fixture text entries. The test did not mount original text assets or dispatch real touches. String temporary lifetime and selection through the full medal UI remain unverified. Similarity scores in the source reports are instruction-shape metrics, not semantic-completeness percentages; both reviewed draw/hint methods remain nonexact.

## Construction, layout and statistics

`StatusWindow::StatusWindow()` at `0x157d80` reads text, layout, screen width/height, iPad state, achievements and canvas from `Globals`; the former local static holders were unassigned and could crash before drawing. The second tab is created at its final X using the first tab's width. The iPad branch adds header/padding to medal-content height; the phone branch does not. A constructor fixture checked both device branches, tabs, medal count, image-handle flow and dimensions, but not original assets or ARM32 execution.

The info card in `draw()` at `0x15831c` uses left rows at `y + pad + n*lineHeight` and a right-aligned ship column. The ship column includes name, firepower and hull points. `getFirePower()` returns float bits through soft-float ABI; those bits must be interpreted as a float, then formatted as integer part, dot and up to two fractional characters. The playing-time formatter's returned string is the one measured and drawn. A separate two-column statistics section has six left rows and five right rows, four standing labels, and column-specific right insets. Five values come directly from Status fields at ARM offsets `0xd8`, `0x118`, `0xa0`, `0xa4`, and `0xd4`; their gameplay meanings are not inferred from labels alone. The table uses boxed columns and localized separators. For language 9, ARM passes an empty string separator; other languages use `":"`.

These additions correct specific draw blocks; `draw()` remains a large, incomplete, nonexact method. Host fixtures checked text, coordinates, image placement, decimal formatting, boxes and rows, but not a full rendered screen.

## Reinitialization, touch and cleanup

`reInit()` at `0x158044` uses the global image factory and canvas, tests four standing/faction entries through `Status::getStanding()->isEnemy(0..3)`, and loads rank images using a five-word zero-initialized descriptor. The local descriptor supplies the five words consumed by `ImageFactory::loadChar(int*)`; the full original BSS symbol boundary is not established. A fixture checked descriptor size, standing calls, rank precedence and dimensions derived from the first handle.

`OnTouchBegin`, `OnTouchMove`, and `OnTouchEnd` read the shared `Globals::layout`, `h`, `mouse_wheel`, `iPad`, `status`, `gameText`, `globals`, `font`, and `achievements` at the observed call sites. Medal detail formatting converts the integer returned by `Achievements::getValue` into a `String` before `Status::replaceHash`; treating the integer as `String*` was an invalid dereference. The selected-medal path releases the prior detail strings, destroys the array, clears the field and creates a new array; it does not allocate fresh storage through `ArrayRemoveAll` between release and destruction. The original destructor at `0x158164` releases and destroys four owned arrays (tab buttons, medal buttons, image parts, detail lines); redundant `ArrayRemoveAll` calls after release were removed.

Fixtures cover phone/iPad tab actions, scrolling, locked/elite medal selection, help text, string conversion and array cleanup. They use fixture services and tracked stand-ins, not original assets or the ARM32 allocator. No physical touch session or full-screen run was reported.

## Focused validation snapshots

| Area | Reported checkpoint | Limit |
| --- | --- | --- |
| Constructor aliases | 96.0% source-shape / 53.1% strict fuzzy | Nonexact; two aliases, 251 local vs 242 original instructions. |
| Main `draw()` after stats table | 84.4% / 21.8% | 1,728 local vs 2,324 original instructions; later language-separator report gives a different checkpoint. |
| `reInit()` | 97.5% / 89.1% | Nonexact; 106 original / 105 local instructions. |
| `OnTouchEnd()` after detail path | 90.1% / 48.7% | Nonexact; 319 local vs 293 original instructions. |
| Destructor aliases | 100% / 100% | Linked-exact, not byte-exact. |

Full-corpus counts vary between 4,719 and 4,720 comparison rows across these dated reports, with 4,323/4,524 originals covered and around 201 missing. They are snapshots, not a single combined score. The main draw still lacks some detail/position/lifecycle branches; interactive screen behavior and ARM32 runtime remain unverified.

## Standing bars

The ARM `StatusWindow::draw` block at `0x15831c` places the standing row after a second statistics header and paired boxes. Both bars use the computed standing-row baseline adjusted by character-image height and half the bar height. Each region draw passes the standing value as data only; rotation and pivots are zero, with the original X/Y destination and image/frame flags preserved. A host smoke checked positive and negative standing values, odd image height, positions, flags, crop geometry and zero-angle calls. The complete `StatusWindow::draw` remains heavily incomplete; this block does not validate all window layout, text or runtime behavior.

## Related entries

- [Medal awards and achievement state](medals.md)
- [ChoiceWindow and medal dialogs](choice-window.md)
- [Campaign achievement thresholds](campaign.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`STATUSWINDOW_DRAW_MEDALS_ARM_2026-10-13.md`, `STATUSWINDOW_MEDAL_HINT_ARM_2026-10-13.md`, `STATUSWINDOW_CTOR_GLOBALS_ARM_2026-10-13.md`, `STATUSWINDOW_DRAW_GLOBALS_ARM_2026-10-13.md`, `STATUSWINDOW_DRAW_INFO_CARD_ARM_2026-10-13.md`, `STATUSWINDOW_DRAW_STATS_TABLE_ARM_2026-10-13.md`, `STATUSWINDOW_DTOR_ARM_2026-10-13.md`, `STATUSWINDOW_REINIT_ARM_2026-10-13.md`, `STATUSWINDOW_TOUCH_END_ARM_2026-10-13.md`, and `STATUSWINDOW_TOUCH_GLOBALS_ARM_2026-10-13.md`.
