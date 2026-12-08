"""Rebuild the local previews from the GHL paste-in blocks.

  custom-block.html  -> index.html            (the landing page)
  reading-block.html -> writing-sample.html   (the writing sample page)

Run after editing either block:  python3 build.py
"""
import re
from pathlib import Path

here = Path(__file__).parent

# On the live site the pages link by path; the previews link to each other's files.
LINKS = {
    'href="/writing-sample': 'href="writing-sample.html',
}

# The previews play the copies in media/; the live page plays the links pasted
# into LC_MEDIA. Only lines left empty in the block are filled for the preview.
PREVIEW_MEDIA = {
    "heroFilm": "media/hero-scroll-film.mp4",
    "heroFirst": "media/hero-first-frame.jpg",
    "heroLast": "media/hero-last-frame.jpg",
    "softbox": "media/06-crew-softbox.mp4",
    "operator": "media/07-camera-operator.mp4",
    "focus": "media/08-focus-ring.mp4",
    "carRide": "media/09-car-ride.mp4",
    "interview": "media/05-interview.jpg",
    "archiving": "media/10-archiving.mp4",
}

PAGES = [
    ("custom-block.html", "index.html", "Family Legacy | Mapel Firm",
     "A book and a documentary film of your parent's life, in their own words, preserved in three countries."),
    ("reading-block.html", "writing-sample.html", "The Writing Sample | Mapel Firm",
     "Pages from a Family Legacy book, in the speaker's own words."),
]

for src, out, title, description in PAGES:
    block = (here / src).read_text()
    for live, preview in LINKS.items():
        block = block.replace(live, preview)
    for key, path in PREVIEW_MEDIA.items():
        block = re.sub(r'(\b' + key + r':\s*)""', lambda m: m.group(1) + '"' + path + '"', block, count=1)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<!-- Generated from {src} by build.py. Edit that file, not this one. -->
{block}</body>
</html>
"""
    (here / out).write_text(page)
    print(out, "rebuilt")
