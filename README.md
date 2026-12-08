# Mapel Firm: Family Legacy Landing Page

Two pages for GoHighLevel, one file each. Each file carries its own styles, so a page needs one paste and nothing else.

| File | What it is | Where it goes in GoHighLevel |
|------|------------|------------------------------|
| `custom-block.html` | The landing page: nav, content, styles and the script (theme switch, menu, contents, the opening, the film player, the book, the ticks) | `/sample`: one **Custom Code** element. Paste the whole file. |
| `reading-block.html` | The writing sample page, with its own styles | `/writing`: one Custom Code element (see below). |
| `index.html`, `writing-sample.html` | Previews of the two blocks, made by `python3 build.py`. Each is its block inside a plain page, so pasting one in place of its block works the same. | Optional, as above. |
| `styles.css` | The source of every style, both themes and the phone layout. `build.py` writes it into both blocks. | Not pasted. |
| `build.py` | Writes the styles into the blocks and rebuilds the previews | Not used in GHL. |
| `design-package.md` | The design decisions: palette, type, the opening's scroll map, motion, the checks it passed | Not used in GHL. |

## Putting it on GoHighLevel

1. Open the `/sample` page in the editor.
2. In its Custom Code element, select everything, delete it, and paste the whole of `custom-block.html` (or `index.html`).
3. Open **Page Settings → Custom CSS** and delete everything in it. The block brings its own styles, and an old copy left there can fight them.
4. Set that section's padding to 0 so the page colour reaches the edges.
5. Save, publish and preview.

## Changing a style

Edit `styles.css`, run `python3 build.py`, and paste the updated block again. The build writes the styles into both blocks and rebuilds both previews. Don't edit the long `<style id="lc-styles">` line in a block by hand: the next build replaces it.

## Page

- Nav: the same logo, links, Apply Now button and phone menu as mapelfirm.com, plus the theme switch. Links go to the sections on mapelfirm.com.
- Theme: off-white by default. The switch changes to black and the choice is remembered. On phones the browser's top bar takes the page colour.
- Sections: the opening (below), The Filmmaking (the film told in shots and captions), The Penmanship (text, with a link to the writing sample), The Book (the hardcover), The Preservation (a 16:9 photo).
- The Investment: one table with the deliverables down the left and the providers across the top: three competitors first, Mapel Firm last and shaded. Each column shows a tick or dash per deliverable, with the price in the bottom row. The ticks draw themselves in, row by row, when the table comes into view; without scripts they show as plain ticks. It fits a phone screen without scrolling sideways.

The Book shows the cover as a hardcover built in CSS (boards, spine, page edges, title page). It turns with the pointer or a drag and opens on a tap or with the "Open the book" button. To change the book, edit the cover image, spine text and title page text in `custom-block.html`, and the `--cloth` colour in `styles.css` (sampled from the cover's edge). The Preservation photo fills a 16:9 frame. The contents list numbers the five parts and a hairline fills as the reader scrolls.

Motion: everything eases in and nothing snaps. Two faint warm pools of light drift behind the page, and animations pause while the tab is hidden. With reduced motion turned on in the visitor's system settings, the clips and the book stay still, the ticks show at once and the opening shows its still; this switches the moment the setting changes. The first Tab on the page shows a "Skip to content" link that jumps past the nav.

## The opening

On a computer screen the page opens on a short film that plays as the visitor scrolls. The screen holds while the camera moves through the room, "What To Expect" fades out, and "Watch the film" settles over the last frame. Scrolling back runs it backwards. A thin ring at the bottom right shows the film loading.

Phones, tablets held upright, small screens held sideways, and visitors with reduced motion turned on see the last frame as a still, with the title and the button over it. If the window or the setting changes, the page switches on the spot. If the film link doesn't load, the opening becomes that still version, and a frame that doesn't load falls back to the empty-chair photo, so the opening is never blank.

"Watch the film" opens the family trailer in a player over the page. Escape, Close or a click outside closes it, and the trailer pauses.

The opening stays a still (the empty chair) until `heroFilm` has a link, so the film only reaches the live page once it's approved and uploaded.

## Competitor prices

From each provider's own pricing page, checked October 2026. Update the table rows in `custom-block.html` if they change, then run `python3 build.py`.

## Media

`media/` holds web-ready copies of the film, photos and clips: clips are silent, 720px wide, and loop without a visible jump. The live page can't load files from this folder: upload each file to the GoHighLevel media library and paste its link into the `LC_MEDIA` block at the top of `custom-block.html`.

A line left empty keeps that item off, and a link that doesn't load is skipped: the clip hides, the shot leaves The Filmmaking and the sequence closes the gap. The page works either way.

To preview, open `index.html` from this folder on your own computer: double-click it, or run `python3 -m http.server` here and open http://localhost:8000. Opened that way, the page fills every empty line with its copy in `media/` and the writing sample link opens `writing-sample.html`, so the preview shows everything. On the live site nothing is filled in: only the links in `LC_MEDIA` count.

| File | Line in `LC_MEDIA` | Where it shows |
|------|--------------------|----------------|
| `hero-scroll-film.mp4` | `heroFilm` | The opening, on computer screens |
| `hero-first-frame.jpg` | `heroFirst` | The opening, while the film loads |
| `hero-last-frame.jpg` | `heroLast` | The opening on phones, and with reduced motion |
| `family-trailer-web.mp4` * | `trailer` | Watch the film (empty keeps the current trailer link) |
| `trailer-thumbnail.jpg` * | `trailerPoster` | Watch the film, before it plays |
| `06-crew-softbox.mp4` | `softbox` | The Filmmaking |
| `07-camera-operator.mp4` | `operator` | The Filmmaking |
| `08-focus-ring.mp4` | `focus` | The Filmmaking |
| `09-car-ride.mp4` | `carRide` | The Filmmaking |
| `05-interview.jpg` | `interview` | The Filmmaking |
| `10-archiving.mp4` | `archiving` | The Preservation |

\* Not in this folder: the trailer is 80 MB, too big for the repository. Both were delivered with the upload set. The web trailer is the same film as the current link, re-encoded so it starts playing sooner (282 MB down to 80 MB).

Files `01` to `04` are lighter copies of photos already linked in the page from the media library.

### Lighter photos

Six photos in the page are linked as large PNGs (14.7 MB together). JPG copies of the same photos come to 1.4 MB. To swap one, upload the JPG, then in `custom-block.html` find the old link by the name below and replace the whole link with the new one.

| Old link ends in | JPG copy | Where it shows |
|------------------|----------|----------------|
| `6acbe5a6bd6bb710ca4f72e5.png` (three places) | `chair-empty.jpg` | The opening's still, The Filmmaking |
| `6acbe5a6bd6bb710ca4f72db.png` | `chair-session.jpg` | The Filmmaking |
| `6acbe5a64770fb500bf57a39.png` | `car-window.jpg` | The Filmmaking |
| `6accfea904c496731f32f3e5.png` | `reading.jpg` | The Penmanship |
| `6ae326bdce53a65ab277bb9f.png` | `book-cover.jpg` | The Book |
| `blurred-preservation-certificate-on-executive-desk.png` | `preservation-certificate.jpg` | The Preservation |

## The Filmmaking sequence

The section's paragraph is told as a film: the screen holds in place while the shots change, and each sentence appears as a caption. The order is set by `data-beats-wide` (desktop, where clips share the screen side by side) and `data-beats-narrow` (a phone held upright, one shot at a time), written as `shot:sentence`. Shots with no link, or whose link doesn't load, are skipped. Without scripts it is one photo with the paragraph under it; with reduced motion the clips stay still.

## The writing sample page

`reading-block.html` is a standalone reading page: the whole writing sample in one column, read by scrolling. The top bar holds only the logo (which goes to mapelfirm.com) and the theme switch; a contents sidebar on the left lists the two chapters and can be hidden with the ×. There are no other links or buttons. The theme a visitor picks carries over from the landing page.

It lives at `/writing` (mapelfirm.com/writing). To update it:

1. Open the `/writing` page in the editor.
2. In its Custom Code element, select everything, delete it, and paste `reading-block.html` (or `writing-sample.html`).
3. Open **Page Settings → Custom CSS** and delete everything in it, set the section's padding to 0, and publish.

The landing page (at `/sample`) links to it from The Penmanship and from the open book. If the page ever moves, change the two `/writing` links in `custom-block.html` (search for `href="/writing"`).

`python3 build.py` rebuilds both previews: `index.html` and `writing-sample.html`.
