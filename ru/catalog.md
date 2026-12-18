[English](../catalog.md) · **Русский**

# Каталог энциклопедии

## Тематический указатель


| Раздел | Содержание |
| --- | --- |
| `PlayerEgo::update` | Метод | [Столкновения и бой](combat.md) |
| `PlayerEgo::calcCollision` | Метод | [Столкновения и бой](combat.md) |
| `PlayerAsteroid::collide` | Метод | [Столкновения и бой](combat.md) |
| `PlayerStaticFar::collide` | Метод | [Столкновения и бой](combat.md) |
| `Gun::collision` | Метод | [Столкновения и бой](combat.md) |
| `Gun::calcLevelCollision` | Метод | [Столкновения и бой](combat.md) |
| [Столкновения и бой](combat.md) | Проверки столкновений игрока, границы, семейство Gun и пределы доказательств |
| [Графика](rendering.md) | Инициализация шейдеров, передача геометрии, эффекты |

| [Преобразования](transforms.md) | Базис геометрии, матрицы, границы и отрисовка камерой |

| [Файлы сохранений](save-files.md) | Хеши Android/iOS, файловый ввод-вывод и пути слотов |

| [Нативный ABI](native-abi.md) | Таблицы ARM32, скрытый буфер результата и отдельный пробник |

| [Жизненный цикл Android](android-lifecycle.md) | Запуск JNI, движок, очередь касаний и состояния кадра |

| [Открытый космос](open-space.md) | Камера, stream-out и точки стыковки |

| [StarSystem](starsystem.md) | Создание, орбиты, масштаб и освещение flare |

| [Отрисовка сеток](mesh-render.md) | Передача материала, шейдеры и диспетчеризация отрисовки |

| [Освещение станции](station-lighting.md) | Направление света, ambient, блик и свидетельства о тенях |

| [Полётный HUD](flight-hud.md) | Очередь касаний, аналоговое управление и реакция корабля |

| [Аудиособытия](audio.md) | FMOD, язык, категории, воспроизведение и остановка |

| [Кампания](campaign.md) | Диспетчер 162 шагов, владение миссиями и таблицы диалогов |

| [Торговля и груз](trade-cargo.md) | Объединение груза, цены и покупка предложений станции |

| [Файловый доступ](file-access.md) | Режимы открытия, архивный поиск, чтение строк и освобождение |

| [Добыча астероидов](mining.md) | Слои, победа/поражение и выдача руды/ядер |

## Алфавитный указатель

- `AEGeometry::render()` — [rendering pipeline](rendering.md)
- `AERandom` — [генератор случайных чисел](aerandom.md)
- `Engine::ShaderInit` — [rendering pipeline](rendering.md)
- `PaintCanvas::CheckNUseRefractFBO` — [rendering pipeline](rendering.md)
- `PaintCanvas::DrawTransform` — [rendering pipeline](rendering.md)

## Указатель классов и функций

| Символ | Тип | Статья |
| --- | --- | --- |
| `PlayerEgo::checkForTurret` | Метод | [Столкновения и бой](combat.md) |
| `PlayerEgo::handleTurretView` | Метод | [Столкновения и бой](combat.md) |
| `Level::createFighterTurrets` | Метод | [Столкновения и бой](combat.md) |
| `PlayerTurret::update` | Метод | [Столкновения и бой](combat.md) |
| `PlayerEgo::handleAutoTurret` | Метод | [Столкновения и бой](combat.md) |
| `PlayerEgo::stopShooting` | Метод | [Столкновения и бой](combat.md) |
| `PlayerFighter::update` | Метод | [Столкновения и бой](combat.md) |
| `PlayerEgo::shoot` | Метод | [Столкновения и бой](combat.md) |
| `ObjectGun::update` | Метод | [Столкновения и бой](combat.md) |
| `ObjectGun::render` | Метод | [Столкновения и бой](combat.md) |
| `Level::createGun` | Метод | [Столкновения и бой](combat.md) |
| `AEGeometry` | Класс | [Графика](rendering.md) |
| `AEGeometry::render()` | Метод | [Графика](rendering.md) |
| `Engine::ShaderInit` | Метод | [Графика](rendering.md) |
| `PaintCanvas::DrawTransform` | Метод | [Графика](rendering.md) |
| `PaintCanvas::CheckNUseRefractFBO` | Метод | [Графика](rendering.md) |

- `ApplicationManager::OnUpdate` — [Жизненный цикл Android](android-lifecycle.md)

- `gEngine` — [Жизненный цикл Android](android-lifecycle.md)

- `ndk23_newrender` — [Жизненный цикл Android](android-lifecycle.md)

- `ToJNI::renderstep` — [Жизненный цикл Android](android-lifecycle.md)

- `Level::initStreamOutPosition`, `StarSystem`, `FileRead::loadSpacePoints` — [Открытый космос](open-space.md)

- `StarSystem::StarSystem` — [StarSystem](starsystem.md)

- `StarSystem::render2D` — [StarSystem](starsystem.md)

- `StarSystem::initLight` — [StarSystem](starsystem.md)

- `Engine::RenderMesh` — [Отрисовка сеток](mesh-render.md)

- `Engine::ShaderSetActive` — [Отрисовка сеток](mesh-render.md)

- `PaintCanvas::MeshConvertToVBO` — [Отрисовка сеток](mesh-render.md)

- `PaintCanvas::MeshChangeMaterialIntern` — [Отрисовка сеток](mesh-render.md)

- `StarSystem::initLight`, `Engine::LightSetGlobalSceneColorAmbient` — [Освещение станции](station-lighting.md)

- `Hud::touchBegin` — [Полётный HUD](flight-hud.md)

- `Hud::touchMove` — [Полётный HUD](flight-hud.md)

- `Hud::touchEnd` — [Полётный HUD](flight-hud.md)

- `Hud::getAnalogX/Y` — [Полётный HUD](flight-hud.md)

- `PlayerEgo::handleShip` — [Полётный HUD](flight-hud.md)

- `FModSound::init` — [Аудиособытия](audio.md)

- `FModSound::play` — [Аудиособытия](audio.md)

- `FModSound::updateEvent3DAttributes` — [Аудиособытия](audio.md)

- `FModSound::fadeOutNow` — [Аудиособытия](audio.md)

- `FModSound::stop` — [Аудиособытия](audio.md)

- `Status::nextCampaignMission` — [Кампания](campaign.md)

- `Status::setCampaignMission` — [Кампания](campaign.md)

- `DialogueWindow::length` — [Кампания](campaign.md)

- `DialogueWindow::hasBriefingDialogue` — [Кампания](campaign.md)

- `DialogueWindow::hasSuccessDialogue` — [Кампания](campaign.md)

- [Покрытие по темам](coverage.md)

- `Ship::addCargo` — [Торговля и груз](trade-cargo.md)

- `Status::calcCargoPrices` — [Торговля и груз](trade-cargo.md)

- `SpaceLounge::OnTouchEnd` — [Торговля и груз](trade-cargo.md)

- `ModStation::OnTouchEnd` — [Торговля и груз](trade-cargo.md)

- `AEFile::Open` — [Файловый доступ](file-access.md)

- `AEFile::findPakFile` — [Файловый доступ](file-access.md)

- `AEFile::Release` — [Файловый доступ](file-access.md)

- `AEFile::ReadSwitched` — [Файловый доступ](file-access.md)

- `MiningGame::update` — [Добыча астероидов](mining.md)

- `MiningGame::isInCurrentLayer` — [Добыча астероидов](mining.md)

- `PlayerEgo::stopMining` — [Добыча астероидов](mining.md)
