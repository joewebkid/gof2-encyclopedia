**English** · [Русский](ru/aerandom.md)　 /　 [Home](README.md)

# AERandom

**Abyss Engine · Static analysis · Android ARMv7**

The generator keeps a 48-bit state. Each step multiplies that state by a constant, adds an increment and keeps the low 48 bits. The two integer methods use this sequence differently.

| Method | Address | Behavior |
| --- | --- | --- |
| `nextInt()` | `0x71aa4` | Advances the state once and extracts 31 bits. |
| `nextInt(int)` | `0x71ad0` | Takes a direct path for powers of two. Other bounds can require repeated draws. |

### Why draw again?

Imagine mapping eight equally likely values (0 through 7) to three outcomes by taking the remainder after division by three. Outcomes 0 and 1 appear three times each, but 2 appears only twice. Discarding 6 and 7 leaves two ways to get each outcome. This small example illustrates rejection sampling.

The Android routine keeps trial states locally and writes the state back once it accepts a draw.

### Evidence and limits

The unbounded method matched 16 of 16 normalized instructions. The bounded method scored 96.4% on [source-shape](evidence.md). Identical output sequences on a device remain unverified here.

Research note · `libgof2hdaa.so` · `ABYSSENGINE_AERANDOM_SOURCE_SHAPE_2026-09-27.md`
