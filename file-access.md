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

## Evidence boundaries

| Finding | Evidence | Limitation |
| --- | --- | --- |
| Relative read fallback and slash prefix | ARM method analysis and host synthetic test | Live game path not shown for every filesystem/interface. |
| Sorted CRC archive lookup | ARM method flow and synthetic raw-entry test | No confirmed shipped `.pak` payload; no compressed-entry test. |
| Root-directory handoff | ARM virtual call and non-null host observer | Normal assignment of `appRoot` remains unknown. |
| Switched string success/failure | ARM return behavior and source-extracted host test | Does not establish every resource reader's behavior. |
| Release ownership | ARM order and repeated host release test | Reentrancy and live device ownership unverified. |

## Related entries

- [Save files and integrity envelope](save-files.md)
- [Android startup and frame lifecycle](android-lifecycle.md)
- [Rendering pipeline](rendering.md)
- [Class and function catalog](catalog.md)

## Merged research notes

`AEFILE_OPEN_ARM_2026-10-30.md`, `AEFILE_PAK_FALLBACK_ARM_HOST_2026-10-24.md`, `AEFILE_PAK_SORT_ARM_2026-10-30.md`, `AEFILE_FIND_PAK_ARM_2026-10-30.md`, `AEFILE_SET_INTERFACE_APP_ROOT_ARM_2026-10-24.md`, `AEFILE_READSWITCHED_STRING_ARM_2026-10-24.md`, `AEFILE_RELEASE_ARM_2026-10-30.md`, `AEFILE_OPEN_MODE_ABI_ARM_2026-10-24.md`, `AEFILE_STRING_RW_ARM_2026-10-24.md`, `AEFILE_CLOSE_RELOAD_ARM_2026-10-30.md`, `AEFILE_FILE_EXIST_ARM_2026-10-30.md`, `AEFILE_MUTATOR_PATHS_ARM_2026-10-30.md`, `AENORMAL_RELEASE_ARM_2026-10-31.md` and `AEPAK_RELEASE_ARM_2026-10-31.md`.
