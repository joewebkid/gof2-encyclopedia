**English** · [Русский](ru/mesh-internals.md) · [Home](README.md) · [Catalog](catalog.md)

# Mesh data, loading, ownership and GPU buffers

This entry consolidates ten mesh-related Android ARM reports. It covers the AEM mesh loader, enhanced animation streams, material cloning, intersection shader flag, release/clone ownership, VBO upload and merger EABI calls. One old loader report declared a compiler ceiling and complete recovery; the later fixed-body continuation supersedes that conclusion: the three-body 99% goal remained unmet, and no objective compiler ceiling was demonstrated.

## Mesh pipeline

```mermaid
flowchart LR
  F[MeshCreateFromFile] --> R[MeshReadData]
  F --> E[ReadEnhancedDataFromFile]
  R --> H[Mesh geometry / bounds / streams]
  E --> A[keyframes / animated channels]
  H --> C[MeshConvertToVBOIntern]
  A --> T[Transform animation]
  C --> G[GL buffers]
  M[MeshCloneMaterial] --> MT[Material array]
  X[MeshIntersect] --> UV[triangle UV result]
  X --> Q[Engine enableShader flag]
  L[MeshRelease] --> TR[TransformRelease]
  L --> I[MeshReleaseIntern]
```

Related references: [resource loaders](asset-loaders.md), [mesh rendering](mesh-render.md), [transforms](transforms.md), [materials](materials.md), and [particles](particles.md).

## AEM and enhanced mesh readers

The documented loader family contains three Android ARMv7 functions: `MeshCreateFromFile` at `0x6d074`, `MeshReadData` at `0x6c608`, and `Mesh::ReadEnhancedDataFromFile` at `0x6bbec`. Their reports describe AEM stream parsing, child meshes, vertex channels, indices, normals/tangents, bounds and optional animation data. Detailed parser experiments are summarized here only where the later reports state an evidence-backed correction.

| Area | ARM-backed behavior or correction | Boundary |
| --- | --- | --- |
| Enhanced animation timing | Ignores non-positive intervals and retains the smallest positive interval. The operation order first checks candidate `> 0`, then replaces current only if current is greater than candidate. | Earlier code selected the maximum; iOS/PC observations must not override Android float/ABI details. |
| Enhanced unknown section types | For the first three animation groups, types 0 and 1 are handled; an unknown type advances to the next group header. Optional UV animation handles type 2; other values continue to the following section. | Unknown types are not automatically parse failures in these branches. Read failures still follow cleanup. |
| Enhanced type/channel parsing | Later fixed-body work retained distinct signed V5 channel count and optional unsigned section count/presence reads. Some source forms reuse a word only where ARM reads the same stack slot; broader sharing regressed shape. | This is an observed read/layout constraint, not a recovered original C++ variable declaration. |
| Normal bounds | The audited source correction uses the original full bounds diagonal, not an earlier half-diagonal radius assumption. | Avoid republishing the superseded radius assertion. |
| `MeshReadData` data flow | Follow-up audits restored per-stream count/pointer reads at their observed allocation/call points, vector operations and asymmetric normal clamps; the normal conversion uses distinct lower/upper comparison precision/order. | Large parser remains nonexact; unusual and malformed data paths are not comprehensively runtime-tested. |
| `MeshCreateFromFile` status | Later focused trials preserved the verified reader `1/-1` return contract and three call sites. A one-call-site success predicate spelling improved measured shape but is explicitly a source-form heuristic, not recovered source syntax. | Keep allocation, child ownership, cleanup and out-parameter behavior separate from compiler-shape hypotheses. |

The latest detailed fixed-three continuation reports source-shape scores of **98.4%** for `MeshCreateFromFile`, **97.4%** for `MeshReadData`, and **97.9%** for enhanced reading at that checkpoint; the fixed-body means were **97.17% unweighted / 97.38% weighted**, below the stated 99% target. Other preceding checkpoints have different scores and denominators. These figures are snapshots, not a claim that the three bodies are complete or exact. The later continuation explicitly says the target remains unmet and no objective compiler ceiling is proven.

## Material and mesh ownership

`PaintCanvas::MeshCloneMaterial` at `0x7a380` checks `index < meshCount`. For a valid index it allocates a `0x74`-byte `Material`, invokes the pointer-taking constructor with the source material at mesh offset `0x30`, appends via `ArrayAdd<Material*>`, and writes `materials.count - 1` to the output. Invalid index writes `0xffffffff` and does not allocate. The recovered path uses `new Material(source)` and the existing out-of-line array specialization. A host production-body smoke checked invalid index, multiple clones, copied texture/default-ambient values, distinct ownership, array growth and cleanup. `addDataSize`, full canvas construction, OpenGL and real assets were outside that fixture; constructor `addData` ownership remains open.

`MeshRelease(Engine*, Mesh**)` at `0x6c362` checks engine and mesh, releases the animation transform, then calls `MeshReleaseIntern` directly. A former zero-initialized function pointer had no assignment and could call null. The corrected typed call reached 98.3% source-shape / 83.3% strict fuzzy in its focused report but remained nonexact; host tests stubbed GL and transform release.

The clone/release smoke used production bodies for `Mesh::Mesh(Mesh*)`, both `Transform` constructors, `Transform::~Transform`, `MeshRelease`, `MeshReleaseIntern`, and `TransformRelease`. It checked root/child meshes, nested animation copies, shared keyframes, raw vertex pointer identity, bounds/pivot and GPU names. Recursive `TransformRelease` walks child transforms but does not delete the child `Transform` objects; the destructor releases the child-pointer array, not the pointed-to objects. This may be an ownership contract or an original leak. No change is justified without caller and asset-lifetime evidence.

## VBO upload and merger call ABI

`MeshConvertToVBOIntern(Mesh*)` at `0x6d510` rejects null/unsupported/already-uploaded meshes and zero indices. It snapshots raw vertex-array pointers before GL calls, but reloads the 16-bit vertex count between upload-size and byte-accounting steps. Depending on format flags it uploads positions, UVs and indices, normals, shader tangents/binormals, and colors; then unbinds both targets, checks `glGetError`, optionally frees raw arrays, marks uploaded, and adds bytes to `Engine::vboSize`.

The source correction preserved pointer snapshots while re-reading count at the original call boundaries, including cases where a GL hook could mutate mesh fields. Focused score reached 100% source-shape / strict fuzzy but not linked- or byte-exact. The host test records GL calls, sizes, order, byte accounting, repeat rejection, error return and both raw-data retention paths. It is not a graphics-driver test; the observed error path checks `uploaded` before deleting generated buffers even though entry rejects uploaded meshes, and the fixture preserves that behavior.

For `MeshMerger`, the Android dynamic imports resolve `__aeabi_uidiv` and `__aeabi_memcpy4`. `MeshMerger` constructor at `0x1737a0` calls unsigned division three times; `init` at `0x173ca6` once; `SimpleMeshMerger` constructor at `0x180ecc` three times; `MeshMerger::update` at `0x173f2c` copies vertex attribute buffers four times through `__aeabi_memcpy4`. ARM32 declarations now bind to those EABI symbols. Windows/ARM64 use ordinary unsigned division and `memcpy`; relocation inspection found seven divide and four memcpy calls on the ARM path. This restores call targets but does not verify merged-mesh rendering.

## Triangle intersection and shader flag

`AbyssEngine::MeshIntersect` at `0x6d818` computes the average triangle V coordinate. ARM loads `Engine::enableShader`; only when nonzero does it replace V with `1.0f - V` (`0x6da90–0x6dab0`). A former zero-initialized `g_MeshIntersect_flipVFlag` pointer could be dereferenced on a hit. It was replaced by the existing engine byte; triangle search and averaging were unchanged. A fixture checked hit, miss, empty index list, and shader flag on/off. It is representative geometry, not exhaustive collision or Android runtime evidence.

## Validation and limits

The cited reports include UCRT native static builds, ARM translation-unit compiles, and extracted production-body host fixtures for parser branches, VBO calls, clone ownership, GL recording and intersection. Corpus checkpoints vary across reports (including older baselines around 4,323/4,524 and later fixed-loader runs around 4,274/4,524); exact-set counts and scores therefore must be read with their date and denominator. Do not combine these into one project-wide accuracy figure.

Unverified areas include live Android ARM32 parser/runtime behavior, asset-backed animation and cleanup, GPU buffer lifetime/rendering, child-transform ownership across real callers, malformed/nonfinite input behavior, and complete renderer/shared-library integration. No game resources, binary, local build paths, or decompiled listings are reproduced here.

## Reviewed source notes

<details>
<summary>10 reviewed reports</summary>

- `MESH_CLONE_MATERIAL_ARM_2026-10-13.md`
- `MESH_INTERSECT_SHADER_FLAG_ARM_2026-10-16.md`
- `MESH_LOADER_ARM_FIXED_THREE_2026-10-02.md`
- `MESH_LOADER_SOURCE_SHAPE_ARM_2026-09-24.md`
- `MESH_MERGER_ARM_EABI_CALLS_2026-11-06.md`
- `MESH_READ_ENHANCED_SEMANTICS_ARM_2026-09-24.md`
- `MESH_RELEASE_ARM_2026-10-13.md`
- `MESH_TRANSFORM_CLONE_RELEASE_SMOKE_2026-10-13.md`
- `MESH_VBO_INTERN_ARM_2026-10-13.md`
- `MESH_PROJECTILE_ROTATION_2026-12-01.md` — cross-linked to the projectile/transform correction; no local replay artifacts are included.

</details>

---

[Catalog](catalog.md) · [Sources](sources.md)
