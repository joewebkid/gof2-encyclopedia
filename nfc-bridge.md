**English** · [Русский](ru/nfc-bridge.md)

# Android NFC bridge and Java static calls

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · JNI method contracts**

The native `NFC` wrapper exposes device-information queries, menu actions, premium-purchase requests and restore/free-credit requests through Android static Java methods. The common path requires a non-null `g_pEnv`, resolves the configured Java class, looks up a static method with signature `()V` where applicable, and dispatches the call. Package paths and product/resource names are omitted. No live Java/NFC or store interaction is established by these source-level recoveries.

```mermaid
flowchart TD
  E[Native NFC entry point] --> G{g_pEnv available?}
  G -->|no| R[Return without Java call]
  G -->|yes| C[Resolve configured Java class]
  C --> M[Find static method]
  M --> D[Dispatch query or action]
  D --> X[Selected paths check and clear JNI exception]
  D --> F[Purchase path sets its pending flag first]
```

## Device-information queries

`NFC::isPad()` at `0x69ccc`, `getWidth()` at `0x69d7c` and `getHeight()` at `0x69e08` call Java static methods for the device class form factor and display dimensions. The query signatures are boolean for form factor and integer for width/height. After each Java result, the original uses the JNI `ExceptionCheck` and `ExceptionClear` table calls. The recovered source had used an uninitialized local environment pointer and empty class/method/signature strings; these methods now use `g_pEnv` and the observed call contract. Non-Android builds return false or zero; a desktop provider is separate work. Java class availability and live device values remain unverified.

## Menu actions

Four wrappers at `0x69b28`, `0x69b7c`, `0x69c24` and `0x69c78` dispatch static Java void methods for external game discovery, rating, privacy and terms actions. `MenuTouchWindow` calls the rating, privacy and terms wrappers. These methods first check `g_pEnv` and do not use the exception-check sequence from the separate DeviceInfo queries. On non-Android builds the actions are no-ops. Live UI dispatch and Java method availability were not tested.

## Premium purchase request flags

Five purchase wrappers at `0x6958c`, `0x69624`, `0x69684`, `0x696e4` and `0x69744` check `g_pEnv`, set their corresponding four-byte request flag to `1`, then dispatch a static Java void method. The request flags share state with the Android bridge and are cleared by the corresponding purchase-result callback. The product labels and Java method strings are intentionally excluded. The native source preserves these calls on Android only; billing, callback timing and flag synchronization on a device remain unverified.

## Credit-pack requests and result callback

Five credit-pack purchase wrappers at `0x697f8`, `0x69858`, `0x698b8`, `0x69918` and `0x69978` set the matching pending request flag before dispatching a static Java void method. The native result callback `setBaughtCredits` at `0x9462c` applies the matching credit award and clears the corresponding pending state. ARM evidence confirms the first and last pack flags; the middle three mappings were already consistent in the recovered source. A focused native smoke covered dispatch but not billing, persistence, Java lifecycle or a real transaction. Credit-pack action labels and product identifiers are omitted.

## Restore and free-credit actions

The restore request at `0x697a4` and five free-credit wrappers at `0x699d8`, `0x69a2c`, `0x69a80`, `0x69ad4` and `0x69bd0` each check `g_pEnv`, resolve the configured class and call a matching static Java void method. These six methods do not write local purchase or reward flags. Their action names are omitted. A separate Android offerwall path handles playtime-based credit awards; the NFC wrappers themselves do not establish reward delivery. Java method availability, external billing/reward responses and live UI behavior remain unverified.

## Menu predicates and virtual-input gates

Seven predicates at `0x69e5c–0x6a01e` read shared `Globals` state used by `VirtualInput`. They gate dialog-visible/hidden input, star-map visibility, submenu state and primary-menu controls. The original ARM confirms `IsInGameSubMenuNotActive` combines `subMenuIndex == -1` with hidden menu and star-map flags; `IsInPrimaryMenu` additionally requires top-menu, touch-window, dialog and choice flags to be clear. A reconstruction that keeps private copies of these flags would miss live menu state. The original ARM return values are integer-shaped; this does not establish a source-level C++ return declaration. Native smoke covered injected predicate states, but does not prove every production path updates those globals.

## Engine device-information result ABI

`Engine::GetDeviceInfo()` at `0x6ddd6–0x6ddee` uses the ARM32 hidden structure-result pointer in `r0`. It calls `NFC::isPad`, `NFC::getWidth` and `NFC::getHeight` directly, storing their results at structure offsets `+8`, `+0` and `+4`, respectively. The call sites set no `NFC` receiver; after the first getter, `r0` contains its return value. This supports static getter dispatch for the recovered ABI. Direct calls match the original ten-instruction wrapper shape; live Java class availability and returned device values remain unverified.

## Evidence boundary

Original Android ARM call targets, JNI signatures, selected exception paths and focused builds support these contracts. Host/ARM builds and instruction-shape scores do not prove that the configured Java class exists on a particular installation, that external actions complete, or that returned/purchased state reaches gameplay. The JNI environment is initialized through the Android bridge, but no complete recovered-app interaction was exercised.

## Related entries

- [Android startup and frame lifecycle](android-lifecycle.md)
- [Android store integration](android-store.md)
- [Audio events and interface calls](audio.md)
- [Class and function catalog](catalog.md)

## Merged research notes

The merged notes are `JNI_COUNTRY_LANGUAGE_HANDOFF_ARM_2026-10-24.md`, `JNI_INTEGER_FLAG_RETURNS_ARM_2026-10-24.md`, `NFC_CREDIT_PURCHASE_ARM_2026-10-31.md`, `NFC_DEVICE_INFO_CALL_SHAPE_ARM_2026-11-03.md`, `NFC_MENU_PREDICATES_ARM_2026-11-03.md`, `NFC_DEVICE_INFO_JNI_ARM_2026-10-31.md`, `NFC_DLC_PURCHASE_JNI_ARM_2026-10-31.md`, `NFC_MENU_LINKS_JNI_ARM_2026-10-31.md`, `NFC_RESTORE_FREE_CREDIT_JNI_ARM_2026-10-31.md` and `ENGINE_DEVICE_INFO_STATIC_NFC_ARM_2026-11-03.md`.
