[English](../engine-state.md) · **Русский**　 /　 [Главная](README.md)

# Начальные значения Engine и матричные вызовы

**Abyss Engine · Android 2.0.16 ARMv7 · `Engine`**

В статье приведены отдельные начальные значения и контракты вызовов для legacy-отрисовки, восстановленные по инструкциям Android ARM. Она не утверждает, что смысл каждого поля и результат живого рендеринга полностью установлены.

## Значения конструктора

`Engine::Engine()` по адресу `0x83eec–0x840be` инициализирует отдельные поля, используемые post-effects, fog и статистикой. Временный вектор по `+0x3cc` равен `(0.5f, 0.0f, 0.3f)`. Float по `+0xcc` имеет битовый шаблон `0x3f333333` (`0.7f`). Минимальное значение fog по `+0x3e8` — ноль, максимальное по `+0x3ec` — `50000.0f` (`0x47435000`).

Конструктор очищает состояние статистики по `+0x4a4` и записывает halfword `0x0100`, начиная с `+0xfd`. При little-endian раскладке это даёт байты `+0xfd=0`, `+0xfe=1`, `+0xff=0`; чтение этого значения как выровненного 16-битного поля с адреса `+0xfd` сместило бы интерпретацию. Также очищаются полные группы полей света, эффектов, viewport, позиции глаз и акселерометра/гравиметра; ARM offset assertions проверяют отдельные поля. Эти факты описывают наблюдаемые записи, а не все поля конструктора или всю их игровую семантику.

## Сброс света и legacy-гейт capability

`Engine::ResetLightParam` по адресу `0x84348` записывает diffuse материала `(0.8,0.8,0.8,1)`, ambient `(0.2,0.2,0.2,1)`, specular `(0,0,0,1)` и shininess 0. Основной diffuse/specular света равен `(1,1,1,1)`; основной ambient и несколько соседних RGBA-слотов равны `(0,0,0,1)`. Метод также инициализирует выбранные векторы scene ambient и shader-side. Некоторые безымянные слоты наблюдаются напрямую, но им не присваиваются выдуманные имена. В маршруте без шейдеров после этих записей вызываются fixed-function GL setters.

`Engine::GlEnable` по адресу `0x84df0–0x84e0a` в legacy-пути без шейдеров сдвигает запрошенную capability вправо на 20 и возвращается, если результат больше `0x10`. Значение `0x1000000` преобразуется в GL alpha-test capability `0xbc0`, после чего вызывается `glEnable` или `glDisable`. Этот диапазонный гейт не даёт передать внутренние значения shader-state как OpenGL capabilities. Отображение битов shader-state не меняется.

## Умножение матриц projection и world-view

`Engine::SetOrthoMatrix` по адресу `0x854e8` вызывает `AbyssEngine::esMatrixMultiply` по `0x855a8` с аргументами `(output projection, copied view, input projection)`. `Engine::SetWorldViewMatrix` по `0x853b0` вызывает её по `0x8542c` с аргументами `(output world-view-projection, local world-view, input projection)`; сама функция расположена по `0x84618`.

```mermaid
flowchart LR
  V[Матрица view] --> M[esMatrixMultiply]
  P[Матрица projection] --> M
  M --> O[Выход projection или world-view-projection]
  F[Legacy-запрос capability] --> G[Диапазонный гейт GlEnable]
  G -->|GL capability после отображения| GL[glEnable / glDisable]
  G -->|Внутреннее shader-state значение| R[Возврат без вызова GL]
```

Восстановленный C++ использует namespace-сигнатуру `ESMatrix` и порядок аргументов, подтверждённый ARM. Host-тест с некоммутирующими матрицами проверил операнды и запись результата поверх входа при `-O0` и `-O2`. Это отдельный host-тест, а не живой GL-проектор или проверка изображения. Упомянутые проверки конструктора, света и legacy capability также не достигли точного совпадения машинного кода.

Объединённые источники: `ENGINE_CONSTRUCTOR_DEFAULTS_ARM_2026-11-03.md`, `ENGINE_RESET_LIGHT_PARAM_ARM_2026-11-03.md`, `ENGINE_PROJECTION_MATRIX_CALL_ARM64_2026-10-25.md` и `ENGINE_GL_ENABLE_LEGACY_CAP_GATE_ARM_2026-10-31.md`.

## Связанные статьи

- [Графический конвейер](rendering.md)
- [Шейдерные программы](shaders.md)
- [Нативный ABI](native-abi.md)
- [Руководство по свидетельствам](evidence.md)
