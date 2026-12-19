**English** В· [Р СѓСЃСЃРєРёР№](ru/strings.md)

# `AbyssEngine::String`

**GOF2 HD В· Android ARM32 В· UTF-16 storage, conversion and operations**

This entry consolidates the documented Android String object layout and selected operations. Addresses refer to the Android ARM32 build; host tests exercise reconstructed code and do not replay the original library.

## Object layout

`String` is reported as a 12-byte polymorphic object:

| Offset | Field | Contract |
| ---: | --- | --- |
| `+0x00` | vtable pointer | One virtual destructor is reported. |
| `+0x04` | `unsigned short* data` | Zero-terminated UTF-16 storage. |
| `+0x08` | `int length` | UTF-16 code units, excluding the terminator. |

The local class declaration agrees with the field order. This layout is Android ARM32 evidence; it does not prescribe host or ARM64 object size.

## Empty values and copying

`Set(unsigned short const*)` (`0x723dc`) and `Set(char const*)` (`0x724b4`) release the prior buffer and normalize null input to an empty string. A zero-length result owns a two-byte UTF-16 terminator and stores `length == 0`; it is not represented by a null `data` pointer. Non-null wide input is scanned through its first zero.

Copy construction through `String(other, false)` uses the zero-terminated data, so an embedded zero truncates the copied value even if the source's stored length is longer. `operator=` (`0x727a8`) retains the observed non-null-source gate; no extra self-assignment behavior is inferred. `operator[]` supplies a terminator fallback for the out-of-range access used by the reverse path.

## Integer conversion and append

`Set(long long)` (`0x72a0c`) frees the old buffer, handles zero, emits a minus sign for negative input, forms the magnitude with unsigned two's-complement operations, writes decimal digits, terminates and reverses the digits in place. `String(char)` (`0x6e484`), `String(int)` (`0x737b4`) and `String(long long)` (`0x72904`) delegate to this conversion; the byte constructor treats `char` as unsigned. `operator+=(int const&)` (`0x72928`) sign-extends to 64 bits and calls `operator+=(long long const&)` (`0x7289c`).

The original `Set(long long)` requests 40 bytes, which static instruction analysis finds insufficient for a minus sign, 19 decimal digits and a UTF-16 terminator. Live original behavior for that boundary was not observed. The reconstructed implementation allocates 21 UTF-16 units to avoid the inferred two-byte overwrite; this is a deliberate safety difference, not an exact reproduction.

`operator+=(String const&)` (`0x727d8`) first constructs a zero-terminated temporary copy, then appends that copy's length and data. For an embedded zero, only the prefix is appended. The Android `operator+=(long long const&)` grows the receiver with `realloc` and copies the temporary digits, but the inspected body has no explicit terminator store after the copy. The resulting byte is allocator-dependent and unverified. The reconstructed class uses `new[]`/`delete[]`; that ownership difference is retained rather than mixing allocator families.

## Substring and reverse

`SubString(start,end)` (`0x72ed8`) returns empty when `end <= start`; otherwise it copies exactly `end-start` UTF-16 units to a temporary, appends zero and constructs the result from that temporary. It does not clamp `end` to `length`; callers need valid bounds. An embedded zero in the selected span truncates the result through the zero-terminated copy constructor.

`Reverse` (`0x722e8`) enters its reversal route only when `data` is non-null and the language value is 9. It constructs a temporary from the zero-terminated data, then walks the original stored length backwards and writes through the existing indexed-access behavior. If an embedded zero makes the temporary shorter, out-of-range reads return the terminator fallback. This is the recovered code path; live locale behavior has not been tested.

## Float formatting

`computeFloatString(float,int,int*,int*,int)` (`0x72af8`) clamps precision to 0вЂ“30, generates integer digits backward and fractional digits forward, then rounds using an additional digit. The integer-digit path includes a double-precision `+0.03` correction. `String::Set(float)` (`0x72cb0`) calls it with precision 10 and mode 1; the helper's mode 1 applies the exponent to the significant-digit limit. Mode 0 instead represents a fixed fractional-digit count. The formatter builds temporary strings for leading `0.` and exponent zeros, inserts the decimal point for positive exponents and prefixes `-` for a nonzero sign flag. `String(float)` (`0x729bc`) initializes its data pointer and delegates to `Set(float)`.

Production helper tests cover selected finite inputs and controlled helper outputs. NaN, infinities, out-of-range conversions, all rounding boundaries, the original ARM runtime and complete shared-library linkability remain unverified. Source-shape percentages are not behavioral proof.

## Inline color tags

`SplitTags(String)` (`0x73368`) splits the literal prefix `<c:` rather than `|`. It returns alternating text and raw color-value strings; the value ends at the next `>`. A malformed opener without `>` can return the partial array already built. The caller owns the returned array, its data and each `String*` element. A null result is possible when the source, tag or matching result is empty.

`PaintCanvas::DrawStringColor` (`0x78274`) binds the font texture, saves the current packed color, draws each even-index text segment and applies each odd-index color command. Values are parsed as hexadecimal `%x` in packed `RRGGBBAA` order. An empty value restores the entry color; an invalid nonempty value becomes zero because the native body ignores the parse result. X advances by the measured width of each text segment, and the original color is restored after processing. If splitting returns null, this method has no plain-text fallback. `Layout::tagString` (`0xd31b0`) wraps input as `<c:-8388353>input<c:>`; the observed instance method uses a hidden ARM32 return pointer. These syntax and call contracts do not establish rendered color on a live device.

## Random-name composition

Android ARM `Globals::getRandomName` at `0xe40b4` asks `FileRead::loadNamesBinary` for separate first- and last-name lists, draws an index for each name half through the global `AERandom`, copies the chosen strings, then releases the loaded lists. It returns `first + " " + last` only when the selected last name is nonempty. This keeps the returned value independent of the loader arrays' lifetime.

`FileRead::loadNamesBinary` at `0x120dd0` selects name-list resources from race and first/last-name inputs. Some race branches select between two source families independently for each half; two other race branches have no second-name resource. Resource filenames and name contents are omitted. Host checks cover recovered source paths, but do not establish Android resource availability or byte identity of a supplementary cross-source name-list set.

## Function index

| Method | Android ARM32 address | Notes |
| --- | ---: | --- |
| `String::operator[]` | `0x72378` | Indexed UTF-16 access; reverse path relies on terminator fallback. |
| `String::Set(unsigned short const*)` | `0x723dc` | Zero-terminated UTF-16 input. |
| `String::String(char)` | `0x6e484` | Unsigned-byte numeric conversion. |
| `String::Set(long long)` | `0x72a0c` | Signed decimal conversion. |
| `String::computeFloatString` | `0x72af8` | Digit generation and exponent/sign outputs. |
| `String::Set(float)` | `0x72cb0` | Calls float helper with precision 10, mode 1. |
| `String::Reverse` | `0x722e8` | Language-gated reverse path. |
| `String::Set(char const*)` | `0x724b4` | Null input becomes an owned empty string. |
| `String::SubString` | `0x72ed8` | Hidden-result ABI; bounds are not clamped. |
| `String::String(int)` | `0x737b4` | Delegates through signed 64-bit conversion. |
| `String::operator+=(String const&)` | `0x727d8` | Appends a temporary zero-terminated copy. |
| `String::operator+=(long long const&)` | `0x7289c` | Original uses `realloc`; terminator result is unknown. |
| `String::operator+=(int const&)` | `0x72928` | Sign-extends then delegates to 64-bit append. |
| `String::SplitTags(String)` | `0x73368` | Splits `<c:` tags into alternating text and command strings. |
| `String::String(long long)` | `0x72904` | Delegates to signed 64-bit conversion. |
| `String::String(float)` | `0x729bc` | Delegates to `Set(float)`. |
| `String::operator=` | `0x727a8` | Observed non-null-source gate. |
| `PaintCanvas::DrawStringColor` | `0x78274` | Applies inline hex color tags to measured text segments. |
| `Layout::tagString` | `0xd31b0` | Adds the native color-tag wrapper; instance method with hidden result. |
| `String::~String` | `0x72594` | Complete destructor; deleting form at `0x725b8`. |
| `Globals::getRandomName` | `0xe40b4` | Selects, copies and joins loaded first/last names. |
| `FileRead::loadNamesBinary` | `0x120dd0` | Selects and loads a name list by race and name-half. |

These are selected function entries, not a complete class catalog. See [Native ABI](native-abi.md), [Native font loading and text rendering](fonts.md), [File access](file-access.md) and the [class/function catalog](catalog.md).

Sources: `STRING_APPEND_COPY_ARM_2026-10-15.md`, `STRING_APPEND_INT_ARM_2026-10-15.md`, `STRING_FLOAT_FAMILY_ARM_2026-10-19.md`, `STRING_FLOAT_HELPER_ARM_2026-10-15.md`, `STRING_FLOAT_SET_OBJECT_ARM_2026-10-15.md`, `STRING_FLOAT_SIGN_ARM_2026-10-15.md`, `STRING_NUMERIC_CTORS_ARM_2026-10-15.md`, `STRING_REVERSE_ARM_2026-10-15.md`, `STRING_SET_EMPTY_ARM_2026-10-15.md`, `STRING_SET_I64_ARM_2026-10-15.md`, `STRING_SUBSTRING_ARM_2026-10-15.md`, `DRAW_STRING_COLOR_TAGS_ARM_2026-08-27.md`, `LAYOUT_TAG_STRING_ARM_2026-10-14.md` and `RANDOM_NAME_LOADER_ARM_2026-10-11.md`.
