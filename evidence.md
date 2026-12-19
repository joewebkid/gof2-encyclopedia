**English** · [Русский](ru/evidence.md)　 /　 [Home](README.md)

# Reading the evidence

| Label | What to look for |
| --- | --- |
| Static analysis | A build, symbol or address and a description of the observed instructions. |
| Runtime observation | A build, device or emulator, reproducible steps and the observed result. |
| Hypothesis | An explanation and a test that could rule it out. |

**Source-shape** measures structural similarity after normalization. A 100% score can coexist with different machine bytes. A score for one function says nothing about total game completion.

**Source-backed** means a behavior or type is supported by a specific recovered body or binary data. It does not mean that the rebuilt function is byte-identical. **Native build green** means the native library compiled or linked in the named build configuration; it is not an Android game-runtime result. **Byte-match** applies only to functions and builds directly covered by a byte comparison.

For example, [AERandom](aerandom.md) has two overloads with different scores. Keep the signature and the build beside each figure.

## Symbol aliases and comparison accounting

A verifier can report a missing or wrong-type symbol when it recognizes only one section or aliases symbols by address without considering the section. In one ARM pass, seven `Array<T>` constructor/destructor C2/D2 variants were present in the object symbol table beside C1/D1 siblings in section-qualified COMDAT text. The corrected verifier keys labels by `(section, address)` and accepts `.text` and `.text.*`; it does not invent aliases absent from the object table. The full rerun reported zero wrong signatures and zero skipped units. This corrected measurement accounting; it did not recover game source. See [native ABI evidence](native-abi.md).

Merged sources: `ARM_ALIAS_SECTION_VERIFIER_2026-10-03.md` and `gof2_source_backing_audit_20260703_ru.md` (terminology and evidence boundary only; dated implementation status is not a current completion metric).
