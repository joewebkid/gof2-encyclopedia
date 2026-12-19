[English](../README.md) · **Русский**

# Galaxy on Fire 2 HD · Энциклопедия

**Abyss Engine**　 /　 Android ARMv7　 /　 Независимое исследование

Как движок выбирает случайное число? Что можно доказать, сравнив две последовательности инструкций ARM? Здесь мы связываем вопросы об игре с конкретными функциями и показываем, что удалось выяснить и что ещё предстоит проверить.

### Первая статья

[**AERandom**](aerandom.md)　→　Почему способ выбора числа зависит от верхней границы диапазона.

[План публикации](roadmap.md)　·　[Как читать доказательства](evidence.md)　·　[Реестр источников](sources.md)

[Графический конвейер](rendering.md)　·　[Преобразования](transforms.md)　·　[Mesh](mesh-internals.md)　·　[Частицы](particles.md)　·　[CutScene](cutscene.md)　·　[EaseInOutMatrix](easing-matrix.md)　·　[HackingGame](hacking-game.md)　·　[Объёмы столкновений](bounding-volumes.md)　·　[SpaceLounge](space-lounge.md)　·　[Сохранения](save-files.md)　·　[Загрузчики ресурсов AEM и AEI](asset-loaders.md)　·　[String](strings.md)

[Окна Layout и метрики интерфейса](ui-layout.md)

[Системы отрисовки и контракты вызовов](render-systems.md)

[VirtualInput: клавиши, pointer и touch-маршрутизация](virtual-input.md)

### Будущие разделы

| Раздел | Вопросы для исследования |
| --- | --- |
| Движок | Как связаны запуск, память, преобразования координат и объекты сцены? |
| Графика | Как модель попадает на экран? На каких этапах применяются шейдеры и свечение? |
| Полёт и бой | Как связаны управление, захват цели, снаряды и урон? |
| Мир и кампания | Что продвигает сюжет? Как станции, груз и торговля влияют на сохранения? |
| Интерфейс и звук | Как игра выводит HUD, меню и переводы и запускает звуковые события? |
| Ресурсы и платформы | Как загружаются ресурсы? Какие выводы зависят от сборки или ABI? |

Неофициальная документация. Здесь нет дистрибутивов игры, оригинальных игровых ресурсов и бинарных файлов.


[Нативный ABI](native-abi.md)


[Жизненный цикл Android](android-lifecycle.md)


[Открытый космос](open-space.md)


[StarSystem](starsystem.md)


[Отрисовка сеток](mesh-render.md)


[Освещение станции](station-lighting.md)


[Жизненный цикл модуля станции](station-lifecycle.md)


[Радиосцена станции](station-radio.md)


[Полётный HUD](flight-hud.md)


[Аудиособытия](audio.md)


[Кампания](campaign.md)　·　[Генерация миссий](mission-generation.md)


[Status и движение wanted](status.md)


[Покрытие по темам](coverage.md)


[Торговля и груз](trade-cargo.md)


[Файловый доступ](file-access.md)


[Добыча астероидов](mining.md)


[Столкновения и бой](combat.md)

[Управление полётом](flight-controls.md)

[Шейдерные программы](shaders.md)

[Постэффекты](post-effects.md)

[Запуск главного меню](startup.md)

[Жизненный цикл главного меню и касания](main-menu.md)

[Материалы и комплектация](materials.md)

[Окна ChoiceWindow и диалоги медалей](choice-window.md)

[Награды за медали и состояние достижений](medals.md)　·　[StatusWindow](status-window.md)

[Интеграция Android-магазина](android-store.md)

[Android NFC-мост](nfc-bridge.md)
[Разбор конфигурации](configuration.md)

[Начальные значения Engine](engine-state.md)　·　[Межверсионные свидетельства](cross-version.md)

[Языковые таблицы Android и GameText](localization.md)

[Окна Hangar, карточки предметов и транзакции](hangar.md)

[Форматы данных мира и сборки моделей](data-formats.md)

[Радар, захват цели и HUD-индикация](radar.md)

- [Доска Wanted](wanted.md) — нативный список, выбор записи и касания.

- [Полёт, стыковка и защитные системы PlayerEgo](player-ego.md) — движение, подлёт, cloak, аварийная система и возрождение.

- [Состояние и сила PlayerAsteroid](player-asteroid.md) — ARM32-layout, качество, проекция и толчок.
