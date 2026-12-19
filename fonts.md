**English** · [Русский](ru/fonts.md)

# Native font loading and text rendering

**Galaxy on Fire 2 HD · Android ARM · `PaintCanvas`, `ImageFont` and UTF-16 text**

This entry consolidates Android font-resource handling, text metrics, line layout and glyph submission from native ARM reports. It describes code-level contracts; it does not publish font atlases or claim that a reconstructed renderer matches a live game frame.

## Font creation and texture ownership

`PaintCanvas::FontCreate` resolves a font record, creates its texture only when the resource has no current handle, then calls `ImageCreateFontFromFile` with the selected font-set index. The resulting texture handle belongs in `ImageFont::field_0x8`; writing it at the start of the object would overwrite glyph state. The new font is appended to `PaintCanvas::fonts`, and the resource caches that array index.

`PaintCanvas::SetTexture(texture, slot)` delegates to `Engine::SetTextures`. Both `DrawString` overloads bind the font texture from `ImageFont +0x08` using slot `0xffffffff`, then call the matching `ImageFontDrawString` overload. The repository declarations for these callees are typed; earlier unresolved call-name placeholders are not part of the original contract.

## Metrics and glyph advance

The Android implementation processes UTF-16 code units and linearly searches `ImageFont::codes[0..glyphCount)` for each glyph. The reviewed draw and width paths show no kerning-pair lookup.

```text
advance = int(glyphMesh->positions[3]) + font->spacing
```

The cast to integer is the observed glyph-width rounding step. One narrow special case is present: for a space (`0x20`) whose glyph advance is exactly 11, the renderer subtracts two more pixels. `ImageFontGetHeight` takes the first glyph mesh height and maps a value of 24 to 19. These are native method behaviors, not scale factors for other renderers.

Font width, creation and draw methods do not apply a scale multiplier. Coordinates enter as integer pixels and become floats when glyph quads are placed. `FontSetSpacing`/`FontGetSpacing` at `0x79c18`/`0x79c30` delegate to `ImageFontSetSpacing`/`ImageFontGetSpacing`. `FontSetYOffset`/`FontGetYOffset` at `0x79c48`/`0x79c60` delegate to the corresponding `ImageFont` methods; the ARM32 bridge preserves the signed-short field access.

## Baseline, clipping and traversal

For `x <= displayWidth`, the text line top is `y + font->yOffset`; each glyph quad is placed at `top - 2`. The draw returns early when the complete string is left of the screen, the vertical span is invalid, or the top lies below `displayHeight`. Per-glyph horizontal clipping checks `x + glyphAdvance >= 0 && x <= displayWidth`; the reviewed body does not perform per-glyph vertical clipping.

Normal glyph traversal starts at the final UTF-16 element and moves backward. It moves forward when `PaintCanvas::field_0x1c` or the explicit direction flag is set. In shader mode, the original also forces forward traversal for a non-Arabic string when language value `9` and the Arabic/reverse flag are both active. This branch is a source observation; its full localization and live rendering implications remain unverified.

`GetLineArray` appends a newline, invokes `GetLine` twice per segment (first to count, then to fill), advances through the untrimmed spans and trims spaces. The recovered implementation uses typed `String` objects rather than undersized raw temporary buffers. The second pass advances by the same source span before trimming; empty segments advance one character to keep the loop finite. Empty post-trim output is explicitly cleared because the current `String::operator=` ignores a null data pointer. The IDA output does not settle every original index/trim boundary, so exact whitespace wrapping still needs runtime comparison.

## Color and draw behavior

In shader mode, glyph meshes are copied into `PaintCanvas::quad2dMesh`; the current engine RGBA values are written to all four vertices, then the batch is flushed at its capacity threshold. Without shader mode, glyph meshes are submitted individually after setting their world/view matrix. The color comes from current engine state in either case.

`DrawString` itself does not add a shadow, alter alpha or apply gamma. `DrawStringColor` separately parses `|` color tags. Callers establish shadows through color/state and separate draw calls; this behavior should not be attributed to the base glyph routine.

## Query methods and evidence limits

The reviewed Android call sites include whole-string width `0x7842c`, range width `0x7c2fc`, height `0x7c33c` and `CheckString` `0x78194`. ARM32 `String::operator const unsigned short*` returns the UTF-16 data pointer at object offset `+4`; the corresponding `PaintCanvas` signatures are pointer-sized so AArch64 does not truncate text pointers. The original `ImageFontCheckString` is a count loop and does not validate glyph availability.

Static call-target recovery, source-body comparisons and host fixtures support the described interfaces and selected line-layout behavior. Host fixtures use stub text methods and do not test real font resources, glyph meshes, Android layout, non-BMP characters, GL output or ARM32 runtime. No font image or extracted game resource is included here.

## Related entries

- [PaintCanvas transforms and projection](paint-canvas.md)
- [Rendering pipeline](rendering.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`PAINTCANVAS_CAMERA_FONT_ARM32_BRIDGES_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_FONT_QUERIES_ARM64_2026-10-26.md`, `PAINTCANVAS_TEXT_LINES_ARM64_2026-10-26.md`, `PAINTCANVAS_TEXT_LINES_CALLS_ARM_2026-10-16.md`, and `gof2_font_native_render_contract_20260723_ru.md`.
