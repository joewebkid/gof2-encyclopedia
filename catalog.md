**English** · [Русский](ru/catalog.md)

# Encyclopedia catalog

## Topic index

| Topic | Coverage |
| --- | --- |
| [AEM and AEI resource loaders](asset-loaders.md) | Native mesh, image, font and texture loader contracts; no game payloads |
| [Materials and ship fitting](materials.md) | Material creation, ambient sentinel, equipment binding and lighting evidence |
| [Main-menu startup](startup.md) | Global services, staged loading and observed initialization failures |
| [Main-menu lifecycle and touch routing](main-menu.md) | Lifecycle globals, logo/text draw calls, touch forwarding and cinematic gesture routing |
| [Post-effects](post-effects.md) | Bloom, Glow and Blur buffers, modes, projection and matrix state |
| [Shader programs](shaders.md) | Program registration, mesh dispatch and reviewed shader interfaces |
| [Asteroid mining](mining.md) | Layer mini-game, win/loss and ore/core handoff |
| [HackingGame minigame](hacking-game.md) | ARM32 state layout, tile randomization, image sizing and screen geometry |
| [Audio events](audio.md) | FMOD setup, language, categories, playback and fade/stop |
| [Android store integration](android-store.md) | JNI store callbacks, product-index mapping and item-info ownership |
| [Campaign](campaign.md) | 162-step dispatcher, mission ownership and dialogue counts |
| [ChoiceWindow](choice-window.md) | Modal construction, shared layout globals, medal display and TouchButton ownership |
| [Medals and achievements](medals.md) | Threshold lookup, award state, reward credits and UI handoff |
| [Collision and combat](combat.md) | Player collision dispatch, strict bounds, Gun family and evidence limits |
| [Radar and target lock](radar.md) | Target-family routing, lock timers, scanner cargo preview, HP/EMP and music state |
| [File access](file-access.md) | Open modes, archive fallback, string reads and cleanup |
| [Configuration parsing](configuration.md) | ConfigReader sections, callback dispatch and key-map validation |
| [Engine state defaults](engine-state.md) | Constructor fields, light reset, legacy capability gate and matrix calls |
| [Cross-version evidence](cross-version.md) | Bounded J2ME v1.0.4 versus Android HD corroboration and divergences |
| [Layout windows and UI metrics](ui-layout.md) | ARM32 window metrics, frame composition, fade, tip/help, scrolling and number formatting |
| [Localization](localization.md) | Android language-code selection, GameText table loading, UTF-8 conversion and fallback behavior |
| [Hangar windows and item cards](hangar.md) | HangarWindow/ListItemWindow contracts, card rules, action routing and Godot runtime boundaries |
| [World-data and assembly formats](data-formats.md) | iOS HD parser layouts and separate J2ME composite assembly structures |
| [Flight controls](flight-controls.md) | Pitch/yaw formulas, manoeuvres, waypoint, boost and jump drive |
| [Flight HUD](flight-hud.md) | Touch queue, analog control boundary and ship response |
| [Mesh rendering](mesh-render.md) | Material propagation, shader and fixed-function draw dispatch |
| [Native ABI](native-abi.md) | ARM32 vtables, hidden returns and isolated runtime probe |
| [String storage and operations](strings.md) | UTF-16 object layout, conversion, append, substring, reverse and evidence limits |
| [Android NFC bridge](nfc-bridge.md) | Device queries and result ABI, menu/input gates, purchase callbacks and restore/free-credit JNI contracts |
| [Open space](open-space.md) | Camera framing, stream-out offsets and docking-point data |
| [Native font loading and text rendering](fonts.md) | UTF-16 glyph metrics, font texture ownership, clipping, traversal and line splitting |
| [ObjectGun rendering and mesh replacement](object-gun.md) | Canvas routing, render gates, orientation math and mesh replacement |
| [Rendering](rendering.md) | Shader setup, mesh routing, post-effects |
| [Render systems and call contracts](render-systems.md) | Shared canvas, shaders, game-object rendering and source-backed call routes |
| [VirtualInput: keys, pointer and touch routing](virtual-input.md) | Key-state words, pointer normalization, joystick/touch gates, submenu predicate and mouse-wheel accumulation |
| [PaintCanvas transforms and projection](paint-canvas.md) | 2D region coordinates, matrix order, projection, resource lifecycle and draw dispatch |
| [Save files](save-files.md) | Android and iOS hash envelopes, file I/O and slot paths |
| [StarSystem](starsystem.md) | Seeded construction, orbit slots, scale and flare lighting |
| [Station lighting](station-lighting.md) | Sun direction, ambient and specular response, shadow-path evidence |
| [Station module lifecycle and input routing](station-lifecycle.md) | Entry/exit, keyboard action gates, child-window state, DLC/hangar/lounge close, rendering and cleanup |
| [Station radio scene and timing](station-radio.md) | Campaign radio setup, scroll direction/timers and fade equation |
| [Status records and wanted movement](status.md) | Mission sentinel, station stack, rerouting, orbit masks and difficulty option |
| [StatusWindow](status-window.md) | Medal-grid placement, selected-medal detail and requirement hints |
| [Trade and cargo](trade-cargo.md) | Cargo stacking, station prices and offer confirmation |
| [Transforms](transforms.md) | Geometry basis, matrix operations, bounds and camera draw dispatch |
| [Bounding volumes and collision geometry](bounding-volumes.md) | ARM32 volume layout, collision/projection, Level shapes and culling gate |
| [SpaceLounge encounters and offers](space-lounge.md) | Station scene, touch/keyboard actions, dialogue and agent offer transactions |
| [CutScene cameras and processing](cutscene.md) | ARM32 time layout, camera modes, race-specific transforms, fog, turrets and ship replacement |
| [Particle systems](particles.md) | Settings ABI, base emission, Sprite lifecycle, Mesh trail state, manager calls and validation limits |
| [Mesh data, loading and ownership](mesh-internals.md) | AEM readers, enhanced animation, material clone, VBO upload, release and merger call ABI |
| [EaseInOutMatrix interpolation](easing-matrix.md) | ARM32 range, quaternion/position interpolation, phase clamps and evidence limits |

## Alphabetical terms
- `AbyssEngine::CameraIsPointinViewFrustum` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `AbyssEngine::CameraIsSphereinViewFrustum` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `AbyssEngine::firstRender` — [Bloom, glow and blur post-effects](post-effects.md)
- `AbyssEngine::firstRenderGlow` — [Bloom, glow and blur post-effects](post-effects.md)
- `AbyssEngine::SpriteSystemCreate` — [Shader programs and mesh dispatch](shaders.md)
- `Level::initParticleSystems` — [Particle systems](particles.md)
- `AbyssEngine::String` — [String storage and operations](strings.md); [Native ABI, ownership and call conventions](native-abi.md)
- `AbyssEngine::String::Set`, `operator+=`, `SubString`, `Reverse`, `operator[]` — [String storage and operations](strings.md)
- `AbyssEngine::String::SplitTags` — [String storage and operations](strings.md)
- `Achievements::checkForNewMedal` — [Medal awards and achievement state](medals.md)
- `Achievements::getValue` — [Medal awards and achievement state](medals.md)
- `AEFile::findPakFile` — [File access and archive lookup](file-access.md)
- `AEFile::Open` — [File access and archive lookup](file-access.md)
- `AEFile::OpenRead` — [Main-menu startup and global service calls](startup.md)
- `AEFile::ReadSwitched` — [File access and archive lookup](file-access.md)
- `AEFile::Release` — [File access and archive lookup](file-access.md)
- `AEGeometry` — [Rendering pipeline](rendering.md)
- `AEGeometry::render()` — [Rendering pipeline](rendering.md)
- `AEMath::Absf(float)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `AERandom` — [AERandom pseudo-random generator](aerandom.md)
- `Agent::getModPricePercentage` — [Cargo, trade and station offers](trade-cargo.md)
- `Agent::setMissionString` — [Campaign progression and mission records](campaign.md)
- `AMeshMerger::render` — [Mesh submission and material flow](mesh-render.md)
- `ApplicationManager::OnUpdate` — [Main-menu startup and global service calls](startup.md)
- `ApplicationManager::VibrateSupported` — [Transforms, geometry and animation](transforms.md)
- `ArrayAdd<Material*>` — [Materials, ship fitting and ambient lighting](materials.md)
- `ArrayReleaseClasses<TouchButton*>` — [ChoiceWindow and medal dialogs](choice-window.md)
- `BloomShader::Init` — [Bloom, glow and blur post-effects](post-effects.md)
- `BloomShader::RenderEffect` — [Bloom, glow and blur post-effects](post-effects.md)
- `BlurShader::Init` — [Bloom, glow and blur post-effects](post-effects.md)
- `BlurShader::RenderEffect` — [Bloom, glow and blur post-effects](post-effects.md)
- `BlurShader::SetInActive` — [Bloom, glow and blur post-effects](post-effects.md)
- `BlurShader::UpdateMeshData` — [Bloom, glow and blur post-effects](post-effects.md)
- `BombGun::BombGun` — [Collision, weapons and damage dispatch](combat.md)
- `BoundingAAB` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingAAB::projectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere::getCollisionNormal` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere::outerCollide` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere::projectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::collide(float, float, float)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::getCollisionNormal` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::getProjectionVector` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::outerCollide` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::projectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::staticProjectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::update(float, float, float)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::~BoundingVolume` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BumpRimCubeShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpRimCubeShader_new::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderCloak::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderParticle::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderRefract::Init` — [Shader programs and mesh dispatch](shaders.md); [Rendering pipeline](rendering.md)
- `BumpShaderV2::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderV3::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderV4::Init` — [Shader programs and mesh dispatch](shaders.md)
- `ChoiceWindow` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::draw` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::set` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::setHeight` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::setMedal` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::setMiscButton` — [ChoiceWindow and medal dialogs](choice-window.md)
- `CubeMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `CubeNormalMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `CutScene::initialize` — [Main-menu startup and global service calls](startup.md)
- `CutScene::initialize`, `process`, `render3D`, `resetCamera`, `checkForTurret`, `replacePlayerShip`, `update` — [CutScene cameras and processing](cutscene.md)
- `DialogueWindow::draw` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::hasBriefingDialogue` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::hasSuccessDialogue` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::init` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::length` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::loadContent` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::OnTouchEnd` — [Audio events and FMOD integration](audio.md)
- `DialogueWindow::pickGermanGenericTextBecauseWeSaved100EurosWithThat` — [Campaign progression and mission records](campaign.md)
- `DialogueWindow::update` — [Campaign progression and mission records](campaign.md)
- `DNSShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `DNSShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `DrawFBOShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `EaseInOutMatrix` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::Decrease` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::EaseInOutMatrix()` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::EaseInOutMatrix(Matrix, Matrix, int)` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::Increase` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::SetRange` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::SetToMaxValue` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::SetToMinValue` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::UpdateCurrentValue` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `Engine::AfterGLInit` — [Rendering pipeline](rendering.md)
- `Engine::Engine` — [Engine state defaults and matrix calls](engine-state.md)
- `Engine::ResetLightParam`, `GlEnable` — [Engine state defaults and matrix calls](engine-state.md)
- `Engine::SetOrthoMatrix`, `SetWorldViewMatrix` — [Engine state defaults and matrix calls](engine-state.md)
- `Engine::DrawQuad` — [Engine state defaults and matrix calls](engine-state.md)
- `Engine::GetDeviceInfo` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `Engine::GetDisplayHeight` — [PaintCanvas transforms and projection](paint-canvas.md)
- `Engine::GetDisplayWidth` — [PaintCanvas transforms and projection](paint-canvas.md)
- `Engine::LightSetGlobalSceneColorAmbient` — [StarSystem lighting and station surface response](station-lighting.md)
- `Engine::RenderMesh` — [Shader programs and mesh dispatch](shaders.md)
- `Engine::SetTextures` — [Rendering pipeline](rendering.md)
- `Engine::ShaderInit` — [Rendering pipeline](rendering.md)
- `Engine::ShaderRegister` — [Shader programs and mesh dispatch](shaders.md)
- `Engine::ShaderSetActive` — [Mesh submission and material flow](mesh-render.md)
- `Engine::ShaderUpdate` — [Shader programs and mesh dispatch](shaders.md)
- `Engine::switchBloom` — [Bloom, glow and blur post-effects](post-effects.md)
- `Engine::switchGlow` — [Bloom, glow and blur post-effects](post-effects.md)
- `Engine::DoPostEffect`, `SetPostEffect` — [Bloom, glow and blur post-effects](post-effects.md)
- `Engine::ActivateTextureFBO`, `ActivateRefractFBO` — [Bloom, glow and blur post-effects](post-effects.md)
- `Engine::ActivateRender2TextureFBO`, `ActivateRender2FracFBO`, `DeactivateRender2TextureFBO`, `DeactivateRender2FracFBO` — [Bloom, glow and blur post-effects](post-effects.md)
- `FBOContainer::Create` — [Bloom, glow and blur post-effects](post-effects.md)
- `FileRead::loadAgents` — [File access](file-access.md)
- `FileRead::loadItemsBinary` — [File access](file-access.md)
- `ConfigReader::ConfigReader`, `ParseFile`, `GetNewLine` — [Configuration parsing](configuration.md)
- `ConfigReader::TIMER`, `KEYMAP`, `VIBRATION` callbacks — [Configuration parsing](configuration.md)
- `FileRead::loadNamesBinary` — [String storage and operations](strings.md)
- `FileRead::loadShipParts` — [File access](file-access.md)
- `FileRead::loadShipsBinary` — [File access](file-access.md)
- `FileRead::loadStationParts` — [File access](file-access.md)
- `FileRead::loadStaticCollision` — [File access](file-access.md)
- `FileRead::loadSystemsBinary` — [File access](file-access.md)
- `FileRead::loadTicker` — [File access](file-access.md)
- `FileRead::loadWanted` — [File access](file-access.md)
- `FileRead::loadSpacePoints` — [Open-space world, camera and station data](open-space.md)
- `FileRead::loadStationsBinary` — [Station data loading and file order](file-access.md)
- `FileRead::loadStationCollision` — [Open-space world, camera and station data](open-space.md)
- `FileRead::loadWreckCollision` — [Open-space world, camera and station data](open-space.md)
- `Galaxy::getStation` — [Status records, station routing and wanted movement](status.md)
- `Galaxy::getSystem` — [Status records, station routing and wanted movement](status.md)
- `Galaxy::distance` — [Status records, station routing and wanted movement](status.md)
- `Galaxy::getAsteroidProbabilities`, `getPlasmaProbabilities` — [Status records, station routing and wanted movement](status.md)
- `Galaxy::distance` — [Status records, station routing and wanted movement](status.md)
- `Galaxy::getAsteroidProbabilities`, `getPlasmaProbabilities` — [Status records, station routing and wanted movement](status.md)
- `Globals::getRandomPlanetName` — [AERandom pseudo-random generator](aerandom.md)
- `LevelScript::canSkipCutsceneNow` — [Campaign progression and mission records](campaign.md)
- `Status::getSystem` — [Status records, station routing and wanted movement](status.md)
- `FindResource` — [Materials, ship fitting and ambient lighting](materials.md)
- `FModSound::fadeOutNow` — [Audio events and FMOD integration](audio.md)
- `FModSound::init` — [Audio events and FMOD integration](audio.md)
- `FModSound::play` — [Audio events and FMOD integration](audio.md)
- `FModSound::stop` — [Audio events and FMOD integration](audio.md)
- `FModSound::updateEvent3DAttributes` — [Audio events and FMOD integration](audio.md)
- `GameRecord` — [Save files and integrity envelope](save-files.md)
- `GameRecord::GameRecord` — [Save files and integrity envelope](save-files.md)
- `GameRecord::load` — [Save files and integrity envelope](save-files.md)
- `GameRecord::~GameRecord` — [Save files and integrity envelope](save-files.md)
- `GenericShader1::Init` — [Shader programs and mesh dispatch](shaders.md)
- `GenericShader2::Init` — [Shader programs and mesh dispatch](shaders.md)
- `GenericShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `Generator::getItemBuyList` — [Cargo, trade and station offers](trade-cargo.md)
- `gEngine` — [Android startup and frame lifecycle](android-lifecycle.md)
- `Globals::addSoundResourceToList` — [Main-menu startup and global service calls](startup.md)
- `Globals::getAgentMissionText` — [Mission generation and station reward UI](mission-generation.md)
- `Globals::getBoundedString` — [Native font loading and text rendering](fonts.md)
- `Globals::getDialogueSoundId` — [Audio events and FMOD integration](audio.md)
- `Globals::getInAppPurchaseArrayIndex` — [Cargo, trade and station offers](trade-cargo.md)
- `Globals::getRandomName` — [String storage and operations](strings.md)
- `Globals::globals` — [Main-menu startup and global service calls](startup.md)
- `GameText::setLanguage` — [Main-menu startup and global service calls](startup.md)
- `GameText::GameText`, `GameText::setLanguage`, `GameText::ReadLangFile` — [Android language tables and text lookup](localization.md)
- `HangarWindow`, `HangarList`, `ListItemWindow` — [Hangar windows, item cards and transactions](hangar.md)
- `ListItemWindow::set`, `draw`, `update`, `render`; `HangarWindow::render3D`, `transaction`, `setSellMode` — [Hangar windows, item cards and transactions](hangar.md)
- `Globals::loadFont` — [Main-menu startup and global service calls](startup.md)
- `Globals::playMusicAndFadeOutCurrent` — [Main-menu startup and global service calls](startup.md)
- `Globals::startNewSoundResourceList` — [Main-menu startup and global service calls](startup.md)
- `GlowPPShader::Init` — [Bloom, glow and blur post-effects](post-effects.md)
- `GlowPPShader::RenderEffect` — [Bloom, glow and blur post-effects](post-effects.md)
- `GlowShader::Init` — [Bloom, glow and blur post-effects](post-effects.md)
- `GreenShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `Gun::calcCharacterCollision` — [Collision, weapons and damage dispatch](combat.md)
- `Gun::shootAt` — [Collision, weapons and damage dispatch](combat.md)
- `Gun::update` — [Collision, weapons and damage dispatch](combat.md)
- `Explosion::Explosion`, `setScaling`, `start`, `update`, `render` — [Collision, weapons and damage dispatch](combat.md)
- `Explosion::addFireStreaks` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerGasCloud::PlayerGasCloud`, `explode`, `render` — [Collision, weapons and damage dispatch](combat.md)
- `HackingGame` — [HackingGame minigame](hacking-game.md)
- `HackingGame::HackingGame(int, int, int, int, int)` — [HackingGame minigame](hacking-game.md)
- `HackingGame::reInit` — [HackingGame minigame](hacking-game.md)
- `HackingGame::render2D` — [HackingGame minigame](hacking-game.md)
- `HackingGame::rotateLeftCW(bool)` — [HackingGame minigame](hacking-game.md)
- `HackingGame::rotateRightCW(bool)` — [HackingGame minigame](hacking-game.md)
- `HackingGame::update(int)` — [HackingGame minigame](hacking-game.md)
- `Hud::getAnalogX/Y` — [Flight HUD and ship control](flight-hud.md)
- `Hud::touchBegin` — [Flight HUD and ship control](flight-hud.md)
- `Hud::touchEnd` — [Flight HUD and ship control](flight-hud.md)
- `Hud::touchMove` — [Flight HUD and ship control](flight-hud.md)
- `ImageCreateFontFromFile` — [Native font loading and text rendering](fonts.md)
- `ImageFontDrawString` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetHeight` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetSpacing` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetWidth` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetYOffset` — [Native font loading and text rendering](fonts.md)
- `ImageFontSetSpacing` — [Native font loading and text rendering](fonts.md)
- `ImageFontSetYOffset` — [Native font loading and text rendering](fonts.md)
- `IParticleSystem::emit`, `emitManual`, `interpolateColor`; `ParticleSystemSprite::updateSingle`, `updateAreaExitParticle`, `setAlpha`; `ParticleSystemMesh::emitTrail`, `updateTrailEdges` — [Particle systems](particles.md)
- `IsDialogNotVisible` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsDialogNotVisible2` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsDialogVisible` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsInGameSubMenuActive` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsInGameSubMenuNotActive` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsInPrimaryMenu` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `KIPlayer::setActive` — [Collision, weapons and damage dispatch](combat.md)
- `KIPlayer::setDead` — [Mission generation and station reward UI](mission-generation.md)
- `KIPlayer::setPosition` — [Collision, weapons and damage dispatch](combat.md)
- `Layout::drawMissionRewardMessage` — [Mission generation and station reward UI](mission-generation.md)
- `Layout::tagString` — [Station module lifecycle and input routing](station-lifecycle.md); [String storage and operations](strings.md)
- `Layout::showMissionRewardMessage` — [Mission generation and station reward UI](mission-generation.md)
- `Layout::Layout` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawBG` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawBGBorder` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawBox` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawEmptyFooter` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawFade` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawFooter` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawFooterNoBackButton` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawFooterStation` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawHeader` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawHelpWindow` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawMask` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawScrollBar` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawTip` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::drawWindow` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::formatNumber` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::getFooterTransitionWidth` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::getHelpButtonOffset` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::getPulseValue` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::initHelpWindow` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::initTip` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::reload` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::resetWindowDimensions` — [Layout windows and UI metrics](ui-layout.md)
- `Layout::startFade` — [Layout windows and UI metrics](ui-layout.md)
- `Level::createCampaignMission` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createFighterTurrets` — [Collision, weapons and damage dispatch](combat.md)
- `Level::createGun` — [Collision, weapons and damage dispatch](combat.md)
- `Level::createAsteroids` — [Open-space world, camera and station data](open-space.md)
- `Level::createGasClouds` — [Open-space world, camera and station data](open-space.md)
- `Level::createRoute` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createMission` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createPlayer` — [Materials, ship fitting and ambient lighting](materials.md); [player lifecycle](player-ego.md)
- `Level::createRadioMessages` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createSentryGuns` — [Collision, weapons and damage dispatch](combat.md)
- `Level::createShip` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createSpace` — [Main-menu startup and global service calls](startup.md)
- `Level::createStaticObject` — [Mission generation and station reward UI](mission-generation.md)
- `Level::getBoundingVolume(int, AEGeometry*)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `Level::initStreamOutPosition` — [Open-space world, camera and station data](open-space.md)
- `MaskShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `MaskShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `Material::Material` — [Materials, ship fitting and ambient lighting](materials.md)
- `MaterialDraw` — [Materials, ship fitting and ambient lighting](materials.md)
- `MenuTouchWindow::callDlcMenu` — [Station module lifecycle and input routing](station-lifecycle.md)
- `MenuTouchWindow::OnTouchEnd` — [Main-menu lifecycle and touch routing](main-menu.md); [Campaign progression and mission records](campaign.md)
- `MenuTouchWindow::OnTouchMove` — [Main-menu lifecycle and touch routing](main-menu.md)
- `MeshCloneMaterial` — [Materials, ship fitting and ambient lighting](materials.md)
- `MeshCreateFromFile`, `MeshReadData`, `Mesh::ReadEnhancedDataFromFile`, `MeshCloneMaterial`, `MeshRelease`, `MeshConvertToVBOIntern`, `MeshIntersect` — [Mesh data, loading and ownership](mesh-internals.md)
- `MGame::OnUpdate` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `MineGun::MineGun` — [Collision, weapons and damage dispatch](combat.md)
- `MineGun::update` — [Collision, weapons and damage dispatch](combat.md)
- `MiningGame::isInCurrentLayer` — [Asteroid mining and result handoff](mining.md)
- `MiningGame::update` — [Asteroid mining and result handoff](mining.md)
- `Mission::setTargetName` — [Mission generation and station reward UI](mission-generation.md)
- `Mission::setTargetSystemName` — [Mission generation and station reward UI](mission-generation.md)
- `MissionsWindow` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::draw` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::init` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::OnTouchBegin/Move/End` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::update` — [Campaign progression and mission records](campaign.md)
- `ModMainMenu` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnInitialize` — [Main-menu startup and global service calls](startup.md), [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnRelease` — [Main-menu startup and global service calls](startup.md), [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnRender2D` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnResume` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnSuspend` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnTouchBegin` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnTouchEnd` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnTouchMove` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnUpdate` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModStation::addAchievement` — [Medal awards and achievement state](medals.md)
- `ModStation::checkMedals` — [Medal awards and achievement state](medals.md)
- `ModStation::checkPendingProducts` — [Cargo, trade and station offers](trade-cargo.md)
- `ModStation::enterStation` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::leaveStation` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnInitialize` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnKeyPress` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnRelease` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnRender2D` — [Station module lifecycle and input routing](station-lifecycle.md), [Station radio scene and timing](station-radio.md)
- `ModStation::OnRender3D` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnResume` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnSuspend` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnTouchBegin` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnTouchEnd` — [Station module lifecycle and input routing](station-lifecycle.md), [Station radio scene and timing](station-radio.md), [Cargo, trade and station offers](trade-cargo.md); [Campaign progression and mission records](campaign.md)
- `ModStation::OnTouchMove` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::OnUpdate` — [Station module lifecycle and input routing](station-lifecycle.md), [Station radio scene and timing](station-radio.md)
- `ModStation::resetLight` — [Station lighting](station-lighting.md)
- `ModStation::showCBSMessage` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::showDlcMenu` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ndk23_newrender` — [Android startup and frame lifecycle](android-lifecycle.md)
- `ndk_iapBoughtConsumable` — [Android store integration and JNI callbacks](android-store.md)
- `ndk_iapBoughtPremium` — [Android store integration and JNI callbacks](android-store.md)
- `ndk_resetNativeItemInformationList` — [Android store integration and JNI callbacks](android-store.md)
- `ndk_setNativeItemInformationList` — [Android store integration and JNI callbacks](android-store.md)
- `NewsTicker` — [Station module lifecycle and input routing](station-lifecycle.md)
- `NewsTicker::NewsTicker` — [Station module lifecycle and input routing](station-lifecycle.md)
- `NFC` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::getHeight` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::getWidth` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::isPad` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::openPrivacyPolicy` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::openTermsOfService` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::rateGame` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::showMoreGames` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NoTexShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpMapping::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `Engine::DrawLine2D` — [Shader programs and mesh dispatch](shaders.md)
- `NoTexVtxColorShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `EnergyShield::Init` — [Shader programs and mesh dispatch](shaders.md)
- `EnergyShield::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `ColorMixAdd::Init` — [Shader programs and mesh dispatch](shaders.md)
- `NoTexVtxColorShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `ObjectGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::ObjectGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::render` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::replaceGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::setEnemies` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::setEnemy` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::setScaling` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::translate` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::update` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::~ObjectGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `OnCheatActivated` — [Android startup and frame lifecycle](android-lifecycle.md)
- `PaintCanvas::Begin2d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::Begin3d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::BeginBG` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraCreate` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraGetLocal` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraIsPointinViewFrustum` — [Transforms, geometry and animation](transforms.md)
- `PaintCanvas::CameraIsSphereinViewFrustum` — [Transforms, geometry and animation](transforms.md)
- `PaintCanvas::CameraSetCurrent` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::CameraSetLocal` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraSetPerspective` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::CheckNUseRefractFBO` — [Rendering pipeline](rendering.md)
- `PaintCanvas::DrawRegion2D` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::DrawString` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::DrawStringColor` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::DrawTransform` — [Rendering pipeline](rendering.md)
- `PaintCanvas::FontCreate` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontGetHeight` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontGetSpacing` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontGetWidth` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontSetSpacing` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontSetYOffset` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::gCanvas` — [Main-menu startup and global service calls](startup.md)
- `PaintCanvas::GetLine` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetLineArray` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetTextHeight` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetTextWidth` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::HasVibration` — [Transforms, geometry and animation](transforms.md)
- `PaintCanvas::Initialize` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::DrawMesh` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::DrawTransform` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::DrawSpriteSystem` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::End3d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::FogSetParameter` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetBlendMode` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::EnableClip` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::ClearDepth` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::StopDraw2FBO` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::GetGravValue` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::GetAccelValue` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::GetTriCount` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::ReleaseSpriteSystemResource` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::DrawImage2D` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::GetMeshResourceId` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::GetTextureResourceId` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::ReleaseAllResources` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::Resume` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::Suspend` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::~PaintCanvas` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::MaterialCreate` — [Materials, ship fitting and ambient lighting](materials.md)
- `PaintCanvas::MeshChangeMaterialIntern` — [Mesh submission and material flow](mesh-render.md)
- `PaintCanvas::MeshChangeShaderAnimValue` — [Shader programs and mesh dispatch](shaders.md)
- `PaintCanvas::MeshClear2DMask` — [Shader programs and mesh dispatch](shaders.md)
- `PaintCanvas::MeshConvertToVBO` — [Mesh submission and material flow](mesh-render.md)
- `PaintCanvas::MeshSet2DMask` — [Shader programs and mesh dispatch](shaders.md)
- `PaintCanvas::ResetPersMatrix` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetGameOrientation` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetProjectionMatrix3d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetProjOrthoMatrix` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::TransformGet2DPickedTextureRegion` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::TransformGetLocal` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::Vibrate` — [Transforms, geometry and animation](transforms.md)
- `Player::reset`, `damage`, `update`, `damageEmp`, `damageGamma` — [Player runtime, layouts and entity behaviors](player-ego.md)
- `PlayerCreature::PlayerCreature`, `getWeight`, `rage`, `update`, `reset` — [Player runtime, layouts and entity behaviors](player-ego.md)
- `PlayerGasCloud::update` — [Player runtime, layouts and entity behaviors](player-ego.md)
- `PlayerStaticFar::update` — [Player runtime, layouts and entity behaviors](player-ego.md)
- `PlayerJunk::reset`, `update` — [Player runtime, layouts and entity behaviors](player-ego.md)
- `PlayerEgo::boost` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `PlayerEgo::checkForTurret` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerEgo::handleAutoTurret` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerEgo::moveToPosition`, `roll`, `dockToAsteroid`, `approachAsteroid`, `dockToDockingPoint`, `toggleCloaking`, `tryToStartEmergencySystem`, `explode`, `revive` — [PlayerEgo flight, docking and survival systems](player-ego.md)
- `PlayerAsteroid::push`, `initPush`, `getProjectionVector`, `setAsteroidCenter`, `getQualityString`, `update` — [PlayerAsteroid state, projection and force](player-asteroid.md)
- `PlayerEgo::draw` — [Flight HUD and ship control](flight-hud.md)
- `PlayerEgo::handleShip` — [Flight HUD and ship control](flight-hud.md)
- `PlayerEgo::handleTurretView` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerEgo::initManeuver` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `PlayerEgo::right/left/up/down` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `PlayerEgo::setShip` — [Materials, ship fitting and ambient lighting](materials.md)
- `PlayerEgo::setThrust/changeThrust` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `PlayerEgo::shoot` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerEgo::startJumpDrive` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `PlayerEgo::stopMining` — [Asteroid mining and result handoff](mining.md)
- `PlayerEgo::stopShooting` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerEgo::toggleCloaking` — [Materials, ship fitting and ambient lighting](materials.md)
- `PlayerEgo::updateManeuver` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `PlayerJumpgate::PlayerJumpgate` — [Open-space world, camera and station data](open-space.md)
- `PlayerWormHole::update` — [Open-space world, camera and station data](open-space.md)
- `PlayerFixedObject::setMoving` — [Mission generation and station reward UI](mission-generation.md)
- `PlayerFixedObject::setPosition` — [Mission generation and station reward UI](mission-generation.md)
- `PlayerFighter::update` — [Collision, weapons and damage dispatch](combat.md)
- `PlayerTurret` — [Native ABI, ownership and call conventions](native-abi.md)
- `PlayerTurret::update` — [Collision, weapons and damage dispatch](combat.md)
- `PulseShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `PulseShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `ResourceMaterial::ResourceMaterial` — [Materials, ship fitting and ambient lighting](materials.md)
- `RocketGun::RocketGun` — [Collision, weapons and damage dispatch](combat.md)
- `RocketGun::seekEnemy` — [Collision, weapons and damage dispatch](combat.md)
- `RocketGun::update` — [Collision, weapons and damage dispatch](combat.md)
- `SandboxShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `SentryGun::render` — [Collision, weapons and damage dispatch](combat.md)
- `SentryGun::SentryGun` — [Collision, weapons and damage dispatch](combat.md)
- `SentryGun::update` — [Collision, weapons and damage dispatch](combat.md)
- `setBaughtCredits` — [Android store integration and JNI callbacks](android-store.md)
- `ShaderBaseStruct::shaderIndexIntern` — [Shader programs and mesh dispatch](shaders.md)
- `ShaderBaseStruct::Update` — [Shader programs and mesh dispatch](shaders.md)
- `Ship::addCargo` — [Cargo, trade and station offers](trade-cargo.md)
- `Ship::Ship` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `SimpleRefractionShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `SimpleShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `SpaceLounge::OnTouchEnd` — [SpaceLounge encounters and offers](space-lounge.md)
- `SpriteSystemDraw` — [Particle systems](particles.md)
- `SpaceLounge::SpaceLounge`, `init`, `draw`, `drawLounge`, `updateScreenPositions`, `update`, `startChat`, `onKeyPress`, `OnTouchBegin/Move/End` — [SpaceLounge encounters and offers](space-lounge.md)
- `SpecCubeAlphaMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `SpecCubeMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `StarMap::initStarSystem` — [StarSystem construction, orbit and lighting](starsystem.md)
- `StarSystem` — [Open-space world, camera and station data](open-space.md)
- `StarSystem::initLight` — [StarSystem construction, orbit and lighting](starsystem.md)
- `StarSystem::render2D` — [StarSystem construction, orbit and lighting](starsystem.md)
- `StarSystem::StarSystem` — [StarSystem construction, orbit and lighting](starsystem.md)
- `StarSystem::switchSunForSupernovaIntro` — [StarSystem construction, orbit and lighting](starsystem.md)
- `SolarSystem::currentOrbitHasWarpGate` — [StarSystem construction, orbit and lighting](starsystem.md)
- `SolarSystem::getName` — [StarSystem construction, orbit and lighting](starsystem.md)
- `SolarSystem::hasHiddenBlueprint` — [StarSystem construction, orbit and lighting](starsystem.md)
- `SolarSystem::hasPirateBase` — [StarSystem construction, orbit and lighting](starsystem.md)
- `SolarSystem::isFullyDiscovered` — [StarSystem construction, orbit and lighting](starsystem.md)
- `SolarSystem::~SolarSystem` — [StarSystem construction, orbit and lighting](starsystem.md)
- `Status::activateNewWanted` — [Status records, station routing and wanted movement](status.md)
- `Status::calcCargoPrices` — [Cargo, trade and station offers](trade-cargo.md)
- `Status::departStation` — [Status records, station routing and wanted movement](status.md)
- `Status::getAgents` — [Status records, station routing and wanted movement](status.md)
- `Status::getCampaignMission` — [Status records, station routing and wanted movement](status.md)
- `Status::getGammaRayDamagePerSecond` — [Collision, weapons and damage dispatch](combat.md)
- `Status::getPendingProducts` — [Cargo, trade and station offers](trade-cargo.md)
- `Status::getPlanetNames` — [Status records, station routing and wanted movement](status.md)
- `Status::getPlanetTextures` — [Status records, station routing and wanted movement](status.md)
- `Status::hardCoreMode` — [Status records, station routing and wanted movement](status.md)
- `Status::inAlienOrbit` — [Status records, station routing and wanted movement](status.md)
- `Status::incKills` — [Status records, station routing and wanted movement](status.md)
- `Status::incPirateKills` — [Status records, station routing and wanted movement](status.md)
- `Status::inEmptyOrbit` — [Status records, station routing and wanted movement](status.md)
- `Status::isOnStack` — [Status records, station routing and wanted movement](status.md)
- `Status::moveWanted` — [Status records, station routing and wanted movement](status.md)
- `Status::nextCampaignMission` — [Campaign progression and mission records](campaign.md)
- `Status::removeMission` — [Status records, station routing and wanted movement](status.md)
- `Status::resetGame` — [Status records, station routing and wanted movement](status.md)
- `Status::setCampaignMission` — [Campaign progression and mission records](campaign.md)
- `Status::setStation` — [Status records, station routing and wanted movement](status.md)
- `StatusWindow::draw` — [StatusWindow medal grid and requirement hints](status-window.md)
- `StatusWindow::OnTouchEnd` — [Station module lifecycle and input routing](station-lifecycle.md)
- `SystemPathFinder::getSystemPath` — [Status records, station routing and wanted movement](status.md)
- `StatusWindow::getMedalHintText` — [StatusWindow medal grid and requirement hints](status-window.md)
- `StatusWindow::StatusWindow`, `reInit`, `~StatusWindow`, `OnTouchBegin/Move/End` — [StatusWindow medal grid and requirement hints](status-window.md)
- `TargetFollowCamera` — [Native ABI, ownership and call conventions](native-abi.md)
- `TargetFollowCamera::resetShipHandling` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `TargetFollowCamera::setShipHandling` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `TargetFollowCamera::update` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `TexOnlyShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureAlphaTestShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureAlphaTestShader::UseShader` — [Shader programs and mesh dispatch](shaders.md)
- `TextureConference` — [Shader programs and mesh dispatch](shaders.md)
- `TextureConference::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureConference::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `TextureCreate` — [Materials, ship fitting and ambient lighting](materials.md)
- `TextureLightShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureLightShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `TextureShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `TextureVtxColorShader::ConnectShaderComponents` — [Shader programs and mesh dispatch](shaders.md)
- `TextureVtxColorShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `ToJNI::renderstep` — [Android startup and frame lifecycle](android-lifecycle.md)
- `TouchButton::OnTouchBegin` — [Audio events and FMOD integration](audio.md)
- `TouchButton::OnTouchEnd` — [Audio events and FMOD integration](audio.md)
- `TouchButton::TouchButton`, `init`, `draw`, `setText`, `touchedInside` — [ChoiceWindow, TouchButton and medal results](choice-window.md)
- `TractorBeam::TractorBeam` — [Materials, ship fitting and ambient lighting](materials.md)
- `Transform::InCameraVF` — [Transforms, geometry and animation](transforms.md)
- `VertexColorAlphaTextureShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `VertexColorShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `WantedWindow::draw`, `init`, `selectWanted`, `getWantedAtPosition`, `getRelativeScrollStartPos`, `getRelativeScrollHeight`, `OnTouchBegin`, `OnTouchMove` — [Wanted board and selection window](wanted.md)
- `WantedWindow::OnTouchEnd` — [Campaign progression and mission records](campaign.md)

## Class and function index

| `BeamGun::update` | Method | [Render systems and call contracts](render-systems.md) |
| `Globals::Canvas` | Global pointer | [Render systems and call contracts](render-systems.md) |
| `Globals::getLine` | Method | [Render systems and call contracts](render-systems.md) |
| `Globals::createBillBoard`, `drawLines`, `getLineArray`, `releaseResources` | Methods | [Render systems and call contracts](render-systems.md) |
| `Hud::draw` | Method | [Render systems and call contracts](render-systems.md) |
| `LensFlare::render2D` | Method | [Render systems and call contracts](render-systems.md) |
| `Level::Level` | Constructor | [Render systems and call contracts](render-systems.md) |
| `MiningGame::render2D` | Method | [Render systems and call contracts](render-systems.md) |
| `PlayerEgo::render` | Method | [Render systems and call contracts](render-systems.md) |
| `PlayerJumpgate::PlayerJumpgate` | Method | [Open-space world, camera and station data](open-space.md) |
| `PlayerWormHole::update` | Method | [Open-space world, camera and station data](open-space.md) |
| `PlayerFixedObject::setMoving` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `PlayerFixedObject::setPosition` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `PlayerFighter::render` | Method | [Render systems and call contracts](render-systems.md) |
| `ResourceTexture` | Class | [Render systems and call contracts](render-systems.md) |
| `Sprite::draw` | Method | [Render systems and call contracts](render-systems.md) |
| `SpriteSystemDraw` | Function | [Particle systems](particles.md) |
| `Level::initParticleSystems` | Method | [Particle systems](particles.md) |
| `StarSystem::render` | Method | [Render systems and call contracts](render-systems.md) |
| `SolarSystem::currentOrbitHasWarpGate` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `SolarSystem::getName` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `SolarSystem::hasHiddenBlueprint` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `SolarSystem::hasPirateBase` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `SolarSystem::isFullyDiscovered` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `SolarSystem::~SolarSystem` | Destructor | [StarSystem construction, orbit and lighting](starsystem.md) |
| `Trail::render` | Method | [Render systems and call contracts](render-systems.md) |

- `AbyssEngine::CameraIsPointinViewFrustum` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `AbyssEngine::CameraIsSphereinViewFrustum` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `AbyssEngine::ImageCreateFontFromFile` — [AEM and AEI resource loaders](asset-loaders.md)
- `AbyssEngine::ImageCreateFromFile` — [AEM and AEI resource loaders](asset-loaders.md)
- `AbyssEngine::ImageCreateRegionFromFile` — [AEM and AEI resource loaders](asset-loaders.md)
- `AbyssEngine::ImageFontRelease` — [AEM and AEI resource loaders](asset-loaders.md)
- `AbyssEngine::SpriteSystemCreate` — [Shader programs and mesh dispatch](shaders.md)
- `AbyssEngine::TextureCreateFromFile` — [AEM and AEI resource loaders](asset-loaders.md)
- `AbyssEngine::TextureCreateFromFileIntern` — [AEM and AEI resource loaders](asset-loaders.md)
- `Achievements` — [Campaign progression and mission records](campaign.md)
- `Achievements::Achievements` — [Campaign progression and mission records](campaign.md)
- `Achievements::checkForNewMedal` — [Medal awards and achievement state](medals.md), [Campaign progression and mission records](campaign.md)
- `Achievements::getValue` — [Medal awards and achievement state](medals.md), [Campaign progression and mission records](campaign.md)
- `Achievements::initCheckEquipmentAndWeapons` — [Campaign progression and mission records](campaign.md)
- `AEFile::Close` — [File access and archive lookup](file-access.md)
- `AEFile::FileDelete` — [File access and archive lookup](file-access.md)
- `AEFile::FileExist` — [File access and archive lookup](file-access.md)
- `AEFile::OpenAppend` — [File access and archive lookup](file-access.md)
- `AEFile::OpenRead` — [File access and archive lookup](file-access.md)
- `AEFile::OpenWrite` — [File access and archive lookup](file-access.md)
- `AEFile::Read/Write` — [File access and archive lookup](file-access.md)
- `AEFile::SetSaveDirectory` — [File access and archive lookup](file-access.md)
- `AEGeometry::addChild` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::getParentPosition` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::getPosition` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::setLodChildMeshes` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::setLodChildTransform` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::setMatrix` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::setPosition` — [Transforms, geometry and animation](transforms.md)
- `AEGeometry::updateLod` — [Transforms, geometry and animation](transforms.md)
- `AELoadedTexture` — [AEM and AEI resource loaders](asset-loaders.md)
- `AEMath::Absf(float)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `AENormalFile::Release` — [File access and archive lookup](file-access.md)
- `AEPakFile::Release` — [File access and archive lookup](file-access.md)
- `Agent::getModPricePercentage` — [Cargo, trade and station offers](trade-cargo.md)
- `Agent::setMissionString` — [Campaign progression and mission records](campaign.md)
- `AMeshMerger::render` — [Mesh submission and material flow](mesh-render.md)
- `ApplicationManager::VibrateSupported` — [Transforms, geometry and animation](transforms.md)
- `ArrayReleaseClasses<TouchButton*>` — [ChoiceWindow and medal dialogs](choice-window.md)
- `BluePrint` — [Campaign progression and mission records](campaign.md)
- `BluePrint::addItem` — [Campaign progression and mission records](campaign.md)
- `BluePrint::getStationName` — [Campaign progression and mission records](campaign.md)
- `BluePrint::isUnlocked` — [Campaign progression and mission records](campaign.md)
- `BluePrint::~BluePrint` — [Campaign progression and mission records](campaign.md)
- `BoundingAAB` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingAAB::projectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere::getCollisionNormal` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere::outerCollide` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingSphere::projectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::collide(float, float, float)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::getCollisionNormal` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::getProjectionVector` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::outerCollide` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::projectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::staticProjectCollisionOnSurface` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::update(float, float, float)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BoundingVolume::~BoundingVolume` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `BumpRimCubeShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpRimCubeShader_new::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderCloak::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderParticle::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderRefract::Init` — [Shader programs and mesh dispatch](shaders.md); [Rendering pipeline](rendering.md)
- `BumpShaderV2::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderV3::Init` — [Shader programs and mesh dispatch](shaders.md)
- `BumpShaderV4::Init` — [Shader programs and mesh dispatch](shaders.md)
- `Camera::Camera` — [Native ABI, ownership and call conventions](native-abi.md)
- `CameraSetPerspective` — [Native ABI, ownership and call conventions](native-abi.md)
- `ChoiceWindow` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::draw` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::set` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::setHeight` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::setMedal` — [ChoiceWindow and medal dialogs](choice-window.md)
- `ChoiceWindow::setMiscButton` — [ChoiceWindow and medal dialogs](choice-window.md)
- `CubeMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `CubeNormalMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `DNSShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `DNSShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `EaseInOutMatrix` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::Decrease` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::EaseInOutMatrix()` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::EaseInOutMatrix(Matrix, Matrix, int)` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::Increase` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::SetRange` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::SetToMaxValue` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::SetToMinValue` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `EaseInOutMatrix::UpdateCurrentValue` — [EaseInOutMatrix interpolation](easing-matrix.md)
- `Engine::AfterGLInit` — [Rendering pipeline](rendering.md)
- `Engine::GetDeviceInfo` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `Engine::GetDisplayHeight` — [PaintCanvas transforms and projection](paint-canvas.md)
- `Engine::GetDisplayWidth` — [PaintCanvas transforms and projection](paint-canvas.md)
- `Engine::SetTextures` — [Rendering pipeline](rendering.md)
- `Engine::ShaderRegister` — [Shader programs and mesh dispatch](shaders.md)
- `Engine::ShaderUpdate` — [Shader programs and mesh dispatch](shaders.md)
- `FileInterfaceAndroid::Close` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::FileDelete` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::FileExist` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::OpenRead` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::OpenWrite` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::Output` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::Read` — [File access and archive lookup](file-access.md)
- `FileInterfaceAndroid::Write` — [File access and archive lookup](file-access.md)
- `FileOpenType` — [File access and archive lookup](file-access.md)
- `GameRecord` — [Save files and integrity envelope](save-files.md)
- `GameRecord::load` — [Save files and integrity envelope](save-files.md)
- `GameSettings` — [Audio events and FMOD integration](audio.md)
- `GenericShader1::Init` — [Shader programs and mesh dispatch](shaders.md)
- `GenericShader2::Init` — [Shader programs and mesh dispatch](shaders.md)
- `Globals::getAgentMissionText` — [Mission generation and station reward UI](mission-generation.md)
- `GreenShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `Gun::~Gun` — [Native ABI, ownership and call conventions](native-abi.md)
- `HackingGame` — [HackingGame minigame](hacking-game.md)
- `HackingGame::HackingGame(int, int, int, int, int)` — [HackingGame minigame](hacking-game.md)
- `HackingGame::reInit` — [HackingGame minigame](hacking-game.md)
- `HackingGame::render2D` — [HackingGame minigame](hacking-game.md)
- `HackingGame::rotateLeftCW(bool)` — [HackingGame minigame](hacking-game.md)
- `HackingGame::rotateRightCW(bool)` — [HackingGame minigame](hacking-game.md)
- `HackingGame::update(int)` — [HackingGame minigame](hacking-game.md)
- `Hud::initHudMenu` — [Flight HUD and ship control](flight-hud.md)
- `Hud::init` — [Flight HUD and ship control](flight-hud.md)
- `Hud::drawPauseButton` — [Flight HUD and ship control](flight-hud.md)
- `Hud::drawChallengeModeScore` — [Flight HUD and ship control](flight-hud.md)
- `Hud::drawOrbitInformation` — [Flight HUD and ship control](flight-hud.md)
- `Hud::drawMenu` — [Flight HUD and ship control](flight-hud.md)
- `Hud::touchedElement`, `touchBegin`, `touchMove`, `touchEnd`, `closeHudMenu` — [Flight HUD and ship control](flight-hud.md)
- `Hud::hudEvent` — [Flight HUD and ship control](flight-hud.md)
- `Hud::hudAction` — [Flight controls, manoeuvres and jump drive](flight-controls.md)
- `Hud::hudEventMedal` — [Flight HUD and ship control](flight-hud.md)
- `Hud::addToEventQueue`, `updateQueue`, `drawEventQueue`, `drawEventString`, `sameHudEventAsBefore` — [Flight HUD and ship control](flight-hud.md)
- `Hud::setCurrentSecondaryWeapon` — [Flight HUD and ship control](flight-hud.md)
- `Image2D` — [AEM and AEI resource loaders](asset-loaders.md)
- `ImageCreateFontFromFile` — [Native font loading and text rendering](fonts.md)
- `ImageFont` — [AEM and AEI resource loaders](asset-loaders.md)
- `ImageFontDrawString` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetHeight` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetSpacing` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetWidth` — [Native font loading and text rendering](fonts.md)
- `ImageFontGetYOffset` — [Native font loading and text rendering](fonts.md)
- `ImageFontSetSpacing` — [Native font loading and text rendering](fonts.md)
- `ImageFontSetYOffset` — [Native font loading and text rendering](fonts.md)
- `IsDialogNotVisible` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsDialogNotVisible2` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsDialogVisible` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsInGameSubMenuActive` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsInGameSubMenuNotActive` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `IsInPrimaryMenu` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `Layout::drawMissionRewardMessage` — [Mission generation and station reward UI](mission-generation.md)
- `Layout::showMissionRewardMessage` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createCampaignMission` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createMission` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createRadioMessages` — [Mission generation and station reward UI](mission-generation.md)
- `Level::createStaticObject` — [Mission generation and station reward UI](mission-generation.md)
- `Level::getBoundingVolume(int, AEGeometry*)` — [Bounding volumes and collision geometry](bounding-volumes.md)
- `MaskShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `MaskShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `MenuTouchWindow` — [Audio events and FMOD integration](audio.md)
- `MenuTouchWindow::callDlcMenu` — [Station module lifecycle and input routing](station-lifecycle.md)
- `MenuTouchWindow::OnTouchMove` — [Audio events and FMOD integration](audio.md), [Main-menu lifecycle and touch routing](main-menu.md)
- `MGame::OnTouchEnd` — [Flight HUD and ship control](flight-hud.md); [Flight controls, manoeuvres and jump drive](flight-controls.md); [Campaign transitions](campaign.md)
- `MGame::switchCamera` — [Flight HUD and ship control](flight-hud.md)
- `Mission::setTargetName` — [Mission generation and station reward UI](mission-generation.md)
- `Mission::setTargetSystemName` — [Mission generation and station reward UI](mission-generation.md)
- `MissionsWindow` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::draw` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::init` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::OnTouchBegin/Move/End` — [Campaign progression and mission records](campaign.md)
- `MissionsWindow::update` — [Campaign progression and mission records](campaign.md)
- `ModMainMenu` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnInitialize` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnRelease` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnRender2D` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnResume` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnSuspend` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnTouchBegin` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnTouchEnd` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnTouchMove` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModMainMenu::OnUpdate` — [Main-menu lifecycle and touch routing](main-menu.md)
- `ModStation::addAchievement` — [Medal awards and achievement state](medals.md)
- `ModStation::checkMedals` — [Medal awards and achievement state](medals.md)
- `ModStation::OnKeyPress` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::showCBSMessage` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ModStation::showDlcMenu` — [Station module lifecycle and input routing](station-lifecycle.md)
- `ndk_iapBoughtConsumable` — [Android store integration and JNI callbacks](android-store.md)
- `ndk_iapBoughtPremium` — [Android store integration and JNI callbacks](android-store.md)
- `ndk_resetNativeItemInformationList` — [Android store integration and JNI callbacks](android-store.md)
- `ndk_setNativeItemInformationList` — [Android store integration and JNI callbacks](android-store.md)
- `NewsTicker` — [Station module lifecycle and input routing](station-lifecycle.md)
- `NewsTicker::NewsTicker` — [Station module lifecycle and input routing](station-lifecycle.md)
- `NFC` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::getHeight` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::getWidth` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::isPad` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::openPrivacyPolicy` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::openTermsOfService` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::rateGame` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `NFC::showMoreGames` — [Android NFC bridge and Java static calls](nfc-bridge.md)
- `ObjectGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::ObjectGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::render` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::replaceGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::setEnemies` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::setEnemy` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::setScaling` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::translate` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::update` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `ObjectGun::~ObjectGun` — [ObjectGun rendering and mesh replacement](object-gun.md)
- `OnCheatActivated` — [Android startup and frame lifecycle](android-lifecycle.md)
- `PaintCanvas::Begin2d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::Begin3d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::BeginBG` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraCreate` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraGetLocal` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraIsPointinViewFrustum` — [Transforms, geometry and animation](transforms.md)
- `PaintCanvas::CameraIsSphereinViewFrustum` — [Transforms, geometry and animation](transforms.md)
- `PaintCanvas::CameraSetCurrent` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::CameraSetLocal` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::CameraSetPerspective` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::DrawRegion2D` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::DrawString` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::DrawStringColor` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontCreate` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontGetHeight` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontGetSpacing` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontGetWidth` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontSetSpacing` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::FontSetYOffset` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetLine` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetLineArray` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetTextHeight` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::GetTextWidth` — [Native font loading and text rendering](fonts.md)
- `PaintCanvas::HasVibration` — [Transforms, geometry and animation](transforms.md)
- `PaintCanvas::Image2DCreate` — [AEM and AEI resource loaders](asset-loaders.md)
- `PaintCanvas::Initialize` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::MeshChangeShaderAnimValue` — [Shader programs and mesh dispatch](shaders.md)
- `PaintCanvas::MeshClear2DMask` — [Shader programs and mesh dispatch](shaders.md)
- `PaintCanvas::MeshCreate` — [PaintCanvas transforms and projection](paint-canvas.md); [AEM and AEI resource loaders](asset-loaders.md)
- `PaintCanvas::SpriteSystemCreate`, `PaintCanvas::TransformCreate` — [PaintCanvas transforms and projection](paint-canvas.md)
- `Mesh::Mesh(Mesh*)` — [AEM and AEI resource loaders](asset-loaders.md)
- `PaintCanvas::MeshSet2DMask` — [Shader programs and mesh dispatch](shaders.md)
- `PaintCanvas::ResetPersMatrix` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetGameOrientation` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetProjectionMatrix3d` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::SetProjOrthoMatrix` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::TextureCreate` — [AEM and AEI resource loaders](asset-loaders.md)
- `PaintCanvas::TextureCreateGlobal` — [AEM and AEI resource loaders](asset-loaders.md)
- `PaintCanvas::TransformGet2DPickedTextureRegion` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::TransformGetLocal` — [PaintCanvas transforms and projection](paint-canvas.md)
- `PaintCanvas::Vibrate` — [Transforms, geometry and animation](transforms.md)
- `PlayerEgo::hasAutoTurret` — [Flight HUD and ship control](flight-hud.md)
- `PlayerEgo::setAutoTurret` — [Flight HUD and ship control](flight-hud.md)
- `PlayerTurret::reset` — [Native ABI, ownership and call conventions](native-abi.md)
- `PlayerTurret::revive` — [Native ABI, ownership and call conventions](native-abi.md)
- `PlayerTurret::setScaling` — [Native ABI, ownership and call conventions](native-abi.md)
- `PulseShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `PulseShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `Radio::Radio` — [Station radio scene and timing](station-radio.md)
- `RepairBeam::update` — [Audio events and FMOD integration](audio.md)
- `ResourceTexture` — [AEM and AEI resource loaders](asset-loaders.md)
- `SandboxShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `setBaughtCredits` — [Android store integration and JNI callbacks](android-store.md)
- `ShaderBaseStruct::Update` — [Shader programs and mesh dispatch](shaders.md)
- `SimpleRefractionShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `SpecCubeAlphaMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `SpecCubeMapping::Init` — [Shader programs and mesh dispatch](shaders.md)
- `Station::getHiddenBlueprintIndex` — [Cargo, trade and station offers](trade-cargo.md)
- `Station::getPirateStationIndex` — [Cargo, trade and station offers](trade-cargo.md)
- `Station::stationHasHiddenBlueprint` — [Cargo, trade and station offers](trade-cargo.md)
- `Station::stationHasPirateBase` — [Cargo, trade and station offers](trade-cargo.md)
- `StatusWindow::draw` — [StatusWindow medal grid and requirement hints](status-window.md)
- `StatusWindow::getMedalHintText` — [StatusWindow medal grid and requirement hints](status-window.md)
- `TargetFollowCamera::getLocal` — [Native ABI, ownership and call conventions](native-abi.md)
- `TargetFollowCamera::hit` — [Native ABI, ownership and call conventions](native-abi.md)
- `TargetFollowCamera::setFixed` — [Native ABI, ownership and call conventions](native-abi.md)
- `TargetFollowCamera::setRoll` — [Native ABI, ownership and call conventions](native-abi.md)
- `TexOnlyShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureConference` — [Shader programs and mesh dispatch](shaders.md)
- `TextureConference::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureConference::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `TextureLightShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `TextureShader::Init` — [Shader programs and mesh dispatch](shaders.md)
- `TextureShader::UpdateMeshData` — [Shader programs and mesh dispatch](shaders.md)
- `Transform::InCameraVF` — [Transforms, geometry and animation](transforms.md)
- `VertexColorAlphaTextureShader::Init` — [Shader programs and mesh dispatch](shaders.md)
| `AbyssEngine::CameraIsPointinViewFrustum` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `AbyssEngine::CameraIsSphereinViewFrustum` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `AbyssEngine::firstRender` | Global | [Bloom, glow and blur post-effects](post-effects.md) |
| `AbyssEngine::firstRenderGlow` | Global | [Bloom, glow and blur post-effects](post-effects.md) |
| `AbyssEngine::ImageCreateFontFromFile` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `AbyssEngine::ImageCreateFromFile` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `AbyssEngine::ImageCreateRegionFromFile` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `AbyssEngine::ImageFontRelease` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `AbyssEngine::SpriteSystemCreate` | Function | [Shader programs and mesh dispatch](shaders.md) |
| `AbyssEngine::String::Set` | Overloads | [String storage and operations](strings.md) |
| `AbyssEngine::String` | Class | [String storage and operations](strings.md); [Native ABI](native-abi.md) |
| `AbyssEngine::String::String` | Constructors | [String storage and operations](strings.md) |
| `AbyssEngine::String::operator[]` | Method | [String storage and operations](strings.md) |
| `AbyssEngine::String::operator+=` | Overloads | [String storage and operations](strings.md) |
| `AbyssEngine::String::SubString` | Method | [String storage and operations](strings.md) |
| `AbyssEngine::String::Reverse` | Method | [String storage and operations](strings.md) |
| `AbyssEngine::String::~String` | Destructor | [String storage and operations](strings.md) |
| `AbyssEngine::String::SplitTags` | Method | [String storage and operations](strings.md) |
| `PaintCanvas::DrawStringColor` | Method | [Native font loading and text rendering](fonts.md); [String storage and operations](strings.md) |
| `Layout::tagString` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `Globals::getBoundedString` | Method | [Native font loading and text rendering](fonts.md) |
| `Hud::hudEvent` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::hudAction` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `Hud::hudEventMedal` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::addToEventQueue` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::updateQueue` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::drawEventQueue` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::drawEventString` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::sameHudEventAsBefore` | Overloads | [Flight HUD and ship control](flight-hud.md) |
| `ListItem::getNumLines` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `AbyssEngine::TextureCreateFromFile` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `AbyssEngine::TextureCreateFromFileIntern` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `Achievements` | Class | [Campaign progression and mission records](campaign.md) |
| `Achievements::Achievements` | Constructor | [Campaign progression and mission records](campaign.md) |
| `Achievements::checkForNewMedal` | Method | [Campaign progression and mission records](campaign.md) |
| `Achievements::getValue` | Method | [Campaign progression and mission records](campaign.md) |
| `Achievements::initCheckEquipmentAndWeapons` | Method | [Campaign progression and mission records](campaign.md) |
| `AEFile::Close` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::FileDelete` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::FileExist` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::findPakFile` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::Open` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::OpenAppend` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::OpenRead` | Method | [Main-menu startup and global service calls](startup.md) |
| `AEFile::OpenWrite` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::Read/Write` | Methods | [File access and archive lookup](file-access.md) |
| `AEFile::ReadSwitched` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::Release` | Method | [File access and archive lookup](file-access.md) |
| `AEFile::SetSaveDirectory` | Method | [File access and archive lookup](file-access.md) |
| `AEGeometry` | Class | [Rendering pipeline](rendering.md) |
| `AEGeometry::addChild` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::getParentPosition` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::getPosition` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::render()` | Method | [Rendering pipeline](rendering.md) |
| `AEGeometry::setLodChildMeshes` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::setLodChildTransform` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::setMatrix` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::setPosition` | Method | [Transforms, geometry and animation](transforms.md) |
| `AEGeometry::updateLod` | Method | [Transforms, geometry and animation](transforms.md) |
| `AELoadedTexture` | Class | [AEM and AEI resource loaders](asset-loaders.md) |
| `AEMath::Absf(float)` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `AENormalFile::Release` | Method | [File access and archive lookup](file-access.md) |
| `AEPakFile::Release` | Method | [File access and archive lookup](file-access.md) |
| `AERandom` | Class | [AERandom pseudo-random generator](aerandom.md) |
| `Agent::getModPricePercentage` | Method | [Transforms, geometry and animation](transforms.md) |
| `Agent::setMissionString` | Method | [Transforms, geometry and animation](transforms.md) |
| `AMeshMerger::render` | Method | [Mesh submission and material flow](mesh-render.md) |
| `ApplicationManager::OnUpdate` | Method | [Main-menu startup and global service calls](startup.md) |
| `ApplicationManager::VibrateSupported` | Method | [Transforms, geometry and animation](transforms.md) |
| `ArrayAdd<Material*>` | Function | [Materials, ship fitting and ambient lighting](materials.md) |
| `ArrayReleaseClasses<TouchButton*>` | Function specialization | [ChoiceWindow and medal dialogs](choice-window.md) |
| `BloomShader::Init` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `BloomShader::RenderEffect` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `BluePrint` | Class | [Campaign progression and mission records](campaign.md) |
| `BluePrint::addItem` | Method | [Campaign progression and mission records](campaign.md) |
| `BluePrint::getStationName` | Method | [Campaign progression and mission records](campaign.md) |
| `BluePrint::isUnlocked` | Method | [Campaign progression and mission records](campaign.md) |
| `BluePrint::~BluePrint` | Method | [Campaign progression and mission records](campaign.md) |
| `BlurShader::Init` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `BlurShader::RenderEffect` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `BlurShader::SetInActive` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `BlurShader::UpdateMeshData` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `BombGun::BombGun` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `BoundingAAB` | Class | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingAAB::projectCollisionOnSurface` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingSphere` | Class | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingSphere::getCollisionNormal` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingSphere::outerCollide` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingSphere::projectCollisionOnSurface` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume` | Class | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::collide(float, float, float)` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::getCollisionNormal` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::getProjectionVector` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::outerCollide` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::projectCollisionOnSurface` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::staticProjectCollisionOnSurface` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::update(float, float, float)` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BoundingVolume::~BoundingVolume` | Destructor | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `BumpRimCubeShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpRimCubeShader_new::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShader::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShaderCloak::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShaderParticle::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShaderRefract::Init` | Method | [Shader programs and mesh dispatch](shaders.md); [Rendering pipeline](rendering.md) |
| `BumpShaderV2::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShaderV3::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpShaderV4::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Camera::Camera` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `CameraSetPerspective` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `ChoiceWindow` | Class | [ChoiceWindow and medal dialogs](choice-window.md) |
| `ChoiceWindow::draw` | Method | [ChoiceWindow and medal dialogs](choice-window.md) |
| `ChoiceWindow::set` | Overloads | [ChoiceWindow and medal dialogs](choice-window.md) |
| `ChoiceWindow::setHeight` | Method | [ChoiceWindow and medal dialogs](choice-window.md) |
| `ChoiceWindow::setMedal` | Method | [ChoiceWindow and medal dialogs](choice-window.md) |
| `ChoiceWindow::setMiscButton` | Method | [ChoiceWindow and medal dialogs](choice-window.md) |
| `CubeMapping::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `CubeNormalMapping::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `CutScene::initialize` | Method | [Main-menu startup and global service calls](startup.md) |
| `DialogueWindow::draw` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::hasBriefingDialogue` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::hasSuccessDialogue` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::init` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::length` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::loadContent` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::OnTouchEnd` | Method | [Audio events and FMOD integration](audio.md) |
| `DialogueWindow::pickGermanGenericTextBecauseWeSaved100EurosWithThat` | Method | [Campaign progression and mission records](campaign.md) |
| `DialogueWindow::update` | Method | [Campaign progression and mission records](campaign.md) |
| `DNSShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `DNSShader::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `DrawFBOShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `EaseInOutMatrix` | Class | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::Decrease` | Method | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::EaseInOutMatrix()` | Constructor | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::EaseInOutMatrix(Matrix, Matrix, int)` | Constructor | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::Increase` | Method | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::SetRange` | Method | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::SetToMaxValue` | Method | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::SetToMinValue` | Method | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `EaseInOutMatrix::UpdateCurrentValue` | Method | [EaseInOutMatrix interpolation](easing-matrix.md) |
| `Engine::AfterGLInit` | Method | [Rendering pipeline](rendering.md) |
| `Engine::Engine` | Constructor | [Engine state defaults and matrix calls](engine-state.md) |
| `Engine::ResetLightParam`, `GlEnable` | Methods | [Engine state defaults and matrix calls](engine-state.md) |
| `Engine::SetOrthoMatrix`, `SetWorldViewMatrix` | Methods | [Engine state defaults and matrix calls](engine-state.md) |
| `Engine::GetDeviceInfo` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `Engine::GetDisplayHeight` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `Engine::GetDisplayWidth` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `Engine::LightSetGlobalSceneColorAmbient` | Method | [StarSystem lighting and station surface response](station-lighting.md) |
| `Engine::RenderMesh` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Engine::SetTextures` | Method | [Rendering pipeline](rendering.md) |
| `Engine::ShaderInit` | Method | [Rendering pipeline](rendering.md) |
| `Engine::ShaderRegister` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Engine::ShaderSetActive` | Method | [Mesh submission and material flow](mesh-render.md) |
| `Engine::ShaderUpdate` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Engine::switchBloom` | Field | [Bloom, glow and blur post-effects](post-effects.md) |
| `Engine::switchGlow` | Field | [Bloom, glow and blur post-effects](post-effects.md) |
| `Engine::DoPostEffect`, `SetPostEffect` | Methods | [Bloom, glow and blur post-effects](post-effects.md) |
| `Engine::ActivateTextureFBO`, `ActivateRefractFBO` | Methods | [Bloom, glow and blur post-effects](post-effects.md) |
| `Engine::ActivateRender2TextureFBO`, `ActivateRender2FracFBO`, `DeactivateRender2TextureFBO`, `DeactivateRender2FracFBO` | Methods | [Bloom, glow and blur post-effects](post-effects.md) |
| `FBOContainer::Create` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `FileInterfaceAndroid::Close` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::FileDelete` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::FileExist` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::OpenRead` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::OpenWrite` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::Output` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::Read` | Method | [File access and archive lookup](file-access.md) |
| `FileInterfaceAndroid::Write` | Method | [File access and archive lookup](file-access.md) |
| `FileOpenType` | Enum | [File access and archive lookup](file-access.md) |
| `FileRead::loadAgents` | Method | [File access](file-access.md) |
| `FileRead::loadItemsBinary` | Method | [File access](file-access.md) |
| `ConfigReader::ConfigReader`, `ParseFile`, `GetNewLine` | Methods | [Configuration parsing](configuration.md) |
| `ConfigReader::TIMER`, `KEYMAP`, `VIBRATION` | Callbacks | [Configuration parsing](configuration.md) |
| `FileRead::loadNamesBinary` | Method | [String storage and operations](strings.md) |
| `FileRead::loadShipParts` | Method | [File access](file-access.md) |
| `FileRead::loadShipsBinary` | Method | [File access](file-access.md) |
| `FileRead::loadStationParts` | Method | [File access](file-access.md) |
| `FileRead::loadStaticCollision` | Method | [File access](file-access.md) |
| `FileRead::loadSystemsBinary` | Method | [File access](file-access.md) |
| `FileRead::loadTicker` | Method | [File access](file-access.md) |
| `FileRead::loadWanted` | Method | [File access](file-access.md) |
| `FileRead::loadSpacePoints` | Method | [Open-space world, camera and station data](open-space.md) |
| `FileRead::loadStationsBinary` | Method | [Station data loading and file order](file-access.md) |
| `FileRead::loadStationCollision` | Method | [Open-space world, camera and station data](open-space.md) |
| `FileRead::loadWreckCollision` | Method | [Open-space world, camera and station data](open-space.md) |
| `Galaxy::getStation` | Method | [Status records, station routing and wanted movement](status.md) |
| `Galaxy::getSystem` | Method | [Status records, station routing and wanted movement](status.md) |
| `Galaxy::distance` | Method | [Status records, station routing and wanted movement](status.md) |
| `Galaxy::getAsteroidProbabilities`, `getPlasmaProbabilities` | Methods | [Status records, station routing and wanted movement](status.md) |
| `Galaxy::distance` | Method | [Status records, station routing and wanted movement](status.md) |
| `Galaxy::getAsteroidProbabilities`, `getPlasmaProbabilities` | Methods | [Status records, station routing and wanted movement](status.md) |
| `Globals::getRandomPlanetName` | Method | [AERandom pseudo-random generator](aerandom.md) |
| `Status::getSystem` | Method | [Status records, station routing and wanted movement](status.md) |
| `FindResource` | Function | [Materials, ship fitting and ambient lighting](materials.md) |
| `FModSound::fadeOutNow` | Method | [Audio events and FMOD integration](audio.md) |
| `FModSound::init` | Method | [Audio events and FMOD integration](audio.md) |
| `FModSound::play` | Method | [Audio events and FMOD integration](audio.md) |
| `FModSound::stop` | Method | [Audio events and FMOD integration](audio.md) |
| `FModSound::updateEvent3DAttributes` | Method | [Audio events and FMOD integration](audio.md) |
| `GameRecord` | Class | [Save files and integrity envelope](save-files.md) |
| `GameRecord::GameRecord` | Constructor | [Save files and integrity envelope](save-files.md) |
| `GameRecord::load` | Method | [Save files and integrity envelope](save-files.md) |
| `GameRecord::~GameRecord` | Destructor | [Save files and integrity envelope](save-files.md) |
| `GameSettings` | Class | [Audio events and FMOD integration](audio.md) |
| `GenericShader1::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `GenericShader2::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `GenericShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Generator::getItemBuyList` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `gEngine` | Global | [Android startup and frame lifecycle](android-lifecycle.md) |
| `Globals::addSoundResourceToList` | Method | [Main-menu startup and global service calls](startup.md) |
| `Globals::getAgentMissionText` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Globals::getDialogueSoundId` | Method | [Audio events and FMOD integration](audio.md) |
| `Globals::getInAppPurchaseArrayIndex` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Globals::getRandomName` | Method | [String storage and operations](strings.md) |
| `Globals::globals` | Global | [Main-menu startup and global service calls](startup.md) |
| `GameText::setLanguage` | Method | [Main-menu startup and global service calls](startup.md) |
| `Globals::loadFont` | Method | [Main-menu startup and global service calls](startup.md) |
| `Globals::playMusicAndFadeOutCurrent` | Method | [Main-menu startup and global service calls](startup.md) |
| `Globals::startNewSoundResourceList` | Method | [Main-menu startup and global service calls](startup.md) |
| `GlowPPShader::Init` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `GlowPPShader::RenderEffect` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `GlowShader::Init` | Method | [Bloom, glow and blur post-effects](post-effects.md) |
| `GreenShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Gun::calcCharacterCollision` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Gun::shootAt` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Gun::update` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Explosion::Explosion`, `setScaling`, `start`, `update`, `render` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `Explosion::addFireStreaks` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerGasCloud::PlayerGasCloud`, `explode`, `render` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `Gun::~Gun` | Destructor | [Native ABI, ownership and call conventions](native-abi.md) |
| `HackingGame` | Class | [HackingGame minigame](hacking-game.md) |
| `HackingGame::HackingGame(int, int, int, int, int)` | Constructor | [HackingGame minigame](hacking-game.md) |
| `HackingGame::reInit` | Method | [HackingGame minigame](hacking-game.md) |
| `HackingGame::render2D` | Method | [HackingGame minigame](hacking-game.md) |
| `HackingGame::rotateLeftCW(bool)` | Method | [HackingGame minigame](hacking-game.md) |
| `HackingGame::rotateRightCW(bool)` | Method | [HackingGame minigame](hacking-game.md) |
| `HackingGame::update(int)` | Method | [HackingGame minigame](hacking-game.md) |
| `Hud::getAnalogX/Y` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::init` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::initHudMenu` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::drawPauseButton` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::drawChallengeModeScore` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::drawOrbitInformation` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::drawMenu` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::touchedElement` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::hudEvent` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::hudEventMedal` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::setCurrentSecondaryWeapon` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::touchBegin` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::touchEnd` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::touchMove` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Hud::closeHudMenu` | Method | [Flight HUD and ship control](flight-hud.md) |
| `Image2D` | Class | [AEM and AEI resource loaders](asset-loaders.md) |
| `ImageCreateFontFromFile` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFont` | Class | [AEM and AEI resource loaders](asset-loaders.md) |
| `ImageFontDrawString` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFontGetHeight` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFontGetSpacing` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFontGetWidth` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFontGetYOffset` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFontSetSpacing` | Function | [Native font loading and text rendering](fonts.md) |
| `ImageFontSetYOffset` | Function | [Native font loading and text rendering](fonts.md) |
| `IsDialogNotVisible` | Function | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `IsDialogNotVisible2` | Function | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `IsDialogVisible` | Function | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `IsInGameSubMenuActive` | Function | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `IsInGameSubMenuNotActive` | Function | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `IsInPrimaryMenu` | Function | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `KIPlayer::setActive` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `KIPlayer::setDead` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `KIPlayer::setPosition` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Layout::drawMissionRewardMessage` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Layout::Layout` | Constructor | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawBG` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawBGBorder` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawBox` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawEmptyFooter` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawFade` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawFooter` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawFooterNoBackButton` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawFooterStation` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawHeader` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawHelpWindow` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawMask` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawScrollBar` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawTip` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::drawWindow` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::formatNumber` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::getFooterTransitionWidth` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::getHelpButtonOffset` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::getPulseValue` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::initHelpWindow` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::initTip` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::reload` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::resetWindowDimensions` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::startFade` | Method | [Layout windows and UI metrics](ui-layout.md) |
| `Layout::showMissionRewardMessage` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::createCampaignMission` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::createFighterTurrets` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Level::createGun` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Level::createAsteroids` | Method | [Open-space world, camera and station data](open-space.md) |
| `Level::createGasClouds` | Method | [Open-space world, camera and station data](open-space.md) |
| `Level::createRoute` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::createMission` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::createPlayer` | Method | [Materials, ship fitting and ambient lighting](materials.md); [PlayerEgo lifecycle](player-ego.md) |
| `Level::createRadioMessages` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::createSentryGuns` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Level::createShip` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::createSpace` | Method | [Main-menu startup and global service calls](startup.md) |
| `Level::createStaticObject` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Level::getBoundingVolume(int, AEGeometry*)` | Method | [Bounding volumes and collision geometry](bounding-volumes.md) |
| `Level::initStreamOutPosition` | Method | [Open-space world, camera and station data](open-space.md) |
| `MaskShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `MaskShader::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Material::Material` | Method | [Materials, ship fitting and ambient lighting](materials.md) |
| `MaterialDraw` | Function | [Materials, ship fitting and ambient lighting](materials.md) |
| `MenuTouchWindow` | Class | [Audio events and FMOD integration](audio.md) |
| `MenuTouchWindow::callDlcMenu` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `MenuTouchWindow::OnTouchEnd` | Method | [Main-menu lifecycle and touch routing](main-menu.md); [Campaign progression and mission records](campaign.md) |
| `MenuTouchWindow::OnTouchMove` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MeshCloneMaterial` | Function | [Materials, ship fitting and ambient lighting](materials.md) |
| `MGame::OnTouchEnd` | Method | [Flight HUD and ship control](flight-hud.md); [Flight controls, manoeuvres and jump drive](flight-controls.md); [Campaign transitions](campaign.md) |
| `MGame::OnUpdate` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `MGame::switchCamera` | Method | [Flight HUD and ship control](flight-hud.md) |
| `MineGun::MineGun` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `MineGun::update` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `MiningGame::isInCurrentLayer` | Method | [Asteroid mining and result handoff](mining.md) |
| `MiningGame::update` | Method | [Asteroid mining and result handoff](mining.md) |
| `Mission::setTargetName` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `Mission::setTargetSystemName` | Method | [Mission generation and station reward UI](mission-generation.md) |
| `MissionsWindow` | Class | [Campaign progression and mission records](campaign.md) |
| `MissionsWindow::draw` | Method | [Campaign progression and mission records](campaign.md) |
| `MissionsWindow::init` | Method | [Campaign progression and mission records](campaign.md) |
| `MissionsWindow::OnTouchBegin` | Method | [Campaign progression and mission records](campaign.md) |
| `MissionsWindow::OnTouchEnd` | Method | [Campaign progression and mission records](campaign.md) |
| `MissionsWindow::OnTouchMove` | Method | [Campaign progression and mission records](campaign.md) |
| `MissionsWindow::update` | Method | [Campaign progression and mission records](campaign.md) |
| `ModMainMenu` | Class | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnInitialize` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnRelease` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnRender2D` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnResume` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnSuspend` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnTouchBegin` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnTouchEnd` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnTouchMove` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModMainMenu::OnUpdate` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `ModStation` | Class | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::addAchievement` | Method | [Medal awards and achievement state](medals.md) |
| `ModStation::checkMedals` | Method | [Medal awards and achievement state](medals.md) |
| `ModStation::checkPendingProducts` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `ModStation::enterStation` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::leaveStation` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnInitialize` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnKeyPress` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnRelease` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnRender2D` | Method | [Station module lifecycle and input routing](station-lifecycle.md); [Station radio scene and timing](station-radio.md) |
| `ModStation::OnRender3D` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnResume` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnSuspend` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnTouchBegin` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnTouchEnd` | Method | [Station module lifecycle and input routing](station-lifecycle.md); [Station radio scene and timing](station-radio.md); [Cargo, trade and station offers](trade-cargo.md); [Campaign progression and mission records](campaign.md) |
| `ModStation::OnTouchMove` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::OnUpdate` | Method | [Station module lifecycle and input routing](station-lifecycle.md); [Station radio scene and timing](station-radio.md) |
| `ModStation::resetLight` | Method | [Station lighting](station-lighting.md) |
| `ModStation::showCBSMessage` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ModStation::showDlcMenu` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ndk23_newrender` | Build configuration | [Android startup and frame lifecycle](android-lifecycle.md) |
| `ndk_iapBoughtConsumable` | JNI callback | [Android store integration and JNI callbacks](android-store.md) |
| `ndk_iapBoughtPremium` | JNI callback | [Android store integration and JNI callbacks](android-store.md) |
| `ndk_resetNativeItemInformationList` | JNI callback | [Android store integration and JNI callbacks](android-store.md) |
| `ndk_setNativeItemInformationList` | JNI callback | [Android store integration and JNI callbacks](android-store.md) |
| `NewsTicker` | Class | [Station module lifecycle and input routing](station-lifecycle.md) |
| `NewsTicker::NewsTicker` | Constructor | [Station module lifecycle and input routing](station-lifecycle.md) |
| `NFC` | Class | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::getHeight` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::getWidth` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::isPad` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::openPrivacyPolicy` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::openTermsOfService` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::rateGame` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NFC::showMoreGames` | Method | [Android NFC bridge and Java static calls](nfc-bridge.md) |
| `NoTexShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpMapping::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `BumpMapping::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Engine::DrawLine2D` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `NoTexVtxColorShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `EnergyShield::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `EnergyShield::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `ColorMixAdd::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `NoTexVtxColorShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `ObjectGun` | Class | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::ObjectGun` | Constructor | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::render` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::replaceGun` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::setEnemies` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::setEnemy` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::setScaling` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::translate` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::update` | Method | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `ObjectGun::~ObjectGun` | Destructor | [ObjectGun rendering and mesh replacement](object-gun.md) |
| `OnCheatActivated` | Callback | [Android startup and frame lifecycle](android-lifecycle.md) |
| `PaintCanvas::Begin2d` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::Begin3d` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::BeginBG` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::GetScreenPosition` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::CameraCreate` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::CameraGetLocal` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::CameraIsPointinViewFrustum` | Method | [Transforms, geometry and animation](transforms.md) |
| `PaintCanvas::CameraIsSphereinViewFrustum` | Method | [Transforms, geometry and animation](transforms.md) |
| `PaintCanvas::CameraSetCurrent` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::CameraSetLocal` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::CameraSetPerspective` | Overloads | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::CheckNUseRefractFBO` | Method | [Rendering pipeline](rendering.md) |
| `PaintCanvas::DrawRegion2D` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::DrawString` | Overloads | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::DrawStringColor` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::DrawTransform` | Method | [Rendering pipeline](rendering.md) |
| `PaintCanvas::FontCreate` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::FontGetHeight` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::FontGetSpacing` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::FontGetWidth` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::FontSetSpacing` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::FontSetYOffset` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::gCanvas` | Global | [Main-menu startup and global service calls](startup.md) |
| `PaintCanvas::GetLine` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::GetLineArray` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::GetTextHeight` | Method | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::GetTextWidth` | Overloads | [Native font loading and text rendering](fonts.md) |
| `PaintCanvas::HasVibration` | Method | [Transforms, geometry and animation](transforms.md) |
| `PaintCanvas::Image2DCreate` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `PaintCanvas::Initialize` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::DrawMesh` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::DrawTransform` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::DrawSpriteSystem` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::End3d` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::FogSetParameter` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::SetBlendMode` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::EnableClip` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::ClearDepth` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::StopDraw2FBO` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::GetGravValue` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::GetAccelValue` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::GetTriCount` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::ReleaseSpriteSystemResource` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::DrawImage2D` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::GetMeshResourceId` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::GetTextureResourceId` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::ReleaseAllResources` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::Resume` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::Suspend` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::~PaintCanvas` | Destructor | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::MaterialCreate` | Method | [Materials, ship fitting and ambient lighting](materials.md) |
| `PaintCanvas::MeshChangeMaterialIntern` | Method | [Mesh submission and material flow](mesh-render.md) |
| `PaintCanvas::MeshChangeShaderAnimValue` | Overloads | [Shader programs and mesh dispatch](shaders.md) |
| `PaintCanvas::MeshClear2DMask` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `PaintCanvas::MeshConvertToVBO` | Method | [Mesh submission and material flow](mesh-render.md) |
| `PaintCanvas::MeshCreate` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `PaintCanvas::SpriteSystemCreate` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::TransformCreate` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `Mesh::Mesh(Mesh*)` | Copy constructor | [AEM and AEI resource loaders](asset-loaders.md) |
| `PaintCanvas::MeshSet2DMask` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `PaintCanvas::ResetPersMatrix` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::SetGameOrientation` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::SetProjectionMatrix3d` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::SetProjOrthoMatrix` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::TextureCreate` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `PaintCanvas::TextureCreateGlobal` | Method | [AEM and AEI resource loaders](asset-loaders.md) |
| `PaintCanvas::TransformGet2DPickedTextureRegion` | Overloads | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::TransformGetLocal` | Method | [PaintCanvas transforms and projection](paint-canvas.md) |
| `PaintCanvas::Vibrate` | Method | [Transforms, geometry and animation](transforms.md) |
| `Player::reset`, `damage`, `update`, `damageEmp`, `damageGamma` | Methods | [Player runtime, layouts and entity behaviors](player-ego.md) |
| `PlayerCreature` | Class | [Player runtime, layouts and entity behaviors](player-ego.md) |
| `PlayerCreature::PlayerCreature`, `getWeight`, `rage`, `update`, `reset` | Methods | [Player runtime, layouts and entity behaviors](player-ego.md) |
| `PlayerGasCloud::update` | Method | [Player runtime, layouts and entity behaviors](player-ego.md) |
| `PlayerStaticFar::update` | Method | [Player runtime, layouts and entity behaviors](player-ego.md) |
| `PlayerJunk::reset`, `update` | Methods | [Player runtime, layouts and entity behaviors](player-ego.md) |
| `PlayerEgo::boost` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `PlayerEgo::checkForTurret` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerEgo::killLiberator` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerEgo::handleAutoTurret` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerEgo::moveToPosition`, `roll`, `dockToAsteroid`, `approachAsteroid`, `dockToDockingPoint`, `toggleCloaking`, `tryToStartEmergencySystem`, `explode`, `revive` | Methods | [PlayerEgo flight, docking and survival systems](player-ego.md) |
| `PlayerEgo::setLevel` | Method | [PlayerEgo flight, docking and survival systems](player-ego.md) |
| `PlayerEgo::setTargetFollowCamera`, `getTargetFollowCamera` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerFighter::initPush`, `PlayerFighter::update` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerFighter::reset`, `cloak`, `setCloakingPossible`, `handleCloaking`, `revive`, `setShootError` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerFighter::push`, `setMissionCrate`, `setPosition` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerFighter::setLevel` | Method | [Particle systems](particles.md) |
| `Globals::getShipGroup` | Method | [PlayerEgo flight, docking and survival systems](player-ego.md) |
| `Globals::getWreckCollision`, `Globals::getRandomEnemyFighter` | Methods | [Collision, weapons and damage dispatch](combat.md) |
| `Globals::init` | Method | [Main-menu startup and global service calls](startup.md) |
| `Globals::playMusicAndFadeOutCurrent` | Method | [Audio events and FMOD integration](audio.md) |
| `Globals::getItemName`, `getRandomStation`, `getRandomSystemForDrinks`, `reportLeaderboards` | Methods | [Runtime world and status contracts](status.md) |
| `Globals::releaseResources` | Method | [Render systems and call contracts](render-systems.md) |
| `Globals::~Globals` | Method | [Main-menu startup and global service calls](startup.md) |
| `PlayerEgo::handleShip` | Method | [Flight HUD and ship control](flight-hud.md) |
| `PlayerEgo::handleTurretView` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerEgo::hasAutoTurret` | Method | [Flight HUD and ship control](flight-hud.md) |
| `PlayerEgo::initManeuver` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `PlayerEgo::right/left/up/down` | Methods | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `PlayerEgo::setAutoTurret` | Method | [Flight HUD and ship control](flight-hud.md) |
| `PlayerEgo::setShip` | Method | [Materials, ship fitting and ambient lighting](materials.md) |
| `PlayerEgo::setThrust/changeThrust` | Methods | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `PlayerEgo::shoot` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerEgo::startJumpDrive` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `PlayerEgo::stopMining` | Method | [Asteroid mining and result handoff](mining.md) |
| `PlayerEgo::stopShooting` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerEgo::toggleCloaking` | Method | [Materials, ship fitting and ambient lighting](materials.md) |
| `PlayerEgo::updateManeuver` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `PlayerFighter::update` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PlayerTurret` | Class | [Native ABI, ownership and call conventions](native-abi.md) |
| `PlayerTurret::reset` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `PlayerTurret::revive` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `PlayerTurret::setScaling` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `PlayerTurret::update` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `PulseShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `PulseShader::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Radar` | Class | [Collision, weapons and damage dispatch](combat.md); [Radar, target lock and HUD feedback](radar.md) |
| `Radar::draw` | Method | [Radar, target lock and HUD feedback](radar.md) |
| `Radar::drawCurrentLock` | Method | [Radar, target lock and HUD feedback](radar.md) |
| `Radar::stationLocked` | Method | [Radar, target lock and HUD feedback](radar.md) |
| `Radio` | Class | [Station radio scene and timing](station-radio.md) |
| `Radio::Radio` | Method | [Station radio scene and timing](station-radio.md) |
| `RecordHandler::writeByteArrayAsOptionsFile` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::writeByteArrayAsRecord` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::changeSaveDirectoryToBackupDirectory` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::convertSDVersionSaves` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::recordStoreWritePreview` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::recordStoreReadPreview` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::readMission` | Method | [Save files and integrity envelope](save-files.md) |
| `RecordHandler::recordStoreRead` | Method | [Save files and integrity envelope](save-files.md) |
| `RepairBeam::update` | Method | [Audio events and FMOD integration](audio.md) |
| `ResourceMaterial::ResourceMaterial` | Method | [Materials, ship fitting and ambient lighting](materials.md) |
| `ResourceTexture` | Class | [AEM and AEI resource loaders](asset-loaders.md) |
| `RocketGun::RocketGun` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `RocketGun::seekEnemy` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `RocketGun::update` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `SandboxShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `SentryGun::render` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `SentryGun::SentryGun` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `SentryGun::update` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `setBaughtCredits` | Method | [Android store integration and JNI callbacks](android-store.md) |
| `ShaderBaseStruct::shaderIndexIntern` | Field | [Shader programs and mesh dispatch](shaders.md) |
| `ShaderBaseStruct::Update` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `Ship::addCargo` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Ship::Ship` | Constructor | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `SimpleRefractionShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `SimpleShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `SpaceLounge::OnTouchEnd` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `SpecCubeAlphaMapping::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `SpecCubeMapping::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `StarSystem` | Class | [Open-space world, camera and station data](open-space.md) |
| `StarSystem::initLight` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `StarSystem::render2D` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `StarSystem::StarSystem` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `StarSystem::switchSunForSupernovaIntro` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
| `Station::getHiddenBlueprintIndex` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Station::getPirateStationIndex` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Station::stationHasHiddenBlueprint` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Station::stationHasPirateBase` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Status` | Class | [Status records, station routing and wanted movement](status.md) |
| `Status::activateNewWanted` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::calcCargoPrices` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Status::departStation` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::getAgents` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::getCampaignMission` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::getGammaRayDamagePerSecond` | Method | [Collision, weapons and damage dispatch](combat.md) |
| `Status::getPendingProducts` | Method | [Cargo, trade and station offers](trade-cargo.md) |
| `Status::getPlanetNames` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::getPlanetTextures` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::hardCoreMode` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::inAlienOrbit` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::incKills` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::incPirateKills` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::inEmptyOrbit` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::isOnStack` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::moveWanted` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::nextCampaignMission` | Method | [Campaign progression and mission records](campaign.md) |
| `Status::removeMission` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::resetGame` | Method | [Status records, station routing and wanted movement](status.md) |
| `Status::setCampaignMission` | Method | [Campaign progression and mission records](campaign.md) |
| `Status::setStation` | Method | [Status records, station routing and wanted movement](status.md) |
| `LevelScript::canSkipCutsceneNow` | Method | [Campaign progression and mission records](campaign.md) |
| `StatusWindow::OnTouchEnd` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `StatusWindow::draw` | Method | [StatusWindow medal grid and requirement hints](status-window.md) |
| `SystemPathFinder::getSystemPath` | Method | [Status records, station routing and wanted movement](status.md) |
| `StatusWindow::getMedalHintText` | Method | [StatusWindow medal grid and requirement hints](status-window.md) |
| `StatusWindow::StatusWindow`, `reInit`, `~StatusWindow`, `OnTouchBegin/Move/End` | Methods | [StatusWindow medal grid and requirement hints](status-window.md) |
| `TargetFollowCamera` | Class | [Native ABI, ownership and call conventions](native-abi.md) |
| `TargetFollowCamera::getLocal` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `TargetFollowCamera::hit` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `TargetFollowCamera::resetShipHandling` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `TargetFollowCamera::setFixed` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `TargetFollowCamera::setRoll` | Method | [Native ABI, ownership and call conventions](native-abi.md) |
| `TargetFollowCamera::setShipHandling` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `TargetFollowCamera::update` | Method | [Flight controls, manoeuvres and jump drive](flight-controls.md) |
| `TexOnlyShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureAlphaTestShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureAlphaTestShader::UseShader` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureConference` | Class | [Shader programs and mesh dispatch](shaders.md) |
| `TextureConference::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureConference::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureCreate` | Function | [Materials, ship fitting and ambient lighting](materials.md) |
| `TextureLightShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureLightShader::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureShader::UpdateMeshData` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureVtxColorShader::ConnectShaderComponents` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `TextureVtxColorShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `ToJNI::renderstep` | Method | [Android startup and frame lifecycle](android-lifecycle.md) |
| `TouchButton::OnTouchBegin` | Method | [Audio events and FMOD integration](audio.md) |
| `TouchButton::OnTouchEnd` | Method | [Audio events and FMOD integration](audio.md) |
| `TractorBeam::TractorBeam` | Method | [Materials, ship fitting and ambient lighting](materials.md) |
| `Transform::InCameraVF` | Method | [Transforms, geometry and animation](transforms.md) |
| `VertexColorAlphaTextureShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `VertexColorShader::Init` | Method | [Shader programs and mesh dispatch](shaders.md) |
| `WantedWindow::OnTouchEnd` | Method | [Campaign progression and mission records](campaign.md) |
| `VirtualInput` | Class | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `VirtualInput::F` | Function | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `VirtualInput::keyIsPressed` | Function | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `VirtualInput::MouseInput` | Method | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `VirtualInput::MouseWheel` | Method | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `VirtualInput::LowerMouseWheel` | Method | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `VirtualInput::simulateTouch` | Method | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `IsSubMenuActive` | Function | [VirtualInput: keys, pointer and touch routing](virtual-input.md) |
| `HangarWindow` | Class | [Station module lifecycle and input routing](station-lifecycle.md) |
| `HangarWindow::OnTouchBegin` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `HangarWindow::OnTouchMove` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `HangarWindow::OnTouchEnd` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `Layout::drawHeader` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `Layout::drawBox` | Overloads | [Station module lifecycle and input routing](station-lifecycle.md) |
| `Layout::drawFooter` | Overloads | [Station module lifecycle and input routing](station-lifecycle.md) |
| `ListItemWindow::draw` | Method | [Station module lifecycle and input routing](station-lifecycle.md) |
| `MenuTouchWindow::OnTouchMove` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::startGOF2` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::render3D` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::OnTouchBegin` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::OnTouchEnd` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::callDlcMenu` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::startValkyrie` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `MenuTouchWindow::startSupernova` | Method | [Main-menu lifecycle and touch routing](main-menu.md) |
| `StarMap::initStarSystem` | Method | [StarSystem construction, orbit and lighting](starsystem.md) |
