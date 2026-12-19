**English** · [Русский](ru/roadmap.md)　 /　 [Home](README.md)

# Publication roadmap

**Updated 20 December 2026 · Ongoing bilingual encyclopedia build**

The encyclopedia now has paired English/Russian entries for rendering, transforms, persistence, runtime/ABI, world/campaign, input/audio and flight/combat findings, including station MissionsWindow, mission-generation, native AEM/PaintCanvas resource builders, native font metrics, Hangar text placement, StarMap resource selection, Android `String` storage/operations and tagged text, random-name composition, bump/no-texture, EnergyShield and ColorMixAdd shader contracts and 2D line dispatch, HUD event queue presentation, the `Hud` ARM32 object/layout and selected draw/init recovery boundaries, hit-direction timers, steering/action masks, mining-progress gates, touch/menu/cargo lifecycles, mission/camera panel rules, Android event routing/time arguments, the explicit HUD source-shape versus byte-match boundary, ARM64 refraction UV uniform selection and port/build/runtime gates, Retina-phone layout metrics, Radar cross-architecture offsets, particle mesh-trail allocation, weapon-position consumers, FileRead ownership, GL material-call initialization, material registration with missing texture inputs and generic station-market selection, configuration callbacks, Engine state defaults, cross-version J2ME corroboration, post-effect/FBO dispatch, Explosion math/global recovery, fire-streak generation, gas-cloud explosion behavior, Galaxy distance, item-catalog runtime, GameData application-data layout, Android localization, section-aware ABI alias accounting, historical project-note triage, Hangar contracts and menu-state/load-save routing and camera-relative StarSystem backdrops, iOS/J2ME data structures and cross-version boundaries, Radar target-lock and HP/EMP behavior, upstream-confirmed HUD reset state, and profile-bounded Android Layout formulas, WantedWindow selection, draw and touch contracts, PlayerEgo flight/docking/cloak/emergency/revival behavior, PlayerAsteroid projection/force/update dependencies, PlayerEgo autopilot bank and volatile-cargo/gamma gates, level particle-set handles, PlayerFighter route/trail/state/death branches, and shared crosshair coordinate routing; SentryGun native behavior was cross-checked against the existing combat entry, while Godot-only rendering audits are explicitly excluded. The source corpus remains only partly reviewed; 2,034 of 2,536 inventory rows have a reviewed disposition or published summary; 502 remain inventory-only.

## Completed publication batches

| Batch | Coverage | Status |
| --- | --- | --- |
| Foundation | EN/RU navigation, evidence guide, source inventory and link checker | Published |
| Engine behavior | AERandom, transforms, geometry and rendering pipeline | Published |
| Runtime and data | Android JNI/frame lifecycle, save envelopes, open-space/station data and StarSystem | Published |
| ABI | Vtables, ARM32 result storage and isolated ABI probe | Published |
| Android ARM64 port evidence | Static build, libzip/crypto probes, strict link closure and limited device-startup observations | Published EN/RU; no stable playable session claimed |

## Newly published batches

| Batch | Coverage | Status |
| --- | --- | --- |
| PlayerEgo beams, protection and rendering | Beam update order, supernova protection constructor, MovingStars allocation gate and Liberator shutdown | Published EN/RU; constructor/update fixtures and missing texture limit recorded |
| Combat and weapons | Collision dispatch, bounds, shooting, projectiles, turrets and fighter firing gates | Published in English and Russian; runtime limits stated |
| Flight controls | Pitch/yaw formulas, manoeuvres, waypoint, boost and jump-drive charging | Published in English and Russian; source rows linked |
| Shader dispatch | Mesh-mode selection, shader registration and selected program interfaces | Published EN/RU; embedded sources are not reproduced |
| Post-effects | Bloom/Glow/Blur render targets, mode gates and projection/matrix state | Published EN/RU; live image output remains unverified |
| Main-menu startup | Global services, staged loading and observed initialization failures | Published EN/RU; complete stable startup remains open |
| Materials and ship fitting | Material creation, ambient sentinel, equipment binding and lighting correction | Published EN/RU; per-ship resource tables excluded |
| Resource loaders | AEM/AEI mesh, image, font and texture contracts | Published EN/RU; parser codes and evidence limits recorded |
| Campaign transitions | Selected `Status::nextCampaignMission` branches, mission-slot rules and ship/cargo/blueprint/visibility side effects for steps 10–90 | Published EN/RU; full 162-step reconciliation and live campaign remain open |
| PlayerEgo constructor and ABI anchors | Cloak/emergency initialization, recharge thresholds, saved material mode and selected ARM32 offsets | Published EN/RU; selected fields only, object-size match is not full ABI proof |
| PlayerFighter movement and lifecycle | Constructor constants, normal steering and angle history, matrix/bank application, landmark/enemy reactions, reset/cloak/revive contracts | Published EN/RU; method fixtures only, full-frame behavior remains open |
| PlayerFighter state and docking | State 3–6 transitions, state 8 approach, state 9 dock wait, boost response and push contract | Published EN/RU; mocked mission/navigation dependencies and full-frame limits recorded |
| PlayerFighter target and wingman routing | Ordered/random target search, wingman validation, allegiance, route handoff and follow-camera bounds | Published EN/RU; unresolved update branches and frame behavior stated |
| Station module | Entry/exit gates, keyboard action gates, child-window state, DLC/Hangar/Lounge close, rendering, suspend/resume and cleanup | Published EN/RU; live station behavior remains unverified |
| Mission cargo and delivery | Type-specific cargo effects, reward threshold/overrides, pending delivery and purchase-result fields | Published EN/RU; delivery and end-to-end purchase remain unverified |
| Station radio | Campaign-step setup, `-0.03` scroll velocity, hold timer and alpha equation | Published EN/RU; live audio and rendering remain unverified |
| Status and wanted movement | Mission sentinel, station stack/departure, saved routes, orbit masks, hardcore option and achievement counters | Published EN/RU; cross-system pathfinding remains unverified |
| Save record pointer layout | Typed ARM offsets, native pointer sidecars, preview strings and limits of pointer-width smoke | Published EN/RU; full save/reload remains unverified |
| Status station selection and new-game setup | Planet-array pointer types, station-ID resolution, resetGame catalog setup and host-fixture boundaries | Published EN/RU; platform runtime and station-to-flight remain unverified |
| Status pointer and gamma float ABI | `getAgents` host pointer-width contract and `getGammaRayDamagePerSecond` return type with similarity/test caveats | Published EN/RU; gamma behavior remains untested in game |
| Agent mod-offer price table | Four recovered price percentages, fallback and data-vs-instruction verification boundary | Published EN/RU; live offer cases remain unverified |
| Agent mission string copy | Explicit temporary-copy path and conditional null-input behavior | Published EN/RU; the null-input gameplay path is unverified |
| ChoiceWindow and medal dialogs | Modal services/layout, sizing, medal result paths, TouchButton array ownership and open Achievements data | Published EN/RU; full modal/game runtime remains unverified |
| Medal awards and StatusWindow | Achievement thresholds and award state, medal-list UI positions, requirement hints and unresolved live runtime | Published EN/RU; actual interactions remain unverified |
| AMeshMerger render dispatch | ARM32 field layout and typed PaintCanvas transform draw call | Published EN/RU; device rendering remains unverified |
| Android store JNI surface | SKU index getters, consumable/premium callbacks, item-info allocation/reset and cheat callback registration | Published EN/RU; billing and device lifecycle remain unverified |
| Android file interface | Disk/ZIP/JNI branches, read/write/close, no-op mutators, archive precedence and source-extracted host boundaries | Published EN/RU; JNI environment initialization and live Android file I/O remain unverified |
| Android localization and integer JNI returns | Country-to-language mapping, native locale handoff, `()I` return ABI and raw flag boundaries | Published EN/RU; runtime locale timing and live Java values remain unverified |
| Android NFC bridge and credit-pack results | Device queries, menu and virtual-input predicates, premium and credit-pack requests/callback, restore and free-credit JNI calls | Published EN/RU; configured Java class and external actions remain unverified |
| ARM32 camera culling and haptics | Point/sphere frustum gates, gravity/orientation matrix, four-argument ABI, vibration forwarding and device-info result layout | Published EN/RU; real culling and physical haptics remain unverified |
| EaseInOutMatrix interpolation | ARM32 constructors/layout, endpoint setup, quaternion and position deltas, `2π` sine weight, phase clamps and focused-validation limits | Published EN/RU; live animation remains unverified |
| HackingGame minigame | ARM32 fields, direct image-handle outputs, shared RNG/audio globals, tile/arrow formulas and remaining render evidence gap | Published EN/RU; screen and sound remain unverified |
| Main-menu lifecycle and touch routing | Recovered Globals map, preview option byte, logo/text rendering, soft-float volume bits and cinematic steer/fire touch-ID forwarding | Published EN/RU; device UI/audio and complete ARM32 shared link remain unverified |
| Bounding volumes and collision geometry | 28-byte vtables, sphere/AAB formulas, child mutation loops, Level record scaling, aggregate projection and culling flag boundary | Published EN/RU; game collision/culling remains unverified |
| SpaceLounge encounters and offers | Station layout/rendering, ARM32 touch and keyboard branches, conversation construction, offer transactions and UI state | Published EN/RU; runtime interactions remain unverified and several branches remain open |
| CutScene cameras and processing | ARM32 time layout, camera modes, race-specific transforms/animation, fog, turret geometry and ship replacement | Published EN/RU; host fragments/static builds do not verify gameplay or GPU output |
| Particle systems | Settings ABI, base emission, Sprite and Mesh behavior, UV/RNG branches, trail geometry, manager dispatch and evidence boundaries | Published EN/RU; full Android renderer/GPU/runtime remains unverified |
| Mesh data, loading and ownership | AEM/enhanced parsing, bounds semantics, material cloning, VBO upload, release ownership and merger EABI calls | Published EN/RU; native parser/runtime and GPU lifecycle remain unverified |
| MissionsWindow | Screen initialization, campaign/freelance content, map reset, update routing, touch ABI and close contract | Published EN/RU; complete Android UI operation remains unverified |
| Mission generation and reward presentation | Stage-one mission dispatch, creation branches, agent-offer text, target fields and reward banner | Published EN/RU; end-to-end gameplay and full device UI remain unverified |
| Shader interfaces and rendering state | Embedded program families, input bindings, dirty-byte ABI, engine shader arrays/update calls and canvas/sprite integration | Expanded EN/RU; GLSL payloads and visual-parity claims excluded |
| PaintCanvas rendering and resource paths | Transforms, camera/projection, resource lifecycle, sprite/mesh traversal, blend/clip/fog, FBO and DrawImage2D dispatch | Expanded EN/RU; live rendering, GL context recovery and device picking remain unverified |
| Cross-system rendering callers | Shared Canvas/shader state, HUD, player/effect renderers, StarSystem, Sprite, mining and resource texture contracts | Published EN/RU summaries; assets and unverified runtime output excluded |
| Native font loading and glyph rendering | Android font-resource flow, UTF-16 metrics, glyph advances, clipping and DrawString contracts | Published EN/RU; assets excluded, runtime text output unverified |
| ObjectGun lifecycle and rendering | Constructor bindings, update/turret offsets, teardown order, enemy forwarding, render matrix ABI and mesh replacement | Expanded EN/RU; live GPU output and full update behavior remain unverified |
| Engine render state and station material links | AfterGLInit mesh ABI, shared byte flags, first texture-slot target and bounded station material linkage | Published as EN/RU summaries; IDs/payloads excluded and live equivalence remains unverified |

| Galaxy and Status pointers; planet-name RNG | Station/system pointer contracts, `Galaxy::getStation` lifetime, and `Globals::getRandomPlanetName` global RNG source | Published EN/RU; host fixtures and device-runtime limits stated |

| SolarSystem ownership and discovery | Constructor/getter string-copy ABI, array release, discovery globals and Android station/race lookup tables | Published EN/RU; game discovery runtime remains unverified |

| HUD mission, cargo and gamma panels | Mission dispatch, cargo/passenger/production formulas, volatile overlay, gamma widths/table and soft-float return contract | Expanded EN/RU; reports differ on one timer gate and live HUD/damage remain unverified |

| Level and PlayerStation entry | Landmark branches, stream-out placement, Station constructor/byte ABI, collision transforms and partial native gate boundaries | Expanded EN/RU; missing gates and incomplete runtime stated; game resources excluded |

| System routing, standing and catalog cross-check | `Standing*` ABI, standing bars, path result/order and bounded 34-system/135-station catalog verification | Published EN/RU; no-route ownership, full UI/game runtime and stochastic movement remain unverified |

| StarSystem sun pose, supernova and fixed-function light gate | ARM orbit transform constants, supernova animation handoff and bounded Pan lighting/ETC1 gate evidence | Expanded EN/RU; assets omitted and full constructor/Level stage remain incomplete |

| Engine particle setup and SpriteSystemDraw | Per-nozzle emitter settings and typed matrix/mesh queue contract; KIPlayer target-array release | Published EN/RU; renderer, allocator and populated-target runtime remain bounded/unverified |

| Freelance mission types and station agent offers | GOF2 selector range/pool and bounded production-agent/mission fixture results; GOF1 adapter material excluded | Published EN/RU; random continuity, full mission matrix and live transition remain unverified |

| Cutscene permission and mission-success touch routing | Mission/state skip gates, mission completion checkpoints, cargo conversion and child-window close return protocol | Expanded EN/RU; large touch dispatcher and live menu behavior remain unverified |

| Binary loader paths, dock-space floats and ticker records | Core loader calls, raw float read overload and 59-record/seven-word ticker contract | Published EN/RU; no game binaries/payloads, loader runtime and full news UI remain unverified |

| Save-record pointer and I/O path | Typed reader slots, global catalog lookups, scalar/string I/O wiring and corrected raw byte-array write | Expanded EN/RU; final executable, hash cycle and real save/reload remain unverified |

| Backup saves, migration and extended records | Slot-count/backup ordering, typed array release, constructor strings, hint/version tag and load cleanup | Expanded EN/RU; synthetic host fixtures only, real save/load remains open |

| Preview serialization, migration slots and Android language handoff | Difficulty and typed preview pointers, bounded preview roundtrip, slot count/path edge and `GameText::setLanguage` argument contract | Published EN/RU; real saves/settings and Android runtime remain unverified |

| ParticleSystem ABI and manager/render dispatch | ARM object sizes/fields, update/add-system gates, init selectors, texture/UV routes and asymmetric mesh selector | Expanded from workspace audits EN/RU; GPU/runtime and unverified tail fields remain bounded |

| Level emitter selection, tint and supernova motion | Six ordinary systems, mission-80 pair, set-7/set-8 colour packing and normalized light-direction velocity | Expanded EN/RU; source configuration does not establish visual output |

| Native AEM mesh decoding and PaintCanvas resource builders | Version/attribute stream distinctions, bounded tangent/keyframe semantics, resource mesh cache/clone behavior, material chain and transform-child ownership | Expanded EN/RU; parser bodies are non-exact and live Android/GPU behavior remains unverified |

| Native font-set and glyph metric evidence | Font-set record shape, UTF-16 lookup, glyph width/advance and spacing contract | Expanded EN/RU; atlas payloads and mixed J2ME/Godot claims excluded |

| Hangar text placement and exhaust-note triage | Native header/box/row/footer text formulas merged; project-specific exhaust implementation and resource inventory reviewed and excluded | Published EN/RU for native formulas; visual behavior and device rendering remain unverified |

| StarMap resource selection cross-check | Android `textureIndex`-derived map mesh resource formula verified across the bounded main family; PC hook details and asset catalog excluded | Expanded EN/RU; special variants use separate handling |

| Android `AbyssEngine::String` layout | ARM32 12-byte object fields and selected method entry points cross-checked against the local class declaration | Expanded EN/RU; third-party discussion and unverified claims excluded |

| Android String operation family | Eleven ARM reports merged across object layout, empty strings, integer/float conversion, append, substring and language-gated reverse | Published EN/RU; original-runtime boundaries and deliberate safe allocation difference documented |

| Inline color tags, bounded text and HUD String lifetimes | `<c:...>` parser/draw contract, width-bounded ellipsis, Hangar/ListItem tag/copy ABI and HUD temporary/packed-state findings | Expanded EN/RU; UI/device output remains unverified |

| HUD event queue, banner and progress state | Reserved queue slot, timers/removal, banner alpha/slide, kind colors, challenge blink and dock/jump/cloak/mining progress contracts | Expanded EN/RU; event assets and live HUD output remain unverified |

| HUD ARM32 layout and init/draw recovery boundaries | `sizeof(Hud) = 0x53c`, confirmed member spans, `Hud::init` coordinate/call-frame shape, selected `Hud::draw` lifetimes and snapshot-specific instruction comparisons | Expanded EN/RU; functions remain nonexact and the complete renderer/device output is unverified |

| HUD hit indicators and action state | Direction flags and 300 ms timers, steering gates and coordinate pairs, tutorial-fire versus autofire state, delayed-secondary lifecycle and mining-progress predicate | Expanded EN/RU; combat and rendered behavior have not been verified in game |

| HUD touch lifecycle and outer draw ownership | Low-byte pause view of the 32-bit mask, touch-slot transitions, menu array release, asymmetric hit regions, cargo event tokens and `MGame::OnRender2D` boundary | Expanded EN/RU; selected ARM comparisons only, live hit-testing remains unverified |

| HUD mission, challenge and camera panel contracts | Mission 12/184/174 dispatch, cargo/passenger/production formulas, ordered volatile-force comparison, challenge/orbit String lifetimes, reticle and dock/camera gates | Expanded EN/RU; renderer and in-game appearance remain unverified |

| Android HUD event dispatch and render time input | Event IDs 1–47, transfer-start asymmetry, important-event mask indexing and distinct HUD/Radio time arguments | Expanded EN/RU; localized payloads omitted and dispatch function remains nonexact |

| HUD source-shape metric and MGame touch routing | August 31 source-shape comparison kept separate from strict/link/byte metrics; selected unpaused action masks traced to `MGame::OnTouchEnd`, with `Hud::hudAction` confirmed as a no-op | Expanded EN/RU in HUD and flight-control entries; source-shape is not byte identity and paused touch prefixes remain incomplete |

| Refraction UV uniform, Retina-phone HUD metrics and Radar ABI | ARM64 `u_UvMatrix` source correction, profile-gated native Layout values and architecture-specific Radar member offsets | Expanded EN/RU; no game assets/device artifacts published, all-profile visual/layout parity remains unverified |
| Particle mesh-trail allocation | ARMv7 `getQuadCount` vtable call and shared emitter vertex-span formula, with bounded fixture result | Published EN/RU; per-asset ranges excluded |
| Controller-port report triage | Reviewed native gamepad design, main-release integration and remapping/map report; these describe GOF1 port additions, not original GOF2 behavior | Disposition recorded; content excluded from encyclopedia |
| Weapon mount loading, FileRead ownership and lit material call target | Raw weapon-position consumer contracts, station temporary-ID ownership, weapon-path string lifetime and `glMaterialfv` pointer initialization | Expanded EN/RU; resource payloads excluded, full runtime and live GL frame remain unverified |
| Player weapon path continuity and ship-parts loader | Bounded continuous fixture returned from `Level::createPlayer`; signed loader fields and unusual close/return paths recorded | Expanded EN/RU; fixture stops before `Level::init` completes, source resource unavailable |
| Per-ship material audit disposition | Reviewed the per-ship mesh/material/texture mapping series; retained only the general `MaterialCreate` behavior when a texture is missing | EN/RU behavior note published; all per-ship mappings and OBB findings excluded |
| Random names, agent fixture scope and generic market | Name-list selection/copy lifetime, distinct agent-test boundary and catalog-driven market gates/host properties | Expanded EN/RU; name data, catalog payload and per-station inventory excluded |

| Level::createPlayer allocation and entry gates | ARM Player/PlayerEgo sizes and offsets, equipment-slot boundary, Y-axis rotation and float-bit factors | Published EN/RU; fixtures stop before full PlayerEgo creation and Level stage-0 return |

| Screen projection and cross-version validation notes | Android ARMv7 GetScreenPosition overload predicates; bounded Kirito-variant projectile, UV-row and empty-mission cross-checks | Published EN/RU; variant boundaries retained, device rendering unverified |

| Stage-one mission population and spawn gates | Hostile route/counts, first-friend and freighter setup, dead-Fighter state, and bounded outpost/turret variants | Expanded EN/RU; forced/synthetic variants, omitted resource records and end-to-end limits stated |

| Level space construction and stage-zero return | Asteroid field, gas-cloud gates, jumpgate/wormhole landmarks, skybox branches, entry coordinates and bounded stage-zero return | Expanded EN/RU; assets, resource tables, live render and armed frame excluded/unverified |
| Layout windows and UI metrics | Constructor profiles, frame/window wrappers, fade, header/footer, help/tips, scrollbar, number formatting and reset contracts | Expanded EN/RU; host fixtures and ARM32 runtime boundaries stated |

| Layout windows and UI metrics | Constructor profiles, frame/window wrappers, fade, header/footer, help/tips, scrollbar, number formatting and reset contracts | Expanded EN/RU; host fixtures and ARM32 runtime boundaries stated |

## Remaining work

1. Continue content-reviewing the 2,536 inventoried Markdown records; 502 are still inventory-only. The native verification and second decomp checkouts overlap at 1,058 relative paths; 1,051 matched byte-for-byte in the initial comparison and seven differed. Workspace docs add a separate 197-file corpus, with 83 still awaiting content review.
2. Replace filename-only topic labels with reviewed topic and relevance decisions. Identify internal, remake-specific, obsolete, duplicated, sensitive or unsuitable source documents without publishing their contents.
3. Consolidate the remaining native reports by subsystem, prioritizing campaign/status, weapons/combat, UI/audio, resources/files, shaders/rendering and engine core.
4. Add English and Russian articles in the same change. Preserve source-specific build/version scope, addresses, formulas and contradictions. Cross-link class/method catalog entries as articles become available.
5. Reconcile all source rows with final article coverage, then run language/navigation and source-register audits before declaring completion.

## Current inventory status

`sources.csv` contains 2,536 Markdown paths with source-relative names, SHA-256, byte size and topic/category labels. As of the current progress snapshot, 2,034 of 2,536 rows have a reviewed disposition or published-summary link; 502 remain inventory-only. A registry row does not imply that the source contents have been analyzed. Do not copy entire source reports into the public encyclopedia without technical and publication review.

## Release rule

Draft English and Russian together. Verify claims against identified Android/iOS/source evidence and label host models, emulator runs, device observations, hypotheses and unknowns separately. Do not claim exact recovered formulas or coordinates where the source does not establish them. Exclude credentials, private paths, personal data, game binaries, extracted assets and full decompiled listings.
