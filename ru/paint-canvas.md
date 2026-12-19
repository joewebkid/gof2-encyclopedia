[English](../paint-canvas.md) · **Русский**

# Преобразования, 2D-области и проекция PaintCanvas

**Abyss Engine · Android 2.0.16 ARMv7 · статические свидетельства ARM**

Статья фиксирует восстановленные контракты вызовов, координат, матриц, проекции и выбора текстурной области для ряда методов `PaintCanvas`. Основа — дизассемблирование ARM и целевые сборки native/ARM. Это не доказывает правильность живой отрисовки или touch-поведения на устройстве.

## Отрисовка 2D-областей

Исследованы две перегрузки: с углом типа float по `0x78818` и с десятью аргументами для обрезанной области по `0x78538`.

```mermaid
flowchart LR
  A[Аргументы DrawRegion2D] --> B[Необязательный RestoreImage2D]
  B --> C[SetTexture со слотом 0xffffffff]
  C --> D[Матрицы поворота, pivot, позиции и масштаба]
  D --> E[SetWorldViewMatrix]
  E --> F[Отключение состояния, MeshDraw, восстановление состояния]
```

Полный порядок аргументов перегрузки с углом: `imageID, angle, pivotX, pivotY, x, y, scaleX, scaleY`; после идентификатора изображения угол без изменения передаётся в `AEMath::Sinf` и `Cosf`. Целые значения преобразуются во float знаковыми инструкциями до арифметики pivot и масштаба. Два вектора переноса различны:

| Роль матрицы | Перенос |
| --- | --- |
| Локальная точка pivot | `(-pivotX * scaleX, -pivotY * scaleY)` |
| Позиция на экране | `(x + pivotX * scaleX, y + pivotY * scaleY)` |

Оригинал создаёт матрицы поворота, переноса и масштаба и комбинирует их через `AEMath::operator*`. Подтверждённый порядок: поворот × перенос локального pivot; перенос экранной позиции × этот результат; затем результирующая матрица × масштабированная identity. Финальная матрица передаётся в `SetWorldViewMatrix`. Предыдущая реконструкция меняла местами роли переносов и повторно умножала на pivot-матрицу, из-за чего пропускался заданный масштаб.

Перегрузка с обрезкой записывает все двенадцать координат вершин четырёхугольника; последний float по смещению сетки `+44` явно обнуляется. Её матричные произведения: `rotation * unpivot`, затем `position * (rotation * unpivot)`. Расчёт UV сохраняет оригинальные беззнаковые размеры области и преобразование `srcX` в знаковый short для верхней U-координаты.

Отчёт о целях вызовов также подтверждает `RestoreImage2D`, `SetTexture`, `AEMath::Sinf/Cosf`, `glDisable`, `MeshDraw` и `glEnable`. Шесть знаковых целых аргументов преобразуются во float инструкциями VFP для signed-конверсии. Эти пути заменили неразрешённые placeholder-функции; сопоставление инструкций перегрузки с углом всё ещё не exact.

## Проекция экранной позиции и видимость

Перегрузка `PaintCanvas::GetScreenPosition(const Matrix&, Vector&)` по `0x7bfb4` копирует перенос матрицы в выходной вектор, выбирает активную камеру и проецирует точку. Её boolean-результат проверяет глубину камеры, горизонтальный делитель проекции, неотрицательный Y, `X < screenWidth` и `Y < screenHeight`. В восстановленном порядке отрицательный X не отклоняется, а вертикальный делитель не проверяется на ноль; поведение для NaN/unordered следует ARM-ветвлениям. Это восстановленный предикат видимости со всеми его исключениями.

Перегрузка для world-вектора по `0x7bd58` преобразует переданную мировую точку заданной матрицей, при наличии камеры применяет обратное преобразование камеры, затем поворот инициализированной ориентации canvas. Этот поворот использует второе gravity-значение типа double, умноженное на `1.57079637`; знак выбирается по landscape orientation. Возвращаемая проверка видимости учитывает глубину, горизонтальный делитель, X и верхнюю границу Y; она также не отклоняет нулевой вертикальный делитель или отрицательный Y. Обёртка с двумя векторами по `0x7bce8` использует identity matrix.

Целевая host-smoke проверяет отдельные преобразования camera/world, отсутствие камеры, отказы по глубине и горизонтальному делителю, поведение отрицательных координат и оба знака ориентации с тестовыми службами. Это не тест реальной камеры/отрисовки и не подтверждение проекции на устройстве.

## Арифметика матрицы проекции

`PaintCanvas::ResetPersMatrix` по `0x7d0b4` использует реальные глобальные `i_fov`, `i_zFar` и `i_zNear`, знаковые преобразования размера дисплея и `AEMath::Sinf/Cosf`. Элемент 11 матрицы получает `-1.0f` (`0xbf800000`). Для элемента 14 сумма и умножение дальнего плана выполняются в double; разность `near - far` сначала вычисляется как float и только затем повышается до double:

```text
element14 = float(((double(far) + double(far)) * double(near)) / double(float(near - far)))
```

Если установлен `Engine::enableShader`, путь вызывает `Engine::SetPerspMatrix`. Иначе настраиваются GL-матрицы текстуры/проекции, Y масштабируется на `-1.0f`, затем вызывается `glLoadIdentity`.

`PaintCanvas::SetProjectionMatrix3d` по `0x7b808` использует ту же границу точности для элемента 14; элемент 10 остаётся на float-арифметике. Свидетельство различает float-разность и последующие операции double, что важно для воспроизведения результата ARM.

## Раскладка матриц Canvas

В ARM32 Canvas содержит три блока матриц по 16 float со смещениями `+0x38`, `+0x78` и `+0xb8`, затем 15-элементную `AEMath::Matrix identityMatrix` по `+0xf8`. Массивы ресурсов и изображений начинаются дальше, по `+0x134` и `+0x14c/+0x150`. Первые три блока не являются 15-элементными объектами `AEMath::Matrix`; элемент `m[15]` входит в соответствующее поле. Конструктор `PaintCanvas` вызывает конструктор члена `identityMatrix` один раз; дополнительный вызов из тела конструктора в прежней AArch64-реконструкции был дубликатом.

`SetProjOrthoMatrix` по `0x7c9f0` вызывает `SetProjectionMatrix3d(float,float,float)` через PLT `0x5fd90`. Сам метод и `ResetPersMatrix` получают размеры дисплея через `Engine*` по `Canvas +0x34`, сначала вызывая `GetDisplayWidth`, затем `GetDisplayHeight`. `ResetPersMatrix` преобразует эти знаковые целые размеры до вычислений с float.

## Создание камеры и ориентация

`CameraCreate` по `0x7b6a8` выделяет `0x5c` байт, сначала получает ширину, затем высоту и создаёт камеру с аргументами `(8000.0f, 256.0f, 16384.0f, float(width), float(height))`. Её 60-байтовая projection matrix начинается по смещению камеры `+0x0c`. Для допустимого индекса `CameraGetLocal` по `0x7b7a4` возвращает эту матрицу; при неверном индексе возвращается identity Canvas по `+0xf8`. `CameraSetLocal` по `0x7b780` присваивает матрицу в поле камеры `+0x0c`.

`Initialize` по `0x7e6bc`, `SetGameOrientation` по `0x7e3fc` и `SetProjectionMatrix3d` вызывают существующие методы Engine для размеров/ориентации и `AEMath::Sinf/Cosf`. Подтверждённые константы включают orthographic `m[10] = -0.05`, orthographic `m[12] = -1` и perspective `m[11] = -1`. Четыре ветви ориентации экрана записывают матрицы поворота; восстановление также возвращает пропущенные записи поворота/переноса `-1` и очищает устаревший перенос при смене на landscape. При соответствующем обновлении проекции применяется активная камера.

## GLES-состояние сцены

`BeginBG` по `0x7e1e1`, `Begin3d` по `0x7ce45` и `Begin2d` по `0x7e2a1` настраивают GLES state и матрицы. Изученная последовательность содержит `glDisable`/`glDepthMask`, `Engine::SetColor`, `glLoadIdentity`, `glScalef`, `glLoadMatrixf`, `glTexEnvi`, `glMatrixMode` и `glMultMatrixf`. ARM-veneers перенаправляют настройку perspective в `Engine::SetPerspMatrix`, а финальный сброс identity — в `glLoadIdentity`. Подтверждённые цели и порядок поддерживают эти контракты вызовов, но не доказывают отрисовку живой сцены.

## Поиск преобразования и выбор текстурной области

Для неверных индексов `PaintCanvas::TransformGetLocal` по `0x7b3f6` и `CameraGetLocal` по `0x7b7d2` вызывают `AEMath::MatrixIdentity` с общей identity-матрицей по смещению объекта `+0xf8`.

У `TransformGet2DPickedTextureRegion` есть рекурсивная перегрузка по `0x7b424` и перегрузка с индексом по `0x7b590`. Вариант с индексом копирует 60-байтовую world matrix, преобразует `(x,y,z)` из знаковых целых, применяет `MatrixInverseTransformVector`, затем передаёт все три преобразованные координаты и исходный `shift` в рекурсию. Для неверного индекса возвращается `(-1.0f,-1.0f)`.

Рекурсивный путь применяет `((x >> shift) >> shift)` и `((z >> shift) >> shift)` перед `MeshIntersect`. При отсутствии пересечения он преобразует исходные `(x,y,z)` обратной матрицей каждого дочернего элемента и рекурсивно вызывает себя с исходным `shift`. Полное отсутствие пересечения также возвращает `(-1.0f,-1.0f)`. Эти sentinel-значения и потоки аргументов подтверждены исходником; выбор области на устройстве не проверялся.

## Жизненный цикл ресурсов и диспетчеризация отрисовки

Конструктор ARMv7 по `0x77674` создаёт line- и quad-сетки через `AbyssEngine::MeshCreate`; литерал индексов линии — `0x20000, 1, 0x20003`. Две перегрузки `PaintCanvas::MeshCreate` и две перегрузки `SpriteSystemCreate` передают работу типизированным методам Engine. Член mesh у sprite system имеет тип `Mesh*`, поэтому material-путь сохраняет ширину указателя на AArch64. Поиск имени ресурса в `GetMeshResourceId` (`0x78030`) и `GetTextureResourceId` (`0x7807c`) использует `String::Compare(const char*)`.

Изменение материала/ресурса mesh использует `FindResource` и `MeshChangeMaterialIntern`. `TransformRemoveMesh` (`0x7b178`) ищет ресурс и передаёт удаление в `TransformRemoveMeshId`; удаление дочернего transform (`0x7b34c`) отвязывает его и обновляет animation data родителя. Это восстановленный поток вызовов и владения, а не каталог записей ресурсов или результат живой сцены.

| Метод | Адрес | Подтверждённое поведение | Граница доказательств |
| --- | ---: | --- | --- |
| `ReleaseAllResources` | `0x77c84` | Инвалидирует загруженные handles, удаляет GL-текстуры, меняет счётчики изображений/байт текстур и VBO, освобождает fonts, images, meshes, transforms, cameras, materials и sprite systems. | Host smoke-checks вызывают извлечённое тело; владение GLES на устройстве не проверено. |
| `Suspend` | `0x7e7c8` | Удаляет ID каждой загруженной текстуры и записывает `-1`. | Потеря/восстановление контекста на устройстве не проверены. |
| `Resume` | `0x7e828` | Пересоздаёт текстуры по сохранённым имени и масштабу, записывает возвращённый ID и повторно привязывает выбранную cube map. | Живое восстановление GL-контекста не тестировалось. |
| `ReloadTextures` | `0x7e8e4` | Пересоздаёт элементы с ID `-1`. | Payload текстур и результат рендеринга здесь не раскрываются. |
| `ChangeCubeTexture` | `0x7c288` | Перед cube binding проверяет байт `isCube` загруженной текстуры. | Поведение полного кадра не установлено. |
| `~PaintCanvas` | `0x77a70` | Освобождает ресурсы, Canvas meshes и записи cube texture; хранилище массивов освобождается без трактовки unsigned glow-цветов как указателей. | Локальное владение подтверждено кодом; освобождение GLES вживую не проверено. |

Изученные перегрузки `DrawImage2D` восстанавливают изображение, привязывают его текстуру, задают world/view matrix и отправляют quad mesh; варианты с переключением GL state отключают, а затем восстанавливают соответствующее состояние. В исходных вызовах присутствуют `RestoreImage2D`, `GetWidth`/`GetHeight`, `SetTexture`, `SetWorldViewMatrix`, `MeshDraw`, `glDisable` и `glEnable`. `Begin2d` устанавливает белый цвет Engine; `End2d` применяет world/view matrix и рисует quad mesh. Цели и порядок подтверждены ARM-кодом, визуальный результат — нет.

В отчётах зафиксированы focused source comparisons, native/AArch64 static builds и host smoke-checks извлечённого тела на 64-битной системе. Они не доказывают сборку игровой shared library, запуск APK, рендеринг на устройстве или полное владение ресурсами во всей игре.

## Границы свидетельств и связанные статьи

## Создание ресурсов Sprite, Mesh и Transform

Изученные перегрузки `SpriteSystemCreate` помещают созданную систему в первый свободный слот массива Canvas (либо добавляют её в конец). Перегрузка с материалом сохраняет созданный индекс материала в узле sprite system. У `MeshCreate` есть отдельные dynamic- и resource-перегрузки: dynamic-вариант передаёт исходные число вершин, число треугольников и тип mesh; перегрузка с материалом связывает созданный материал с `Mesh+0x30`.

Перегрузка ресурсной сетки по `0x79d5c` кэширует handle по смещению ресурса `+0x08`, создаёт payload-материал и загружает файл через типизированный loader Engine. Если VBO поддерживается, она устанавливает native-флаг и вызывает `MeshConvertToVBO`. Кэшированная сетка клонируется только при наличии анимационного Transform или явном `forceClone`; выходное значение и кэш записываются после успешного создания. Native-проверка `materialIndex <= materials.count` сохранена как наблюдаемое условие, а не как рекомендуемый шаблон проверки границ. Семантика формата и копирования описана в статье [Загрузчики ресурсов AEM и AEI](asset-loaders.md).

`TransformCreate(resId, out)` (`0x7af64`) сохраняет иерархию ресурсов: созданные сетки присоединяются к `Transform::meshes`, а дочерние Transform рекурсивно — к `Transform::children`. Перегрузка без ресурса создаёт Transform и добавляет его в массив Canvas. Эти связи подтверждены телом Android и проверкой исходного кода/host; живой рендеринг сцены и работа GPU не установлены. Фокусные ARM source-shape метрики не являются побайтным совпадением.

Источники: `GOF2_AEM_AEI_NATIVE_LOADER_SPEC.md`, `gof2_aem_mesh_loader_vbo_audit_20260825_ru.md`, `gof2_paintcanvas_particle_resource_builder_audit_20260825_ru.md` и `gof2_paintcanvas_resource_mesh_clone_audit_20260826_ru.md`.

## Обход сцены, спрайты и состояние рендеринга

`DrawTransform(Transform*, const Matrix&, Matrix&)` по `0x798e4` завершается для null или невидимого transform. Иначе метод составляет мировые матрицы родителя и локального объекта, добавляет rotation matrix при наличии keyframes и отправляет каждый mesh с объединённой world matrix, входящей view matrix, ID transform и локальной UV matrix. Дочерние элементы проверяются через frustum относительно объединённого transform родителя, если выбрана текущая камера; отклонённые дети и дети без допустимой камеры увеличивают `culledCount`. Проверка самого родителя относится к индексной обёртке.

`DrawMesh(Mesh*, Matrix&, Matrix&, unsigned, Matrix&)` по `0x7e978` объединяет анимационные position, pivot, rotation и обратный pivot, преобразует границы mesh для frustum-проверки и либо сразу рисует видимый mesh без материала, либо ставит mesh с материалом в очередь. Дочерние анимационные meshes обходятся в обратном порядке. В непосредственном пути `view * world` используется как world-view, при этом `world` сохраняется как model; затем задаётся UV matrix, выполняется draw и UV сбрасывается. Host fixture проверяет отдельные ветви на упрощённых affine-матрицах и stub renderer; произвольная 3D-математика и ARM32 runtime им не доказаны.

Три перегрузки `DrawSpriteSystem` сохраняют разные исходные контракты. Вариант только с индексом по `0x7aa70` рисует с identity-матрицами, если камера не выбрана; иначе инвертирует матрицу камеры, а в ветви инициализированной ориентации объединяет её с поворотом из gravity, масштабированным на `1.57079637`, со знаком, зависящим от landscape. Перегрузка с одной матрицей по `0x7ac20` вращает на второе значение gravity, умноженное на `1.57079637`, меняет знак, если `gameOrientation != 1`, и инвертирует полученную матрицу. Перегрузка с двумя матрицами по `0x7adb0` использует `-1.57079637`, преобразует угол в integer до `Sinf`/`Cosf` и применяет поворот к обеим матрицам перед вызовом draw. Это усечение — наблюдаемое различие, оно не заменено более плавным float-поворотом. `ParticleSystemSprite::render` вызывает вариант с двумя матрицами. Тестовые fixtures упрощают умножение и не доказывают GL-вывод устройства.

| Метод | Адрес | Контракт по исходному коду |
| --- | ---: | --- |
| `SetBlendMode` | `0x7cb48`–`0x7cb49` | Использует `Engine::enableShader` для выбора shader/fixed-function пути; вызовы света Engine и GLES-состояние blend, записи глубины, alpha-test и texture-combine зависят от режима. Изученные цели: `glTexEnvi`, `glDisable`, `glEnable`, `glBlendFunc`, `glDepthMask`, `glAlphaFunc`. |
| `ClearBuffer` | `0x7ca84` | Включает depth test и запись глубины, затем очищает цвет и глубину через `Engine::ClearBuffer`. |
| `ClearDepth` | `0x7caa6` | Вызывает `glClear(0x100)`, очищая только глубину. |
| `EnableClip` | `0x7cab0` | Включает scissor test; ориентация 0 преобразует координаты как `(y,x,h,w)`, ориентация 2 — `(x, GetHeight()-(y+h), w, h)`. Остальные ветви используют отдельные преобразования. |
| `DisableClip` | `0x7cb36` | Выключает scissor test через `glDisable(0x0c11)`. |
| `FillRectangle` | `0x79289` | Задаёт world/view matrix, включает требуемое состояние Engine и отправляет mesh на отрисовку. |
| `StopDraw2FBO` | `0x7d08e` | Вызывает `DeactivateRender2TextureFBO`, `SetBlendMode(0)`, `DoPostEffect`, затем tail-branch к `ActivateViewBuffer`. |
| `End3d` | `0x7d53c` | Завершает scene pass: fog/light/material modes, переключение shader, захват/восстановление glow, refraction и финальный glow. Точный вывод GPU не проверен. |
| `FogSetParameter` | `0x7cf28`–`0x7d068` | Выбирает ветвь через `Engine::enableShader`; нормализует байты packed color делением на 255. Fixed-function передаёт четыре канала в порядке от старшего к младшему; shader записывает start/end в Engine `+0x3e8/+0x3ec` и три канала в `+0x3f0` (младший байт не используется). |

Поиск mesh-ресурса с 16-битным ID вызывает `String::Compare(const char*)` по `0x77fdc`; `MeshChangeResourceMaterial` и `MeshChangeMaterial` переходят на `MeshChangeMaterialIntern` через наблюдаемый veneer. Material-путь сохраняет исходную форму внешнего вызова для удержания linked-exact совпадения. `GetGravValue` (`0x7e7bc`) и `GetAccelValue` (`0x7e7c2`) делегируют через указатель Engine в Canvas `+0x34`; оба возвращают предоставленный Engine `double*`, тип выведен по цели и сохранённому регистру результата. `ReleaseSpriteSystemResource` (`0x7c7f4`) проверяет индекс и вызывает `SpriteSystemRelease`, который освобождает CPU-массивы и mesh, удаляет систему и очищает слот; host fixture подменяет mesh-release stub, поэтому владение mesh там не проверяется.

Пути подсчёта треугольников mesh по `0x7a5cc`, `0x7a5f2` и `0x7b690` делят `indexCount` на 3 и рекурсивно учитывают animation meshes и дочерние transforms; null и недопустимые индексные аргументы дают ноль. Циклические некорректные графы не тестировались. Обёртки UV/RGBA спрайтов проверяют индексы системы и sprite, а где применимо — 16-битный индекс элемента, после чего вызывают типизированные helpers без изменения порядка float-аргументов.

Эти результаты устанавливают отдельные ARM-цели вызовов, условия ветвления и потоки данных. Static builds, нормализованные совпадения инструкций и host smokes не равны рабочей игровой библиотеке, исходному ARM runtime или видимому результату рендеринга.

## Границы свидетельств и связанные статьи

Целевые метрики source-shape и strict-fuzzy для изученных методов улучшились, но некоторые функции не exact. Агрегатные показатели корпуса не передают улучшения отдельных методов. Отчёты явно оставляют непроверенными живую отрисовку областей, вид проекции, выбор касанием, переключение камеры и полную ARM32 shared-сборку. Host-fixture ориентации использует фиксированные размеры и mock-методы Engine; она не доказывает поворот Android surface или результат проекции на конкретном устройстве.

## Передача выбранной камеры

`PaintCanvas::CameraSetCurrent` по `0x7b7ec` передаёт первые три слова выбранной камеры как битовые шаблоны FOV, near plane и far plane в `SetProjectionMatrix3d` по PLT `0x5fd90`. В ARM32 отдельный bridge восстанавливает эти float без изменения битов и делает tail-call типизированного метода. Вариант AArch64 вызывает типизированную функцию напрямую. Перегрузки `CameraSetPerspective` по `0x7b99e` и `0x7ba1e` передают ширину/высоту дисплея и повторно применяют текущую камеру, если обновлялась именно она. Это контракты вызова и аргументов; переключение камеры в игре не проверялось.

- [Графический конвейер](rendering.md)
- [Передача сетки и материала](mesh-render.md)
- [Шейдерные программы и диспетчеризация сеток](shaders.md)
- [Каталог классов и функций](catalog.md)

Дополнительные заметки проекции: `GET_SCREEN_POSITION_MATRIX_ARM_2026-10-13.md` и `GET_SCREEN_POSITION_WORLD_ARM_2026-10-13.md`.

## Объединённые исследовательские заметки

`PAINTCANVAS_DRAW_REGION_2D_CALLS_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_COORDINATES_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_CROP_ARM_2026-11-06.md`, `PAINTCANVAS_DRAW_REGION_2D_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_IDENTITY_FALLBACK_ARM_2026-11-06.md`, `PAINTCANVAS_RESET_PERS_MATRIX_ARM_2026-11-06.md`, `PAINTCANVAS_SET_PROJECTION_DEPTH_ARM_2026-11-06.md`, `PAINTCANVAS_TRANSFORM_PICK_ARM_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_ARM32_BRIDGES_2026-11-06.md`, `PAINTCANVAS_CAMERA_FONT_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_CAMERA_CREATE_ARM_2026-10-15.md`, `PAINTCANVAS_DISPLAY_SIZE_ARM_2026-11-05.md`, `PAINTCANVAS_MATRIX4_LAYOUT_ARM_2026-10-12.md`, `PAINTCANVAS_MATRIX_CONSTRUCTION_ARM64_2026-10-26.md`, `PAINTCANVAS_ORIENTATION_PROJECTION_ARM64_2026-10-26.md`, `PAINTCANVAS_SET_PROJECTION_CALL_ARM_2026-11-05.md`, `PAINTCANVAS_SCENE_GLES_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_CREATE_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_MESH_CALLS_ARM64_2026-10-26.md`, `PAINTCANVAS_RESOURCE_NAME_LOOKUP_ARM_2026-11-05.md`, `PAINTCANVAS_RELEASE_RESOURCES_ARM64_2026-10-26.md`, `PAINTCANVAS_TEXTURE_LIFECYCLE_ARM64_2026-10-26.md`, `PAINTCANVAS_DESTRUCTOR_ARM64_2026-10-26.md`, `PAINTCANVAS_DRAW_DISPATCH_ARM64_2026-10-26.md` и `PAINTCANVAS_DRAWIMAGE2D_CALLS_ARM64_2026-10-26.md`.

Дополнительные источники: `PAINTCANVAS_BLEND_GLES_ARM64_2026-10-26.md`, `PAINTCANVAS_BLEND_MODE_ARM64_2026-10-26.md`, `PAINTCANVAS_CLEAR_CLIP_ARM64_2026-10-26.md`, `PAINTCANVAS_END3D_ARM64_2026-10-26.md`, `PAINTCANVAS_FILLRECT_CALL_TARGETS_2026-10-26.md`, `PAINTCANVAS_FOG_PARAMETER_ARM_2026-10-19.md`, `PAINTCANVAS_MESH_DRAW_ARM_2026-10-13.md`, `PAINTCANVAS_NAME_MATERIAL_ARM_2026-11-05.md`, `PAINTCANVAS_RECURSIVE_DRAW_TRANSFORM_ARM_2026-10-13.md`, `PAINTCANVAS_REGION_TRANSFORM_ARM_2026-10-12.md`, `PAINTCANVAS_SENSOR_FORWARD_ARM_2026-11-05.md`, `PAINTCANVAS_SPRITE_CALLS_ARM_2026-10-16.md`, `PAINTCANVAS_SPRITE_DRAW_CAMERA_ARM_2026-10-13.md`, `PAINTCANVAS_SPRITE_DRAW_ONE_MATRIX_ARM_2026-10-13.md`, `PAINTCANVAS_SPRITE_DRAW_TWO_MATRIX_ARM_2026-10-13.md`, `PAINTCANVAS_SPRITE_RELEASE_ARM_2026-10-13.md`, `PAINTCANVAS_STOP_FBO_CALL_ARM_2026-10-15.md`, `PAINTCANVAS_TRI_COUNT_ARM_2026-10-13.md`.
