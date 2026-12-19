**English** · [Русский](ru/asset-loaders.md)

# AEM and AEI resource loaders

**Abyss Engine · Android 2.0.16 ARM · Mesh, image, atlas and font parsing**

This entry describes native loader contracts and ownership. It contains no game resource files, binary payloads, resource tables, extracted atlas contents, or full decompiled listings.

```mermaid
flowchart TD
  ID[Resource identifier] --> RC[PaintCanvas resource lookup]
  RC -->|mesh| M[MeshCreate / AEM loader]
  RC -->|image region| I[Image2DCreate / AEI region parser]
  I --> T[Texture cache and AEI upload]
  T --> GL[Raw, compressed or cubemap upload]
  RC --> F[AEI font metadata parser]
  F --> G[One glyph mesh per selected code point]
```

## Resource dispatch and mesh streams

The canvas layer resolves a resource record and delegates file parsing to the engine. A mesh route resolves mesh and material information, loads the mesh, and may convert/cache its runtime handle. An image-region route resolves texture and region information, ensures that the texture is loaded, then creates the atlas quad. These are separate resource and file-parser responsibilities.

The reviewed GOF2 HD mesh corpus uses `V4AEMesh`. `MeshCreateFromFile` reads a nine-byte signature, a `vertexFormat` byte and a top-level mesh count before dispatching to `MeshReadData`. Its observed Android ARM entry is `0x6d074`; `MeshReadData` is at `0x6c608`, and enhanced-data parsing is at `0x6bbec`. In the V4 stream, a three-float pivot precedes optional indices, then the vertex count and enabled attribute streams; enhanced bounds and animation groups precede child meshes.

| `vertexFormat` mask | Stream |
| ---: | --- |
| `0x01` | Positions / base mesh |
| `0x02` | UV coordinates |
| `0x04` | Normals |
| `0x08` | Colors |
| `0x10` | Indices |

Legacy branches include integer-encoded attributes, while newer branches use floating-point streams. The loader's exact version and stream order must be respected; a geometry-only export does not preserve material binding, pivots, bounds, child structure or animation metadata.

This description records the loader architecture, not any mesh, material or texture table entries. It does not publish resource identifiers, paths, geometry, animation keys or extracted assets.

## Native AEM decoding details

The Android loader family includes `MeshCreate` (`0x6c4d4`), `MeshReadData` (`0x6c608`), `MeshCreateFromFile` (`0x6d074`) and `Mesh::ReadEnhancedDataFromFile` (`0x6bbec`). The format gate distinguishes `AEMesh`, `V2AEMesh`, `V3AEMesh`, `V4AEMesh` and `V5AEMesh`; the sampled GOF2 HD corpus is V4. The version mask selects stream decoding independently of the per-mesh `vertexFormat` bits.

| Stream | Older compressed branch | V4/V5 float branch |
| --- | --- | --- |
| Position | `AEMesh` reads signed 16-bit XYZ; V2/V3 use a legacy branch whose exact position semantics require broader sample proof | Three float32 values per vertex |
| UV | Signed 16-bit values scaled by `1 / 4096` | Two float32 values; V flip is `1-v` only when `Engine::enableShader` is set |
| Normal | Signed 16-bit values scaled by `1 / 32768`; zero normal falls back to `(0,1,0)` | Three float32 values |
| Color | Unsigned bytes normalized by `1 / 255` | Four float32 values |

`MeshReadData` routes the file handle through every read. Enhanced data carries bounds and animation groups, followed by a child-mesh count and recursive child streams. Enhanced keyframes use `Transform::InsertKeyFrame(values, channelMask, time)`; positive key times update the engine animation duration. The V5 seven-channel block and all channel names are not fully semantically resolved. Tangent construction uses the UV determinant reciprocal and `binormal = cross(normal, normalized_tangent)`; these source findings do not establish rendered appearance.

The loader/source-shape audits verify selected decode and ownership behavior, but the large parser bodies are not byte-exact and do not claim a live Android runtime test. Their normalized instruction similarity scores are compiler-shape observations, not a measure of format correctness. See [Mesh internals](mesh-internals.md).

## Resource mesh creation and cloning

`PaintCanvas::MeshCreate(resId, out, forceClone)` (`0x79d5c`) resolves a resource record: its cached runtime handle is at `Resource+0x08`, and its payload begins at `+0x0c`. A cached mesh is reused unless it has an animation `Transform` (`Mesh+0x34`) or cloning is forced. Those cases call `Mesh::Mesh(Mesh*)` (`0x6ba90`); animated transforms are deep-copied while raw mesh/VBO storage is shared and the clone is marked shared. A new resource creates its material, loads the AEM path through `MeshCreateFromFile`, and converts it to VBO when `Engine::vboSupported` is true. Failed lookup or file creation leaves the caller's output unchanged.

Resource material binding is external to the AEM stream: `ResourceMesh` selects a material resource, whose eight texture references are resolved through the texture loader. The native material-index condition `materialIndex <= materials.count` is unusual but source-backed and is recorded as observed behavior. These pointer and allocation rules describe the native engine; they are not instructions to reproduce raw ownership in another runtime. The resource creation and copy bodies remain non-exact in ARM source-shape comparisons.

`PaintCanvas::TransformCreate(resId, out)` (`0x7af64`) also builds a resource tree: mesh children are appended to `Transform::meshes` and nested transforms recursively to `Transform::children`. This confirms hierarchy attachment, but not a live scene render. See [PaintCanvas](paint-canvas.md) and [Transforms](transforms.md).

## AEI image header and atlas regions

The Android and iOS image readers agree on an eight-byte `AEimage` signature and a common metadata sequence containing an image-type byte, atlas dimensions, a region count and rectangle records. Pixel payload follows that metadata. The native reader dispatches by type to raw, block-compressed or cubemap upload paths; Android additionally has an ETC1 route. The mipmap state begins from `type & 0x02`, with Android-specific type branches that clear it.

The Android ARM entry points are `ImageCreateRegionFromFile` (`0x6eeb8`), `ImageCreateFontFromFile` (`0x6f13c`) and `ImageCreateFromFile` (`0x6f4d4`). The shared image reader uses an eight-byte `AEimage` signature and metadata containing a type byte, atlas dimensions, region count and rectangle records. Pixel payload follows. Android and iOS bodies share the header shape; the following upload table is confirmed for Android, while the inspected iOS body cross-checks the common raw, PVRTC, ATC and S3TC families.

| Type byte(s) | Upload family |
| --- | --- |
| `0x01`, `0x03` | Raw RGBA |
| `0x81` | Raw RGBA cubemap |
| `0x0D`, `0x0F` | PVRTC RGBA 2bpp |
| `0x10`, `0x12` | PVRTC RGBA 4bpp |
| `0x11`, `0x13` | ATC explicit alpha |
| `0x14`, `0x16`, `0x17`, `0x40`, `0x42` | ETC1 RGB8 OES (Android route) |
| `0x20`, `0x22` | S3TC/DXT1 |
| `0x21`, `0x23` | S3TC/DXT3 |
| `0x24`, `0x26` | S3TC/DXT5 |

The mipmap flag begins as `(typeByte & 0x02) != 0`; Android type bytes `0x17` and `0x40` clear it. Unknown types retain the native successful empty-image behavior in the examined Android parser. These are parser format codes, not a catalog of game assets.

`ImageCreateRegionFromFile` (`0x6eeb8`) turns one rectangle into a four-vertex, two-triangle quad:

| Part | Native mapping |
| --- | --- |
| Positions | `(0,0)`, `(w,0)`, `(w,h)`, `(0,h)` |
| UV coordinates | Rectangle coordinates divided by atlas width/height |
| Triangle order | `0,2,1, 0,3,2` |

The rectangle origin is normalized as unsigned, while the far edge adds the size to the native signed 16-bit interpretation of the stored offset. This parser rule is recorded without reproducing any real rectangle coordinates. Android parse errors distinguish open/header/read/index failure (`-1`), invalid arguments (`-4`) and mesh allocation failure (`-2`). Some early Android error branches do not close the file handle, an observed native quirk rather than a recommended ownership pattern.

## Font metadata and glyph mesh ownership

Font data follows the image metadata and pixel payload with one or more font sets. Each set has a glyph count, UTF-16 code points and matching rectangle records. Unselected sets are skipped using the native per-glyph record size; the selected set creates one four-vertex mesh per code point, with positions from glyph width/height and UVs from its atlas rectangle. `ImageFontRelease` (`0x7227e`) frees the code table, releases each glyph mesh and its pointer table, deletes the font object and clears the caller's slot.

No font atlas, glyph records, language-specific counts or sample glyph geometry are included here.

## Texture cache and managed ownership

`ResourceTexture` stores its creation scale as a float. `PaintCanvas::TextureCreate` invalidates the first two bound-texture cache slots, resolves the resource, returns a cached handle when available, otherwise calls the native loader and stores the result only after successful creation. The managed flag is forwarded unchanged.

When managed loading is requested without a caller-provided record, the loader creates an `AELoadedTexture`, stores metadata and uploaded-byte accounting, appends the record to the canvas-owned collection, and returns its collection index. A managed upload error can leave a record marked invalid; an unmanaged GL error updates the engine error state and returns an error code. This is native ownership behavior, not a statement that every texture family has been exercised in a live GL context.

## Native format versus importer policy

Native evidence establishes the AEM/AEI stream layout, version and texture-format branches, resource/material lookup, image-region construction and ownership paths described above. An export to OBJ/GLB is a derived representation: it can omit or transform native pivots, child-mesh hierarchy, enhanced animation/bounds and material state.

Coordinate remapping, unit scaling, importer fallback materials, reconstructed asset maps and engine-specific scene setup are decisions in a consuming tool such as Godot. They are not native loader contracts. A useful importer may preserve source provenance and native metadata in sidecars, but that does not make the exported geometry or material visually identical to the original. The Godot project task that motivated this distinction is a plan, not independent evidence for additional native behavior.

## Evidence and limits

| Evidence | What it establishes | Limit |
| --- | --- | --- |
| Android ARM parser bodies | Header order, selected format branches, atlas construction and ownership calls. | Does not prove every image type or error branch in a live GL session. |
| iOS parser cross-check | Shared image header and several common upload families. | Android ETC behavior is not generalized to iOS. |
| Extracted-body and host fixtures | Selected stream, geometry, lifetime and call-routing contracts. | No full Android rendering, suspend/restore or device resource-loading test. |
| Historical source-shape reports | Relative instruction-form results for the reviewed snapshot. | Metrics are not treated as semantic or runtime correctness. |

Sources: `AEM_AEI_NATIVE_LOADER_SPEC.md`, `AEI_IMAGE_PARSER_ARM_2026-08-27.md`, `AEI_FONT_ATLAS_PARSER_ARM_2026-08-27.md`, `AEI_TEXTURE_UPLOAD_ARM_2026-08-27.md` and `AEI_TEXTURE_CREATE_SOURCE_SHAPE_ARM_2026-09-24.md`.

## Platform-dependent resource registration

`BuildResourceList` selects texture-registration branches from byte flags for HD, iPad, Retina and large-iPad modes. Android ARM evidence resolves these as global flag reads and conditional branches; filenames or resource labels alone are not sufficient to infer the gate. A bounded host gate compared the ordered records produced by the recovered table tail with an instruction-level ARM oracle across all 256 combinations of four flags in `{0, 1, 2, 255}`. It checked record order and generic field shape as well as branch selection. This does not execute the full initialization path: initial GL setup, initial image registrations and downstream portrait/low-texture helpers remain outside the gate. The host fixture also does not test Android ABI execution, texture loading, GPU upload or rendering.

The platform resource record tables and filenames are intentionally omitted. Earlier branch-specific reports are consolidated against the later combined-tail gate; where recovery remains incomplete, host-safety initialization of missing table slots is not proof that the original game considered those entries optional.

Merged sources: `BUILD_RESOURCE_HD_TAIL_ARM_2026-10-19.md`, `BUILD_RESOURCE_IPAD_TAIL_ARM_2026-10-19.md` and `BUILD_RESOURCE_LIST_GAPS_ARM_2026-10-19.md`.

## Related entries

- [File access and archive lookup](file-access.md)
- [Mesh submission and material flow](mesh-render.md)
- [Transforms, geometry and animation](transforms.md)
- [Class and function catalog](catalog.md)
