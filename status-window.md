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

## Related entries

- [Medal awards and achievement state](medals.md)
- [ChoiceWindow and medal dialogs](choice-window.md)
- [Campaign achievement thresholds](campaign.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`STATUSWINDOW_DRAW_MEDALS_ARM_2026-10-13.md` and `STATUSWINDOW_MEDAL_HINT_ARM_2026-10-13.md`.
