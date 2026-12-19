**English** · [Русский](ru/save-files.md)

# Save files and integrity envelope

**Galaxy on Fire 2 HD · Android 2.0.16 ARMv7, with separate iOS 1.1.4 evidence**

The save path spans `RecordHandler`, `AEFile` and Android JNI-owned key material. Existing notes establish several method contracts, but not a full recovered Android game save/load cycle against a genuine Android save fixture.

```mermaid
flowchart LR
 R[RecordHandler] -->|serialization reads and writes| A[AEFile]
 A -->|Android FILE boundary| F[Android filesystem]
 R -->|payload + salt + key| H[SHA-256 digest]
 H -->|append or verify 32-byte tail| F
 J[Android JNI key setup] -->|16-byte key material| H
```

## Android 2.0.16 hash envelope

ARM bodies at `0xcdea0`, `0xcd7b0` and `0xcdafc` feed SHA-256 with file bytes, a shared 25-byte salt and 16 bytes referenced through JNI-owned `g_android_origami_super_club`. A 32-byte digest is appended:

`SHA256(payload || 25-byte salt || 16-byte JNI key)`

The salt is recovered from ELF address `0x1fb520`, including its terminal NUL. The source notes report that all three paths use this salt and key order. This describes the recovered Android 2.0.16 format, not a modern authenticated MAC design.

A source-extracted Windows host harness tested a synthetic 16-byte key at `-O0` and `-O2`. It checked intact payload acceptance and rejection after changing payload, digest, key or truncating the record. These tests establish the tested bodies against controlled inputs. They do not validate a genuine Android keyed save.

## iOS evidence describes another envelope

Two iOS 1.1.4 full saves were independently checked as `SHA256(payload || 25-byte salt)`. Their digest tails matched. The Android verifier rejected those files with its synthetic key because Android includes an additional 16-byte key segment. The iOS files are cross-version evidence, not Android fixtures. No iOS fallback was added to Android.

## File I/O and save names

Android ARM shows `AEFile::OpenWrite` calling `Open` in write mode. The Android file interface uses `fopen("wb")`; FILE-backed writes report success when `fwrite` writes the requested byte count. A host harness exercised production `AEFile`, `AENormalFile`, `AEPakFile` and extracted Android FILE methods at two optimization levels. It created, wrote, reread and closed a small temporary file. The adapter did not emulate JNI, so this is not a full device-path test.

The Android `RecordHandler` constructor at `0xcba2c` loads these filename literals:

| Field | Literal | Intended use |
| --- | --- | --- |
| `optionsPath` | `gof2_save_options` | Options file |
| `recordDir` | `gof2_save_game_` | Full-save slot prefix |
| `backupDir` | `gof2_save_game_preview_` | Preview slot prefix |

A separate run of the original application observed the options file under its app data directory. It did not confirm full-save or preview paths using live files. The documentation reports `Globals::recordSlots` as 6 or 12 depending on a platform flag. That count is list-reader capacity and does not prove that slots contain valid saves.

## GameRecord blueprint pointer ownership

In Android ARM `GameRecord::load` at `0x1559f0`, the pointer-sized slot at record offset `0x13c` transfers `Status::standing`; the slot at `0x140` is traversed as an array of `BluePrint*`. The record reader constructs that typed array and assigns the same pointer fields. The recovered native port replaces 32-bit integer pointer handling with typed pointers and separate aligned 64-bit members where required, avoiding pointer truncation on 64-bit builds.

This establishes the observed field roles and pointer treatment, not a complete serialization round trip: adjacent pointer-bearing record slots remain under audit, and the full game executable is not linked. See [campaign progression](campaign.md) for the `BluePrint` destructor and its owned-array release contract.

## GameRecord pointer slots and native-width sidecars

The Android ARM `GameRecord` size is `0x1c1` bytes. `RecordHandler::recordStoreRead` constructs typed arrays into fixed 32-bit ARM slots, and `GameRecord::load` transfers their pointers to `Status`. Ten array slots occur at offsets `0x160`, `0x168`, `0x164`, `0x170`, `0x16c`, `0x174`, `0x180`, `0x184`, `0x178` and, for the extended record, `0x17c`; their file read order is intentionally not increasing offset order. The arrays include byte-flag arrays, integer arrays, and item/ship pointer arrays.

Additional pointer-bearing fields confirmed by ARM are:

| `GameRecord` offset | Observed value transferred or used |
| ---: | --- |
| `+0x05c` | Station stack array; passed to `Status::setStationStack`. |
| `+0x134` | Previous `Ship*`; loaded into `Status +0x8c`. |
| `+0x13c` | `Status::standing` pointer. |
| `+0x140` | Array of `BluePrint*`. |
| `+0x144` | Array of `PendingProduct*`, transferred to `Status::pendingProducts`. |
| `+0x148` | Array of `Agent*`, whose elements are copied to `Status::agents`. |
| `+0x1b4` | Extended-record array of `Wanted*`, copied to `Status::wanted`. |

The previous-shipment field resolves a conflicting `Status` interpretation: `Status +0x8c` is the saved ship pointer, the departure counter is at `+0x88`, and two menu-start presets write `6666` to `+0x84`. These offsets are distinct. ARM layout slots retain their 32-bit offsets; native 64-bit builds use aligned sidecars for full-width pointers rather than writing 64-bit addresses through neighboring 32-bit fields. The reports state that file order and ownership behavior were not changed.

`GameRecord::GameRecord` at `0x155900` constructs preview `String` objects at `+0x188` and `+0x194`; the destructor at `0x1559d4` destroys them in reverse order. `+0x194` receives the station name, while `+0x188` receives the system name. ARM uses two 12-byte strings at those offsets; native builds keep wider strings in aligned sidecars.

A native pointer-width smoke stored and retrieved 29 distinct high-bit pointer markers and checked four adjacent scalar values. Its test-only compile configuration omitted `GameRecord::load` and supplied minimal String stubs. The markers were not dereferenced: this proves storage width and adjacent-field integrity for the tested accessors, not allocation ownership, loading, serialization, or a save/reload cycle. The complete executable remains unlinked; additional raw pointer fields (including the wingmen slot at `+0x14c`) and `Array<bool>`/`Array<uint8_t>` runtime behavior remain under audit.

## Record reader wiring and byte-array writes

`RecordHandler::recordStoreRead` at `0x0cbd34` reads ship and item definitions through the live `Globals::ships` and `Globals::items` arrays. The Android writer also distinguishes the saved reroute counter at `Status+0x88` from the previous `Ship*` at `Status+0x8c`. The reader uses typed `Mission*`, `Array<bool>*` and `Array<int>*` slots within the 32-bit ARM `GameRecord`; on 64-bit native builds the pointer values are kept in aligned sidecars to avoid overwriting adjacent fields. The field order and widths in the serialized file are unchanged.

Record I/O forwards the 1-, 2-, 4- and 8-byte scalar operations to existing `AEFile::Read/Write` overloads; raw float-bit writes preserve all four bytes and string forwarding retains the wide/narrow flag. The historical helper name `Read_bool` is used for both wide-string reads (flag 1) and one-byte item flags (flag 0), so its wrapper dispatches on that flag. This establishes symbol wiring, not a complete save/load cycle; later audit snapshots still reported unresolved declared-only helper calls and an unlinked final executable.

`RecordHandler::writeByteArrayAsRecord` and `writeByteArrayAsOptionsFile` call the raw three-argument `AEFile::Write(byteCount, buffer, handle)` at Android `0x0cdd06–0x0cdd0a` and `0x0cde12–0x0cde16`. The previous C++ overload expression converted the non-null buffer pointer to `bool` and selected a one-byte writer, truncating whole-buffer writes. A source-extracted host fixture checked seven distinct bytes for primary, backup and options writes at `-O0/-O2`. This gate does not validate successful open, hash computation/validation, all record fields or live Android save compatibility.

The pointer-slot layout and caller corrections remain separate from a genuine serialization round trip. In particular, the fixture proves the tested write overload and buffer bytes at a controlled file boundary, not the integrity of a real saved game.


A separate Kirito ARMv7 validation report records the `RecordHandler::readMission` empty-object branch: mission type `-1` loads `Mission::empty` via the GOT path near `0xcefa4`. This is a variant-specific validation note; it does not establish a malformed-record recovery rule for every release.

## Backup transfer, migration and extended fields

`RecordHandler::changeSaveDirectoryToBackupDirectory` at Android `0x0d0258` reads `Globals::recordSlots` to size the record arrays and rereads it around record I/O. The exported value is pointer-shaped in the recovered declaration but stores a small record count (6 or 12 during initialization). The method sets `Engine::backupSaveGames = 1` before writing. A host smoke checked populated and missing slots, current/backup writes, next-slot hash updates, flag order and the zero-slot case using in-memory methods; it did not perform file I/O. The original keeps an unusual `addHash(i+1)` during backup transfer, and that behavior is retained.

Both `convertSDVersionSaves` and backup transfer release their temporary arrays with `ArrayReleaseArrays<signed char*>` at their Android success tails. This releases array payloads without deleting the byte elements or resizing to an empty element. Source-extracted host checks cover populated record/preview slots and output mapping; real format, absent-slot failure paths and Android execution remain unverified. A source-shape decrease was accepted for the source-backed cleanup call, not presented as an overall match improvement.

The `RecordHandler` constructor default-constructs three string fields and then assigns temporary copies for the options, game and preview save-name roles. The original does not initialize `currentMission` and `currentAgent`; the reconstruction keeps them zero-initialized to avoid a native uninitialized read. This remaining call-shape difference is not claimed to be identical behavior on every path. No genuine save fixture was used.

`GameRecord::load` destroys replaced status arrays before assigning new pointers: three `Array<bool>` fields and one `Array<int>` field are destroyed and then deallocated using their typed ARM call targets. The original now-observed path does not establish save behavior for every absent or malformed array.

The extended save tag is `0x6e6a78`. When present, byte `GameRecord+0x109` restores the gas-cloud hint at `Globals::hints` index `0x2d`; the writer serializes the live `Globals::hints` and `Globals::options` values. Version/DLC flags and the empty mission likewise come from their live globals. These field/tag contracts are source-backed, but no real game save was rewritten or round-tripped.

## Preview records and save-slot migration

`RecordHandler::recordStoreWritePreview(int)` at `0x0cfd78` writes the current campaign mission and level, then the difficulty float, then the ship index. The receiver field is still named `rank` in one recovered structure, but its value is difficulty: `Globals` initializes it to `0.5f`, and `Status::hardCoreMode()` compares it with `1.5f`. The writer now serializes the confirmed raw float bits; no preview field order changed.

The `GameRecord*` preview writer at `0x0cfea4` reads a `Station*` at `GameRecord+0x138` for the station name and a `Ship*` at `+0x130` for the ship index. Its reader consumes the corresponding ordered preview fields: play time, credits, station name, system name, campaign mission, level, difficulty and ship ID. The live-`Status` writer instead obtains station and system through typed getters. A host `-O0/-O2` fixture extracted production preview read/write bodies and checked independently generated little-endian bytes, UTF-16 station text, Cyrillic system text, absent slot, null input and replacement of an existing preview. This is a bounded 64-bit host round trip with synthetic getter values, not Android or real-save compatibility.

`RecordHandler::convertSDVersionSaves` and backup migration both use `Globals::recordSlots` for sizing and iteration. The ARM global is declared pointer-shaped but stores a small integer count; the reconstructed path converts through `uintptr_t`. Temporary paths are formed separately for each slot using `String(i)`. Android `String::Set(long long)` maps zero to the empty-string overload, so slot 0 receives no numeric suffix and slot 1 receives `"1"`. The migration fixture checks slot mapping, reads, deletes, hashes and cleanup with synthetic records; real file operations, missing slots and Android migration remain unverified. The backup branch's unusual `addHash(i+1)` is retained from the original.

## Evidence boundaries

| Finding | Evidence type | Remaining limitation |
| --- | --- | --- |
| Android hash input order and salt/key lengths | Static ARM analysis | No genuine Android key/save fixture in the host envelope check. |
| Hash append and rejection behavior | Source-extracted host test with synthetic key | Not a live Android or original-save round trip. |
| iOS salt-only envelope | Independent calculation over two iOS full-save files | Applies to iOS 1.1.4 only. |
| Android FILE read/write | Host harness with production methods | JNI branch and actual game save lifecycle are outside this harness. |
| Slot count and filename literals | ARM literal/global analysis; options path also observed at runtime | Full-save and preview live paths remain unconfirmed. |

A strong end-to-end confirmation needs a genuine Android 2.0.16 save and preview fixture, validation of JNI key material in an authorized test setup, and a recovered serializer read/write round trip. The pointer smoke is narrower than a load test; it validates pointer storage without dereferencing any marker. Until a real round trip is available, save-envelope and record-layout correctness remain method-level and controlled-fixture evidence.

## Related entries

- [AERandom](aerandom.md)
- [Status records and wanted movement](status.md)
- [Transforms and rendering](transforms.md)
- [Source register](sources.md)
- [Evidence guide](evidence.md)

## Merged research notes

`RECORD_HANDLER_HASH_ARM_2026-10-11.md`, `RECORD_HANDLER_HASH_ENVELOPE_HOST_2026-10-24.md`, `RECORD_IOS_HASH_ENVELOPE_2026-10-24.md`, `AEFILE_ANDROID_SAVE_IO_HOST_2026-10-24.md`, `RECORD_ANDROID_SAVE_PATHS_ARM_LIVE_2026-10-24.md`, `RECORD_ALL_SLOTS_ARM_2026-11-03.md`, `GAME_RECORD_STANDING_BLUEPRINT_POINTERS_ARM_2026-10-11.md`, `GAME_RECORD_ARRAY_POINTERS_ARM_2026-10-11.md`, `GAME_RECORD_POINTER_NATIVE_RUNTIME_SMOKE_2026-10-11.md`, `GAME_RECORD_PREVIEW_STRINGS_ARM_2026-10-11.md`, `GAME_RECORD_PREVIOUS_SHIP_STATUS_OFFSETS_ARM_2026-10-11.md`, `GAME_RECORD_PRODUCT_AGENT_POINTERS_ARM_2026-10-11.md` and `GAME_RECORD_STATION_STACK_WANTED_ABI_ARM_2026-10-11.md`.

Additional merged sources: `RECORD_CORE_POINTERS_SAVE_WRITER_ARM_2026-10-11.md`, `RECORD_FILE_IO_WIRING_ARM_2026-10-11.md`, `RECORD_READER_DEFINITION_TABLES_ARM_2026-10-11.md`, `RECORD_READER_HELPER_CALLS_ARM_2026-10-11.md`, `RECORD_HANDLER_BYTE_ARRAY_WRITE_ARM_2026-10-24.md`.

Additional merged sources: `GAMERECORD_ARRAY_DELETE_ARM_2026-11-06.md`, `RECORD_BACKUP_TRANSFER_ARM_2026-11-03.md`, `RECORD_HANDLER_CONSTRUCTOR_STRINGS_ARM_2026-11-03.md`, `RECORD_HINT_AND_VERSION_WIRING_ARM_2026-10-11.md`, `RECORD_MIGRATION_ARRAY_CLEANUP_ARM_2026-10-24.md`.

Additional merged sources: `RECORD_PREVIEW_DIFFICULTY_ARM_2026-11-03.md`, `RECORD_PREVIEW_POINTERS_ARM_2026-10-11.md`, `RECORD_PREVIEW_ROUNDTRIP_HOST_2026-10-24.md`, `RECORD_SD_SLOT_COUNT_ARM_2026-11-03.md`, `RECORD_SD_TEMPORARY_PATHS_ARM_2026-11-03.md`.
