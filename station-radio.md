**English** · [Русский](ru/station-radio.md)

# Station radio scene and timing

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · `ModStation` and `Radio`**

The campaign radio branch allocates a `Radio`, four `RadioMessage` entries and a scroll box, then `ModStation::OnUpdate` moves the scene and `OnRender2D` applies a fade. The Android ARM reports establish the native state and timing formulas below. Message text, image IDs and sound-resource IDs are omitted; live presentation and audio remain unverified.

## Campaign radio setup

`ModStation::OnTouchEnd(int,int,void*)` at `0xd7600` has a branch for campaign step `0x2b`. It removes the dialogue mission, installs `Mission::empty` as the campaign mission, clears the dialogue-window state, changes the current music event and starts the radio event. It allocates a `Radio` object at `ModStation +0x54` and an array of four `RadioMessage*` entries at `+0x58`. The array is passed to `Radio::setMessages`.

The branch allocates a `ScrollTouchBox` at `+0x98`, sized from screen width with a 100-unit margin and height 5,000; it uses centered text alignment. The image position vector at `+0x104` has X=50 and Y=`imageHeight + screenHeight + screenHeight/2 + 10`. Station timer words `+0xb4/+0xb8` are initialized to `-12000/0`, and radio state byte `+0x60` is set. The original source also creates an image and four conditional message records; their game-resource payloads are not reproduced.

The constructor `Radio::Radio()` at `0x154f7c` obtains box width and Y placement from global layout values and centers the box using screen width. The ARM allocation and field reads identify `lastMessageShown` at `Radio +0x2c`, sound ID at `+0x30` and box Y at `+0x40`; the eight bytes at `+0x20` remain unnamed.

## Scroll timing

The radio update reads its Y anchor from `ModStation +0x108`. Elapsed time is in milliseconds. The original ARM literal decodes to approximately `-0.03f`, and both scroll branches apply that negative displacement:

```text
displacement = -0.03 × elapsedMilliseconds
anchorY += displacement
```

When the anchor reaches or crosses half the screen height, the code starts a 4,000 ms hold. Once the hold timer at `+0xb8` is nonpositive, the later scroll-box positioning path applies the same upward displacement. An earlier reconstruction used a positive sign in this later branch; the original instruction literal establishes the negative sign. Exact visual motion and timer cadence were not tested in-game.

The radio-step initializer writes `-12000` to `+0xb4` and `0` to `+0xb8`. The pair is loaded and stored together in the ARM trace; the earlier use of the separate reward threshold as the radio timer was corrected. `ModStation +0x108` remains described as a Y anchor rather than assigning it a broader ownership meaning.

## Render fade

For timer values from `-6000` through `-1`, `ModStation::OnRender2D` at `0xdb810` adds 6,000, converts to float, divides by the original literal `-6000.0f`, then adds 1:

```text
alpha = (timer + 6000) / -6000 + 1
```

This gives alpha `0.5` at timer `-3000`. The sign matters: using `+6000.0f` produces `1.5` at that midpoint and does not match the original ARM literal. Other timer gates and drawing calls are outside this formula summary. No rendered image was captured from the game.


## Update, rendering and campaign handoff

`ModStation::OnUpdate()` at `0xd9c78–0xdaabc` advances elapsed time through the injected application manager at `+0x08`, then updates sound, layout, playing time, the credits button and achievements. The playing-time guard reads the DLC/window byte `+0x62`; it is not a byte inside the elapsed-time accumulator. The `Globals::enterSpaceLounge` relocation branch sets alarm byte `+0xd8`, sets sound parameter 2.0, stops event `0x7a` and plays `0x6c`.

The radio phase at `0xda144–0xda374` advances station timer `+0xb4`. When it crosses `-6000`, the cutscene is replaced with mode 2 and rotation speed `0.00003f`, then updated with the frame delta. The `Radio` object at `+0x54` supplies `lastMessageShown()`. After the final message, the image Y vector at `+0x104` moves by the confirmed `-0.03` per millisecond; hold time is stored at `+0xb8`, and the `ScrollTouchBox` at `+0x98` is repositioned from image height `+0x5c` and half the screen height.

At radio timer `+0xb4 == 136001`, the original calls `Status::nextCampaignMission(true)`, clears `Globals::switch_to_target_setting`, selects application module 5 and clears radio state byte `+0x60`. In the render path, `ModStation::OnRender2D()` at `0xdb810` calls `Radio::draw(timer, nullptr, nullptr)` while the radio state is active. After the last message it draws image `+0x5c` with placement flags 20 and 68 and centers the scroll box. The timer-based screen fade uses the previously documented `-6000..-1` expression, and the cutscene renders only while its timer is greater than `-6000`.

```mermaid
flowchart LR
  U[ModStation::OnUpdate(dt)] --> T[Advance +0xb4 timer]
  T -->|cross -6000| C[Replace/update mode-2 cutscene]
  T --> R[Radio::lastMessageShown]
  R -->|messages remain| D[Radio::draw]
  R -->|last message| H[Scroll hold and upward movement]
  T -->|136001| N[Status::nextCampaignMission(true)]
  N --> F[Clear radio state and switch module]
```

The module manager and Canvas fields at `ModStation +0x08/+0x04` are supplied by `ApplicationManager::RegisterApplicationModule` through `SetApplicationManager`; they are not initialized by the station constructor. Static ARM builds and disassembly comparison confirmed the typed fields and call path. The full radio scene, actual audio, text/image timing and final screen composition remain unverified in-game.## Evidence boundary and related entries

These are static Android ARM findings with source-extracted and build checks reported by the research notes. They do not prove that the radio scene plays, that the text and image choices are correct at runtime, or that its layout matches the original screen.

- [Station module lifecycle and input routing](station-lifecycle.md)
- [Audio events and FMOD integration](audio.md)
- [Campaign progression and mission records](campaign.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`MODSTATION_CAMPAIGN43_RADIO_ARM_2026-11-03.md`, `MODSTATION_RADIO_SCROLL_DIRECTION_ARM_2026-11-03.md`, `MODSTATION_RADIO_FADE_ARM_2026-11-03.md` and `MODSTATION_RADIO_UPDATE_RENDER_ARM_2026-11-03.md`.
