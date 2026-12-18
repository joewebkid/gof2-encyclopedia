**English** · [Русский](ru/hacking-game.md)

# HackingGame: minigame state and screen layout

**Galaxy on Fire 2 HD · Android 2.0.16 · ARMv7**

The recovered `HackingGame` path ties tile initialization, randomization, rotations, sound and the 2D screen renderer to shared engine globals. This entry records code-level behavior and object offsets. It does not reproduce game imagery or publish resource payloads/IDs, and no live minigame screen was validated.

```mermaid
flowchart TD
  C[Constructor] --> H[Image handles written into object slots]
  R[reInit] --> G[Globals::rnd supplies tile and rotation draws]
  T[Rotate/update] --> S[Globals::sound playback calls]
  C --> D[render2D]
  G --> D
  T --> D
  D --> V[Globals Canvas, dimensions, layout and image-size queries]
  V --> P[Tile, arrow, panel and solved-state drawing]
```

## Object layout and construction

The ARM32 object size is `0x320` bytes. The recovered fields used by the constructor and related methods are:

| Field | Offset | Evidence-backed use |
| --- | ---: | --- |
| `target` array | `+0x04` | Used by `render2D`, `update` and rotation behavior |
| `current` array | `+0x1c` | Used by rendering, update and rotation behavior |
| `tileImages` handle array | `+0x4c` | This constructor loop fills six output pairs; the array contains additional handles |
| type | `+0x124` | Written by the constructor |
| `rotatingLeft`, `rotatingRight` flags | `+0x128`, `+0x129` | Read or changed by update and rotation behavior |
| `wonTimer` | `+0x130` | Drives the solved-state flash selection |
| `rewardItem`, `rewardAmount`, `dockingIndex` | `+0x134`, `+0x138`, `+0x13c` | Constructor fields; their game-economy behavior is outside this source set |

The constructor begins at `0x14ecc8`. Across six iterations it creates two image handles per iteration and writes the returned handles directly into the object array beginning at `+0x4c`. The recovered ARM output-reference type is a 32-bit unsigned handle. This direct-slot behavior avoids using a shared stack temporary for both image creations. The original resource identifiers are omitted.

## Shared engine services

`render2D` at `0x14f1e4` reads `Globals::Canvas`, `Globals::w`, `Globals::h` and `Globals::layout`. It queries image dimensions through the canvas instance instead of reading private null slots or the separately declared `PaintCanvas::gCanvas`. Several image sizes are queried again immediately before later panel and mark draws; the original order includes six additional queries for the mirrored top/bottom panels and target mark.

`reInit` at `0x14ed9c` reads `Globals::rnd` for its `AERandom::nextInt` calls while choosing/shuffling target tiles and selecting rotations. The reconstructed call sites used `AERandom::gRandom`; startup currently assigns both names the same generator, but the original call sites resolve through `Globals::rnd`.

`rotateLeftCW(bool)`, `rotateRightCW(bool)` and `update(int)` dispatch `FModSound::play` through `Globals::sound`. This identifies the shared sound service used by these methods; it does not establish that playback was audible in a running build.

## Tile and arrow geometry

For a tile row, the ARM-confirmed vertical row term is `(row - 2) × tileHeight`. It is combined with half the screen height, minus half the main image height, plus the animation delta and the layout value at `Globals::layout + 0x310`:

```text
tileY = (row - 2) × tileHeight
      + screenHeight / 2
      - mainImageHeight / 2
      + animationDelta
      + layout[0x310]
```

Both arrow Y positions use the full tile height in their vertical offset, not half of it:

```text
arrowY = screenHeight / 2
       - tileHeight
       - mainImageHeight / 2
       - arrowHeight / 2
       + layout[0x310]
```

The solved-state image selection alternates on even intervals of `wonTimer / 200`. These formulas preserve the recovered arithmetic; they are not claims of pixel-perfect appearance at every screen size. `render2D` remains nonexact in the focused comparison and has not been inspected on a permitted device.

## Focused validation and limits

| Area | Reported ARM comparison | Limit |
| --- | --- | --- |
| Constructor variants | 100% source-shape / strict fuzzy and linked-exact after direct output-slot correction | Not byte-exact; no live image creation validated |
| `reInit` | 99.4% source-shape / 96.4% strict fuzzy; 166 instructions versus 166 original | Validates code shape and RNG relocation, not observed tile sequences |
| `render2D` after dimension-query updates | 80.3% source-shape / 16.1% strict fuzzy; 532 generated instructions versus 685 original | Remains nonexact; call-count metric fell to 82.1%; live drawing unverified |
| Build checks | Focused ARMv7 build compiled 209/209 translation units; Windows-native and ARM64 static builds passed | Does not demonstrate gameplay or sound on a device |

The screen, tile rotation feedback, solved animation, image sizing and audio remain unverified in a running game. Instruction-shape similarity is a decompilation metric, not a visual or gameplay result.

## Related entries

- [Asteroid-mining minigame](mining.md)
- [Audio events and FMOD integration](audio.md)
- [Transforms, geometry and animation](transforms.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`HACKINGGAME_CONSTRUCTOR_IMAGE_OUTPUT_ARM_2026-11-03.md`, `HACKINGGAME_GLOBALS_ABI_ARM_2026-11-03.md`, `HACKINGGAME_RANDOM_SOURCE_ARM_2026-11-03.md`, `HACKINGGAME_RENDER_DIMENSION_QUERIES_ARM_2026-11-03.md` and `HACKINGGAME_TILE_GEOMETRY_ARM_2026-11-03.md`.
