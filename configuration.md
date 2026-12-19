**English** · [Русский](ru/configuration.md)　 /　 [Home](README.md)

# Configuration parsing

**Abyss Engine · Android 2.0.16 ARM · `ConfigReader`**

`ConfigReader` registers named section callbacks and dispatches input lines to them. The observations below describe parser behavior; they do not publish configuration files or user settings.

## Registered sections and callbacks

| Section | Android ARM callback | Observed behavior |
| --- | ---: | --- |
| `TIMER` | `0x873a0` | Reads one line and updates the engine timer when the line is not EOF. |
| `KEYMAP` | `0x87408` | Splits mapping lines on commas and builds up to 64 temporary entries; applies the map only when all 64 entries are present, then releases the temporary entries. |
| `VIBRATION` | `0x875e8` | Enables the engine flag when the value is `ON`. |

`ConfigReader::ConfigReader` at `0x87258` registers these names with the engine as callback context. `ParseFile` extracts the section name using a substring from index 1 to the exclusive end at `line length - 1`; the closing `]` is excluded. It trims tabs as well as spaces. Incomplete or malformed key maps are not applied.

```mermaid
flowchart TD
  F[Configuration input] --> P[ParseFile]
  P --> S[Trim and extract section name]
  S --> D{Registered callback?}
  D -->|TIMER| T[Read timer line]
  D -->|KEYMAP| K[Build 64-entry temporary map]
  K --> V{All entries present?}
  V -->|yes| A[Apply map]
  V -->|no| X[Leave map unchanged]
  D -->|VIBRATION| B[Set flag for ON]
```

## Evidence and limits

ARM instructions confirm the registered sections, callback targets, substring bounds and line-reader calls. A host test extracted the production constructor/parser/callback bodies and exercised tab, CRLF, comments, incomplete maps, EOF and OFF cases at `-O0` and `-O2`. Its small `String`, `Array`, file and application-manager seams do not establish Android archive decoding, production allocation behavior or live engine initialization. The available iOS sample supports the timer and 64-entry key-map shape; it does not contain a vibration section, so that callback's evidence comes from ARM only.

The focused methods remain non-exact. Similarity scores are compiler-shape measurements, not semantic or runtime correctness scores; see [how to read the evidence](evidence.md).

Merged source: `CONFIGREADER_SECTION_CALLBACKS_ARM_IOS_2026-10-25.md`. Configuration file contents, device-specific settings and private build artifacts are excluded.

## Related entries

- [VirtualInput](virtual-input.md)
- [File access](file-access.md)
- [Class and function catalog](catalog.md)
