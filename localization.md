**English** · [Русский](ru/localization.md)　 /　 [Home](README.md)

# Language tables and text lookup

**Abyss Engine · Android 2.0.16 ARM · `GameText`**

`GameText` selects a language table, reads its records through `AEFile`, and returns a fallback string when a key is unavailable. This article documents the parser and language-selection contract without publishing game text or language files.

## Language selection and fallback

`GameText::GameText` at `0x8165c` initializes shared `currentLang` to `0xffff` and stores the fallback text `Error Language`. `GameText::setLanguage(short language, int count)` at `0x7f2c0` receives language first and table-entry count second; Android startup passes `3401`. The selection bridge maps English/default to 0, German 1, French 2, Italian 3, Spanish 4, Russian 5, Polish 6, Portuguese 7, Korean 14 and Japanese 15; unsupported codes fall back to 0. The parser also has language 9 Arabic handling. If a selected table is absent, lookup falls back to the default English table.

The first English request is not skipped: the sentinel `0xffff` differs from language 0. This contract does not establish that the Java settings UI or every locale path reaches the native selector in a running game.

## Binary record reader

`GameText::ReadLangFile(unsigned, int)` at `0x7f64c` reads a two-byte big-endian record length, converts the 16-bit value, allocates a length-plus-terminator buffer, reads the UTF-8 bytes and appends a null terminator. Each output `String` is allocated before the ordinary/Arabic branch; ordinary records are constructed from converted wide text, while the Arabic branch converts a temporary wide string through `convertStringFromArabic`.

The Android UTF-8 decoder applies a post-decode homoglyph replacement loop. For example, Cyrillic `Р` (U+0420) maps to ASCII `P`, and Cyrillic `с` (U+0441) maps to ASCII `c`. This is a source behavior and can change exact string comparisons; it is not a general transliteration rule.

## Verification and limits

A production-body host fixture read 3,401 records from each of two original language tables and matched an independent UTF-8-to-UTF-16 decode plus the observed replacement rules. It checked the `Error Language` fallback, selected-table fallback when a file is absent, and cleanup when the first record is incomplete. A combined host gate exercised `setLanguage` through production `GameText`/`AEFile` paths and checked selected entries and file-handle counts. This was host execution using libarchive and an in-memory adapter, not Android JNI or a running game.

`setLanguage` releases old text entries but replaces the table pointer without freeing the previous pointer array; repeated-language reload leak behavior remains. Arabic reshaping is not fully validated. The language files and their contents are excluded.

Merged sources: `GAMETEXT_CTOR_LANGUAGE_PATHS_ARM_2026-10-24.md` and `GAMETEXT_READLANG_APK_ARM_2026-10-24.md`.

## Related entries

- [Android startup and frame lifecycle](android-lifecycle.md)
- [String storage and operations](strings.md)
- [Configuration parsing](configuration.md)
- [Class and function catalog](catalog.md)
