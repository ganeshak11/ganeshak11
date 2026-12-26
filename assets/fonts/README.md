# Fonts

Subsets, embedded in the cards so they render the same everywhere.

| File | Theme | Font | License |
|---|---|---|---|
| `ruf.woff` | Frost | Rufscript, Copyright (c) 2007 Lithu K Kumar, Hiran Venugopalan | GNU GPL v3 or later, with font exception |
| `jb-regular.woff`, `jb-medium.woff` | Frost | JetBrains Mono, Copyright 2020 The JetBrains Mono Project Authors | SIL Open Font License 1.1 (https://openfontlicense.org) |
| `poppins-medium.woff`, `poppins-semibold.woff` | Ivory | Poppins | SIL Open Font License 1.1 |
| `archivo.woff` | Ivory | Archivo, at width 80 and weight 800 | SIL Open Font License 1.1 |
| `hurricane.woff` | Ivory | Hurricane | SIL Open Font License 1.1 |
| `cardo.woff` | Ivory | Cardo | SIL Open Font License 1.1 |

They hold the plain Latin letters (U+0020 to 007E) and `· × – — ‘ ’ “ ” … → ↗ ›`; other characters fall back to a
system font. `widths.json` has the letter widths of the Ivory fonts, which `ivory.py` uses to wrap lines.
