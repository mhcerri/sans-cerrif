# Sans Cerrif

A personal monoline handwritten typeface family.

![The same sample rendered in Sans Cerrif Faithful, Refined, and Mono](preview.svg)

- **Sans Cerrif Faithful** — natural, irregular handwriting.
- **Sans Cerrif Refined** — more regular handwritten print.
- **Sans Cerrif Mono** — fixed-width handwritten print, with 390-unit advance widths and zero-width combining marks.

All three support Portuguese. Glyphs are reconstructed vector paths; reference photographs are not needed to build them.

Run `make preview` to regenerate the self-contained SVG above when the fonts or preview script change.

## Download and use

Download [Faithful](SansCerrifFaithful.ttf), [Refined](SansCerrifRefined.ttf), or [Mono](SansCerrifMono.ttf) directly from this repository. You can also reference the files by URL, for example:

```css
@font-face {
  font-family: 'Sans Cerrif Faithful';
  src: url('https://raw.githubusercontent.com/mhcerri/sans-cerrif/main/SansCerrifFaithful.ttf') format('truetype');
}
@font-face {
  font-family: 'Sans Cerrif Refined';
  src: url('https://raw.githubusercontent.com/mhcerri/sans-cerrif/main/SansCerrifRefined.ttf') format('truetype');
}
@font-face {
  font-family: 'Sans Cerrif Mono';
  src: url('https://raw.githubusercontent.com/mhcerri/sans-cerrif/main/SansCerrifMono.ttf') format('truetype');
}

.handwritten { font-family: 'Sans Cerrif Faithful', cursive; }
```

For production sites, consider hosting a copy yourself or pinning a release URL instead of depending on the latest `main` branch.

## Build and install (Linux / Ubuntu)

```sh
make
make install
```

The Makefile creates `.venv` and installs dependencies automatically. Installation is per-user in `~/.local/share/fonts/sans-cerrif` by default. Use `make clean` to remove generated fonts, `make distclean` to also remove `.venv`, and `make uninstall` to remove the installed Sans Cerrif fonts.

Alternatively, run `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, and `.venv/bin/python build.py`.

## Test

Open `index.html` in a browser after building. Keep the three generated files beside it: `SansCerrifFaithful.ttf`, `SansCerrifRefined.ttf`, and `SansCerrifMono.ttf`. Bold and italic are browser-synthesized.

## Migration

The former Handwriting fonts have different internal names. Remove old installed copies if you no longer need them, and update application font preferences to the new names. No glyph designs or metrics were changed in the rename.
