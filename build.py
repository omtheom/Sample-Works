"""Build the GoHighLevel blocks and their local previews.

  styles.css          -> the <style id="lc-styles"> line inside both blocks
  custom-block.html   -> index.html            (preview of the landing page, /sample)
  reading-block.html  -> writing-sample.html   (preview of the writing sample, /writing-sample)

Each block carries its own styles, so one paste per page is all GoHighLevel needs.
The previews are the same blocks inside a plain page, so they are safe to paste too:
on the live site the media links come from LC_MEDIA, and only a copy opened from this
folder on your own computer fills empty lines from media/ (see "Media links" in the block).

Run after editing any of the three files:  python3 build.py
"""
import re
from pathlib import Path

here = Path(__file__).parent


def compact_css(css):
    """Comments out and whitespace squeezed. Strings (font names, the grain texture) stay as written."""
    parts, i, n = [], 0, len(css)
    plain = []

    def flush():
        if plain:
            s = re.sub(r'\s+', ' ', ''.join(plain))
            parts.append(re.sub(r'\s*([{};,])\s*', r'\1', s))
            plain.clear()

    while i < n:
        c = css[i]
        if c in '"\'':
            flush()
            j = i + 1
            while j < n and css[j] != c:
                j += 2 if css[j] == '\\' else 1
            parts.append(css[i:j + 1])
            i = j + 1
        elif css.startswith('/*', i):
            j = css.find('*/', i + 2)
            i = n if j < 0 else j + 2
            plain.append(' ')
        else:
            plain.append(c)
            i += 1
    flush()
    return ''.join(parts).strip()


css = compact_css((here / 'styles.css').read_text())
assert '</style' not in css.lower()
STYLE = re.compile(r'(<style id="lc-styles">)(.*?)(</style>)', re.S)
for name in ('custom-block.html', 'reading-block.html'):
    path = here / name
    text = path.read_text()
    new, count = STYLE.subn(lambda m: m.group(1) + css + m.group(3), text)
    assert count == 1, f'{name}: expected one <style id="lc-styles"> line, found {count}'
    if new != text:
        path.write_text(new)
    print(f'{name}: styles written ({len(css):,} characters of CSS, {len(new.encode()):,} bytes in all)')

PAGES = [
    ("custom-block.html", "index.html", "Family Legacy | Mapel Firm",
     "A book and a documentary film of your parent's life, in their own words, preserved in three countries."),
    ("reading-block.html", "writing-sample.html", "The Writing Sample | Mapel Firm",
     "Pages from a Family Legacy book, in the speaker's own words."),
]

for src, out, title, description in PAGES:
    block = (here / src).read_text()
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">
</head>
<body>
<!-- Preview of {src}, made by build.py. The block inside is unchanged, so this file works pasted into GoHighLevel too. -->
{block}</body>
</html>
"""
    (here / out).write_text(page)
    print(out, "rebuilt")
