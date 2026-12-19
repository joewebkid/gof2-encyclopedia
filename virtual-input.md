**English** · [Русский](ru/virtual-input.md)

# VirtualInput: keys, pointer and touch routing

**Abyss Engine · Android 2.0.16 ARMv7 · source-backed input paths**

This entry documents selected `VirtualInput` globals, input state and routing paths recovered from Android ARM instructions. It records data flow and formulas without claiming that all producers of those values or the complete UI runtime have been reconstructed.

## Key state and pressed predicate

The exported `Globals::keys` object is 1,020 bytes in the original symbol table and is represented in the recovered declaration as 255 32-bit words. `simulateTouch` reads word `+0xbc`; when nonzero it toggles `Engine::EnablePostEffect`. `keyPressed` reads word `+0xa8`; in the completed key-combination path, if neither Accelerate nor Decelerate is pressed, a nonzero value clears both virtual-input speed flags. The roles and writers of those two words remain unknown, so they are retained as offsets rather than assigned speculative names.

`keyIsPressed()` at `0x6a668` ORs the `pressed` words of four arrow-key records at object offsets `+0x14`, `+0x6c`, `+0xc4` and `+0x11c`, together with `g_mouseCaptured` at `0x217994`, and returns one when any is nonzero. The source body now reads these shared states rather than unrelated private placeholders.

The function `F(unsigned int)` at `0x6b2d4` evaluates the recovered Blowfish S-box expression:

```text
(S[2][byte1] ^ (S[0][byte3] + S[1][byte2])) + S[3][byte0]
```

The S-box is a code/data dependency, not a published key or credential. This article does not reproduce the table contents.

## Pointer state and normalization

`MouseInput(int,int)` at `0x6a848` uses exported `stackX`/`stackY` at `0x217980/0x217984` and the shared mouse-capture flag. When the enabled stick state's first field is nonzero, horizontal input assigns `stackX = dx`; otherwise it adds the delta. In that branch the previous `stackY` is added to the incoming vertical delta, then the resulting value is stored back to `stackY`. `SwitchToOtherMouseConifguration` writes that same stick field. The initial ARM data describes one integer flag followed by six floats initialized to `0.5`.

At the start of `simulateTouch` (`0x6aaf0`), a one-time display inset sets left/top to 10 and right/bottom to display dimensions minus 10. A separate `resetKeyboard` branch restores both eased stick coordinates to `0.5`, clears `stackX`/`stackY`, then clears the reset flag. Pointer-stack values decay by `0.96` in the observed path; live device behavior is unverified.

The pointer normalization path computes `abs(easedX)`, takes the maximum of that value and `500.0`, converts the result to integer, then compares it with `abs(easedY)` to select an integer denominator. Horizontal offset is divided by that denominator, vertical offset by half of it, and both results are clamped to `[-1,1]` before easing. This is the ARM-observed order; replacing `max` with `min` or keeping a float denominator changes small pointer movements.

## Touch module and joystick override

`UseJoystick` at `0x6a04c` writes the hidden shared flag at `0x217998`; `GetUseJoystick` at `0x6a058` reads it. In `simulateTouch`, that same flag controls copying the two saved stick floats into the eased values. It is distinct from `SoftwareStick::useJoystick`, which controls another mouse-configuration path.

Before synthetic touch dispatch, `simulateTouch` reads `Globals::appManager`, calls `ApplicationManager::GetCurrentApplicationModule`, and compares the current module with 2. The Android branch also checks both eased coordinates against `0.5` before `OnTouchEnd`; the two-coordinate test is confirmed by ARM conditional compares. Synthetic touch and joystick behavior have not been tested on-device.

## Virtual submenu predicate

`IsSubMenuActive(int)` at `0x69f7c` uses a virtual-key record stride of `0x58` and reads the touch-window handle at record offset `0x40`. It rejects handles `<= 0x578` and indexes at or above `Globals::sub_menu_button_count`. For a visible menu it returns whether unsigned `Globals::topMenuIndex - 1` is greater than one. If the menu is hidden, an active `Globals::subMenuIndex` returns true; otherwise the predicate compares the current application module with 5. The recovered path reads live `Globals` values instead of unwritten private pointer placeholders.

## Mouse wheel

`MouseWheel(float,float)` at `0x6a7ac` tests the first value against `+4` and `-4`. When either threshold is crossed it queries the current module through `Globals::appManager`; in module 2 it sets `Globals::keyboard_swipe` to `+1` or `-1`. The exported `wheelStack` at `0x217988` is computed in the observed order:

```text
int((delta + residual) + float(wheelStack))
```

`simulateTouch` reads the same accumulator. `LowerMouseWheel` at `0x6a6a0` independently decays `Globals::mouse_wheel`, `mouse_wheelX` and `mouse_wheelY` by `0.95`, truncates toward zero and clamps a sign crossing to zero. A separate private zoom-request reset remains unexplained and is not treated as recovered behavior.

## Evidence limits and related entries

The cited focused reports include native/ARM builds, source-shape comparisons and bounded host fixtures. They explicitly leave live key, pointer, wheel, joystick and touch behavior unverified. A source score or successful static build does not prove device input or a complete game runtime.

- [Flight HUD and ship control](flight-hud.md)
- [Main-menu lifecycle and touch routing](main-menu.md)
- [Native ABI and call conventions](native-abi.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`VIRTUALINPUT_F_KEYPRESSED_ARM_2026-11-17.md`, `VIRTUALINPUT_KEYS_ARM_2026-10-31.md`, `VIRTUALINPUT_POINTER_ARM_2026-10-31.md`, `VIRTUALINPUT_SUBMENU_ACTIVE_ARM_2026-11-03.md`, `VIRTUALINPUT_TOUCH_MODULE_ARM_2026-10-31.md`, `VIRTUALINPUT_TOUCH_SCALE_ARM_2026-10-31.md` and `VIRTUALINPUT_WHEEL_ARM_2026-10-31.md`.
