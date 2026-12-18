**English** · [Русский](ru/choice-window.md)

# ChoiceWindow: modals, layout and medal results

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Focused source recovery**

`ChoiceWindow` builds text and buttons from shared `Globals` services, uses `Layout` for sizing and draws choice or medal-result content through `Canvas`. The evidence below combines focused ARM body analyses. Linked-instruction similarity does not validate constant tables, and none of these reports establishes a complete live modal/medal flow.

```mermaid
flowchart TD
  C[Caller supplies text or medal result] --> S[ChoiceWindow::set overload]
  S --> G[Globals: gameText, layout, font, sound, screen size]
  S --> W[Wrap and size text; create scroll window/buttons]
  W --> D[ChoiceWindow::draw]
  D --> L[Layout and Canvas drawing]
  M[ModStation::checkMedals] --> SM[ChoiceWindow::setMedal]
  SM --> A[Status and Achievements values]
  SM --> I[Image handles and medal display]
  I --> D
```

## Shared services and modal construction

The Android relocation table resolves `Globals::layout`, `Globals::w`, `Globals::h`, `Globals::gameText`, `Globals::sound`, `Globals::globals` and `Globals::font` through GOT entries. The original constructor and sizing/button methods read those shared owners. Focused recovery replaces file-local pointers that were initialized to null with the observed global bindings.

The five reviewed `ChoiceWindow::set` overloads load `Globals::gameText`; the primary eight-argument overload also uses layout, screen width/height, sound, global text wrapping and font. The evidence records separate global reloads at specific call boundaries, rather than assuming that a previously read pointer remains current across other calls. `Globals::globals` remains represented as `void*` in the shared header and is locally cast at the observed call; this article does not claim a project-wide type correction.

`setWidth(int)` and the primary modal path use the shared layout and screen width. `setHeight(int)` at `0x146dc4` reads `Globals::layout` and `Globals::h`; its focused ARM comparison is reported linked-exact after binding these globals. `setMiscButton` at `0x147068` reloads the layout row height for each button placement and reads the inset for final scroll placement. The paired-button path captures padding after width queries, while the missing-button path captures it at entry. These read timings are part of the observed call sequence, not a recovered screen-coordinate table.

## Drawing and reward presentation

`ChoiceWindow::draw()` at `0x1471bc` uses shared layout, canvas, status, achievements and font. It compares the medal field at `ChoiceWindow +0x30` with `0x24` and indexes a color table using the count field at `+0x2c`. The reviewed source had compared the count instead. The original color tables and four credit values (`0, 5000, 2500, 1000`) were checked against Android ELF constants. Medal reward text adds a `"+ "` prefix to formatted credits. The source also calls the five-argument `PaintCanvas::DrawImage2D` overload and six-argument `Layout::drawBox` overload; these signatures are part of the recovered dispatch contract.

`ChoiceWindow::setMedal(int,int)` at `0x146e8c` obtains game text, status, achievements and canvas from shared globals. It constructs a result message with leading and trailing line breaks, the medal title and label, and the value returned by `Achievements::getValue`. Image creation writes 32-bit handles into fields `+0x34` and `+0x38`; the recovered fields preserve Android ARM layout and the `-1` sentinel. Resource identifier tables are intentionally not reproduced.

An earlier medal-window report described the then-current 135-word `Achievements::getValue` table as zero-filled. A separate data-recovery report subsequently compared all 135 signed values in order against Android ELF and restored the matching 540-byte table in the recovered source. Thus the zero-filled table is a historical defect, not the current source state. The table contents are not reproduced here. The original accessor has no observed index/tier bounds check; `ChoiceWindow::draw` likewise has no observed guard for the count used to index its color table. The focused `draw` body remains nonexact, and neither corrected table data nor global bindings establish malformed-input safety.

## TouchButton construction, drawing and input

The Android ARM constructors and `init` establish this argument order: `subId, kind, medalId, medalStage, x, y, requestedWidth, flags0, flags1`. Six of seven constructors had shifted roles in the prior source; the corrected ones forward the observed roles and use `Globals::font` and `Globals::Canvas`. `init` also reads the observed achievement, layout and device globals. Numeric icon/frame/medal resource tables are not reproduced here.

The original measures created image handles rather than passing zero. The medal path measures its icon image; framed cases use the left frame for button body or size, the normal frame path measures top-left/top-middle/top-right for height and horizontal extents, and wide text also measures the left frame. Special kinds `0x10` and `0x13` store `subId` in the left-frame handle. `setText` measures `subId` when present. These are resource-handle roles, not an asset dump.

`TouchButton::draw()` reads `Globals::Canvas` and `Globals::layout`. Its three-slice mask is `0x001ef400`; kinds with the corresponding bit clear draw the middle pattern and right cap. The ARM path supplies medal tint, pressed-overlay coordinates, progress tint `0xffffff80`, actual button `x/y`, text color, split-text width, and a separate gray number label. When a `subId` image exists, it is drawn at the computed text offset. `touchedInside()` reads the kind-3 hit inset from `Globals::layout + 0x38`, not the canvas engine pointer. `Layout::drawBGPattern()` uses `Globals::Canvas` for image calls.

A later expanded host fixture caught and corrected a partial-tile coordinate error in `Layout::drawBGPattern`: the right partial-width strip starts at input `y`, then advances by image height; it does not start at `y + fullH`. The fixture covers touch bounds/transitions, sound call order, three-slice/progress drawing, text, overlays, partial tiles and fade/fill branches. It uses fixture services, not original image assets, renderer initialization, or ARM execution.

Focused reports at this stage list 44 TouchButton symbols, 29 linked-exact and 14 byte-exact. `init` reached 80.7% source-shape / 32.3% strict fuzzy; `draw` 93.3% / 33.1%; `setText` 95.6% / 80.2%; `touchedInside` 90.6% / 64.8%. None of these method results demonstrates a complete live button. `Layout::drawBGPattern` reached 95.7% source-shape while strict fuzzy was 22.7% in the partial-tile follow-up. The semantic correction is retained despite that metric change.

## TouchButton ownership and method-level verification

The Android binary exports `ArrayReleaseClasses<TouchButton*>` out-of-line at `0x000d923c`. The specialization deletes each non-null button, clears each slot, releases array storage and clears the data pointer. Keeping one explicit specialization in `ArrayInstantiations.cpp` restores the observed call boundary for `Hud::~Hud`; the reported destructor comparison becomes linked-exact apart from unwind/LSDA tail instructions. This is ownership evidence for the reviewed specialization, not proof of every `TouchButton` lifetime or a full HUD teardown.

The focused reports include method-level ARM source-shape, strict-fuzzy and exact-match counts. Those metrics compare generated instruction forms and are not percentages of semantic correctness. Native-library and ARM translation-unit builds are reported, but a full modal, medal-window, device or integrated application runtime test was not performed.

## Related entries

- [Flight HUD and ship control](flight-hud.md)
- [Audio events](audio.md)
- [Status records and wanted movement](status.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`ARRAY_TOUCHBUTTON_ARM_ABI_2026-08-17.md`, `CHOICEWINDOW_DRAW_ARM_2026-10-04.md`, `CHOICEWINDOW_LAYOUT_GLOBALS_ARM_2026-10-04.md`, `CHOICEWINDOW_SET_GLOBALS_ARM_2026-10-04.md`, `CHOICEWINDOW_SETHEIGHT_GLOBALS_ARM_2026-10-04.md`, `CHOICEWINDOW_SETMEDAL_ARM_2026-10-04.md`, `CHOICEWINDOW_UNIQUE_ARM_98_2026-10-08.md`, `TOUCHBUTTON_CTOR_TABLES_ARM_2026-10-12.md`, `TOUCHBUTTON_DRAW_LAYOUT_PATTERN_ARM_2026-10-12.md`, `TOUCHBUTTON_IMAGE_HANDLES_ARM_2026-10-12.md`, `TOUCHBUTTON_UI_HOST_SMOKE_ARM_2026-10-12.md` and the later `ACHIEVEMENTS_VALUE_TABLE_ARM_2026-10-04.md` correction summarized in [campaign evidence](campaign.md).
