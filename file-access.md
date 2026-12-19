**English** · [Русский](ru/file-access.md)

# File access and archive lookup

**Abyss Engine · Android 2.0.16 ARMv7 · `AEFile` and PAK method contracts**

`AEFile` dispatches file operations through an installed `FileInterface`, tracks open files and can fall back from a loose-file miss to a registered archive entry. The original ARM method reports establish those call paths. Synthetic host tests verify selected raw-entry behavior, while actual shipped PAK use remains unconfirmed.

```mermaid
flowchart TD
 P[Requested path] --> M[AEFile::Open mode dispatch]
 M --> L[FileInterface loose-file open]
 L -->|read miss, relative path| N[Prefix slash and retry archive lookup]
 N --> C[CRC lookup in sorted PAK entries]
 C --> R[Open raw or packed entry]
 O[AEFile::Release] --> F[Close open handles]
 O --> E[Destroy archive entries and arrays]
```

## Open modes, string I/O and close ordering

The public `FileOpenType` numeric ABI in Android 2.0.16 is `OPEN_WRITE=0`, `OPEN_READ=1`, `OPEN_APPEND=2`. The corresponding `AEFile::OpenWrite`, `OpenRead` and `OpenAppend` wrappers pass these values directly to `AEFile::Open` at `0x70b3a`, `0x70532` and `0x70b8e`, respectively. This is the native enum contract; it does not establish that every caller or platform wrapper is recovered.

`AEFile::Read(String&, unsigned, bool)` at `0x70c44` selects wide or narrow handling and checks the length-read result before using the length. On Android, `FileInterfaceAndroid::Read` reports success only when the returned byte count equals the requested count. Partial low-level reads therefore do not establish a successful full read on this target. `AEFile::Write(const String&, unsigned, bool)` at `0x70fe4` obtains wide-character data through `String::GetAEWChar()`, reads the length in the relevant branch, and uses array deletion for the allocated narrow-character buffer. These statements describe the traced Android paths, not unusual failure semantics on every platform.

`AEFile::Close(uint32_t)` at `0x70610–0x7064e` loads the selected file pointer, calls its virtual deleting destructor when non-null, reloads the global file-array data pointer, then clears the selected slot. The observed sequence avoids relying on a slot reference retained across destruction; it does not prove safety if arbitrary array mutation occurs inside a destructor.

## File existence and mutator calls

`AEFile::FileExist(String const&)` at `0x710a8–0x7116e` constructs a temporary `String(path, false)` for the by-value `FileInterface::FileExist` call and destroys it after return. On a native miss, the path is checked and prefixed with `/` when needed before archive lookup. The archive-hit object's lifetime is not established by this trace.

`AEFile::FileDelete(String const&)` at `0x711b8–0x7120c` and `SetSaveDirectory(String)` at `0x71288–0x712d4` likewise construct the by-value String argument directly and destroy the temporary after the virtual call. This records the Android call/temporary-lifetime contract, not the side effects of deleting a file or changing a directory in a live game.

These reports include focused source-shape checks and synthetic host tests, but no live Android file-operation run. Metrics are not treated as behavior evidence. Sources: `AEFILE_OPEN_MODE_ABI_ARM_2026-10-24.md`, `AEFILE_STRING_RW_ARM_2026-10-24.md`, `AEFILE_CLOSE_RELOAD_ARM_2026-10-30.md`, `AEFILE_FILE_EXIST_ARM_2026-10-30.md` and `AEFILE_MUTATOR_PATHS_ARM_2026-10-30.md`, `AENORMAL_RELEASE_ARM_2026-10-31.md` and `AEPAK_RELEASE_ARM_2026-10-31.md`.

## Open and interface setup

`AEFile::Open(String&, FileOpenType, uint32_t*)` occupies Android ARM `0x708c4–0x70a78`. The wrapper converts the input to a wide-string representation before dispatching read, write or append through virtual interface methods. If a relative loose read misses, the native path prefixes `/` to the caller's path and then looks for an archive entry. An occupied unnamed file-table slot zero is closed and cleared before reuse.

`AEFile::SetInterface(FileInterface*)` at `0x7019c` forwards the exported `appRoot` pointer through the interface's `SetAppRootDir` virtual method when the pointer is non-null, before creating the tracking arrays and installing the interface. A host observer verified this handoff with an explicitly supplied pointer. The source notes did not find an in-tree assignment to `appRoot`, so normal launch activation of this branch is not established.

## Android FileInterface: disk, archive and JNI streams

`FileInterfaceAndroid::OpenWrite` at `0x6e208` uses mode `"wb"` for `fopen` and reuses the wide-name pointer when constructing the path. The FILE constructor at `0x6de68` increments the shared `fileCounter`. A source-extracted host gate checked a two-byte write/read-back under an isolated directory and verified that a failed open does not increment the counter. This does not execute Android filesystem, JNI or ZIP services.

`OpenRead` at `0x6dfe0` and `FileExist` at `0x6e630` probe the main archive before the patch archive, then use an app-root disk fallback. The path builder strips one leading slash. The disk fallback uses the stripped name without an archive prefix; the archive lookup receives the caller's windowed flag and the located entry offset. Both methods share the archive-handle slots populated by archive setup. A synthetic host gate checked precedence, slash stripping, missing-patch behavior, a filesystem read and archive seek. An independent real-archive host adapter also checked main-before-patch selection and offset reads against supplied archives, but it used a host ZIP library, not Android's linked libzip. No archive names, game-entry paths, payloads or hashes are published here.

`FileInterfaceAndroid::Read` at `0x6e2e4–0x6e41c` compares the returned count with the request on FILE and ZIP paths. In the JNI branch it reads the class `env` field, allocates a byte array, calls Java `read([B)I` through cached `methodRead`, describes/clears an exception only when present and always deletes the local array reference. A full-size read copies bytes to the caller; a short read follows a distinct failure path. The original also constructs and destroys a temporary `String` from the returned bytes, with no observed consumer. Extracted-body host mocks covered full/short reads, exception handling, byte copying and local-reference deletion. The initialization and lifetime of `FileInterfaceAndroid::env` remain unresolved, so normal reachability of this JNI route is not established.

The JNI stream constructor at `0x6de9c` selects cached read/write and close method IDs from its mode. `Write` at `0x6e4ac` builds a Java byte array, copies input bytes, calls the Java writer, handles an exception and deletes the local reference. `Close` at `0x6e7a0` selects the mode-specific close method and clears the stream field after the call. These class-cache paths now use the observed fields/signatures; their live Java/JNI behavior remains unverified.

Two interface methods are intentional no-ops in the observed Android body. `FileDelete(String)` at `0x6e764–0x6e78c` copies the input `String` and returns zero; it makes no file-removal call. `Output(char*)` at `0x6e800` is `void` and consists of a return instruction without reading the argument. The recovered declarations now reflect these observed contracts; the host FileDelete gate confirmed the file remained present.

The reported FILE/ZIP/JNI source-extracted tests ran at host `-O0/-O2`, and Android ARM unit builds passed. They do not prove Android `env` initialization, actual Android libzip, JNI callback order, successful game save/load or device filesystem behavior. A separate original-application launch observation is not a test of this recovered C++.

## PAK index and fallback

`RegisterPakFile` at `0x70658` parses and sorts archive entries. The entry parser at `0x703bc` reads a signed one-byte name length, name bytes and 32-bit packed/raw sizes, then advances across payload data. A raw-size sentinel of `0xffffffff` selects the packed-size skip. The entry list is sorted by CRC before binary search.

`findPakFile` at `0x7075c` compares the requested CRC against the sorted entries and opens the matching path. For a raw entry it passes `false, 0, 0, offset`; for a packed entry it passes `true, packedSize, rawSize, offset`. The resulting `AEPakFile` stores packed size at `+8` and raw size at `+12`.

A synthetic Windows host gate creates raw test records in a temporary directory, sorts them, falls back from missing loose files, reads entries, checks size limits and closes file streams. It passes at `-O0/-O2`. The APK and OBB checked in the source report contained no `.pak` entries. The gate therefore tests the recovered API shape with synthetic raw data, not a confirmed shipped archive. Compressed/windowed entry reading remains unsupported by that gate.

## Low-level file stream release

`AENormalFile::Release()` at Android ARM `0x70140–0x70160` and `AEPakFile::Release()` at `0x700d4–0x700f4` share an ownership sequence. If the stored `FileInterface*` is non-null, each calls the virtual `Close` method through vtable offset `+0x44`, reloads the pointer, invokes its virtual deleting destructor, clears the field and returns `1`. The null path also clears the field and returns `1`.

This explicit close-before-delete order is a native contract for these release methods. It does not prove that every alternate `FileInterface` implementation is idempotent or that live Android ownership was exercised.

## String and resource reads

`AEFile::ReadSwitched(String&, unsigned)` at `0x70d40` returns 0 when reading the switched 16-bit length or payload fails and 1 after assigning the destination. On failed reads, the destination string remains unchanged. A source-extracted host test checked the big-endian length and payload path and both failure cases.

Save-file `OpenWrite` and Android FILE behavior are described separately in [the save-file entry](save-files.md), including the explicit gap between controlled host tests and a live save/load cycle.

## Release and ownership

`AEFile::Release()` at `0x70254–0x702d8` releases file objects through `ArrayReleaseClasses<AELowLevelFile*>`, destroys the array, and clears its global pointer. It then walks archive-entry pointers, destroys each embedded name and object, and clears the slot after deletion. The host PAK harness calls `Release` twice and checks that handles close. Reentrant destruction and live Android file ownership are outside that test.

## Star-system station loaders

Android exposes three `FileRead::loadStationsBinary` paths: the no-argument color-table pass at `0x1206b0`, selected-ID loader at `0x11f970`, and per-`SolarSystem` loader at `0x12014c`. The later resource-path audit finds all three probe and open the same package path, `data/bin/stations.bin`; an earlier snapshot used a different filename, and the later ARM call-site evidence is the corrected contract. The binary resource itself is not included.

The per-system loader allocates an output `Array<Station*>`, obtains IDs through `SolarSystem::getStations()`, then scans up to 135 station-record numbers in file order. For each match it appends the new `Station*` at the next sequential output position rather than writing to the matching ID-array slot. Normal routes close the file. The absent-file branch returns null after allocation without freeing the array; this original leak is recorded as a source observation, not recommended ownership behavior.

A synthetic host fixture compiles the production loader body with stub file/data boundaries. It checks unsorted IDs yield file-record order, duplicate IDs create distinct instances, unmatched IDs leave output slots empty and empty input yields an empty array; every tested open is closed once. A later fixture runs the unchanged body over the available system inputs and observes sorted output from a nonascending input list. These checks do not prove real binary decoding, actual package ordering, or full game behavior. The original constructor indexes its loaded station result by input position, so a positional mismatch is structurally possible; its on-screen consequence has not been observed and no stronger claim is made.

Focused source-shape/strict-fuzzy scores for the per-system loader vary by report snapshot; the source-backed implementation remains nonexact. Build and host-loop results are separate from binary parsing and a live station-to-radar path.

`FILE_READ_STATION_ORDER_ARM_2026-10-10.md`, `FILE_READ_STATION_SYNTHETIC_SMOKE_2026-10-10.md`, `FILE_READ_STATIONS_RESOURCE_ARM_2026-10-11.md` and `FILE_READ_SYSTEM_STATION_ORDER_ARM_2026-10-17.md`.

## Core loaders, dock-space floats and ticker records

Android has dedicated `FileRead` routes for the systems, wanted records, agents, items, ships, collision records, station parts and ship parts. Their path literals were corrected to match the original ARM `FileExist` and `OpenRead` call sites. The parser bodies, ownership and missing-resource paths were not changed in that path audit; actual runtime mounts and downstream behavior on missing files remain unverified. Binary filenames and contents are intentionally omitted.

In Android 2.0.16 `FileRead::loadWeaponPositions(int)` (`0x121302–0x12131e`), the temporary path `String` is destroyed immediately after `AEFile::FileExist`, before branching on the result and calling `OpenRead` for a present resource. A recovered function-scoped string lived until method return; the temporary restores the observed lifetime without changing parser behavior or adding a missing-file policy. The resource bytes are excluded.

`FileRead::loadSpacePoints(int,int)` at `0x121550` reads two 16-bit record-header words and a 16-bit point type through the integer read method, then reads nine 32-bit floats per point through `AEFile::Read(float&)`. This preserves little-endian float bit patterns before position and rotation processing. The existing coordinate mapping, XZY rotation order and group filtering were not changed. The dock-space records were not independently parsed in a resource-backed runtime fixture; the loader remains nonexact in focused ARM comparison.

`FileRead::loadTicker()` at `0x121144` reads 59 fixed-size records. Each record contains seven 32-bit words: one switched active flag, four raw race-flag words and two switched level bounds. The four race words become booleans and the constructor receives the fixed race count of four. The ARM path audit confirmed the original record layout and ordered bounds without publishing ticker text or record payload. The complete news UI, locale behavior and live resource mount remain unverified.

`FileRead::loadStation(int)` at `0x11f948` allocates a two-byte `new[]` temporary for the narrowed station ID, passes it to the selected-ID station loader, reads the first station pointer, then deletes the temporary before returning. It does not delete the returned `Array<Station*>` container. This is the observed Android 2.0.16 ownership contract, including its limitation; it is not a general recommendation to preserve leaks. The absent-resource path has no safe fallback in the original and remains an unresolved behavior boundary.

Android ARM `FileRead::loadShipParts` at `0x11fad0–0x11fc2c` reads its first two fields through `AEFile::Read(signed char&,uint)`. The recovered source uses signed 8-bit fields (`int8_t`) so group comparison and count-to-array sizing follow that overload. The loop scans at most 64 groups; the matching-group path returns its array without closing the file, while exhaustion closes and returns the last allocated array. These unusual paths are observed source behavior, not a recommended ownership pattern. A matching loader caller was not found in the reviewed source, and the original ship-parts resource was unavailable for record-level validation.

## Evidence boundaries

| Finding | Evidence | Limitation |
| --- | --- | --- |
| Relative read fallback and slash prefix | ARM method analysis and host synthetic test | Live game path not shown for every filesystem/interface. |
| Sorted CRC archive lookup | ARM method flow and synthetic raw-entry test | No confirmed shipped `.pak` payload; no compressed-entry test. |
| Root-directory handoff | ARM virtual call and non-null host observer | Normal assignment of `appRoot` remains unknown. |
| Switched string success/failure | ARM return behavior and source-extracted host test | Does not establish every resource reader's behavior. |
| Release ownership | ARM order and repeated host release test | Reentrancy and live device ownership unverified. |

## Core item and ship catalogs

`FileRead::loadItemsBinary` at `0x120afc` and `FileRead::loadShipsBinary` at `0x120ca8` open their catalog streams, read fixed record counts (233 items and 64 ships), construct one object per record and close the handle. A production-body host fixture at `-O0` and `-O2` verified ordered parsing and cleanup for the available catalog inputs. It did not execute game startup or station-to-flight play; malformed/truncated catalogs and actual packaging in a runnable host remain unverified. Catalog payloads and private asset hashes are omitted.

Merged source: `CORE_CATALOG_ASSET_FILE_STACK_2026-10-17.md`.

## Item record ownership and initialized fields

`FileRead::loadItemsBinary` at Android ARM `0x120afc` constructs each `Item` from three separately length-prefixed integer arrays: ingredients, quantities and attributes. `AEFile::ReadSwitched(String&)` uses a big-endian `u16` byte length, then reads that many UTF-8 bytes and terminates the temporary buffer; switched signed 32-bit values are byte-swapped. `Item::init` uses the attribute array at odd indexes: `data[1]` is the index, `[3]` type, `[5]` sort, `[7]` tech level, `[9]` and `[11]` min/max price system, `[13]` occurrence, and `[15]/[17]` minimum/maximum price. Its starting price is integer midpoint `minPrice + (maxPrice - minPrice) / 2`; amount, station amount, blueprint amount and missing-ingredient count start at zero, with `unsaleable` false. This maps loader-created arrays to typed runtime fields; no item identifiers, names, per-record values or resource payloads are reproduced.

A June 2026 workspace note proposed a different `items.bin` marker/field-value record shape and tentative enum meanings. That hypothesis conflicts with the later reviewed `FileRead::loadItemsBinary` and `Item::init` bodies and is superseded; it is not evidence for the published schema. The available loader body covers 233 records but does not validate malformed streams or provide a resource-backed parse fixture.

## FileInterfaceAndroid storage and default handles

The Android ARM32 layout of `FileInterfaceAndroid` is 56 bytes (`0x38`), aligned to 4, with `appRootDir` and `zipDirectory` at offsets 48 and 52. The reviewed 64-bit layout is 88 bytes, aligned to 8, with those pointers at 72 and 80. Two `Engine` factory sites still allocated `0x38` before placement construction; the 64-bit path now allocates `sizeof(FileInterfaceAndroid)`, while ARM32 retains `0x38` and its emitted storage/relocations remain unchanged.

The default root-factory constructor previously left `file`, `zipFile` and `jniStream` uninitialized even though destruction calls `Close()` and checks them. The 64-bit constructor path now clears these three handles; parameterized read/write constructors already initialized their handles, and the original ARM32 stores remain unchanged. An isolated ARM64 canary test checked construction and surrounding memory but did not call `Close()` or a destructor, so it does not prove complete shutdown safety or causation of prior crashes.

Merged source: `FILE_INTERFACE_ALLOCATION_ARM64_2026-12-01.md`.

## Related entries

- [Save files and integrity envelope](save-files.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Rendering pipeline](rendering.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`AEFILE_OPEN_ARM_2026-10-30.md`, `AEFILE_PAK_FALLBACK_ARM_HOST_2026-10-24.md`, `AEFILE_PAK_SORT_ARM_2026-10-30.md`, `AEFILE_FIND_PAK_ARM_2026-10-30.md`, `AEFILE_SET_INTERFACE_APP_ROOT_ARM_2026-10-24.md`, `AEFILE_READSWITCHED_STRING_ARM_2026-10-24.md`, `AEFILE_RELEASE_ARM_2026-10-30.md`, `AEFILE_OPEN_MODE_ABI_ARM_2026-10-24.md`, `AEFILE_STRING_RW_ARM_2026-10-24.md`, `AEFILE_CLOSE_RELOAD_ARM_2026-10-30.md`, `AEFILE_FILE_EXIST_ARM_2026-10-30.md`, `AEFILE_MUTATOR_PATHS_ARM_2026-10-30.md`, `AENORMAL_RELEASE_ARM_2026-10-31.md`, `AEPAK_RELEASE_ARM_2026-10-31.md`, `FILE_ANDROID_DELETE_ARM_2026-10-31.md`, `FILE_ANDROID_JNI_READ_ARM_2026-10-30.md`, `FILE_ANDROID_JNI_WRITE_STREAM_ARM_2026-10-30.md`, `FILE_ANDROID_OPENWRITE_ARM_2026-10-24.md`, `FILE_ANDROID_OUTPUT_ABI_ARM_2026-10-31.md`, `FILE_ANDROID_READEXIST_ARM_2026-10-24.md`, `FILE_ANDROID_REAL_ARCHIVE_GATE_2026-10-24.md`, `FILE_READ_STATION_ORDER_ARM_2026-10-10.md`, `FILE_READ_STATION_SYNTHETIC_SMOKE_2026-10-10.md`, `FILE_READ_STATIONS_RESOURCE_ARM_2026-10-11.md` and `FILE_READ_SYSTEM_STATION_ORDER_ARM_2026-10-17.md`.

Additional merged sources: `FILE_READ_COLLISION_PART_PATHS_ARM_2026-10-11.md`, `FILE_READ_CORE_RESOURCE_PATHS_ARM_2026-10-11.md`, `FILE_READ_SPACE_POINTS_RAW_FLOAT_ARM_2026-10-11.md`, `FILE_READ_TICKER_RESOURCE_ARM_2026-10-11.md`, `FILE_READ_LOAD_STATION_OWNERSHIP_ARM_2026-10-17.md`, `FILE_READ_WEAPON_PATH_LIFETIME_ARM_2026-10-17.md`, `FILE_READ_SHIP_PARTS_ARM_2026-10-30.md`, and `WEAPON_FILE_STACK_ASSET_MOUNT_2026-10-17.md`.
