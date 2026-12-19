[English](../particles.md) · **Русский** · [Главная](README.md) · [Каталог](catalog.md)

# Системы частиц: определения, эмиссия, Sprite- и Mesh-пути

Справочник объединяет 22 отчёта об Android ARMv7/AArch64. Основной источник адресов и поведения — Android ARMv7; отчёты AArch64 относятся к статическому ABI вызовов и совместимости bridge-функций. Повторные контрольные точки сведены как отдельные срезы доказательств, а не в одну общую оценку. Host-fixture тесты и статические сборки не подтверждают вывод GPU или поведение в игре.

## Архитектура

```mermaid
flowchart TD
  L[Level / ParticleSystemManager] --> S[ParticleSettingsRef]
  S -->|48 наборов × 0xa0 байт| D[SetDefinition]
  L --> M[ParticleSystemMesh]
  L --> P[ParticleSystemSprite]
  M --> B[базовый IParticleSystem emitter]
  P --> B
  B -->|virtual setParticle| M
  B -->|virtual setParticle| P
  B --> R[AERandom]
  M --> T[секции trail и геометрия рёбер]
  P --> U[позиция / UV / цвет / размер Sprite]
  M --> C[вызовы PaintCanvas Mesh*]
  P --> C[вызовы PaintCanvas для Sprite]
```

Схема показывает восстановленные связи и виртуальную диспетчеризацию, а не все режимы manager. См. также [AERandom](aerandom.md), [трансформы и геометрия](transforms.md), [рендеринг](rendering.md) и [загрузчики ресурсов](asset-loaders.md).

## Таблица определений и ABI

`ParticleSettings` содержит 48 определений с шагом `0xa0` байт. `ParticleSettingsRef::cur` — изменяемая таблица текущих значений; `init` — базовая таблица для масштабирования и интерполяции. Android сначала инициализирует `cur`, затем `init` и записывает `42` в `assertInit`. `ParticleSettings::multiplyAll` читает базовые значения и записывает масштабированные в текущую таблицу; `Interpolate` смешивает два базовых элемента в текущий. Вызывающий код обращается к набору как `cur + set * 0xa0`.

| Смещение SetDefinition | Наблюдаемое поле |
| --- | --- |
| `0x00..0x0b` | Android `String` (12-байтовый ARM-объект); host-адаптер для 64 бит трактует область как непрозрачную. |
| `0x0c` | Флаги. |
| `0x10` | Количество частиц. |
| `0x14` | Lifetime в проверенной карте аргументов emitter-вызова. |
| `0x18` | Случайная добавка lifetime в изученном пути вызова. |
| `0x1c`, `0x20` | Начальный/конечный размеры в сопоставлении аргументов вызывающего кода. |
| `0x28` | Lifetime, читаемый `interpolateColor`. |
| `0x34` | Упакованный цвет. |
| `0x38` | Второй упакованный цвет. |
| `0x3c` | Кадры fade. |
| `0x40` | `colorFlag` в исправленном Sprite-layout. |
| `0x44` | Целое `posBase`. |
| `0x48` | `posSpread`. |
| `0x58..0x60` | Базовая скорость area-exit Sprite. |
| `0x64` | Скорость area-exit Sprite. |
| `0x6c` | Signed ID набора частиц в area-exit пути. |
| `0x70` | Скорость направления. |
| `0x78`, `0x7c`, `0x80` | Радиусы/полосы area-exit для дистанции в квадрате и alpha-пути. |
| `0x88..0x94` | Начальный UV-прямоугольник `U0,V0,U1,V1`. |

В отчётах размер статических объектов `ParticleSettings` указан как `0x1e00` байт (`48 × 0xa0`). Ширина указателя host не позволяет разместить Android-layout `String` в 12-байтовой области с тем же шагом, поэтому только host-адаптер оставляет её непрозрачной. Payload имён частиц и полный паритет renderer не заявляются. `ParticleSystemSprite::init` и mesh-перегрузки хвостовым переходом вызывают виртуальный `reset` и не создают целочисленный результат; восстановленный интерфейс использует `void`, хотя тип возврата не закодирован в mangled-именах.

## Базовая эмиссия

`IParticleSystem::emit(int)` — обычный путь, выбранный `ParticleSystemMesh::emit`, когда флаг `0x8000` сброшен; при установленном флаге mesh-эмиссия переходит хвостовым переходом в `ParticleSystemMesh::emitTrail`. Цель ARM-вызова является отдельным свидетельством: нормализованные байты вызова сами по себе не подтверждают адрес назначения.

Изученное состояние базового emitter содержит вход speed-squared и промежуточные значения inverse-square-root в VFP-регистрах. Обратная длина пути используется для размещения частиц вдоль траектории кадра; её нельзя заменять другим значением inverse-speed. Сохранённый emission step равен либо пройденному расстоянию, делённому на число частиц, либо настроенному шагу при флаге `0x10`. Наблюдаемый update delay: `S26 * (S17 * (count - phase) * 1000)`, ограниченный delta кадра. Это описание ARM-потока регистров, а не утверждение, что весь emitter восстановлен.

В режиме rate количество эмиссий вычисляется по формуле:

```text
rate × (emitTimer + delta) × 0.001
```

остаток времени сохраняется в timer. В описанном host-fixture тесте на четырёх кадрах при rate 5/s и delta 100, 200, 100, 200 мс число эмиссий равно 0, 1, 1, 1; timer — 100, 100, 0, 0 мс; трёхслотовое кольцо проходит индексы 0, 1, 2, 0. Это проверяет только выбранные переходы состояния из извлечённого тела.

Порядок случайных вызовов различается по ветвям. Изученная ветвь разброса берёт velocity X/Y/Z, затем phase; флаг `0x80` вызывает три случайных компонента позиции, а обычная ветвь — разброс направления, X/Z и Y. При случайном lifetime выполняются дополнительные вызовы для lifetime и двух размеров. Production-body smoke сверяет конечный seed и выбранные значения вывода с независимо инициализированным генератором, но не доказывает полную эквивалентность `AERandom`.

Базовый emitter поворачивает UV, когда `(flags & 0x02000000) != 0`, то есть установлен bit 1 байта `+0x37`; проверка `0x80000000` была ошибочной. Соседние ветви показывают, что флаги `0x80` и `0x40` подавляют вторую эмиссию. `rotateUVs` расширяет целый seed со знаком, вызывает `AERandom::nextInt(40000)` и выбирает одну из четырёх перестановок UV по двум младшим битам результата. Host-проверка охватывает 256 отрицательных и неотрицательных seed. Она подтверждает выбор перестановки, но не координаты живой текстуры и не эквивалентность RNG.

`ParticleSystemMesh::emit(int)` устанавливает `newSectionStarted` по `+0x90`, когда эмиссия или отрисовка отключена. ARM32-размер класса `ParticleSystemMesh::emitTrail(int)` — `0xa0`; наблюдаемые поля включают signed координаты emitter по `+0x78/+0x7c`, вектор `+0x80` и signed frame counter `+0x94`. Восстановленный путь вычисляет зеркальные рёбра right/up/direction, позицию emitter после трансформации, необязательную leading cap, рёбра/UV активного quad, frame timer, завершение удалённой секции, продвижение кольца и состояние новой секции. Функция остаётся nonexact; host-fixture подменяет canvas/math-службы.

## Жизненный цикл Sprite-частиц

`ParticleSystemSprite::setParticle` по `0x182c7c–0x182d6c` получает начальный размер через явный аргумент `p2` в `r2`; более поздний stack-аргумент `p9` для размера не используется. В наблюдаемом порядке вызываются SetPosition, SetSize, SetUv и SetRGBA; при clear-color флаге маскируется младший байт цвета, а `resourceOffset + currentParticle` усекается до 16-битного ID Sprite. Карта аргументов выглядит неочевидно: анализ вызывающего кода в другом контракте идентифицирует `p2` как lifetime, но callee использует его и как начальный размер. Справочник фиксирует поведение регистра и не переименовывает аргументы ради устранения этой семантической неоднозначности.

В обычной функции `updateSingle(int,float)` по `0x1830b4–0x18335c` флаг `0x80` переключает на area-exit. Стандартный путь:

- усекает новый age до целого;
- оставляет частицу активной при `age == lifetime`;
- при `age > lifetime` записывает age `-1`, позицию `4294967296.0f` по всем осям и размер 0;
- вычисляет предыдущий кадр анимации, вычитая целочисленный `dt` из `age - 1` до деления;
- применяет смещение UV-доли `1/1024`;
- выполняет изменение размера/цвета/UV до перемещения `velocity * dt * 0.001`.

Порядок и границы получены из ARM-инструкций. Host-тесты используют recording canvas и подставные math/definition-данные, а не оригинальный ARM-runtime или GPU.

`interpolateColor` по `0x181c1c–0x181d54` читает age и signed set index, использует шаг набора `0xa0`, lifetime `+0x28`, цвета `+0x34/+0x38`, fade frames `+0x3c` и ограничивает age fraction единицей. При установленном `alphaFade` по `IParticleSystem+0x45` масштабируются alpha/red/green; иначе — blue. Fixture проверяет blend на половине lifetime, ограничение, оба fade-режима, второй набор и передачу RGBA текущей/соседней/перенесённой через wrap вершине trail. Нулевой/отрицательный lifetime, NaN и живой рендер Sprite не проверены.

`setAlpha` по `0x183028–0x1830b4` читает цветовые каналы от младших байтов к старшим, нормализует на `1/255`, затем умножает только blue при `alphaFade == 0`, иначе alpha/red/green. RGBA передаются по 16-битному индексу resource offset. Сфокусированное сравнение функции осталось nonexact; host-запись вызовов проверяет порядок каналов и ветви.

### Поведение area-exit

`updateAreaExitParticle(int,float)` по `0x182d6c–0x183028` интегрирует скорость с `dt * 0.001`, получает позицию Sprite и матрицы emitter, сравнивает квадрат расстояния с квадратами настроенных радиусов. За внешним радиусом очищает выбранный alpha/color-канал. Дальше `outer² * 1.01` делает четыре вызова `nextInt(2000)`. Кандидат из четырёх компонент с квадратом длины меньше 1 отклоняется; иначе нормализованное значение задаёт позицию Sprite на внешнем радиусе, а скорость заменяется базовой скоростью из определения. Полосы fade используют `+0x7c`, `+0x80` и `+0x40`; последнее — `colorFlag`, тогда как `+0x44` — целый `posBase`, а `+0x48` — `posSpread`. Ранее поле `+0x40` ошибочно трактовалось как float position base; это исправлено.

Fixture проверяет границы полос, случаи чуть/далеко за радиусом, принятые и отклонённые случайные кандидаты, а также расположение вывода цвета. Используются скриптуемый RNG и подставные renderer/math; время вызовов производственного RNG и визуальный результат не установлены.

## Состояние Mesh trail и геометрия

`updateSingleColor` по `0x1863d0` использует маскированный `color1`, если предыдущий слот trail не активен, иначе вызывает `interpolateColor`; записывает передние вершины текущей секции и, если следующий слот активен, задние вершины следующей секции. `updateSingle` по `0x186968` обновляет цвет до проверки срока жизни. При `age == lifetime` частица остаётся активной; только `age > lifetime` деактивирует её и очищает все вершины.

Dormant sentinel-ветвь в `updateSingle(int,float)` вызывает `updateTrailEdges`, проверяет sentinel age `-2` и возвращается без увеличения age/обновления цвета, если `newSectionStarted` по `+0x90` равно нулю. Если новая секция началась, завершается ожидающая частица trail и выполнение продолжается. Это отличается от базового `IParticleSystem::update`, который пропускает только age `-1`.

В `updateTrailEdges` оба вектора перемещения ребра инвертируются по всем трём осям перед `MeshTranslatePoint`; парные положительные перемещения остаются положительными. ARM использует XOR знакового бита для X и VFP `VNEG` для Y/Z. Предыдущий исходник передавал положительный Y в оба отрицательных вызова. Host-запись проверяет ненулевые XYZ-приращения, но не показывает кадр реального GPU.

`ParticleSystemSprite::render(PaintCanvas*,uint32_t)` по `0x18347c` проверяет handle `-1`, дважды получает 15-float локальную матрицу текущей камеры, копирует оба значения по 60 байт и передаёт `DrawSpriteSystem`. В оригинальном теле нет вызовов конструктора Matrix по умолчанию или цикла копирования элементов. Отдельная четырёхаргументная перегрузка render здесь не рассматривается. ABI-аудит вызовов сообщает о типизированных matrix-операциях и virtual mesh-endpoint вместо заглушек, но полная сборка shared library и renderer в этих отчётах не была завершена.

## Эффекты двигателя и очереди SpriteSystem

`Level::initParticleSystems()` по адресу Android `0x000bd6f8` создаёт по одной системе менеджера для каждой геометрии сопла двигателя игрока, если существуют `Level::player` и массив сопел. Он сохраняет handle и передаёт `ParticleSet(0x1d + i)`, transform игрока и флаг false. В соответствующий слот настроек с ARM-stride `0xa0` записываются локальная позиция сопла, вычисленные из масштаба lifetime/size и направление скорости, `count = 20`, `flLifetime = 8.0`, `posBase = -1000`, а также цвет/fade и состояние sprite-UV. Выбор корабля с индексом от 1 выбирает один из девяти UV-прямоугольников; ноль сохраняет исходный прямоугольник. `Level::setPlayerEngineColor(short)` записывает упакованный RGB в `color0` динамических слотов, начиная с `ParticleSettingsRef::cur + 0x1254` (slot 29, `color0 + 0x34`). Данные имён частиц не раскрыты; общий renderer и ARM-сравнение этого метода не установлены.

`SpriteSystemDraw` по адресу `0x86ddc` вычисляет `view * world`, а вершины создаёт из `world`. В ветви с материалом он помещает в очередь mesh, 15-float матрицу view, UV-матрицу с `m[5] = -1` и `m[12..14] = 1`, 15-float матрицу world и непрозрачный белый цвет. Без материала он напрямую вызывает `MeshDraw`. Host-fixture производственного тела проверял null-system, варианты размера частиц, координаты quad и обе ветви рендера, но использует тестовые math/array/render-службы. В последующей проверке cached-array source-shape улучшился до 86,6%, strict fuzzy составил 22,7%; точного совпадения нет. Пара `new[]`/`realloc`/`delete[]` в очереди вызывает вопрос портируемости и оставлена без изменений; запуск в исходном ARM-процессе и GL-кадр не проверялись.

## ABI ParticleSystem, настройка manager и render dispatch

Базовый Android ARM `IParticleSystem` имеет размер `0x70` байт. Подтверждённые поля: reset/velocity-dirty по `+0x04/+0x05`, canvas `+0x08`, enable-гейты `+0x0c..+0x0e`, встроенный `AERandom` `+0x10`, матрица emitter `+0x18`, скорость и предыдущая позиция `+0x1c/+0x28`, flags `+0x34`, встроенный `Array<ParticleSet>` `+0x38`, выбранный set `+0x44`, максимум частиц `+0x48`, mirror `+0x4c`, кольцевой курсор `+0x50`, resource/offset `+0x54/+0x58`, initialized `+0x5c`, timer `+0x60`, указатели payload velocity/age/set-ID `+0x64..+0x6c`. Размер `ParticleSystemSprite` — `0x78`, `ParticleSystemMesh` — `0xa0`; неподтверждённые хвостовые/рабочие слова не именуются. Stride определения settings равен `0xa0`.

`ParticleSystemManager::update` сначала обновляет каждую систему. Если установлен `resetEmitterVelocityPending`, скорость emitter сбрасывается; иначе она пересчитывается, когда накопленный delta больше 9 или установлен `emitterVelocityDirty`, затем выполняется emit. Null canvas не является условием reset. `addSystem(matrix,set,flag)` читает `ParticleSettingsRef::cur.sets[set].flags`: бит `0x01` выбирает sprite, иначе бит `0x02` выбирает mesh с `index | 0x4000`; если ни один не задан, возвращается `-1`. При бите `0x01000000` созданная система отключается для update с подтверждённым аргументом false.

`initSprites` работает только при непустом sprite-массиве и ненулевом `cameraSet`; handle сначала получает `0xffffffff`. При обычном texture selector создаётся sprite-system напрямую, альтернативная UV-ветвь создаёт систему и generated texture. Затем инициализируются размеры/UV и вызывается `init` каждой системы с накопленными 16-битными particle offsets. `initMesh` аналогично сбрасывает mesh/transform handles в `0xffffffff`; обычный selector создаёт capacity `count*4` вершин и `count*2` индексов с primitive `0x1b`, UV-ветвь создаёт generated texture. Количество mesh берётся из младших 16 бит `meshParticleCount`; transform связывается с mesh, а offset систем увеличивается на `particleCount*4`. Здесь описаны selector и control contracts, не содержимое игровых ресурсов.

Для mesh trail функция `ParticleSystemManager::initMesh` в Android ARMv7 по `0x1a4522–0x1a4528` получает число quad каждого emitter через vtable slot `+0x10` (`getQuadCount`). Базовый vertex-offset emitter увеличивается на четыре вершины за каждый quad, то есть span равен `4 * quadCount`; шаг лишь на четыре вершины за particle привёл бы к пересечению диапазонов, если particle занимает несколько quad. Рассмотренное исправление использует одинаковый quad count при выделении и инициализации. Это контракт исходника, а не публикация таблиц диапазонов отдельных ресурсов. Сопутствующий native-fixture сообщает 25 систем, 5 360 используемых вершин при capacity 5 360 и ноль пересечений; это ограниченный результат fixture, а не утверждение обо всех runtime-ресурсах или кадрах GPU.

`ParticleSystemManager::render3d` возвращается при disabled; если установлен байт `+0x01`, сначала вызывает mesh dispatch, затем при `+0x00` — sprite dispatch. Обычные маршруты рисуют по system handles. Специальные textured-маршруты привязывают texture со slot `0xffffffff`, выбирают blend mode и используют нужное camera/world-преобразование. В special mesh-ветви Android проверяет `spriteUvId`, а не `meshUvId`; эта асимметрия сохранена как наблюдаемое поведение. В указанном аудите методы достигли 100% нормализованного source-shape, но это не byte identity и не визуальное совпадение. Particle callers отдельно не меняют depth/cull: за blend/cull/lighting отвечает `PaintCanvas::SetBlendMode`, а `SetTexture` передаёт пару texture/slot в Engine.

Аудит consumers также подтверждает чтение определения размера `0xa0` из `ParticleSettingsRef::cur.sets[setIndex]`: Sprite использует lifetime `+0x28`, size/base `+0x44`, число кадров `+0x9c`, UV `+0x88..+0x94`; Mesh читает color flag `+0x40`, `color1` по `+0x38` и поля base/lifetime. Canvas ID Sprite равен `idOffset + particleIndex`; каналы packed ARGB масштабируются на `1/255`, смещение от скорости — `particleVelocities[index] * dt`. Host/source-аудиты не доказывают живой GPU-рендеринг или полный кадр Android.

## Particle-handles Level, настройка цвета и скорость сверхновой

`Level::initParticleSystems` создаёт шесть обычных sprite-system handles через manager в `Level+0x74`, каждый с identity matrix и флагом `false`. Значения particle-set: `0x0a`, `0x0b`, `0x14`, `0x15`, `0x16` и `0x17`. После инициализации manager emission выключается для handles наборов `0x16` и `0x17`. Для миссии 80 создаются ещё два handle с отдельными identity matrices и set `0x18` у обоих; затем после инициализации emission обоих отключается. Второй set миссии 80 подтверждён как `0x18`, а не `0x19`. Этот путь отдельный от описанного выше цикла сопел двигателя.

Manager использует `ParticleSettingsRef::cur` со stride `SetDefinition` `0xa0`. В обычной системе цвет настраивается для sets 7 и 8; set 8 использует постоянные packed-значения, set 7 получает RGB из 19-элементной Android-таблицы по texture index и масштабирует их на `0.6` (alpha `0xbb`) или `0.5` (alpha `0xff` в ветви сверхновой). Упаковка обычного цвета: `alpha | (green << 16) | (red << 24) | (blue << 8)` с signed float-to-int преобразованием RGB. В alien orbit верхние 24 бита `color0` заменяются на `0x9274d4`, младший байт сохраняется.

Базовая скорость set 7 равна нулю, когда активной ветви сверхновой нет, в том числе для миссии 89 и значений миссии выше 157. В активной ветви она равна `-normalize(StarSystem::getLightDirection()) * 2000.0f`. Эти значения инициализации подтверждены исходником; визуальный вид эффекта и вывод renderer этот аудит конфигурации не проверял.

## Вызовы manager и границы доказательств

ARM `ParticleSystemManager::init` по `0x1836c6` вызывает `initSprites`, `initMesh`, устанавливает enabled и затем хвостовым переходом вызывает `update(0)`; реконструированный метод использует `void` и удаляет placeholder-вызов. `cameraToggle` при смене набора камеры освобождает Sprite и переходит к `initSprites`. `String::PrintOut` вызывает `GetAEChar`, затем `operator delete[]`; в этой сборке функция не выводит текст, несмотря на своё имя.

Заметки manager/ABI описывают типизированные `AEMath::MatrixGetRight/Up/Dir/Position`, virtual-вызовы `IParticleSystem::reset`, `getQuadCount` и `getParticleCount`, заменившие неопределённые stand-in функции. Mesh bridge-аудит сообщает о типизированных операциях `PaintCanvas::MeshSetPoint`, `MeshSetUv`, color, triangle и translate. Это находки о целях вызовов, но не доказательство точной работы каждой renderer-функции.

В датированных отчётах встречаются разные focused source-shape/fuzzy значения и размеры corpus (часть охватывает 4 323 оригинала; один particle-control gate использовал 4 274). У этих отчётов разная дата, ревизия исходников, набор сравнений и цель. Их намеренно не сводим в единый общий показатель качества. Host-fixture тесты извлечённых тел при `-O0/-O2`, native archive и компиляция ARM translation units подтверждают ограниченные сведения об исходнике/сборке. Запуск на ARM32, вывод GPU, полная Android `.so`-сборка, renderer-интеграция, поведение с настоящими ресурсами и отдельные ABI iOS/PC остаются непроверенными.

## Проверенные исходные заметки

<details>
<summary>23 изученных отчёта</summary>

- `PARTICLE_BASE_EMIT_TIMING_ARM_2026-10-16.md`
- `NATIVE_PROJECTILE_TRAIL_RANGES_2026-12-10.md`
- `PARTICLE_CAMERA_STRING_PRINT_ARM_2026-11-06.md`
- `PARTICLE_CONTROL_SOURCE_SHAPE_ARM_2026-10-02.md`
- `PARTICLE_EMIT_ARGUMENT_ABI_ARM_2026-10-16.md`
- `PARTICLE_INIT_VOID_SPRITE_ALPHA_ARM_2026-10-16.md`
- `PARTICLE_INTERPOLATE_COLOR_ARM_2026-10-16.md`
- `PARTICLE_MANAGER_INIT_UPDATE_ARM_2026-11-06.md`
- `PARTICLE_MESH_COLOR_EXPIRY_OUTPUT_ARM_2026-10-16.md`
- `PARTICLE_MESH_DIRECT_TRAIL_DISPATCH_ARM_2026-10-16.md`
- `PARTICLE_MESH_EMIT_DISPATCH_ARM_2026-10-16.md`
- `PARTICLE_MESH_EMIT_TRAIL_ARM_2026-10-16.md`
- `PARTICLE_MESH_SENTINEL_UPDATE_ARM_2026-10-16.md`
- `PARTICLE_MESH_TRAIL_EDGE_SIGN_ARM_2026-10-16.md`
- `PARTICLE_SETTINGS_REF_ABI_RUNTIME_2026-07-21.md`
- `PARTICLE_SPRITE_AREA_EXIT_ARM_2026-10-15.md`
- `PARTICLE_SPRITE_AREA_EXIT_ARM_2026-10-16.md`
- `PARTICLE_SPRITE_RENDER_ARM_2026-10-15.md`
- `PARTICLE_SPRITE_SPAWN_SIZE_ARM_2026-10-16.md`
- `PARTICLE_SPRITE_UPDATE_ARM_2026-10-15.md`
- `PARTICLE_SPRITE_UPDATE_OUTPUT_ARM_2026-10-16.md`
- `PARTICLE_SYSTEM_CALL_ABI_ARM64_2026-10-26.md`
- `PARTICLE_SYSTEM_MESH_BRIDGE_ARM64_2026-10-26.md`

</details>

---

[Каталог](catalog.md) · [Источники](sources.md)

Дополнительные объединённые источники: `LEVEL_PARTICLE_SYSTEMS_2026-07-21.md`, `SPRITE_SYSTEM_DRAW_MATRIX_QUEUE_ARM_2026-10-13.md`.

Дополнительные объединённые источники workspace: `gof2_particle_system_abi_constructor_audit_20260824_ru.md`, `gof2_particle_system_consumers_source_audit_20260824_ru.md`, `gof2_particle_system_manager_init_audit_20260824_ru.md`, `gof2_particle_system_render_state_audit_20260824_ru.md`.

Дополнительный объединённый источник workspace: `gof2_level_initparticlesystems_source_audit_20260824_ru.md`.
