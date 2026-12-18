**English** · [Русский](ru/catalog.md)

# Encyclopedia catalog

## Topic index


| Topic | Coverage |
| --- | --- |
| `PlayerEgo::update` | Method | [Collision and combat](combat.md) |
| `PlayerEgo::calcCollision` | Method | [Collision and combat](combat.md) |
| `PlayerAsteroid::collide` | Method | [Collision and combat](combat.md) |
| `PlayerStaticFar::collide` | Method | [Collision and combat](combat.md) |
| `Gun::collision` | Method | [Collision and combat](combat.md) |
| `Gun::calcLevelCollision` | Method | [Collision and combat](combat.md) |
| [Collision and combat](combat.md) | Player collision dispatch, strict bounds, Gun family and evidence limits |
| [Rendering](rendering.md) | Shader setup, mesh routing, post-effects |

| [Transforms](transforms.md) | Geometry basis, matrix operations, bounds and camera draw dispatch |

| [Save files](save-files.md) | Android and iOS hash envelopes, file I/O and slot paths |

| [Native ABI](native-abi.md) | ARM32 vtables, hidden returns and isolated runtime probe |

| [Android lifecycle](android-lifecycle.md) | JNI startup, engine singleton, touch queue and frame states |

| [Open space](open-space.md) | Camera framing, stream-out offsets and docking-point data |

| [StarSystem](starsystem.md) | Seeded construction, orbit slots, scale and flare lighting |

| [Mesh rendering](mesh-render.md) | Material propagation, shader and fixed-function draw dispatch |

| [Station lighting](station-lighting.md) | Sun direction, ambient and specular response, shadow-path evidence |

| [Flight HUD](flight-hud.md) | Touch queue, analog control boundary and ship response |

| [Audio events](audio.md) | FMOD setup, language, categories, playback and fade/stop |

| [Campaign](campaign.md) | 162-step dispatcher, mission ownership and dialogue counts |

| [Trade and cargo](trade-cargo.md) | Cargo stacking, station prices and offer confirmation |

| [File access](file-access.md) | Open modes, archive fallback, string reads and cleanup |

| [Asteroid mining](mining.md) | Layer mini-game, win/loss and ore/core handoff |

## Alphabetical terms

- `AEGeometry::render()` — [rendering pipeline](rendering.md)
- `AERandom` — [random number generator](aerandom.md)
- `Engine::ShaderInit` — [rendering pipeline](rendering.md)
- `PaintCanvas::CheckNUseRefractFBO` — [rendering pipeline](rendering.md)
- `PaintCanvas::DrawTransform` — [rendering pipeline](rendering.md)

## Class and function index

| Symbol | Kind | Entry |
| --- | --- | --- |
| `PlayerEgo::checkForTurret` | Method | [Collision and combat](combat.md) |
| `PlayerEgo::handleTurretView` | Method | [Collision and combat](combat.md) |
| `Level::createFighterTurrets` | Method | [Collision and combat](combat.md) |
| `PlayerTurret::update` | Method | [Collision and combat](combat.md) |
| `PlayerEgo::handleAutoTurret` | Method | [Collision and combat](combat.md) |
| `PlayerEgo::stopShooting` | Method | [Collision and combat](combat.md) |
| `PlayerFighter::update` | Method | [Collision and combat](combat.md) |
| `PlayerEgo::shoot` | Method | [Collision and combat](combat.md) |
| `ObjectGun::update` | Method | [Collision and combat](combat.md) |
| `ObjectGun::render` | Method | [Collision and combat](combat.md) |
| `Level::createGun` | Method | [Collision and combat](combat.md) |
| `AEGeometry` | Class | [Rendering](rendering.md) |
| `AEGeometry::render()` | Method | [Rendering](rendering.md) |
| `Engine::ShaderInit` | Method | [Rendering](rendering.md) |
| `PaintCanvas::DrawTransform` | Method | [Rendering](rendering.md) |
| `PaintCanvas::CheckNUseRefractFBO` | Method | [Rendering](rendering.md) |

- `ApplicationManager::OnUpdate` — [Android lifecycle](android-lifecycle.md)

- `gEngine` — [Android lifecycle](android-lifecycle.md)

- `ndk23_newrender` — [Android lifecycle](android-lifecycle.md)

- `ToJNI::renderstep` — [Android lifecycle](android-lifecycle.md)

- `Level::initStreamOutPosition`, `StarSystem`, `FileRead::loadSpacePoints` — [Open space](open-space.md)

- `StarSystem::StarSystem` — [StarSystem](starsystem.md)

- `StarSystem::render2D` — [StarSystem](starsystem.md)

- `StarSystem::initLight` — [StarSystem](starsystem.md)

- `Engine::RenderMesh` — [Mesh rendering](mesh-render.md)

- `Engine::ShaderSetActive` — [Mesh rendering](mesh-render.md)

- `PaintCanvas::MeshConvertToVBO` — [Mesh rendering](mesh-render.md)

- `PaintCanvas::MeshChangeMaterialIntern` — [Mesh rendering](mesh-render.md)

- `StarSystem::initLight`, `Engine::LightSetGlobalSceneColorAmbient` — [Station lighting](station-lighting.md)

- `Hud::touchBegin` — [Flight HUD](flight-hud.md)

- `Hud::touchMove` — [Flight HUD](flight-hud.md)

- `Hud::touchEnd` — [Flight HUD](flight-hud.md)

- `Hud::getAnalogX/Y` — [Flight HUD](flight-hud.md)

- `PlayerEgo::handleShip` — [Flight HUD](flight-hud.md)

- `FModSound::init` — [Audio events](audio.md)

- `FModSound::play` — [Audio events](audio.md)

- `FModSound::updateEvent3DAttributes` — [Audio events](audio.md)

- `FModSound::fadeOutNow` — [Audio events](audio.md)

- `FModSound::stop` — [Audio events](audio.md)

- `Status::nextCampaignMission` — [Campaign](campaign.md)

- `Status::setCampaignMission` — [Campaign](campaign.md)

- `DialogueWindow::length` — [Campaign](campaign.md)

- `DialogueWindow::hasBriefingDialogue` — [Campaign](campaign.md)

- `DialogueWindow::hasSuccessDialogue` — [Campaign](campaign.md)

- [Coverage by topic](coverage.md)

- `Ship::addCargo` — [Trade and cargo](trade-cargo.md)

- `Status::calcCargoPrices` — [Trade and cargo](trade-cargo.md)

- `SpaceLounge::OnTouchEnd` — [Trade and cargo](trade-cargo.md)

- `ModStation::OnTouchEnd` — [Trade and cargo](trade-cargo.md)

- `AEFile::Open` — [File access](file-access.md)

- `AEFile::findPakFile` — [File access](file-access.md)

- `AEFile::Release` — [File access](file-access.md)

- `AEFile::ReadSwitched` — [File access](file-access.md)

- `MiningGame::update` — [Asteroid mining](mining.md)

- `MiningGame::isInCurrentLayer` — [Asteroid mining](mining.md)

- `PlayerEgo::stopMining` — [Asteroid mining](mining.md)
