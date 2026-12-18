**English** · [Русский](ru/android-store.md)

# Android store integration and JNI callbacks

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7 · Callback contracts, not live billing**

The reviewed Android store surface has separate JNI paths for product identifiers, consumable-credit delivery, premium-DLC results, and localized item-info arrays. These findings describe native callback contracts and recovered source behavior. They do not demonstrate Google Play billing, a completed purchase, or on-device persistence. Product SKU strings and store text are omitted.

```mermaid
flowchart TD
  J[Java / Google Play integration] --> S[SKU getter: index 0..4]
  J --> C[Consumable callback]
  C --> A[Credit amount dispatch]
  A --> P[Status::changeCredits, pending flag, autosave]
  J --> D[Premium callback]
  D --> O[DLC option and selected Status effects]
  J --> I[Item-info setter: five records]
  I --> G[Globals item-info arrays]
  I --> R[Release acquired JNI UTF strings]
  X[Item-info reset] --> G
```

## Product-index getters

Android exports separate premium and consumable SKU getters at `0x6b8dc` and `0x6b940`. Both accept indexes 0–4, branch to `NewStringUTF` for the selected product and return null outside that range. The recovered getters replace invented product names with the original five-way mapping. The literal identifiers are not reproduced here. Shape similarity is not exact relocation or string-address proof; a focused mapping check is reported, but no live purchase workflow exercised these getters.

## Consumable-credit result

The JNI export `Java_net_fishlabs_googleplay_ToJNI_iapBoughtConsumable` at `0x6b9ac` forwards its index to `ndk_iapBoughtConsumable` at `0x945d8`. The native callback rejects an index outside 0–4 and a missing `gEngine`. Its five-way Thumb switch maps indexes 0–4 to credit quantities of 100,000; 300,000; 1,000,000; 3,000,000; and 10,000,000. `setBaughtCredits` at `0x9462c` changes `Status` credits, clears the corresponding pending flag when set, optionally records first-pack state, and autosaves.

An opt-in native smoke exercised the production dispatch for all five indexes and the invalid-index/missing-engine gates, while stubbing `setBaughtCredits`. It therefore validates dispatch only; billing confirmation, persistence, Java lifecycle and an actual store transaction remain untested. This callback does not populate `GameData +0x54/+0x58/+0x60`, which are read by `ModStation`; whether another original producer writes those fields remains open.

## Premium-DLC result

`Java_net_fishlabs_googleplay_ToJNI_iapBoughtPremium` forwards to `ndk_iapBoughtPremium` at `0x94410`. The native callback rejects a missing engine, pack indexes outside 0–4, and `bought` values outside 0–1. It clears the matching pending flag and stores the result in DLC option bytes. Depending on pack index, it also sets system visibility 25 or writes the observed campaign/status field at `Status +0x114` to 3. No product names are included.

The native smoke covered all five pack indexes with both boolean results, pending flags, invalid arguments and the missing-engine gate. It did not execute Google Play or the JNI lifecycle end to end; credit/option persistence and content unlock in a running application remain unverified. These callbacks likewise do not identify the producer of the `GameData` purchase-list fields.

## Item-information setter and reset

`ndk_setNativeItemInformationList` copies five fields for each of five store items into `Globals`: ID, name, description, currency and price. The setter acquires 25 Java UTF strings and releases each element/string pair through the recovered `releaseStringUTFChars` helper. The helper conditionally calls JNI `ReleaseStringUTFChars` when both inputs are present, with the original fallback cleanup otherwise. This records ownership cleanup; it does not add a null-array validation policy.

The matching reset at `0x94e38` checks each five-pointer group, deletes its members with `operator delete[]`, and clears the group. The original symbol inventory contains five ID globals plus the other named-field globals; synthetic extra ID names from an earlier reconstruction were removed. The native smoke copied strings into all 25 fields and confirmed reset clears them. Java-side setter/reset ordering, repeated setter without reset, partial/null arrays and allocation failure remain unverified. A source-behavior difference is retained: the original ARM appears to copy name index 3 into both final name slots, while the recovered readable source preserves distinct index 4 rather than introducing that visible data regression solely to match.

## Verification boundary

The source reports include native and ARM builds, focused verifier results and bounded test fixtures. They do not establish original store billing, Google Play responses, device callback order, end-to-end credits/DLC unlock, item-info display, or a full Android gameplay session. Build and instruction-shape metrics must not be read as billing or runtime proof.

## Related entries

- [Android startup and frame lifecycle](android-lifecycle.md)
- [Main-menu startup and global services](startup.md)
- [Trade and cargo](trade-cargo.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`ANDROID_CONSUMABLE_IAP_ROUTE_ARM_2026-10-11.md`, `ANDROID_ITEM_INFO_RELEASE_ARM_2026-10-25.md`, `ANDROID_ITEM_INFO_RESET_ARM_2026-10-11.md`, `ANDROID_JNI_GOOGLEPLAY_SKU_ARM_2026-10-25.md` and `ANDROID_PREMIUM_IAP_CALLBACK_ARM_2026-10-11.md`.
