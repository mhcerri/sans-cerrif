# Sans Cerrif fonts

Two handwritten TrueType fonts reconstructed from the supplied handwriting samples.

## Quick start

Extract the entire ZIP and open `index.html` in your browser. Both prebuilt fonts are included. No server or Python installation is needed for testing. Keep the HTML and TTF files in the same directory.

The tester supports font selection, editable text, size, bold, italic, underline, line height, letter spacing, alignment and colors. Bold and italic are synthesized by the browser.

## Build from source

Requires Python 3 and the dependencies in `requirements.txt`. From the extracted directory, on Linux or macOS:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py
```

On Windows PowerShell (without activating the environment):

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build.py
```

The build writes `SansCerrifFaithful.ttf` and `SansCerrifRefined.ttf` beside `build.py`, replacing existing versions. Reload the tester after rebuilding. If the browser caches an older font, use a hard refresh or load the TTF using the file picker.

## Contents

- `build.py`: latest vector glyph definitions and font generator.
- `requirements.txt`: Python build dependencies.
- `SansCerrifFaithful.ttf`: more irregular handwritten version, including crossed lowercase q.
- `SansCerrifRefined.ttf`: more regular version.
- `index.html`: offline interactive font tester.
- `references/`: original handwriting photographs and additional symbol sample.

Both variants include the revised lowercase f, Portuguese accented letters, and the added not sign (¬, U+00AC) and broken bar (¦, U+00A6). The fonts are reconstructed approximations rather than exact reproductions of the handwriting. This package preserves the latest glyph definitions; it is not a new design revision.

Both fonts also include the mathematical minus sign (−, U+2212), distinct from the ASCII hyphen-minus (-).
