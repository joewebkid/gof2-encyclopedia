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

## Build and evidence scope

| Evidence | What it establishes | Limit |
| --- | --- | --- |
| Original ARM code and FMOD exports | Call order, lookup modes, categories, properties and virtual method routes. | Does not prove every event in every gameplay scene is correct. |
| Focused ARM comparisons and source extraction | Selected recovered methods follow reported control/data flow. | Similarity values differ by method; most are not byte-exact. |
| ARM64 silent path | The separately authorized silent implementation returns without contacting FMOD. | No audio playback is expected from this configuration. |

No FMOD project or game audio resources are included. These findings describe native event-system behavior rather than audible output quality.

## Related entries

- [Flight HUD and ship control](flight-hud.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Source register](sources.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`FMOD_INIT_LANGUAGE_ARM_2026-11-06.md`, `FMOD_PLAY_ARM_2026-11-06.md`, `FMOD_EVENT_LOOKUP_ARM_2026-11-06.md`, `FMOD_MUSIC_CATEGORY_ARM_2026-11-06.md`, and `FMOD_FADE_STOP_ARM_2026-11-06.md`.
