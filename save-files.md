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

## Evidence boundaries

| Finding | Evidence type | Remaining limitation |
| --- | --- | --- |
| Android hash input order and salt/key lengths | Static ARM analysis | No genuine Android key/save fixture in the host envelope check. |
| Hash append and rejection behavior | Source-extracted host test with synthetic key | Not a live Android or original-save round trip. |
| iOS salt-only envelope | Independent calculation over two iOS full-save files | Applies to iOS 1.1.4 only. |
| Android FILE read/write | Host harness with production methods | JNI branch and actual game save lifecycle are outside this harness. |
| Slot count and filename literals | ARM literal/global analysis; options path also observed at runtime | Full-save and preview live paths remain unconfirmed. |

A strong end-to-end confirmation needs a genuine Android 2.0.16 save and preview fixture, validation of JNI key material in an authorized test setup, and a recovered serializer read/write round trip. Until then, save-envelope correctness is method-level and controlled-fixture evidence.

## Related entries

- [AERandom](aerandom.md)
- [Transforms and rendering](transforms.md)
- [Source register](sources.md)
- [Evidence guide](evidence.md)

## Merged research notes

`RECORD_HANDLER_HASH_ARM_2026-10-11.md`, `RECORD_HANDLER_HASH_ENVELOPE_HOST_2026-10-24.md`, `RECORD_IOS_HASH_ENVELOPE_2026-10-24.md`, `AEFILE_ANDROID_SAVE_IO_HOST_2026-10-24.md`, `RECORD_ANDROID_SAVE_PATHS_ARM_LIVE_2026-10-24.md`, `RECORD_ALL_SLOTS_ARM_2026-11-03.md` and `GAME_RECORD_STANDING_BLUEPRINT_POINTERS_ARM_2026-10-11.md`.
