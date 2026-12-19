**English** · [Русский](ru/audio.md)

# Audio events and FMOD integration


**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Event lifecycle**

The native Android audio layer loads an FMOD project, resolves event categories, applies category and pitch settings, optionally attaches 3D attributes, starts events and handles fade/stop behavior. The source notes below are ARM-backed method recovery reports. They do not distribute audio files and do not establish that an ARM64 silent build produces sound.

```mermaid
flowchart TD
 I[FModSound::init] --> E[EventSystem]
 E --> P[Load project and categories]
 P --> L[Resolve language]
 L --> Q[Lookup event by system ID]
 Q --> C[Read category and enabled flag]
 C --> A[Set pitch and optional 3D attributes]
 A --> S[Start event]
 S --> F[Fade, pause or stop]
```

## Music selection

`Globals::playMusicAndFadeOutCurrent(int)` at `0xe55cc` routes its three observed modes through `Globals::sound`. It stops the current music event before selecting a replacement based on station, campaign stage, orbit or race. Track selection was recovered from the original ARM tables; the resource IDs themselves are intentionally omitted. Native compilation and ARM comparison were performed, but live audio playback and the complete FMOD call chain were not verified.

## Initialization and language

`FModSound::init()` at Android ARM `0x92c30` creates the event system and calls `EventSystem::init(32, 0x82, nullptr, 0)`. It obtains the game language and calls `setAudioLanguage(int)`, which selects the strings `english` or `deutsch` for `EventSystem::setLanguage`.

The event project path depends on `lowMemory`: `FMOD_GOF2.fev` for the low-memory path, otherwise `data/audio/FMOD_GOF2.fev`. Initialization loads the project, resolves categories `master`, `music`, `sfx` and `voice`, and stores project index zero at object offset `+0x2404`.

## Event lookup and playback

`FModSound::play(int, Vector*, Vector*, float)` at `0x932f4` rejects a missing project, event ID above `0x8f4`, or missing event system. Empty slots first resolve an event using `FMOD_EVENT_INFOONLY` mode `4`. A successful category query provides the actual category index. Category zero records the music event ID, indices above two return, and enabled state is read at `categoryEnabled[index + 1]`.

Playback applies the default/down pitch and any requested nonzero pitch. Optional position and velocity are passed to `Event::set3DAttributes`. If the event's `purge` property is one, its ID is stored in the first free `fxSlots` entry. The final event is resolved in `FMOD_EVENT_DEFAULT` mode `0` and started.

For `updateEvent3DAttributes` at `0x935a8`, invalid-handle result `0x24` triggers a fresh information-only lookup. A valid category index and enabled flag are checked before cached position/velocity are updated. On successful update with restart requested, state bit `0x8` leads to a stop and restart. The information-only event is then replaced by a default-mode event for playback.

## Categories and stopping

`enableCategory(int, bool)` at `0x93288` updates the category flag. Disabling calls the category's `stopAllEvents` virtual method. Enabling category one with an existing music event calls `play` again for that event. `stopAllSoundFXEvents` uses the category stop method for sound-effect categories. Music cue and parameter methods route through `MusicSystem` virtual methods; category volume routes through `EventCategory::setVolume`.

`fadeOutNow()` at `0x93550` returns if no current music event exists or it is already the fade target. Otherwise it calls `setParamValue(0, currentMusicEvent, 0.1f)`. `FModSound::stop(Event*)` at `0x9357c` returns `this` for a null event and calls `Event::stop(false)` for a live event.

## Listener updates, event cleanup and progress

`FModSound::updateAll(...)` at Android ARM `0x92ff0` passes listener index zero and the position, up, velocity and forward vectors—in that order—to `EventSystem::set3DListenerAttributes`, then calls `EventSystem::update()`. When a tracked event finishes, its parent group receives `freeEventData(event, false)`; the playback path uses the same cleanup call when reusing an occupied slot. These calls and vector layout are source-backed, while live listener behavior has not been exercised.

`FModSound::getPlayingProgress(int)` at `0x93988` reads FMOD event info and returns `positionms / lengthms`, using the corresponding 32-bit millisecond fields. The original path has no zero-length guard; zero-duration behavior is therefore not established. The silent Android adapter reports no event and clears the output fields, so no playback progress is expected from that configuration.

## Reverb preset contract

`enableReverb(int)` at `0x938b8` checks the requested preset against FMOD's preset count and current selection, stores the selection and applies the returned 80-byte properties structure. `disableReverb()` at `0x9392c` applies FMOD's `FMOD_PRESET_OFF` properties and sets the stored preset to `-1`. The recovered off preset is a defined FMOD structure, not an all-zero buffer. Static ARM call targets are confirmed; live audible reverb and full ARM32 shared linking remain unverified.

## Settings UI bridge and stored audio values

The Android options window is one `MenuTouchWindow` state machine: state 3 is the options overview, state 7 is audio, state 8 is controls, and state 11 is the iPad HUD-layout editor. These state numbers identify control flow, not localized text or UI resources.

The audio controls store normalized `float` values in `GameSettings`. Dragging a volume slider updates the corresponding FMOD category, while mute controls call `FModSound::enableCategory` and update their stored flags.

| Setting | Native storage | Observed category behavior |
| --- | --- | --- |
| SFX volume | `GameSettings+0x00`, float `[0,1]` | Category 1; slider index 1 |
| Music volume | `+0x04`, float `[0,1]` | Category 2; slider index 2 |
| Speech/ambient volume | `+0x08`, float `[0,1]` | Category 3; slider index 3 |
| Master category | No individual slider field in this UI | Category 0 has no separate mute button in the reviewed menu route. |

Additional control settings include sensitivity at `+0x14` or `+0x18` depending on the active preset, Y-axis inversion at `+0x11`, accelerator calibration X/Z floats at `+0x1c/+0x20`, gamma/contrast at `+0x2c`, and quality/resolution scale at `+0x44`. The menu applies the selected audio values through engine calls; the exact platform-specific HUD anchor remapping is not included here.

Source: `gof2_menutouchwindow_settings_hud_audio_evidence_ru.md`, Android and iOS menu-method analysis. The iPad anchor coordinates, localized text IDs, texture/image IDs, extracted UI assets and Godot settings implementation are excluded.

## Build and evidence scope

| Evidence | What it establishes | Limit |
| --- | --- | --- |
| Original ARM code and FMOD exports | Call order, lookup modes, categories, properties and virtual method routes. | Does not prove every event in every gameplay scene is correct. |
| Focused ARM comparisons and source extraction | Selected recovered methods follow reported control/data flow. | Similarity values differ by method; most are not byte-exact. |
| ARM64 silent path | The separately authorized silent implementation returns without contacting FMOD. | No audio playback is expected from this configuration. |

No FMOD project or game audio resources are included. These findings describe native event-system behavior rather than audible output quality.

## ARM64 port boundary and engine-sound dispatch

The reviewed ARM64 configuration uses an explicit silent compatibility adapter because the original Android ARMv7 FMOD Ex event library is unavailable as an ARM64 binary in that port. In this mode, `FModSound::init` skips the event bank, leaves the system/music/initialized state empty, and event lookups produce no sound. This is a port scaffold rather than recovered FMOD playback behavior; host smoke evidence covers the no-bank path, not an Android device.

The original Android ARM `FModSound` constructor at `0x92b70` calls `AEFile::GetAppRootDir` at `0x92b8a` and stores the returned pointer as borrowed state. Its lifetime has not been verified. A separate 64-bit object-size review found the original 32-bit allocation was too small for the larger 64-bit object; the ARM64 port allocates the platform-sized object while preserving the original ARMv7 route.

On ARM64, `KIPlayer::PauseEngineSound`, `PlayEngineSound`, `ResumeEngineSound` and `StopEngineSound` check the player and engine-sound event before calling the corresponding typed `Player` methods. The Android ARM entry points are `0xa617e`, `0xa6192`, `0xa61a8` and `0xa61be`, respectively. Resume passes `false`; play passes the event ID and a null third argument. This repairs dispatch routing but does not enable ARM64 sound output.

## Player engine-sound gates

Android ARM `PlayerEgo::PlayEngineSound` (`0x9a550`) and `StopEngineSound` (`0x9a5ec`) gate their path on engine equipment of sort 38, a non-alien orbit, positive gamma-ray damage and a valid engine sound ID at `PlayerEgo +0xb4`. The stop method suppresses this branch at docking point 1. When the gate passes, both methods first call `FModSound::play` for that event; the play method then calls `Player::PlayEngineSound` with the ship sound resource stored at `+0x1c`, while the stop method calls the corresponding player stop method. The method bodies and call order are static Android evidence; an extracted-method smoke covered gate cases, but live audible output remains unverified.

`PlayerEgo::dockToDockingPoint` calls `PlayEngineSound` at `0x9fa7e` and `0x9fc0a` on its docking/undocking path. The exact sound content is intentionally not enumerated. `PlayerFighter::update(int)` at `0xdcfd8` stops the associated player's engine sound in states 3 and 4; otherwise it updates the Player with sound enabled only when state is not 5 and FOV is not `-1`. This is a bounded prelude finding, not a reconstruction of the entire Fighter update or its later combat logic.

## Interface and dialogue feedback

`TouchButton::OnTouchBegin` and `OnTouchEnd` request interface sounds only after their respective hit/release conditions pass. `DialogueWindow::OnTouchEnd` routes voice stops, page-change stops and a dialogue music change through `Globals::sound`; the choice-result order and retained choice window follow the original Android call flow. The individual UI sound IDs and dialogue text/resource IDs are omitted.

In Android `MenuTouchWindow::OnTouchMove` at `0x12a33c`, the options route checks `tryToStopMusicForBGMusic`; when it returns zero, slider 1 updates category 1 volume. Sliders 2 and 3 update their corresponding categories regardless of that result. `OnTouchBegin` uses the ordinary non-positional `FModSound::play` overload for button feedback. Slider values are passed through as floats; live UI/audio behavior remains unverified.

Saved audio options are loaded by `RecordHandler::loadOptions` at `0xcd704`; the original ARM passes category indices 1, 2 and 3 to both `enableCategory` and `setVolume`. The same category mapping is used by `Globals::loadSettings`. This establishes the native category arguments, but the reviewed loader still has unresolved singleton wiring and does not establish a runnable end-to-end settings load.

Closing station windows also resets the current music event parameter to zero, with the `resetLight` call order depending on whether the closed window is the star map or mission window; the status window path has no light reset. See [cargo, trade and station offers](trade-cargo.md) for the station interaction context.

The station initialization route replaces the active sound-resource list and registers station sounds before continuing its state transition; the exact identifiers and ordering are omitted. `SpaceLounge::getSoundId(Agent*)` at `0x1714f8` uses a special-text check for offer 1, while other offers first take a 30% random override branch. Only the offer-1 path checks the special dialogue-text cases. The sound and text IDs are game data and are intentionally not listed.

## Dialogue lookup and repair-beam audio

`Globals::getDialogueSoundId(int, Agent*)` at Android ARM `0xe5818` looks up a dialogue key in a native key/sound mapping and retains an agent-specific fallback. `DialogueWindow` and `Radio` are callers. The mapping values and raw table are game data and are not reproduced here.

`RepairBeam::RepairBeam` (`0xa7100`) and `RepairBeam::update` (`0xa72f8`) use the shared `Globals::sound` service for sound play/stop and 3D position updates. The event choice comes from a native ship-to-event mapping; the mapping contents are omitted. Source comparison confirms the static route, but beam rendering, healing and audible output were not validated on a device.

Player construction resolves its sound-registration service through the initialized `Globals::globals` singleton. The original Android image exports that singleton at `0x2181d0` and references it through GOT slot `0x210218`; this corrects a separate null `gGlobals` alias in the reviewed port. These addresses describe symbol linkage, not resource contents.

## Related entries

- [Flight HUD and ship control](flight-hud.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Source register](sources.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`FMOD_INIT_LANGUAGE_ARM_2026-11-06.md`, `FMOD_PLAY_ARM_2026-11-06.md`, `FMOD_EVENT_LOOKUP_ARM_2026-11-06.md`, `FMOD_MUSIC_CATEGORY_ARM_2026-11-06.md`, `FMOD_FADE_STOP_ARM_2026-11-06.md`, `FMOD_PLAYING_PROGRESS_ARM_2026-11-02.md`, `FMOD_REVERB_ARM_2026-11-06.md`, `FMOD_LISTENER_EVENT_CLEANUP_ARM_2026-11-06.md`, `ARM64_SILENT_AUDIO_ADAPTER_2026-10-26.md`, `FMOD_APP_ROOT_ARM64_LINK_2026-10-25.md`, `KIPLAYER_AUDIO_DISPATCH_ARM64_2026-10-26.md`, `PLAYER_EGO_ENGINE_SOUND_ARM_2026-10-14.md`, `PLAYER_DOCK_ENGINE_SOUND_ARM_2026-11-06.md`, `PLAYER_FIGHTER_UPDATE_AUDIO_ARM_2026-10-21.md`, `PLAYER_EGO_HUD_SOUNDS_ARM_2026-10-20.md`, `DIALOGUEWINDOW_TOUCH_SOUND_ARM_2026-10-31.md`, `TOUCHBUTTON_TOUCH_SOUND_ARM_2026-10-12.md`, `MENUTOUCH_AUDIO_SLIDER_ARM_2026-11-05.md`, `MODSTATION_TOUCH_END_AUDIO_ARM_2026-11-03.md`, `KIPLAYER_ENGINE_SOUND_ARM_2026-11-06.md`, `REPAIRBEAM_TARGET_AUDIO_ARM64_2026-10-26.md`, `GLOBALS_DIALOGUE_SOUND_PAIRS_ARM_2026-10-11.md`, `ARM_PLAYER_EGO_GLOBALS_SOUND_CALLS_2026-10-28.md`, `MODSTATION_SOUND_RESOURCES_ARM_2026-11-03.md`, `RECORD_ANDROID_OPTIONS_AUDIO_CATEGORIES_2026-10-24.md`, `SPACELOUNGE_SOUND_SPECIAL_ARM_2026-11-02.md` and `gof2_menutouchwindow_settings_hud_audio_evidence_ru.md`. Game sound-event tables, exact resource mappings and asset-validation details remain omitted.
