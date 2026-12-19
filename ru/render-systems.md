[English](../render-systems.md) · **Русский**

# Системы отрисовки и контракты вызовов

**Abyss Engine · Android 2.0.16 ARMv7 · отдельные подтверждённые пути**

Статья объединяет исследования рендерера, которые связывают `PaintCanvas`, глобальные сервисы, шейдеры, игровые объекты и UI. Указанные адреса обозначают функции оригинальной Android-библиотеки. Они описывают изученный control flow и ABI-вызовы, но не гарантируют работу каждой сцены или GPU-пути в реконструированной игре.

## Общий Canvas и состояние шейдеров

`Globals::Canvas` — общий указатель, используемый `Globals::init` и восстановленными rendering-caller’ами. На Android ARM инициализация сохраняет уже ненулевой указатель; иначе присваивает ему типизированное поле `paintCanvas` объекта application manager. Это устраняет копирование указателя через `int`, которое обрезало бы его в 64-битной сборке. `BeamGun` (`0x177754`, `0x1778a4`), `Trail` (`0x15c36c` и связанные методы) и `Sprite` используют этот глобальный маршрут. Отдельная переменная `PaintCanvas::gCanvas` задаётся по другой ветви инициализации; равенство этих globals не предполагается.

Флаг shader-пути — `Engine::enableShader`. `Engine::InitGL` получает и сохраняет общий байт до инициализации шейдеров. Пути texture и texture-alpha-test проверяют `Engine::fogEnabled`, выбирая fog-программу; обновление mesh выбирает соответствующие uniform/attribute слоты и задаёт `u_EnableFog`. Один машинный код читает три float для `u_eyeposmodel` из Engine `+0x34c`. В layout это поле называется `lightColor`, но чтение по адресу не подтверждает семантическое значение исторического имени.

`TextureVtxColorShader::Init` ссылается на один встроенный vertex source и два fragment source в оригинальной библиотеке. Энциклопедия фиксирует их роль и соответствие восстановленного пути, но не текст GLSL. Компиляция шейдеров в runtime и рендеринг на целевом устройстве остаются непроверенными.

## Примитивы Canvas, преобразования и отправка сцены

`DrawRectangle` (`0x79368`) использует `Engine::DrawLine2D(lineVerts, 4, true)` в shader-ветви. Fixed-function путь выключает texture 2D, включает vertex client array, рисует четыре вершины с GL mode 2 и затем восстанавливает texture 2D. `DrawLine` (`0x794d8`) использует `DrawLine2D(lineVerts, 2, false)` или рисует две вершины в GL mode 1; Android-путь перед этим fixed-function draw не включает texture 2D. Оба метода используют `Engine::enableShader` и типизированные 15-float матрицы.

См. [преобразования, ресурсы и отрисовку PaintCanvas](paint-canvas.md), где описаны композиция матриц, обход DrawTransform/DrawMesh, варианты камеры/ориентации спрайтов, clip, blend, fog, завершение FBO и lifecycle текстур. [Шейдерные программы](shaders.md) описывают проверенные интерфейсы шейдеров, а [отрисовка mesh](mesh-render.md) — передачу материала и вызовов draw.

## Игровые объекты и эффекты

| Caller | Восстановленный маршрут | Ограничения |
| --- | --- | --- |
| `PlayerEgo::render(bool)` по `0xa1b78` | Ветви dead/live управляют explosion, кораблём, auxiliary/turret geometry, tractor/repair beams и движущимися звёздами. Для звёзд требуются живой корабль, отсутствие freeze, разрешённый HUD и `dockingPointIndex != 1`. | Smoke извлечённого метода проверяет порядок и гейты; живой Android-рендеринг не проверен. |
| `PlayerFighter::render` по `0xdfa50` | Сначала рисует wreck geometry, если она есть; активные состояния 3/4 показывают взрыв и условно корпус, в состоянии 4 отрисовка корпуса прекращается при `field_0x1f8 >= 300`; другие ветви управляют trail и временной заменой матрицы subgeometry. | Исходник предполагает ненулевой `subGeometry` в state 4; host fixture не доказывает GPU-поведение. |
| `LensFlare::render2D` по `0x11d088` | Требует отрицательную глубину и координаты строго внутри `(-width,2*width) × (-height,2*height)`, вычисляет fade и выполняет семь image pass через `Globals::Canvas`. | В host smoke не использовались оригинальные текстуры, проекция камеры или ARM32 runtime. |
| `MiningGame::render2D` по `0x11f12c` | Берёт layout/canvas/status/font/text из globals; квадранты колец используют восьмиаргументный image path, core/icons/labels — пятиаргументный. Для campaign prompt используется ключ 616 и делитель импульса 1 000 ticks. | Recording fixture проверяет аргументы, но не игровые ресурсы или вывод устройства. |
| `BeamGun::update` по `0x1778a4` | Получает transforms через Canvas, вращает смещения посредством `MatrixRotateVector`, сдвигает позиции через `Vector::operator+=`, читает secondary direction через `MatrixGetDir`. | Таблица выбора secondary meshes всё ещё не восстановлена; рендер луча не проверен. |
| `Trail::render` по `0x15c36c` | Читает `Globals::Canvas` и вызывает `DrawTransform(transformIndex, nullptr)`; смена типа маршрутизируется в `TransformSetColor`. | Fixture проверяет маршрутизацию и выбранные цвета, не построение mesh и не GPU-вывод. |
| `StarSystem::render` по `0x135104` | Использует типизированные matrix API `AEMath`, сохраняя ABI скрытого struct-return; ветвь planet ring копирует matrix геометрии в локальную матрицу, затем масштабирует и применяет её. | Статическое восстановление вызовов не доказывает рендеринг солнца, streak или кольца. |
| `Level::Level(int)` / `Level::init()` по `0xadac8` / `0xadf94` | Члены-матрицы автоматически конструируются один раз; инициализация берёт `Globals::Canvas` для первого particle-system manager. | Полная инициализация уровня с ресурсами и первый кадр ещё не проверены. |
| Конструкторы и draw `Sprite` по `0xd0d18`–`0xd0f8c` | Используют `Globals::Canvas`; в ветви нескольких изображений проверка не-масштабированного draw — только `scaleX == 1.0f`, поэтому горизонтальный scale сохраняется, даже когда `scaleY == 1.0f`. | Host fixture разделяет два Canvas globals; владение оригинальными изображениями и GL не проверено. |

`Hud::draw` (`0x163b90`) изучен по связному участку щита, брони, gamma, rocket-control, steering и четырёх hit-pulse индикаторов. Подтверждены расчёты геометрии `(rate * 0.01f) * width` и `gammaHP / 100.0f * width`, 300-мс вспышки и различный сброс цвета при выходе из rocket-control и normal-flight ветвей. Не включались ID изображений, координаты интерфейса или новые игровые предикаты; метод остаётся не byte-exact, а часть внутренних lifetime/cleanup различий ещё открыта.

## Контракты ресурсов и спрайтов

Конструктор ARMv7 `ResourceTexture` (`0x11b6d2`) вызывает `String::GetAEChar`, читает сохранённую длину String по `+8`, выделяет `length + 1`, копирует ровно это число байтов и сохраняет scale. Деструктор удаляет отдельно владеемый буфер имени и очищает указатель. Это преобразование не называется UTF-8. Указанные смещения относятся к 32-битному ARM layout; смещения host-процесса не используются как ABI-эталон.

`Globals::getLine(unsigned, String, int, String*)` по `0xe4230` измеряет символы через `Globals::Canvas`. Control flow ARM останавливается, когда ширина достигает лимита либо текущий символ — LF/CR; ветвь newline копирует до `i + 1`, а при переполнении используется последний пробел, только если его индекс не меньше единицы; иначе копирование также идёт до `i + 1`. Это подтверждает порядок ветвей, но не Unicode-ширину и не живую компоновку текста.

`Globals::createBillBoard` (`0xe3e08`) создаёт mesh с 12 вершинами, шестью треугольниками и типом mesh 19. Последний аргумент задаёт младшие 16 бит handle материала; два предшествующих размера формируют плоскости, каждая получает четыре угла UV. Вызов `MovingStars` передаёт размеры `70` и `500`. Payload ресурса не публикуется. `Globals::drawLines` (`0xe458c`, `0xe4608`) измеряет и рисует через общий canvas и сдвигает каждую строку на поле `+4` объекта `Globals::layout`; короткая обёртка `0xe4688` выбирает centered-перегрузку с `false`. ARM-источник подтверждает контракт вызовов; живая компоновка и отрисовка не проверены.

`MovingStars::MovingStars` по адресу `0x146050` выделяет четыре массива по 50 элементов и инициализирует срок жизни каждого элемента значением `-1`. Конструктор делает 50 случайных выборок, создаёт billboard-mesh и Canvas-transform, присоединяет по одной сетке к каждому transform, затем запрашивает текстуру. Gate префикса конструктора запускал производственное тело на Windows SwiftShader и Android ARMv7, но в фикстуре не было нужной текстуры; поэтому отрисовка звёздного поля не подтверждена. Идентификаторы текстур/материалов и данные ресурсов исключены.

`Globals::getLineArray` (`0xe4384`) добавляет sentinel-перенос строки перед двухпроходным разделением текста. Оригинальный литерал равен `"\n"`; обрезка пробелов и выделение строк выполняются отдельно. Это важно, поскольку количество строк используется, например, `ScrollTouchBox`, `StatusWindow` и `Radio`, но не доказывает точные метрики шрифта. `Globals::releaseResources` (`0xe479c`) вызывает `ReleaseAllResources()` для `Globals::Canvas`, затем `Layout::reload()` для `Globals::layout`. Здесь используется именно `Globals::Canvas`, а не `PaintCanvas::gCanvas`; живую перезагрузку ресурсов не проверяли, а зависимости `Layout::reload` остаются незакрытыми.

`SpriteSystemCreate` по `0x86adc` вызывает `MeshCreate(Engine*, unsigned short, unsigned short, signed char, Mesh**)` с форматом `0x1f` и типизированным выходом-слотом mesh. UV и RGBA обёртки проверяют индексы системы и sprite до вызова helper; подробности приведены в статье [PaintCanvas](paint-canvas.md).

В рамках ограниченного исследования station-orbit texture подтверждён порядок вызовов от выбора station-mode до RGBA upload и генерации mipmap для первой итерации цикла. Оно намеренно не утверждает, что проверены последующие загрузки станций, геометрия кольца, всё размещение или что сгенерированные mip-пиксели являются оригинальными данными. Замеры пикселей/runtime относятся к изолированному fixture и не гарантируют общую работоспособность рендеринга игры. См. [StarSystem](starsystem.md).

## Границы доказательств

Источники содержат ARM-дизассемблирование, проверки типизированных relocations/целей вызовов и изолированные fixtures с извлечёнными телами функций. Их охват различается. Успешная сборка static archive, проверка подписи, сравнение shader source или host fixture не доказывают полную исполняемую игру, APK gameplay, живое состояние рендерера, точное визуальное совпадение или поведение на всех Android GPU. Payload ресурсов, proprietary images, полные GLSL-строки и листинги декомпиляции исключены.

## Связанные статьи

- [Преобразования, ресурсы и отрисовка PaintCanvas](paint-canvas.md)
- [Шейдерные программы](shaders.md)
- [Отрисовка mesh](mesh-render.md)
- [StarSystem](starsystem.md)
- [Нативная загрузка шрифтов и отрисовка текста](fonts.md)
- [Реестр источников](sources.md)

## Объединённые исследовательские заметки

`ARM_TEXTURE_FOG_DISPATCH_2026-10-26.md`, `ARM_TEXTURE_VTX_COLOR_GLSL_2026-10-28.md`, `BEAM_GUN_CANVAS_VECTOR_ARM64_2026-10-26.md`, `GLOBALS_CANVAS_NATIVE_POINTER_ARM_2026-10-11.md`, `GLOBALS_GETLINE_CANVAS_BREAKS_ARM_2026-10-11.md`, `HUD_HEALTH_HIT_CANVAS_ARM_2026-08-23.md`, `LENS_FLARE_RENDER_ARM_2026-10-14.md`, `LEVEL_ENTRY_CTOR_CANVAS_ARM_2026-10-17.md`, `MINING_RENDER_ARM_2026-10-14.md`, `PAINT_CANVAS_LINE_DRAW_ARM64_2026-10-26.md`, `PLAYER_EGO_RENDER_ARM_2026-10-14.md`, `PLAYER_FIGHTER_RENDER_ARM_2026-10-20.md`, `RESOURCE_TEXTURE_STRING_ARM_2026-10-19.md`, `SPRITE_CANVAS_SCALE_ARM_2026-10-13.md`, `SPRITE_SYSTEM_MESH_CALL_ARM64_2026-10-26.md`, `STAR_SYSTEM_RENDER_MATRIX_ABI_ARM64_2026-10-25.md`, `STATION_TEXTURE_STARSYSTEM_ARM_2026-10-19.md`, `TEXTURE_ATLAS_REAL_GLES_ARM_2026-10-19.md` и `TRAIL_CANVAS_ROUTING_ARM_2026-10-16.md`.
