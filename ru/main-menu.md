[English](../main-menu.md) · **Русский**

# ModMainMenu: жизненный цикл, отрисовка логотипа и маршрутизация касаний

**Galaxy on Fire 2 HD · Android 2.0.16 · ARMv7**

`ModMainMenu` использует общие службы `Globals` при инициализации, обновлении, отрисовке, работе со звуком и сохранении. Пути касаний либо скрывают логотип, либо передают исходный указатель касания в `MenuTouchWindow`. Связанный обработчик меню использует сохранённые touch ID для маршрутизации движения в управление или стрельбу. Статья описывает восстановленные нативные вызовы, но не подтверждает результат UI на работающем устройстве.

```mermaid
sequenceDiagram
  participant A as ApplicationManager
  participant M as ModMainMenu
  participant G as Службы Globals
  participant W as MenuTouchWindow
  A->>M: OnInitialize
  M->>G: options, recordHandler, Canvas, флаг логотипа
  loop каждый кадр
    A->>M: OnUpdate / OnRender2D
    M->>G: update layout, звук, размеры и текст
  end
  A->>M: OnSuspend / OnRelease
  M->>G: сохранить options и освободить ресурсы
  A->>M: OnResume
  M->>G: остановить фоновую музыку и восстановить биты громкости
  A->>M: события касания
  M->>W: передать исходный указатель касания
  W->>G: обновить координаты управления или стрельбы по совпавшему touch ID
```

## Карта общих служб

| Метод | Восстановленное состояние или вызов | Граница свидетельств |
| --- | --- | --- |
| `OnInitialize` | `Globals::options`, `recordHandler`, `switch_to_target_setting`, `Canvas`, `logoIsShown` | Корни глобальных объектов найдены по ARM GOT-релокациям; layout options ещё требует отдельной проверки |
| `OnUpdate` | `Globals::layout` → два вызова `Layout::update`; `Globals::sound` → `FModSound::updateAll` | Восстановлена последовательность вызовов; работа кадра в игре не проверялась |
| `OnRelease` | `Canvas`, `globals`, `layout`, `imageFactory`, `sound` | Восстановлен порядок освобождения ресурсов и условных служб |
| `OnSuspend` | `recordHandler` сохраняет options, если он задан | Цикл сохранения на устройстве не проверялся |
| `OnResume` | `sound`, `options` | Громкость передаётся как исходные биты option по soft-float ABI |
| `OnRender2D` | canvas, application manager, font, game text, ширина/высота экрана | Восстановлены порядок рисования и аргументы; изображение не наблюдали |

`OnInitialize` по адресу `0x175844` читает флаг первого просмотра из `Globals::options + 0x48`, считывает параметры preview/save через `Globals::recordHandler`, условно меняет музыку через существующий вызов `Globals::globals` по `Globals::switch_to_target_setting`, затем сбрасывает это значение в `-1`, создаёт изображение логотипа через `Globals::Canvas`, затем устанавливает `Globals::logoIsShown` в `1`. Член восстановленной C++-структуры `OptionsRecord::firstRunPreviewChecked` из-за выравнивания находится по смещению `0x4e`, поэтому функция явно обращается к исходному байту по адресу `0x48`. Корректность всей структуры `OptionsRecord` из этого не следует.

`OnUpdate` по адресу `0x175b78` дважды вызывает наблюдавшееся обновление layout и вызывает `FModSound::updateAll` через глобальный указатель звука. `OnSuspend` по адресу `0x17582c` просит глобальный record handler сохранить options, если тот существует. `OnRelease` по адресу `0x175aec` освобождает ресурсы canvas и font, при необходимости перезагружает layout и данные image factory и инициализирует tips, затем выполняет необязательную очистку sound events. Этот порядок подтверждён исходным кодом, но не доказывает успешность каждой внешней службы во время игры.

`OnResume` по адресу `0x1757f8` проверяет глобальный объект звука, вызывает `tryToStopMusicForBGMusic()`, затем `FModSound::setVolume` для категории `1`. Первое 32-битное слово `Globals::options` загружается в целочисленный регистр-аргумент для параметра float. Исходный soft-float ABI передаёт эти биты как float, а не преобразует целое число математически. Восстановленный метод сохраняет слово через `memcpy` перед типизированным вызовом.

## Отрисовка логотипа и текста

`OnRender2D` по адресу `0x175c00` устанавливает цвет member canvas в `0xffffffff`, рисует cutscene, затем touch window или логотип. В ветви логотипа он задаёт вычисленный цвет затухания для member canvas и вызывает `DrawImage2D` через `Globals::Canvas`, передавая логотип и флаги размещения `0x44`.

Для пульсирующего текста оригинал читает системное время и дважды вызывает `Sinf`. Он сравнивает первый результат синуса с нулём, выбирает положительный или отрицательный знак второго результата, умножает его на `255` и использует как байт alpha в `SetColor(255, 255, 255, alpha)`. Затем дважды вызывается `GameText::getText(0xc7)`, ширина второго результата измеряется через `Globals::font`, а первая строка рисуется по координатам:

```text
x = (screenWidth / 2) - (textWidth / 2)
y = (screenHeight / 2) + (logoHeight / 2) + 10
```

Последний boolean-аргумент `DrawString` равен false. Эти аргументы рисования и сходство инструкций не доказывают попиксельное совпадение или тайминг на устройстве.

## Передача касаний и состояние жестов меню

По адресу `0x175a98` метод `ModMainMenu::OnTouchMove(int, int, void*)` передаёт исходный указатель в `MenuTouchWindow::OnTouchMove`; в оригинале он остаётся в `r3`. `OnTouchBegin` уже передаёт его дальше. При отпускании касания ветвь закрытия логотипа по адресу `0x175ab4` записывает ноль в `Globals::logoIsShown`. В ветви без логотипа по `0x175ad0` исходный указатель передаётся в `MenuTouchWindow::OnTouchEnd` без замены. Обработчик сравнивает этот указатель с сохранёнными cinematic touch ID, поэтому передача null меняет маршрутизацию жеста.

`MenuTouchWindow::OnTouchMove` по адресу `0x12a33c` проверяет сохранённые ID по смещениям `+0x08` и `+0x0c`. В изученной ветви состояния первое совпадение направляет событие в управление, второе — в стрельбу; несовпавшие ID не меняют ни одну координату. Выбранная ветвь использует прежний anchor `GameSettings` плюс разность текущей и предыдущей координаты касания, вызывает `Globals::setCoordsSteer` либо `Globals::setCoordsFire`, затем сохраняет обновлённый anchor по `+0x90` либо `+0x94`. Эта ветвь также меняет положение двух touch-кнопок согласно `Globals::iPad` и `Globals::iPadAssetsWithLowerRes`. Правила восстановлены по ARM-коду, а не по наблюдавшемуся игровому сеансу.

## ABI и ограничения верификатора

В отчётах о главном меню `Globals::Canvas`, `options`, `recordHandler`, `layout`, `sound`, `globals`, `imageFactory`, `logoIsShown`, `appManager`, `font`, `gameText`, `w` и `h` определены по ARM GOT-релокациям. Они заменяют незаписанные указатели-заглушки; это не доказывает, что все производители `Globals` выполняются в правильном порядке на устройстве.

В одном из приложенных снимков верификатора 201 запись файла `missing.txt` классифицирована как символы зависимостей: 57 C++ ABI/runtime, 23 OpenSSL/ARM crypto, 47 zlib и 74 libzip. Этот список не равен числу неопределённых ссылок, появившихся в ARM32-объектах реконструкции, и его нельзя трактовать как 201 отсутствующий метод игры. В том же аудите касаний на тот момент был один неопределённый helper `_mtw_steerFromTouchId`; связанное восстановление `MenuTouchWindow` убрало этот символ из пересобранного объекта, но ещё семь ссылок `_mtw_` оставались. Эти отчёты не подтверждали полную ARM32 shared linking.

Сфокусированные ARMv7-отчёты компилировали 209/209 translation units. `OnRelease`, `OnSuspend` и `OnTouchEnd` после исправления передачи указателя достигли linked-exact. `OnInitialize`, `OnUpdate`, `OnResume`, `OnRender2D`, `OnTouchMove` и путь движения `MenuTouchWindow` оставались non-exact, хотя их метрики source-shape улучшились. Прошли Windows-native и статические ARM64 сборки; несколько отчётов также зафиксировали strict ARM64 shared linking с нулём unresolved symbols и 53 JNI exports. Здесь не подтверждены живые отрисовка, касания, сохранение или аудио на устройстве.

## Связанные статьи

- [Запуск главного меню и глобальные службы](startup.md)
- [Запуск Android и жизненный цикл кадра](android-lifecycle.md)
- [Аудиособытия и FMOD](audio.md)
- [Каталог классов и функций](catalog.md)

## Объединённые исследовательские заметки

## Контракты диспетчеризации меню ARM64

Карта вызовов Android ARM показывает, что `MenuTouchWindow::render3D` (`0x12cfe4`) вызывает `MissionsWindow::render3D`, если состояние меню равно 9 и окно существует. Реализация AArch64 использует этот типизированный метод, существующую проверку остановки фоновой музыки, `AEMath::Sinf` для вычисления pulse и типизированные пути application-data/leaderboard. Эти изменения с условием архитектуры не меняют побайтно проверенные ARMv7-объекты; они подтверждают маршрутизацию вызовов, но не вывод меню вживую.

`MenuTouchWindow::OnTouchMove` читает sliders 1–3, получает их значения и вызывает `FModSound::setVolume` с ID категорий 1, 2 и 3. До изменения категории 1 проверяется, следует ли остановить фоновую музыку. Ветка карты Missions делегирует действие в `StarMap::OnTouchEnd`. Типизированный путь AArch64 заменяет raw pointer arithmetic и передаёт аргумент категории; живой ввод слайдера и карты не проверялся.

`MenuTouchWindow::startGOF2` (`0x12cf84`) сбрасывает состояние игры, копирует option fade value в глобальное поле fade, останавливает текущее музыкальное событие, запускает событие `0x8f` с null position/velocity и нулевым pitch, затем выбирает application module 2. Источник fade — `OptionsRecord::fadeValue`; восстановление из `Status::fadeValue` использовало неверное поле. Другие звуковые эффекты меню передают null velocity типизированному `FModSound::play`. Silent adapter не выдаёт звук, переход в gameplay не тестировался.

В этих отчётах зафиксированы static builds и неизменившиеся хэши ARMv7-объектов, а также уменьшение числа unresolved names в JNI-initialize диагностике. Они не подтверждают собранную игровую `.so`, APK или действия на устройстве.

`ARM64_MENU_DISPATCH_2026-10-26.md`, `ARM64_MENU_SLIDERS_STARMAP_2026-10-26.md` и `ARM64_MENU_START_DISPATCH_2026-10-26.md`.

## Маршрутизация касаний, cinematic controls и DLC-переход

Исходные `MenuTouchWindow::OnTouchBegin` (`0x139bd4`) и `OnTouchMove` (`0x13a33c`) передают обе входные координаты выбранному методу `TouchButton`, `TouchSlider`, `ChoiceWindow`, `Layout`, `ScrollTouchWindow` или `MissionsWindow`. Восстановление AArch64 заменило обёртки, передававшие только первую координату, и убрало неопределённую обёртку integer division. Это подтверждает маршрутизацию аргументов, но не взаимодействие на устройстве.

Для `callDlcMenu` (`0x12d064`) исходный код дважды читает `Globals::appManager`, получает application data, меняет два флаговых байта, читает choice window, задаёт его message flags, получает две текстовые записи и вызывает `ChoiceWindow::set`. Повторные чтения global соответствуют исходной последовательности; реконструкция не предполагает, что указатель не меняется между внешними вызовами. Java-часть магазина и смысл одного байта application data остаются неизвестными; реальный DLC/store-путь не тестировался.

В cinematic state `0xb` обработчик начала касания проверяет iPad/layout-флаги до двух управляющих областей. Слот steer назначается только при ненулевом ID касания, пустом слоте, первой координате не больше `0xd1`, отличающемся содержимом второго слота и второй координате строго внутри steer-anchor interval; ветвь устанавливает state `1`. Если первая проверка не пройдена, слот fire назначается только при ненулевом ID, отличном от первого слота, пустом втором слоте и координатах строго внутри fire-anchor bounds; тогда задаётся state `0x100`. Иначе state становится нулём без назначения слота. Поля anchor соответствуют `GameSettings::steerAnchorX` и `fireAnchorX` по `+0x54` и `+0x58`.

В начале `OnTouchEnd` сбрасываются `pendingActivate` и `dragging`, затем проверяется маршрут choice window и выполняется диспетчеризация menu state. В cinematic state `0xb` перед сравнением ID проверяются iPad/layout guards; ненулевой ID очищает каждый совпавший слот, а halfword cinematic state очищается даже при null ID. Порядок отличается от ранней реконструкции, очищавшей все cinematic-поля до early-return/layout guards. Поведение жеста на устройстве не проверено.

Функции preset-старта Valkyrie и Supernova выбирают разные состояния начала кампании, корабли и начальное состояние, используя типизированные вызовы Status/Ship/Item/Galaxy/sound/achievement/record/application. Повторные операции с кораблём и кредитами, а также записи equipment slots сохранены в наблюдаемом порядке. Конкретные таблицы индексов equipment/resources здесь опущены; source regression test и статическое ARM-сравнение не доказывают полный runtime-путь от станции до полёта.

## Карта состояний MenuTouchWindow

Изученный Android-отчёт помещает `menuState` по смещению `+0x16c`. Ниже перечислены состояния, описанные в том отчёте; список не объявляется полным для всех значений и версий.

| Состояние | Экран / назначение | Основной маршрут отрисовки и ввода |
| ---: | --- | --- |
| 0 | Главное меню | Кампания, загрузка, настройки, магазин и выход |
| 1 | Загрузка игры | Слоты сохранений и загрузка выбранной записи |
| 2 | Сохранение игры | Выбор слота и подтверждение перезаписи |
| 3 | Вкладки настроек | Подвкладки аудио, графики и управления |
| 4 | Титры / информация | Прокручиваемые страницы титров и юридической информации |
| 7 | Настройки аудио | Слайдеры громкости и отключение звука |
| 8 | Настройка управления | Чувствительность и калибровка акселерометра |
| 9 | Миссии / справка | Передача ввода и отрисовки в `MissionsWindow` |
| 11 (`0xb`) | Настройка HUD cinematic | Перетаскивание и сохранение steer/fire anchor |
| 13 | Магазин DLC | Маршрут выбора покупки DLC |
| 16 | Список DLC | Выбор кампании и прокручиваемый список |

В заметках по load/save указано, что `loadPreviewRecords`, `createRecordButtons(bool)`, `saveGame(int)` и `loadGame(int)` связали с типизированными методами `RecordHandler`, `GameRecord`, `GameText`, `Status`, `ApplicationManager` и `ModStation`. `_mtw_draw_loadSaveList` рисует фон и заголовок (текстовые ID 29 или 30) перед списком слотов. В последующем обновлении placeholder-глобалы заменили, а выбранную строку вычисляют по `rowHeight + listRowGap`. В задаче указана проверка сборкой static library; ARM byte-match и взаимодействие с сохранениями на устройстве не подтверждены.

Слайдеры аудио 1–3 в изученном touch-пути вызывают `FModSound::setVolume` для категорий 1–3; логика настроек также направляет калибровку акселерометра через `Engine::GetAccelValue()[2]` и сохраняет control-presets в `GameSettings`. Это описание целей нативных вызовов, а не архитектура Godot AudioServer, рекомендуемая в заметке о порте. См. также [аудиособытия](audio.md), [разбор конфигурации](configuration.md) и [файлы сохранений](save-files.md).

В workspace также есть задача о stack overflow Godot-аудио. В самом документе сказано, что причина не была подтверждена, и запрошено воспроизведение с полным stack trace. Задача не содержит подтверждённого результата декомпиляции и не используется как свидетельство рекурсии нативного audio engine.

Объединённые workspace-отчёты: `gof2_menutouchwindow_full_recovery_and_godot_port_notes_ru.md`, `gof2_menutouchwindow_draw_load_save_recovery_task_ru.md` и `gof2_audio_stack_overflow_regression_task_ru.md` (неподтверждённая проблема Godot исключена из нативных выводов).

`MENU_TOUCH_DISPATCH_ARM64_2026-10-26.md`, `MENUTOUCH_CALL_DLC_MENU_ARM_2026-10-11.md`, `MENUTOUCH_CINEMATIC_BEGIN_ARM_2026-11-05.md`, `MENUTOUCH_CINEMATIC_END_ARM_2026-11-05.md` и `MENUTOUCH_DLC_PRESETS_ARM_2026-10-17.md`.

`MODMAINMENU_INIT_GLOBALS_ARM_2026-11-04.md`, `MODMAINMENU_INPUT_UPDATE_GLOBALS_ARM_2026-11-05.md`, `MODMAINMENU_RELEASE_SUSPEND_GLOBALS_ARM_2026-11-05.md`, `MODMAINMENU_RENDER2D_ARM_2026-11-05.md`, `MODMAINMENU_RESUME_VOLUME_ARM_2026-11-05.md`, `MODMAINMENU_TOUCH_FORWARD_AND_MISSING_AUDIT_2026-11-05.md` и `MENUTOUCH_CINEMATIC_MOVE_ARM_2026-11-05.md`.
