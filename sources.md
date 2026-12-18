**English** · [Русский](ru/sources.md)

# Source register

The `sources.csv` inventory records Markdown files found in the three supplied corpora. Each row includes a source-relative path, SHA-256, byte size and preliminary topic category. The disposition column tracks whether a source is pending, excluded, superseded or summarized in an encyclopedia entry. Inventory presence alone does not mean that a source has been read or incorporated. Internal filenames containing personal details are represented by neutral public identifiers, and their contents are not published.

| Corpus | Files |
| --- | ---: |
| Native verification checkout | 1,165 |
| Second decomp documentation checkout | 1,174 |
| Workspace documentation | 197 |
| Inventory rows, including overlap | 2,536 |

## Checkout comparison

The two decomp copies share 1,058 relative paths. Of these, 1,051 have identical contents and seven differ. Other paths are unique to one copy. Workspace docs use a separate path namespace.

## Encyclopedia entries

- [Rendering pipeline](rendering.md)
- [Class and function catalog](catalog.md)
- [How to read evidence](evidence.md)
- [Publication roadmap](roadmap.md)


[Coverage by topic](coverage.md)

## Updating the register

Use `python update_inventory.py --source-id <id> --relative-path <path> --disposition <status> --page <article>` to update one exact record while preserving the other rows. The command fails if the source key is missing or ambiguous.
