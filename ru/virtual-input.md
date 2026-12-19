[English](../virtual-input.md) · **Русский**

# VirtualInput: клавиши, pointer и touch-маршрутизация

**Abyss Engine · Android 2.0.16 ARMv7 · подтверждённые исходником пути ввода**

Статья описывает выбранные globals, состояния ввода и маршрутизацию `VirtualInput`, восстановленные по инструкциям Android ARM. Приведены потоки данных и формулы; полное восстановление источников этих значений и всего UI-runtime не заявляется.

## Состояние клавиш и predicate нажатия

Экспортируемый объект `Globals::keys` имеет размер 1 020 байт в таблице символов оригинала и представлен в восстановленном объявлении как 255 32-битных слов. `simulateTouch` читает слово по `+0xbc`; если оно ненулевое, переключается `Engine::EnablePostEffect`. `keyPressed` читает слово по `+0xa8`; в завершённом пути комбинации клавиш ненулевое значение очищает оба speed-флага VirtualInput, если не нажаты ни Accelerate, ни Decelerate. Роль и места записи этих двух слов остаются неизвестными, поэтому они описаны смещениями без предположительных имён.

`keyIsPressed()` по `0x6a668` объединяет операцией OR слова `pressed` четырёх записей arrow-key по смещениям объекта `+0x14`, `+0x6c`, `+0xc4` и `+0x11c`, а также `g_mouseCaptured` по `0x217994`; метод возвращает единицу, если что-либо ненулевое. Исходник теперь читает эти общие состояния, а не не связанные с ними private placeholders.

Функция `F(unsigned int)` по `0x6b2d4` вычисляет восстановленное выражение Blowfish S-box:

```text
(S[2][byte1] ^ (S[0][byte3] + S[1][byte2])) + S[3][byte0]
```

S-box — зависимость кода/данных, а не публикуемый ключ или credential. Содержимое таблицы здесь не приводится.

## Состояние pointer и нормализация

`MouseInput(int,int)` по `0x6a848` использует экспортируемые `stackX`/`stackY` по `0x217980/0x217984` и общий mouse-capture flag. Если первое поле активного состояния stick ненулевое, горизонтальный ввод присваивает `stackX = dx`; иначе прибавляет delta. В этой ветви предыдущее `stackY` прибавляется к входной вертикальной delta, после чего результат сохраняется в `stackY`. `SwitchToOtherMouseConifguration` записывает это же поле stick. Начальные ARM-данные задают одно integer-поле и шесть float со значением `0.5`.

В начале `simulateTouch` (`0x6aaf0`) одноразовая установка inset дисплея задаёт left/top равными 10, а right/bottom — размерам дисплея минус 10. Отдельная ветвь `resetKeyboard` возвращает обе eased stick-координаты к `0.5`, очищает `stackX`/`stackY`, затем сбрасывает флаг. В наблюдаемом пути значения pointer stack затухают с коэффициентом `0.96`; поведение на устройстве не проверено.

Нормализация pointer вычисляет `abs(easedX)`, выбирает максимум этого значения и `500.0`, преобразует его в integer, затем сравнивает с `abs(easedY)` для выбора integer-знаменателя. Горизонтальное смещение делится на этот знаменатель, вертикальное — на его половину; оба результата ограничиваются диапазоном `[-1,1]` до easing. Это порядок, наблюдаемый в ARM; замена `max` на `min` или float-знаменатель меняют малые движения указателя.

## Touch-модуль и joystick override

`UseJoystick` по `0x6a04c` записывает общий скрытый флаг по `0x217998`; `GetUseJoystick` по `0x6a058` читает его. В `simulateTouch` этот же флаг управляет копированием двух сохранённых stick-float в eased-значения. Он отличается от `SoftwareStick::useJoystick`, управляющего другим путём настройки мыши.

Перед синтетической отправкой touch-события `simulateTouch` читает `Globals::appManager`, вызывает `ApplicationManager::GetCurrentApplicationModule` и сравнивает текущий модуль с 2. Android-ветвь также сравнивает обе eased-координаты с `0.5` перед `OnTouchEnd`; проверка двух координат подтверждается условными ARM-сравнениями. Синтетический touch и joystick не тестировались на устройстве.

## Predicate виртуального submenu

`IsSubMenuActive(int)` по `0x69f7c` использует stride записи virtual key `0x58` и читает handle touch-window по offset записи `0x40`. Метод отклоняет handles `<= 0x578` и индексы не меньше `Globals::sub_menu_button_count`. Для видимого меню возвращается результат сравнения unsigned `Globals::topMenuIndex - 1` с единицей: больше единицы — true. Если меню скрыто, активный `Globals::subMenuIndex` возвращает true; иначе predicate сравнивает текущий application module с 5. Восстановленный путь использует живые значения `Globals` вместо незаписанных private pointer placeholders.

## Колесо мыши

`MouseWheel(float,float)` по `0x6a7ac` сравнивает первое значение с `+4` и `-4`. При превышении любого порога метод запрашивает текущий модуль через `Globals::appManager`; в module 2 он записывает `+1` или `-1` в `Globals::keyboard_swipe`. Экспортируемый `wheelStack` по `0x217988` рассчитывается в наблюдаемом порядке:

```text
int((delta + residual) + float(wheelStack))
```

`simulateTouch` читает тот же аккумулятор. `LowerMouseWheel` по `0x6a6a0` независимо уменьшает `Globals::mouse_wheel`, `mouse_wheelX` и `mouse_wheelY` на `0.95`, отбрасывает дробную часть к нулю и ограничивает пересечение нуля. Отдельный сброс private zoom-request остаётся необъяснённым и не описывается как восстановленное поведение.

## Границы доказательств и связанные статьи

Цитируемые focused reports включают native/ARM-сборки, сравнения source-shape и ограниченные host-fixture тесты. В них прямо отмечено, что живое поведение клавиш, указателя, колеса, joystick и touch не проверено. Source score или успешная static build не доказывают ввод на устройстве и полный runtime игры.

- [Полётный HUD и управление кораблём](flight-hud.md)
- [Жизненный цикл главного меню и касания](main-menu.md)
- [Нативный ABI и соглашения вызова](native-abi.md)
- [Каталог классов и функций](catalog.md)

## Объединённые исследовательские заметки

`VIRTUALINPUT_F_KEYPRESSED_ARM_2026-11-17.md`, `VIRTUALINPUT_KEYS_ARM_2026-10-31.md`, `VIRTUALINPUT_POINTER_ARM_2026-10-31.md`, `VIRTUALINPUT_SUBMENU_ACTIVE_ARM_2026-11-03.md`, `VIRTUALINPUT_TOUCH_MODULE_ARM_2026-10-31.md`, `VIRTUALINPUT_TOUCH_SCALE_ARM_2026-10-31.md` и `VIRTUALINPUT_WHEEL_ARM_2026-10-31.md`.
