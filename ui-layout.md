**English** · [Русский](ru/ui-layout.md)　 /　 [Home](README.md)

# Layout windows, frame drawing and UI metrics

**Abyss Engine · Android 2.0.16 ARMv7 · `Layout`**

This article consolidates selected Layout constructor metrics, window/frame composition, footer/header drawing, fades, help/tip panels, scrollbars and numeric formatting. Contracts come from Android ARM instructions and production-body host fixtures. Fixtures do not prove original texture output, full ARM32 gameplay or visual parity on a device.

## Constructor metrics and global data flow

`Layout::Layout()` at `0xd1028` initializes seven save-menu/button/row metrics at `+0x294..+0x2ac`. They are copied by `MenuTouchWindow` into button width and Y bias, row gaps and related layout values:

| Profile | `+0x294` | `+0x298` | `+0x29c` | `+0x2a0` | `+0x2a4` | `+0x2a8` | `+0x2ac` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ordinary low / iPad low | 200 | 84 | 12 | 12 | 110 | 100 | 105 |
| Ordinary Retina / iPad Retina | 400 | 168 | 24 | 24 | 220 | 200 | 210 |
| N9 | 360 | 146 | 8 | 6 | 198 | 180 | 189 |
| iPad HD | 281 | 118 | 16 | 16 | 154 | 140 | 147 |

The constructor also sets adjacent metrics for wanted panels and other windows. This table records specifically the save-menu group `+0x294..+0x2ac`. Across the audited methods, Android reads canvas, screen dimensions, font, status and other layout services through `Globals`. Several reconstructed bodies previously used never-initialized local holders. The contracts below describe the global routes recovered from ARM, not a complete screen design specification.

## Window, box and border geometry

| Method | Android ARM address | Recovered contract |
| --- | ---: | --- |
| `drawWindow(String,bool)` | `0xd36f4` | Full-screen wrapper forwards a non-reversing `String` copy and screen dimensions; height is reduced by the top inset before the callee applies its own inset. Preserve this two-step subtraction. |
| `drawWindow(String,int,int,int,int,bool)` | `0xd3780` | Saves canvas color, optionally paints the area below the top inset, outlines the same rectangle, draws the header at caller `(x,y)`, and restores color. The title test requires both nonzero length and equality with the empty string; ordinary nonempty titles do not satisfy it. |
| `drawWindow(String)` | `0xd387c` | Calls the window overload with background disabled. |
| `drawBox(...,String,unsigned char)` | `0xd4384` | Styles 0–10 use `Globals::Canvas`, `Globals::font` and layout offsets. Flag bit 1 right-aligns and bit 2 centers text. Styles 5 and 8 forward the caller's height to the border renderer. The host smoke tested `drawBox` bodies but stubbed `drawBGBorder`, so the production border body is not separately verified here. |
| `drawBox(...,String)` | `0xd48f0` | Creates one explicit non-reversing String copy and calls the seven-argument overload with flags `1`. |
| `drawBGBorder(...)` | `0xd395c` | Tiles corner, horizontal remainder, vertical edge and vertical remainder segments with rotations `3.1416`, `-1.5708` and `1.5708`. The vertical loop advances by the covered span observed in ARM, not by one edge width. |

A host fixture exercised all box styles, text alignment, border tiling and color restoration with fixture resources. It did not render original images. The title branch's apparent unreachability is preserved as an observation; no intended behavior is inferred for malformed strings.

## Header, footer, background and mask

`drawHeader(String,bool)` at `0xd4100` measures the cap image, tiles the pattern between caps, draws the title icon/text when present and reads text offsets from layout `+0x28` and `+0x44`. The help button is drawn only when transition is requested and no choice window is open.

`drawFooter(bool,bool)` at `0xd3c3c` is the shared renderer. The no-argument, no-back and station wrappers forward `(false,true)`, `(false,false)` and `(true,false)`. Footer height comes from layout `+0x10`, the station credits inset from `+0x74`, and load/credits from status. No-back mode draws neither button; station mode draws the secondary button. The cargo warning uses `0xff2a00ff`. `drawEmptyFooter(bool)` at `0xd3fbc` draws the bottom left cap, fills the middle, draws the right cap and optionally reveals/draws the back button.

`drawBG()` at `0xd3544` and no-argument `drawMask()` at `0xd3140` use `Globals::w/h`. The rectangle mask overload at `0xd3168` saves/restores canvas color and fills with fixed tint `0x80`. `getFooterTransitionWidth()` at `0xd3c08` measures both footer images; `getHelpButtonOffset()` at `0xd4bd0` subtracts the inset at layout `+0x38` from help-button width.

## Fade, help, tip and scrolling

`drawFade()` at `0xd5038` saves canvas color, fills the full screen and restores color. The fade fraction is inverted when the stored flag at `+0x401` is false; the capped fraction starts at `1.0` and is replaced only when the computed value is less. For zero duration at zero progress (`0/0`), ARM keeps full alpha. `startFade()` at `0xd5014` stores the flag. `getPulseValue(float)` at `0xd4bf0` calls `AbyssEngine::AEMath::Sinf(float)@plt` twice (`0xd4c18`, `0xd4c34`) and separately reads `Status::getPlayingTime()` for each sine evaluation. The ARM32 call target is confirmed; this entry does not reconstruct the complete pulse formula.

`initHelpWindow(String)` at `0xd4b40` creates a `ChoiceWindow` only if absent, sets its localized title/message and then changes the open/pressed flags. `drawHelpWindow()` at `0xd4bc0` directly calls `ChoiceWindow::draw()` without a null check. Normal callers gate it on the open flag; direct null invocation remains invalid.

`initTip()` at `0xd495c` selects one of 13 tip entries through `Globals::rnd`, wraps to `layout[+0x78] - 2*layout[+0x4c]`, releases prior line strings/array and creates a replacement. `drawTip()` at `0xd4a14` returns when `tipLines` is null; otherwise it sets white, draws a centered box and tip image, then centers the lines using the recovered line-height offset. Original fonts/images and text payloads are not included.

`drawScrollBar()` at `0xd4258` reads track width from layout `+0x48`, uses colors `0x111417ff` and `0x193043ff`, places the top cap at computed thumb Y and restores layout draw color. The method is shared by status, wanted, hangar and scroll windows. The production-body fixture checks long/short thumb branches and color order; on-device UI remains unverified.

## Number formatting and window reset

`formatNumber(int)` at `0xd32b4` groups decimal digits from the right in blocks of three. It uses comma separators for language IDs 0, 10 and 11, and periods otherwise; a negative sign is prepended. The host fixture observes `--2,147,483,648` for `INT_MIN` because ARM-style 32-bit negation retains the sign bit before `String(int)` formatting. That edge output is not confirmed on ARM32 runtime.

`reload()` at `0xd2c20` rebuilds images and typed buttons using current canvas, screen size, font, iPad profile and game-text service, then clears adjacent state flags `+0x2ed` and `+0x401`. `resetWindowDimensions()` at `0xd3048` uses `Globals::w/h` and layout inset `+0x28`, positions help/back/secondary buttons, and publishes integer back-button coordinates through `other_buttons_x/y`. The original calls `setPosition()` before checking the back-button pointer; that order is retained.

## Related entries

- [Touch buttons and choice windows](choice-window.md)
- [Wanted window](wanted.md)
- [Status window](status-window.md)
- [Class and function catalog](catalog.md)

Merged ARM research notes: `LAYOUT_BG_BORDER_ARM_2026-10-12.md`, `LAYOUT_CONSTRUCTOR_METRICS_ARM_2026-10-14.md`, `LAYOUT_DRAW_BOX_ARM_2026-10-12.md`, `LAYOUT_DRAW_FADE_ARM_2026-10-12.md`, `LAYOUT_DRAW_HEADER_ARM_2026-10-13.md`, `LAYOUT_DRAW_WINDOW_ARM_2026-10-13.md`, `LAYOUT_DRAWBOX_WRAPPER_ARM_2026-10-13.md`, `LAYOUT_EMPTY_FOOTER_ARM_2026-10-13.md`, `LAYOUT_FOOTER_ARM_2026-10-12.md`, `LAYOUT_FORMAT_NUMBER_ARM_2026-10-13.md`, `LAYOUT_HELP_WINDOW_ARM_2026-10-14.md`, `LAYOUT_INIT_TIP_ARM_2026-10-13.md`, `LAYOUT_ONE_ARG_WINDOW_ARM_2026-10-13.md`, `LAYOUT_PULSE_SINE_ARM_2026-11-06.md`, `LAYOUT_RELOAD_RESET_ARM_2026-10-12.md`, `LAYOUT_RESET_WINDOW_DIMENSIONS_ARM_2026-10-13.md`, `LAYOUT_SCROLLBAR_ARM_2026-10-13.md`, `LAYOUT_TIP_ARM_2026-10-13.md`, `LAYOUT_UI_METRICS_ARM_2026-10-12.md`, `LAYOUT_WINDOW_WRAPPER_ARM_2026-10-13.md`.
