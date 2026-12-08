# Design Package: Family Legacy, the opening

The decisions behind the landing page's opening and the motion around it, in the order the build used them. A Tier 1 package: one continuous shot, two bands, the rest of the page as it was, polished to the same standard.

## 1. The brand premise

**The empty chair.** Before anyone speaks, the room is ready: the lights are set, the camera is waiting, and the chair is lit for the person whose story the family wants to keep. The opening film moves through that room and comes to rest on the chair. Every section below it shows what happens once someone sits down: the film, the writing, the book, the archive, and the price of all four.

## 2. The palette as CSS tokens

The page keeps the mapelfirm.com palette (off-white and black, no colour accent: the call to action is the ink itself). The film's tokens and the warm glow are warm tones chosen to match the footage's lamplit grade, so the page and the film read as one room.

```css
:root{
  /* page, light theme (dark theme in brackets) */
  --lc-bg:#FBFAF6;         /* canvas (#1F1E1D) */
  --lc-frame:#EEEBE3;      /* panels and media frames (#33322F) */
  --lc-highlight:#F2EFE7;  /* the Mapel Firm column (#2B2A28) */
  --lc-text:#1F1E1D;       /* text and the Apply Now button (#F0EEE6) */
  --lc-muted:#5F5D58;      /* secondary text (#B5B2AA) */
  --lc-faint:#6C6962;      /* labels, the dash in the table (#9A978F) */
  --lc-line:#E3DFD5;       /* hairlines (#3A3936) */
  --lc-glow:rgba(201,164,112,.1);  /* the warm pools, whisper level (214,178,128 at .075 in dark) */

  /* the opening */
  --stage:#1A1714;          /* behind the film before it loads */
  --lc-film-ink:#F6F2EA;    /* words over the film */
  --lc-scrim:14,12,10;      /* every shade over the film */
}
```

## 3. The type trio

- **Display:** EB Garamond 400 and 500, italic 400. "What To Expect" and the section titles.
- **Body:** Source Serif 4 400 and 600, italic 400, optical sizes 8 to 60. Paragraphs, the table, "Family Legacy Project", "Watch the film".
- **Labels:** Cormorant Garamond 400 and 500. The nav's wordmark and links, in spaced capitals, matching mapelfirm.com. This takes the place of the mono the skill suggests: the main site already sets its labels this way.

Jost 500 appears once, on the book's spine.

## 4. The band map

The hero is 400vh tall: 300vh of scroll runs the 5.54 second film from first frame to last.

| Band | Range | Footage moment | Copy (verbatim) | Entrance |
|---|---|---|---|---|
| 1 | 0.00 to 0.40 | The camera begins its move through the lit room | "Family Legacy Project" / "What To Expect" | Rises in on load. On scroll it fades and grows 7% as it leaves, as if the camera passes it. |
| Breath | 0.40 to 0.48 | The move continues; no words over it | none | |
| 2 | 0.48 to 1.00 | The camera settles on the empty chair | "Watch the film" | Lifts 1.5rem and grows from 88% as the film comes to rest. |

Ranges were validated by the flick test (a flick is one wheel step):

| Flick size | Band 1 fully visible | Band 2 fully visible |
|---|---|---|
| 120px | 7 flicks | 14 flicks |
| 240px | 3 flicks | 8 flicks |
| 360px | 2 flicks | 6 flicks |

Neither band can be skipped at any flick size tested.

## 5. The static-hero copy block

Visitors who get the still (phones, upright tablets, small sideways screens, reduced motion) see the same three lines over the film's resting frame, laid out in one column at the bottom left:

- "Family Legacy Project"
- "What To Expect"
- "Watch the film"

## 6. The below-fold outline

Unchanged in substance by this upgrade; the copy is as the page already had it.

1. The Filmmaking: the paragraph told as a film, one caption per shot.
2. The Penmanship: the writing, with a link to the full writing sample.
3. The Book: the hardcover. **The interactive moment:** it turns with the pointer or a drag and opens on a tap.
4. The Preservation: the certificate photo, 16:9.
5. The Investment: the comparison table, Mapel Firm last, price in the bottom row.

**One call to action:** Apply Now, in the nav and after the table, both going to mapelfirm.com/application-form-page. No form on this page: applications go through the main site's form.

**Not built yet:** an FAQ that answers buyers' real objections. It needs the firm's own answers (how long it takes, who sees the material, what happens to the files), so it waits for them. There are no testimonials and no footer in the block.

## 7. The vector layer plan

- **Drawn ticks:** each tick in the table is an SVG path that draws itself (stroke-dashoffset, 0.7s), row by row, when the table is 30% in view. The dashes grow in from the left in the same order. Without scripts the ticks are CSS marks; with reduced motion they are drawn at once.
- **The loading ring:** an SVG circle at the bottom right of the opening, filled by the share of the film downloaded. Gone when the film is ready.
- **The scroll cue:** a hairline at the bottom centre of the opening, with a light running down it, shown only at the very top.
- **Environment:** two warm pools of light (72vmax each, with a fine grain so the gradient never bands) drifting over 90 and 124 seconds behind the whole page. Paused while the tab is hidden, held still with reduced motion.

Motion tokens: `--lc-ease: cubic-bezier(.2,.7,.2,1)` for entrances, `--lc-ease-soft: cubic-bezier(.45,0,.25,1)` for drifts. The new motion animates only transform and opacity, plus the ticks' stroke offset.

## 8. The engineering list

Built to the skill's scrub standard:

- The film is fetched whole as a Blob, streamed behind the loading ring, with a 20s stall watchdog that resets on every chunk; on any failure it falls back to a plain video source. The fetch waits for the still to load (or 4s) so the first paint is never blocked.
- Displayed time follows scroll through a frame-rate-independent lerp (k = 0.16 per 60fps frame) that stops when it settles and only runs while the opening is on screen.
- Seeks are gated: one at a time, the latest target queued.
- The page writes to the DOM only when a value moves past a threshold (opacity 0.004, entrance 0.008).
- Bands ease in and out over about 20vh; the first band starts fully visible, the last stays.
- Legibility: a scrim over the whole film, a soft shade behind each band that deepens as the band arrives, and a three-step text shadow. Worst single pixel behind the words: 5.18:1 on desktop sizes, 4.59:1 on an upright iPad, 5.67:1 on a sideways phone, against a floor of 3.5:1.
- Five static gates, live (the page switches when they change): width up to 720px; portrait up to 1024px wide; portrait touch screens; sideways touch screens up to 560px tall; reduced motion.
- Complete without video: if the film link fails at the top of the page, the opening becomes the still version; if it fails once the visitor is scrolling, the still stays and the words still move with scroll. A frame that doesn't load falls back to the empty-chair photo, and the player still opens.
- The film: 1920x1080, H.264 at CRF 20 with a keyframe every 8 frames for clean seeking, no audio, index at the front. 11.7 MB as generated, 5.3 MB as encoded.

**Deviations, on purpose:**

- The gates live in JavaScript, which sets one class (`is-scrub`) that the CSS follows, instead of repeating the five media queries in CSS. One source of truth.
- The film's first half second was a still frame; it was trimmed so the first flick moves the camera.
- The live block keeps `heroFilm` empty. The film reaches the page only when the firm uploads it and pastes the link, after approving it.
- The trailer's thumbnail shows only when `trailerPoster` is set.
- The skill's fourth legibility layer, a chip behind small text, isn't used: the small lines ("Family Legacy Project", "Watch the film") pass the audit without one.
- Hosting on Hostinger is skipped: the site lives on GoHighLevel.

## 9. The copy gate

Every viewer-facing line above ships verbatim. The built page passed the gate before anyone saw it: zero em dashes outside the book's own text (quoted exactly from the manuscript), zero stock words (leverage, seamless, empower, unlock, robust, actionable, data-driven, solutions), and a body-copy sweep for constructions that drift in uninvited.
