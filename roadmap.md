**English** · [Русский](ru/roadmap.md)　 /　 [Home](README.md)

# Publication roadmap

**Updated 18 December 2026 · Ongoing bilingual encyclopedia build**

The published entries currently consolidate selected verified research on random generation, transforms, rendering, save-file evidence, Android startup, open-space camera/station data, StarSystem construction and native ABI. This is a staged reference build. The complete source corpus has not yet been reviewed.

## Completed publication batches

| Batch | Coverage | Status |
| --- | --- | --- |
| Foundation | EN/RU navigation, evidence guide, source inventory and link checker | Published |
| Engine behavior | AERandom, transforms, geometry and rendering pipeline | Published |
| Runtime and data | Android JNI/frame lifecycle, save envelopes, open-space/station data and StarSystem | Published |
| ABI | Vtables, ARM32 result storage and isolated ABI probe | Published |

## Remaining work

1. Review the 2,536 inventoried Markdown records. The native verification and second decomp checkouts overlap at 1,058 relative paths; 1,051 matched byte-for-byte in the initial comparison and seven differed. Workspace docs add a separate 197-file corpus.
2. Replace filename-only topic labels with reviewed topic and relevance decisions. Identify internal, remake-specific, obsolete, duplicated, sensitive or unsuitable source documents without publishing their contents.
3. Consolidate the remaining native reports by subsystem, prioritizing campaign/status, weapons/combat, UI/audio, resources/files, shaders/rendering and engine core.
4. Add English and Russian articles in the same change. Preserve source-specific build/version scope, addresses, formulas and contradictions. Cross-link class/method catalog entries as articles become available.
5. Reconcile all source rows with final article coverage, then run language/navigation and source-register audits before declaring completion.

## Current inventory status

`sources.csv` contains 2,536 Markdown paths with source-relative names, SHA-256, byte size and preliminary topic/category labels. Only the rows linked to published source notes have been marked reviewed. A registry row does not imply the source contents have been analyzed. Do not copy entire source reports into the public encyclopedia without technical and publication review.

## Release rule

Draft English and Russian together. Verify claims against identified Android/iOS/source evidence and label host models, emulator runs, device observations, hypotheses and unknowns separately. Do not claim exact recovered formulas or coordinates where the source does not establish them. Exclude credentials, private paths, personal data, game binaries, extracted assets and full decompiled listings.
