**English** · [Русский](ru/startup.md)

# Main-menu startup and global service calls

**Galaxy on Fire 2 HD · Android 2.0.16 ARM · `ModMainMenu`, `CutScene`, `Globals`**

This entry consolidates the audited main-menu initialization and selected startup crash observations. It avoids publishing sound/resource identifiers, asset data, package details or local paths.

## Global service pointer

The Android ARM GOT entry for `Globals::globals` is at `0x210218`. `ModMainMenu::OnInitialize` loads this canonical singleton before calling `Globals::playMusicAndFadeOutCurrent(int)`; `ModMainMenu::OnRelease` uses it before calling `Globals::loadFont(int)`. A separate reconstruction holder, `Globals::gGlobals`, had a null definition without an initializer and was not the pointer used by the original calls.

`ModMainMenu::OnInitialize` also starts a sound-resource list and registers menu sounds through the canonical `Globals::globals` receiver. Its return value reports staged progress (`100`, `80`, `60`, `30` or `0`), which `ApplicationManager::OnUpdate` consumes. In the first stage, a writable texture slot is passed to `TextureCreate`, then the resulting slot is passed to `ChangeCubeTexture`. On ARM64 the full canvas pointer comes from `PaintCanvas::gCanvas`; ARMv7 retains the original 32-bit member path.

`Globals::init` (`0xe3618`) constructs the core services in this order: `Mission`, `Galaxy`, `Achievements`, `FileRead`, `AERandom`, `Generator`, then `FModSound`. ARM32 allocation sizes are `0x78`, `8`, `0x28`, `1`, `8`, `1` and `0x243c` bytes respectively. The constructor/destructor evidence was also used to replace fixed 32-bit allocation sizes with typed `new`/`delete` on AArch64; ARM32 retains its guarded original call form. This establishes allocation and dispatch, not successful initialization of all game data.

```mermaid
flowchart TD
 A[ApplicationManager::OnUpdate] --> B[ModMainMenu::OnInitialize]
 B --> C[Read Globals::globals]
 C --> D[Start and populate sound list]
 B --> E[Create texture and update cube texture]
 B --> F[Return staged progress]
 F --> A
 G[CutScene::initialize] --> H[Level::createSpace]
 H --> I[Register sound through Globals::globals]
```

The `CutScene::initialize` path also registers a sound while calling `Level::createSpace`. The original ARM call at `0xaeb62` resolves through the same GOT entry; the corrected call therefore uses `Globals::globals` instead of the unwritten `gGlobals` holder. The cutscene loop itself was not changed by that correction.

## Android options and language handoff

`RecordHandler::loadOptions` at `0x0cd450` uses initialized `Globals` services for options, status, player-name state, last-record state, game text, main globals and sound; earlier null local aliases were not valid service sources. Both options readers use the typed `AEFile::Read(short&, handle)` overload. Android `GameText::setLanguage(short language, int count)` at `0x7f2c0` treats the first argument as the language and the second as string count; the startup, menu and options paths pass the language with count `3401`. The first English-language request is not skipped because Android initializes `GameText::currentLang` to `0xffff`. The options path also calls `Globals::loadFont` with the loaded language.

The call/argument mapping and global owners are source-backed, while full Android settings interaction and language-table loading remain unverified in a live game. Language-file names, contents and binaries are omitted.

## Global service teardown

`Globals::~Globals()` at `0xe3444` calls `RecordHandler::saveOptions()` only when the handler exists, destroys its typed service objects and class arrays, then clears the singleton pointer. Typed `delete` and array-release calls are required to preserve object layout and ownership; the AArch64 implementation avoids reusing fixed 32-bit ARM allocation sizes. These destructor paths were checked against ARM and builds, but live shutdown and save completion were not exercised.

## Runtime observations and limits

Sequential ARM64 test builds passed earlier null-global sound-call and item-catalog crash sites, advanced through title initialization into the menu transition, and kept the process alive for the recorded test interval. The screen remained black, so this is startup progression rather than a playable or visually correct result. A separate later build crashed in `PlayerEgo::setShip(int,int)` when an existing mesh had a null `materialBlock` and the code read offset `+0x20`; the original ARM path also reads through that field without a null guard, and the material creation path remains unverified.

A separate startup trace reached `AbyssEngine::String::Set` through `AEFile::OpenRead`, image loading and material creation after a malformed material field was interpreted as a path pointer. The exact material record was not identified. This is evidence of unresolved resource/material initialization, not proof that Bloom or another post-effect caused the dark output.

These observations come from distinct sequential package checks; they do not prove a stable complete startup. The individual menu methods have source-backed pointer and call evidence, but the two corrected global calls were not independently observed executing in isolation. No visual acceptance or complete menu interaction is claimed.

## Related entries

- [Android lifecycle and frame dispatch](android-lifecycle.md)
- [Shader programs and mesh dispatch](shaders.md)
- [Bloom, glow and blur post-effects](post-effects.md)
- [File access](file-access.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`ARM_MAIN_MENU_GLOBALS_CALLS_2026-10-28.md` and `ARM_BLOOM_MENU_STARTUP_RECOVERY_2026-10-28.md`. The latter's Bloom shader source recovery is also covered in [Shader programs and mesh dispatch](shaders.md).

Additional merged source: `RECORD_LANGUAGE_OPTIONS_ARM_2026-10-24.md`.
