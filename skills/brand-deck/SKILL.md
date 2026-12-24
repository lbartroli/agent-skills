---
name: brand-deck
description: Builds a slide deck as one self-contained HTML file in the user's own brand, with dark and light themes, keyboard, dot and swipe navigation, a progress bar, and links that open on a given slide. All brand settings (colors, fonts, logo, language) sit in one block, so the same deck can change brand by swapping that block. Use when the user asks for HTML slides, a branded deck, a presentation that opens in a browser, slides in their company's colors, a light and dark deck, or wants an existing deck from this skill rebranded or extended, even if they only say "make me some slides" and no other format is named. Not for .pptx or Google Slides files.
---

# Brand deck

Make one `.html` file that holds the whole presentation. Start from [template.html](template.html), in this folder. It already has the header, footer, themes, navigation and slide components, so a new deck means two edits: the **brand block** and the **slides**. Leave the rest alone unless the user asks for a change in how decks work. That is what keeps ten decks looking like one family.

## Steps

1. Collect the brand (next section).
2. Copy `template.html` to where the user wants the deck, with a name that says what it is. Never edit the template itself.
3. Fill in the block between `BRAND:START` and `BRAND:END`.
4. Set the per-deck text: `<html lang>`, `<title>`, `.brand-text` (deck or product name) and `.footer-version` (version, date or status, in the deck's language; empty it if the user has none).
5. Replace the sample slides with the user's content.
6. Run the check, fix what it reports, then look at the deck in a browser if you have one.

## 1. Collect the brand

Look before asking. In this order:

1. An earlier deck from this skill: copy its brand block whole and skip to the slides.
2. Files the user gave or pointed to: a brand guide, a CSS or Tailwind theme, a logo.
3. The site they named, if you can read it.

Then ask for whatever is still missing in **one** message, and say what you will do if they would rather not answer:

> To put this in your brand I need: main color (and a second one if you have it), fonts, logo as SVG or PNG, the language of the slides, and the site the logo should link to. Send what you have. I'll fill in the rest and tell you what I chose.

If they don't answer, or you can't ask, go on with this table and list your choices when you deliver:

| Missing | What to do |
|---|---|
| All colors | Keep the template's neutral grays. Don't guess a brand color from the company's name or industry. |
| Second or third color | Reuse the main color for `--accent-2` and `--highlight`, lighter or darker. They may end up close to each other, and that is fine: words, not color, carry the meaning. |
| One of the themes | Derive it, as described below. Every deck ships with both. |
| Fonts | Keep the template's system fonts. |
| Font name known, but not whether it can be loaded | If it is on Google Fonts, link it. If it is licensed, name it first in the stack with a system fallback, and say that it only shows where it is installed. |
| Logo | Leave `<template id="brand-logo">` empty. The header then shows the brand name as text. Never draw a stand-in logo. |
| Logo that only reads on one background | Use it in that theme with class `on-dark` or `on-light`, and put the brand name in the other: `<span class="wordmark on-light">Name</span>`. Ask for the other version. |
| Site | Leave `url` empty. The logo is then not a link. |
| Default theme | `dark`, or `light` if their site or guide is mostly light. The viewer can always switch. |
| Language | Use the language the user writes to you in. |

## 2. Fill in the brand block

It has four parts, and nothing about the brand belongs outside them:

- **Font links**, if any, at the top.
- **`#brand-tokens`**: the two font stacks, then nine colors for each theme.
- **`#brand-logo`**: one `<svg>` or `<img alt="">`, or two with `on-dark` and `on-light`. Inline SVG or a `data:` URI keeps the deck in one file. An SVG that uses `currentColor` follows the theme by itself. Remove any `<script>` from an SVG you were given.
- **`#brand-data`**: JSON with the id, name, site, default theme, language and interface words.

| Token | Where it shows |
|---|---|
| `--bg-deep` | Page background |
| `--bg-card` | Cards, diagram boxes, light theme header |
| `--bg-elevated` | Progress track, pills, theme button |
| `--text` / `--muted` / `--muted-dim` | Headings / paragraphs / counter, footnotes and footer |
| `--accent` | Links, tags, card titles, focus ring. Borders, grid and glow are mixed from it. |
| `--accent-2` | Finished items, second diagram color |
| `--highlight` | Deck name, step numbers, active dot, start of the progress bar |

Write each one as a six-digit hex so the check can measure contrast.

**From one brand color to two themes.** Take the hue of the main color.

- **Dark:** `--bg-deep` is that hue almost black (lightness 5 to 9%), `--bg-card` and `--bg-elevated` step up from it by 4 to 6 points each. Lighten the brand color for `--accent` until it passes.
- **Light:** `--bg-deep` is a very pale tint of the hue (lightness 92 to 95%), `--bg-card` is white, `--bg-elevated` is a step darker than the page. Darken the brand color for `--accent` until it passes. A yellow or pastel brand color always needs this.
- **Text, both themes:** start from near white on dark and near black on light, with a trace of the brand hue. `--muted` and `--muted-dim` step toward the background, and `--muted-dim` is the faintest that still passes. Keep backgrounds and text low in saturation, so the accents are what stands out.

Colors used for text need a contrast of 4.5:1 in both themes, against all three backgrounds. The tightest pairs are usually `--accent` on a `tag` and `--accent-2` on `--bg-elevated`. The check in step 4 measures them all. If the exact brand color fails, adjust it only as far as needed and tell the user the original and the adjusted value.

`id` is lowercase with hyphens. It names the saved theme (`deck-theme:<id>`), so decks of one brand share the viewer's choice and two brands never mix. Translate every value in `labels` to the deck's language. They are read aloud by screen readers as well as shown.

## 3. Write the slides

Each slide is a `<section class="slide">` directly inside `#deckMain`. The first one also has `active`, and no other does. Dots, counter and progress come from the slides, so adding or removing one needs nothing else. Take out `data-sample` when a slide holds real content.

| Class | Use |
|---|---|
| `title-slide` with `h1` | Opening, section break, close |
| `tag` | Short label above a heading. Skip it when the heading says enough. |
| `lede` | The one or two sentences that carry the slide |
| `card-grid` > `card` | Two to four comparable items, each titled with `<strong>` |
| `two-col` | A contrast, such as before and after |
| `ul.plain` | Bullets, inside a card or alone |
| `phase-list` > `phase-item` | Steps in order, with `phase-num` and, if the steps have a status, a pill: `done`, `partial`, or plain for what comes later |
| `stack-pills` > `pill` | Short names. `done` and `partial` add a status color. |
| `demo-path` | A short route or sequence. It wraps on narrow screens. |
| `mono-block` | Commands or code |
| `diagram-wrap` > `svg.diagram` | Boxes and arrows |
| `slide-scroll` | A long list that scrolls in place. Add `tabindex="0"` so keys can scroll it. |
| `footnote`, `slide-refs` | Sources and caveats |

- One idea per slide, and a heading that states it: "Night service costs twice as much", not "Costs".
- Use only facts and figures the user gave or that you can source. If something the audience will ask about is missing, leave it off the slide and tell the user when you deliver.
- If a slide needs scrolling on a laptop, split it.
- If a deck needs a style of its own, put it in `<style id="deck-extra">` after the engine styles, using the tokens and never a literal color.

### Diagrams

Draw on a `viewBox` 960 wide, with boxes about 200 by 90. Labels are 18 px (about 18 characters per 200) and `sub` lines 15 px (about 24). SVG text doesn't wrap, so shorten it or widen the box.

Give the SVG the class `diagram` and each box a class: `node-a`, `node-b`, `node-c`, or none for a neutral one. Those classes set fill and border for both themes. An SVG shape with a border and no fill is painted **black** by the browser: it goes unnoticed in the dark theme, and in the light one it hides its own label. The `diagram` class guards against it, so don't remove it or hard-code colors in the SVG.

Marker ids such as `arrow` must be unique in the file. When a second diagram needs arrows, reuse the first marker only if both diagrams are on the same slide. A hidden slide's marker may not draw, so give each diagram its own (`arrow-2`).

## 4. Check

```bash
python3 scripts/check_deck.py path/to/deck.html
```

It looks for contrast in both themes, missing brand values, leftover filler, labels left in English, colors outside the brand block, repeated ids, and changes to the template's own code. Python 3.8 or later, no packages. If you can't run it, go through that list by hand.

Then open the deck in a browser, if you have one, and look at every slide:

- Both themes: logo and diagram labels are readable, and exactly one icon shows in the theme button.
- Reload keeps the theme. `deck.html#3` opens slide 3, and the address follows as you move.
- Arrow keys, Page Up, Page Down, Home, End and the dots all work.
- At phone width (375 px) nothing runs off the side, except diagrams, which scroll inside their box.
- The console shows no errors.

Without a browser, reread each slide's text for overflow in SVG boxes and for headings over two lines, and tell the user which of the points above are still unchecked.

## How the template works

Read this before changing anything outside the brand block and the slides.

- **Theme:** `data-theme` on `<html>`. A small script in `<head>` sets it before anything is painted, so the page never flashes the wrong theme. Keep that script right after the brand block.
- **Theme button:** in the header, on the right, at least 44 by 44 px. CSS alone decides which icon shows. Hiding icons from JavaScript as well is how you get two at once.
- **Header:** a three-column grid. The progress bar has a fixed width and the counter sits beside it in the middle column. With `flex: 1` on the bar, or the counter in a column of its own, it is no longer centered. On phones the brand takes the spare width instead.
- **Navigation:** every way of moving calls `go()`, which also updates the address. Add new controls the same way, or shared links will open the wrong slide. `#3`, `#slide-3` and `#slide_3` all work.
- **Accessibility:** animations stop with `prefers-reduced-motion`, `prefers-contrast: more` strengthens text and borders, and focus is always visible.
- **No frameworks or build step.** The file has to open from a double click, years from now.

## Deliver

Give the user the file, the brand choices you made for them (from the table above), any color you had to adjust, and anything you couldn't check. If the deck loads web fonts, say that it falls back to system fonts offline. Suggest keeping the deck: its brand block is the starting point for the next one.
