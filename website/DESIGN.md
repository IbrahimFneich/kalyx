---
name: Kalyx
description: Bilingual (English and Arabic) site for a business development and executive consulting firm. The logo's gold y is drawn as a calyx holding a rose bud.
colors:
  burgundy: "#6B1E33"
  burgundy-deep: "#541528"
  burgundy-soft: "#8C3350"
  wine: "#380D1A"
  gold: "#E3B23C"
  gold-hi: "#F1CB6A"
  gold-ink: "#86600F"
  paper: "#FCF7F7"
  petal-1: "#F6EBED"
  petal-2: "#EBC1CB"
  petal-3: "#DFA3B1"
  petal-4: "#D08A9C"
  petal-blush: "#FCEEF0"
  petal-blush-2: "#F3D2D9"
  ink: "#33101A"
  ink-2: "#6B4651"
  on-dark: "#FAEEF0"
  on-dark-2: "#E0BCC5"
  white: "#FFFFFF"
  rule: "rgba(107, 30, 51, .17)"
  rule-dark: "rgba(250, 238, 240, .2)"
  danger: "#A3162D"
typography:
  display:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(2.6rem, 1.5rem + 4.6vw, 5.5rem)"
    fontWeight: 300
    lineHeight: 1.04
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(2.1rem, 1.4rem + 3vw, 4rem)"
    fontWeight: 300
    lineHeight: 1.1
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(1.65rem, 1.2rem + 1.8vw, 2.7rem)"
    fontWeight: 300
    lineHeight: 1.18
    letterSpacing: "-0.02em"
  statement:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(1.3rem, 1rem + 1.35vw, 2.05rem)"
    fontWeight: 300
    lineHeight: 1.42
    letterSpacing: "-0.012em"
  subtitle:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(1.1rem, 1.02rem + .35vw, 1.3rem)"
    fontWeight: 600
    lineHeight: 1.4
  lead:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(1.05rem, .98rem + .4vw, 1.3rem)"
    fontWeight: 350
    lineHeight: 1.7
  body:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 350
    lineHeight: 1.7
  body-ar:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.95
    letterSpacing: "0"
  label:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "0.74rem"
    fontWeight: 500
    lineHeight: 1.5
    letterSpacing: "0.2em"
  label-ar:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "0.88rem"
    fontWeight: 600
    lineHeight: 1.5
    letterSpacing: "0"
  numeral:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 4vw, 3.6rem)"
    fontWeight: 200
    lineHeight: 1
  button:
    fontFamily: "Alexandria, system-ui, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 500
    lineHeight: 1.25
rounded:
  sepal-button: "18px"
  sepal-button-flat: "3px"
  sepal-lang: "12px"
  sepal-input: "14px"
  sepal-marker: "11px"
  sepal-note: "22px"
  sepal-card: "40px"
  sepal-details: "48px"
  sepal-panel: "clamp(56px, 8vw, 120px)"
  sepal-flat: "2px"
spacing:
  page-gutter: "clamp(20px, 5vw, 64px)"
  section: "clamp(72px, 9vw, 140px)"
  header: "76px"
  header-mobile: "64px"
  content-max: "1240px"
  actions-gap: "14px"
components:
  button-gold:
    backgroundColor: "{colors.gold}"
    textColor: "{colors.wine}"
    typography: "{typography.button}"
    rounded: "{rounded.sepal-button}"
    padding: ".7em 1.55em"
    height: "50px"
  button-gold-hover:
    backgroundColor: "{colors.gold-hi}"
    textColor: "{colors.wine}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.on-dark}"
    typography: "{typography.button}"
    rounded: "{rounded.sepal-button}"
    padding: ".7em 1.55em"
    height: "50px"
  button-burgundy:
    backgroundColor: "{colors.burgundy}"
    textColor: "{colors.white}"
    typography: "{typography.button}"
    rounded: "{rounded.sepal-button}"
    padding: ".7em 1.55em"
    height: "50px"
  button-burgundy-hover:
    backgroundColor: "{colors.burgundy-deep}"
    textColor: "{colors.white}"
  input:
    backgroundColor: "{colors.white}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sepal-input}"
    padding: "13px 15px"
    height: "52px"
  chip:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    padding: "9px 10px"
  chip-pressed:
    backgroundColor: "{colors.burgundy}"
    textColor: "{colors.white}"
  case-card:
    backgroundColor: "{colors.petal-1}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sepal-card}"
    padding: "clamp(22px, 2.4vw, 34px)"
  case-card-hover:
    backgroundColor: "{colors.burgundy}"
    textColor: "{colors.on-dark}"
  details-panel:
    backgroundColor: "{colors.petal-1}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sepal-details}"
    padding: "clamp(24px, 3vw, 40px)"
  drawing-panel:
    backgroundColor: "{colors.burgundy}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.sepal-panel}"
  note:
    backgroundColor: "{colors.petal-1}"
    textColor: "{colors.ink-2}"
    rounded: "{rounded.sepal-note}"
    padding: "18px 22px"
  message-ok:
    backgroundColor: "{colors.burgundy}"
    textColor: "{colors.on-dark}"
    rounded: "{rounded.sepal-note}"
    padding: "18px 22px"
  site-header:
    backgroundColor: "{colors.burgundy}"
    textColor: "{colors.on-dark}"
    height: "76px"
  site-header-stuck:
    backgroundColor: "{colors.burgundy-deep}"
  site-footer:
    backgroundColor: "{colors.wine}"
    textColor: "{colors.on-dark}"
---

# Design System: Kalyx

## Overview

**Creative North Star: "The Calyx"**

The site is the calyx. The gold y from the Kalyx logo is drawn as the calyx it is named after: a gold structure that holds a rose bud. Scrolling opens the bud while the gold stays still. The client's business is the bloom, and Kalyx is the structure underneath it. Every visual decision in the build follows from that picture. Burgundy fields are the ground. Gold is the structure. Rose tints are the petals. One typeface, Alexandria, sets both languages.

The structure is a standard company site: header, hero, sections, cases, contact form, footer. There is one creative idea, and scroll position carries it. Four scroll scenes grow drawings: the bud opening in the hero and in the pinned bloom scene, the eight-sepal wheel opening, and the plant growing through seven stages. The only timed entrance runs on the first viewport when the page loads. There are no photographs and no icon-card rows. Every illustration is an inline SVG built by `build.py` from one y path, one sepal path and one petal function.

Density is calm. Sections use a lot of vertical space, headings are light and large, and body text has generous line height. Rows are divided by hairline rules, not by bordered boxes. The few filled panels (case cards, contact details, drawing panels, notes, messages) all have the sepal corner.

**Key Characteristics:**
- Burgundy owns the large fields: hero, bloom scene, page heads, closing band, header. Wine owns the footer.
- Gold is the calyx and the structure marks. As text it appears only on burgundy grounds.
- Light sections use a rose-tinted white, never cream.
- One family, Alexandria, at weight 300 for display sizes and 350 for Latin body text. Arabic body text uses 400 and never gets letter-spacing.
- The sepal corner: one diagonal pair of large radii, written with logical properties so it mirrors in RTL.
- Scroll drives growth. Without JavaScript, or with reduced motion, every drawing shows its finished state.

## Colors

Burgundy and wine for the ground, one warm gold for the structure, and four rose tints of the burgundy for the petals.

### Primary
- **Kalyx Burgundy** (burgundy): The brand field. Used for the hero, the bloom scene, page heads, the closing band, the header at rest, the drawing panels, the pressed filter chip, the burgundy submit button, the confirmation message and the hovered case card. On light grounds it is the accent text colour: links ("more" links), numerals, row titles, group headings, focus outlines and rule lines under group headings.
- **Deep Burgundy** (burgundy-deep): The second, darker field. Used for the header once the page has scrolled, the open mobile menu, the "why" section, and the hover state of the burgundy button.
- **Soft Burgundy** (burgundy-soft): Alternate sepals on the wheel (groups 2 and 4), and the large area numerals in the areas list at rest.
- **Wine** (wine): The footer field, text on gold (gold buttons, the skip link, text selection), soil under the plant, and the label colour on a lit sepal.

### Secondary
- **Calyx Gold** (gold): The y drawing, stamens, wheel sepals on hover or focus or when active, the outlined y in page heads and the closing band, the nav underline, the gold button fill, the sepal markers, the focus outline on dark, the slot marker, and emphasis text on burgundy (the "why" row titles, the second bloom line, links on dark, the current mobile nav item, the pressed chip number).
- **Bright Gold** (gold-hi): The gold button hover, stamen tips, and the seed in the plant drawing.
- **Gold Ink** (gold-ink): Gold for light grounds when it has to read or carry a line: the hairline through the three levels, the rule above the pull quote, and the chip numbers on the work filter. Contrast is 5.36:1 on paper and 4.88:1 on petal-1.

### Tertiary
- **Petal tints** (petal-blush, petal-blush-2, petal-2, petal-3, petal-4): The five tones of the bloom, from the innermost front petal (petal-blush) to the outer petals (petal-4). The petal drawing appears in the hero, the bloom scene, the anatomy diagram and the plant. Petal-3 and petal-4 also colour the leaves and roots of the plant and the bud at the centre of the wheel. Petal-2 is the inactive sepal colour on case-card wheels.

### Neutral
- **Rose Paper** (paper): The page ground. It also fills case cards that sit inside a tinted section.
- **Petal Wash** (petal-1): Tinted sections, case cards, the contact details panel, notes, and the scrollbar track.
- **Ink** (ink): Body text and headings on light grounds. Contrast is 16.09:1 on paper.
- **Muted Ink** (ink-2): Secondary text on light grounds (section intros, descriptions, captions, labels, form hints). Contrast is 7.55:1 on paper and 6.88:1 on petal-1.
- **On Dark** (on-dark): Primary text on burgundy and wine. Contrast is 9.98:1 on burgundy.
- **On Dark Muted** (on-dark-2): Secondary text on dark grounds. Contrast is 6.55:1 on burgundy, 8.03:1 on burgundy-deep and 9.81:1 on wine.
- **White** (white): Input backgrounds, and text on the burgundy button and the pressed chip.

petal-blush, petal-blush-2 and white are custom properties too (`--petal-blush`, `--petal-blush-2`, `--white`).
- **Rule** (rule) / **Rule on dark** (rule-dark): Hairline dividers between rows on light and on dark grounds.
- **Danger** (danger): Form errors, invalid-field borders, and the failure message. Contrast is 7.75:1 on white.

### Contrast-safe pairings in use
- Gold on burgundy 5.76:1, on burgundy-deep 7.06:1, on wine 8.62:1.
- Wine on gold 8.62:1, on gold-hi 10.87:1.
- White on burgundy 11.30:1.
- Burgundy on paper 10.65:1, on petal-1 9.70:1.
- Soft burgundy on petal-1 6.66:1.
- Ink on the gold slot marker over paper 11.89:1.

### Named Rules
**The Gold Holds Rule.** Gold is structure, not decoration. Use it for the calyx, for structure marks (rules, sepal markers, the nav underline, the outlined y), for the primary action, and for emphasis text on burgundy. Gold is never a section background, and it never carries text on a light ground: gold on paper is 1.85:1. When gold has to read on light, use gold-ink.

**The Rose Not Cream Rule.** Light grounds are rose-tinted (paper, petal-1). Do not introduce a warm cream or a neutral grey ground.

**The Burgundy Field Rule.** Large fields are burgundy, burgundy-deep or wine. A dark section always gets the on-dark context: text in on-dark and on-dark-2, and gold for accents and focus.

## Typography

**Display Font:** Alexandria (with system-ui, sans-serif)
**Body Font:** Alexandria (with system-ui, sans-serif)

**Character:** One family for both scripts. Alexandria is the Arabic companion to the logo's Montserrat. It is light and open at display sizes and calm at body size. The Google Fonts load uses the variable range 200 to 800.

### Hierarchy
- **Display** (300, `--fs-display`, line-height 1.04, -0.035em): The home hero headline only, at a maximum width of about 9.5em.
- **Headline** (300, `--fs-h1`, line-height 1.1, -0.03em): Page-head h1 and the closing-band h2.
- **Title** (300, `--fs-h2`, line-height 1.18, -0.02em): Section h2 everywhere, and the 404 heading.
- **Statement** (300, `--fs-statement`, line-height 1.42, -0.012em, max 30em): Large reading paragraphs: brief texts, vision and mission, the testimonial quote, the pull quote, and case challenge and result.
- **Subtitle** (`--fs-h3`): Row titles. Weight 600 for levels, values, contact details and the "who" and "how" terms. Weight 500 for the "why" terms and FAQ questions.
- **Lead** (350, `--fs-lead`, max 36em): The sentence under a heading, stage text, and large tick lists.
- **Body** (350, 1rem, line-height 1.7): Running text. Measures cap at 34em to 44em depending on the block.
- **Label** (500, 0.74rem, 0.2em tracking, uppercase, ink-2 or on-dark-2): Wide-tracked capitals, taken from the logo tagline.
- **Numeral** (200, about 2.5rem to 4.8rem, line-height 0.95 to 1, burgundy): Level numbers, stage numbers and figures. Area numbers use the same weight at 1.6rem in burgundy-soft.

### Named Rules
**The No Tracking In Arabic Rule.** Arabic never gets letter-spacing. The stylesheet enforces this with `:lang(ar) * { letter-spacing: 0 !important }`. Arabic labels are not uppercased. Instead they move to 0.88rem (0.9rem for case fact terms) at weight 600.

**The Taller Arabic Line Rule.** Arabic sets with more line height: body 1.95 at weight 400, headings 1.5, the hero headline 1.32, page h1 1.4, statements 1.8, and the bloom lines 1.5. Any new text style needs a `:lang(ar)` line height.

**The Label Is A Heading Rule.** The wide-tracked label is the heading or the term itself. It is used for group headings, Vision and Mission, Values, Team, footer columns, case fact terms, pager direction labels, the stage counter, and the hero foot descriptor. Never put it as an eyebrow above a section heading.

## Layout

- **Container.** Content sits in a centred column at most 1240px wide, plus the page gutter (`--pad`, clamp(20px, 5vw, 64px)) on each side.
- **Sections.** Sections use `--sec`, clamp(72px, 9vw, 140px), above and below. Grounds alternate between paper, petal-1 (tinted) and burgundy-deep (deep).
- **Header.** The header is sticky, 76px tall (64px at 680px and below). The scroll offset for anchors is the header height plus 20px.
- **Grids.** Most two-column layouts use a 5:7 or 4:8 split with a sticky left column: section heading, wheel, drawing panel, filter or contact details. Sticky columns sit at the header height plus 24 to 32px. Other grids: the hero is 7:5, the contact page 7:4, levels and values use 3 columns, case grids use 3 or 2 columns, and the footer is 5:3:4.
- **Breakpoints.**
  - At 1240px and below, the nav collapses into a full-screen burgundy-deep menu.
  - At 960px and below, the splits stack and sticky columns become static. The exception is the plant panel: it stays sticky at 40svh while the stages scroll under it. The bloom scene stacks its words above the flower.
  - At 680px and below, everything is one column, the header shrinks, the outlined y is hidden, and action buttons fill the row.
- **Rhythm.** Lists are rows separated by 1px hairlines (`rule` on light, `rule-dark` on dark), with 20px to 30px vertical padding per row.
- **Direction.** All layout uses logical properties (`margin-inline`, `padding-inline-start`, `inset-inline-end`, `text-align: end`), so Arabic mirrors without overrides. Write new layout the same way.

## Elevation & Depth

The system is flat. Depth comes from tonal layering: burgundy over burgundy-deep over wine, and petal-1 over paper. There are only two shadows, and both respond to state.

### Shadow Vocabulary
- **Stuck header** (`box-shadow: 0 14px 30px -20px rgba(22, 4, 10, .8)`): Added when the page has scrolled more than 8px, together with the burgundy-deep background.
- **Field focus glow** (`box-shadow: 0 0 0 3px rgba(227, 178, 60, .55)`): A gold ring on focused inputs, selects and textareas, together with a burgundy border.

The bloom scene adds a soft radial rose glow behind the flower (`rgba(196, 92, 120, .42)`). Its opacity follows the bloom.

### Named Rules
**The Flat Fields Rule.** Panels and cards have no resting shadow. Separate surfaces by ground colour or a hairline.

## Shapes

**The sepal corner.** Every filled or outlined shape in the system cuts one diagonal pair of corners to a large radius (start-start and end-end) and keeps the other pair almost square (2px to 6px). Write it as `border-radius: <small>; border-start-start-radius: <large>; border-end-end-radius: <large>`. Because the large pair uses logical properties, the leaf shape mirrors in Arabic with no override.

Large / small pairs as built:
- Buttons: 18px / 3px. On hover the pair swaps to 3px / 18px over .45s, so the sepal turns over.
- Language switch: 12px / 2px.
- Inputs, selects and textareas: 14px / 2px.
- Sepal markers (17px gold squares on levels, figures and signs): 11px / 2px. Tick markers (16px): 10px / 2px.
- Notes and form messages: 22px / 3px.
- Case cards: 40px / 4px.
- Contact details panel: 48px / 4px.
- Drawing panels (the anatomy figure and the plant figure): clamp(56px, 8vw, 120px) / 6px.

Other forms: the sepal path (`M0-54C36-80 52-132 0-200C-52-132-36-80 0-54Z`), eight of them rotated 45 degrees apart, makes the wheel. The petal is one cubic leaf shape. The level dots are circles. The FAQ toggle is a plus drawn from two gradients that rotates 135 degrees when open.

**The Sepal Corner Rule.** New buttons, fields, panels and markers use the diagonal sepal pair. Use the logical properties, never physical corners. No uniform-radius pills and no plain rectangles with borders.

## Components

### Buttons
- **Shape:** Sepal corner, 18px / 3px. Minimum height 50px (44px in the header). Padding .7em 1.55em. Weight 500 at .95rem.
- **Gold (primary):** A gold fill with wine text. Used for every "Request a consultation" action, on burgundy grounds and in the header. On hover it moves to gold-hi.
- **Ghost:** A 1px border in currentColor with a transparent fill, used as the secondary action on burgundy. On hover it gets a faint on-dark wash (12%).
- **Burgundy:** A burgundy fill with white text, used for the form submit on light grounds. On hover it moves to burgundy-deep. While sending it is disabled at 60% opacity.
- **Hover:** The corner pair swaps diagonals. The colour changes over .25s.
- **More link:** A text link at weight 500, with a 1px underline drawn as a border-bottom and an arrow icon that moves 5px toward the reading direction on hover. It is burgundy on light and gold on dark.

### Chips (work filter)
- **Style:** Full-width rows inside a list topped by a burgundy rule. Each row has a gold-ink number at weight 600 and the area name in ink, with a hairline below. There is no fill and no border box.
- **State:** On hover the text turns burgundy. Pressed (`aria-pressed="true"`) gives a burgundy fill, white text and a gold number. The wheel above the chips filters the same cases.

### Cards / Containers
- **Case card:** Sepal corner 40px / 4px. Petal-1 fill, or paper inside a tinted section. Padding clamp(22px, 2.4vw, 34px). The card holds the title, the areas line, a mini wheel (84px; lit sepals in burgundy, the rest in petal-2), the result line above a hairline, three level dots and a "Read the case" link. On hover or focus the whole card turns burgundy, the text turns on-dark, the accent turns gold and the rules turn rule-dark.
- **Contact details panel:** Sepal corner 48px / 4px, petal-1 fill, sticky beside the form.
- **Drawing panel:** A burgundy fill with the large sepal corner, holding the anatomy diagram or the plant.
- **Note and messages:** Sepal corner 22px / 3px. Notes are petal-1 with ink-2 text. The confirmation message is burgundy with on-dark text. The failure message is a pale rose (#FBE9EC) with danger text.
- **Shadow:** None (see Elevation & Depth).

### Inputs / Fields
- **Style:** White fill, a 1px border in burgundy at 40% opacity, sepal corner 14px / 2px, minimum height 52px, burgundy caret. The label sits above at .9rem, weight 500. Optional fields add a muted "(optional)" in ink-2.
- **Hover / Focus:** On hover the border turns burgundy. On focus the border is burgundy and a 3px gold glow appears.
- **Error:** The border turns danger and the message appears under the field in danger at .85rem. The error line always keeps its height, so the layout never jumps.
- **Select:** A burgundy chevron sits on the end side. Its position flips in RTL through a `[dir="rtl"]` rule.

### Navigation
- **Header:** A burgundy bar with the logo on the start side. The links sit on the end side at .9rem, weight 400. A 2px gold underline grows from the start edge on hover and on the current page. Then comes the language switch (outlined, sepal 12px / 2px, the border turns gold on hover) and the gold button.
- **Mobile (1240px and below):** A two-line menu button that turns into a cross opens a full-screen burgundy-deep panel. Links there are large (up to 2.1rem, weight 300) with hairlines between them, and the current page is gold.
- **Footer:** Wine ground with the logo, the descriptor, the nav, contact lines and a base row with the language switch.

### Placeholder slot (signature)
Bracketed text from the client's copy (for example `[percentage]`, `[period]`, phone numbers or names) is wrapped in a slot by `build.py` and stays visible until the client supplies real data. On light grounds the slot is a gold highlighter marker: the bottom 44% of the line is gold at 50% opacity, with a help cursor and a "pending" tooltip. On any burgundy ground the slot is a 1px dashed gold underline with no fill. In the build this switch is tied to `.on-dark`. Slots are never hidden, and the text inside them is never replaced with an invented figure.

### Sepal wheel (signature)
The eight service areas drawn as the sepals of a calyx seen from above, with a three-circle rose bud at the centre. Sepals alternate burgundy and burgundy-soft by group, and their numbers are in on-dark.
- On hover, focus, when active or current, or when pressed, a sepal fills gold and its number turns wine. Linked sepals also lift 11px.
- The wheel has three modes: links to the area pages, filter buttons on the work page, and a decorative glyph on cases and page heads.
- On light grounds inside a case card, the colours are overridden through the custom properties `--sa`, `--sb`, `--son` and `--st`.

### Calyx drawings (signature)
All drawings are built in `build.py` from three shapes: the logo y path, the sepal path, and the `petal(h, w)` cubic.
- **Flower:** The y with a long stem that runs off the bottom of its viewBox, plus the petals and five gold stamens.
- **Anatomy diagram:** The flower with gold leader lines and labels.
- **Plant:** The stages of growth: seed, a faint plan of the y, roots, leaves, then a stem and calyx that rise and open, then the bloom.
- **Outlined y:** A 1.3px gold stroke at 55% opacity on the end side of page heads and the closing band.
- **Quote mark:** The gold y (y.svg) stands where a quote mark would.

### Scroll scenes (signature)
`app.js` gives every `[data-scene]` element a `--p` value from 0 to 1. It also gives one eased variable per named range in `data-ranges="name:from:to,..."`. The easing is cubic in-out, and the value is smoothed toward its target by 16% per frame. CSS does all the drawing maths in `calc()` and `clamp()` from those variables. Modes:
- **exit:** 0 at the top of the page, 1 when the element has scrolled away. Used by the hero (`tease`), which opens the bud to 42%.
- **pin:** Progress through a tall section (360vh) whose stage is sticky. Used by the home bloom scene (ranges `a`, `bloom`, `recede`, `b`, `end`).
  - The first line fades in, the bud blooms, the first line recedes, the gold second line arrives, then the note.
  - Each petal opens by `--o = clamp(0, (bloom - delay) / (1 - delay), 1)`, which rotates and scales it from its base.
- **center:** How far the middle of the screen (55% of the viewport height) has travelled through a `[data-scene-track]` child. Used by How We Work. The plant reads `--g = p * 7`, and each part has a stage index `--k` and shows by `clamp(0, g - k, 1)`.
  - The roots draw with a stroke-dashoffset.
  - The stem and calyx rise with a clip-path inset.
  - The fork opens at stage 6 and the petals bloom from stage 6.
- **enter:** 0 when the element's top reaches the bottom of the screen, 1 once it is 78% of a viewport inside. Used by the areas block on Home and Services (`open`). Each sepal slides out from the centre with a stagger of `--i * .13`.

A separate observer marks the stage crossing the middle of the screen as `.is-active` and updates the "Stage n of 7" counter.

**The Readable Scene Rule.** A scene may fade text in, but text that stays on screen must hold 4.5:1 at every scroll position. The one line that fades and stays, the first bloom line, stops at half opacity (about 3.6:1, large text, floor 3:1). Stages that are not active keep full-contrast text: only the numeral (petal-3) and the title (ink-2) change colour.

### Motion
- The easing is `--ease: cubic-bezier(.16, 1, .3, 1)` for movement. Colour changes take .25s.
- The only timed entrance is on the first viewport: the hero flower rises 26% over 1.3s and the headline and actions settle 26px over 1s.
- Page navigation uses cross-document view transitions with a .28s root crossfade. The header is named so it stays in place. The work filter uses `startViewTransition` when motion is allowed.

### Right-to-left
- Layout, corners and insets use logical properties, so they mirror on their own.
- The generator flips the wheel: the sepal angle is multiplied by -1 when `dir` is `rtl`, so area 1 starts on the reading side. Anatomy labels swap side and text-anchor in the same way.
- Arrow icons flip with `scaleX(-1)`, and their hover nudge reverses (-5px).
- The nav underline grows from the right. The select chevron moves to the left.
- On small screens the plant panel's single rounded corner moves to the bottom-left through a `[dir="rtl"]` override.

### Reduced motion and no JavaScript
An inline script adds `.js`, and it adds `.fx` only when `prefers-reduced-motion` is not set. Every scroll scene, the pinned 360vh height, the dimmed stages and the entrance animations sit behind `.fx`. Without `.fx` the CSS defaults render each drawing finished, in normal flow:
- the bloom scene fully open, with both lines and the note shown;
- the wheel open;
- the plant fully grown;
- the hero bud closed (`--tease` 0).

Under reduced motion, element animations and transitions are also cut to .01ms. The .28s view-transition crossfade is only declared when motion is allowed. Without JavaScript the header shows its links inline instead of the menu button, and the form uses the browser's own validation and a plain POST to the endpoint; the work filter needs JavaScript.

## Do's and Don'ts

### Do:
- **Do** put large fields in burgundy, burgundy-deep or wine, and light sections in paper or petal-1.
- **Do** use gold for the calyx, structure marks, the primary action and emphasis text on burgundy. Use gold-ink when a gold line or number has to sit on a light ground.
- **Do** give every button, field, panel and marker the sepal corner: one diagonal pair of large radii written as `border-start-start-radius` and `border-end-end-radius`.
- **Do** separate rows with 1px hairlines (`rule` on light, `rule-dark` on dark).
- **Do** set headings in Alexandria 300 and use `--fs-display`, `--fs-h1`, `--fs-h2`, `--fs-h3`, `--fs-lead` and `--fs-statement`. Do not invent new sizes.
- **Do** add a `:lang(ar)` line height to every new text style, and keep Arabic letter-spacing at 0.
- **Do** build new illustrations from the y path, the sepal path and the petal function, and drive any motion from a `data-scene` range so the no-JS state shows the finished drawing.
- **Do** keep bracketed client data as visible slots: a gold marker on light, a dashed gold underline on any burgundy ground.
- **Do** write layout in logical properties, and flip anything directional (arrows, wheel order, label sides) in the generator or with `[dir="rtl"]`.

### Don't:
- **Don't** use stock photos, invented client logos or icon-card rows. Don't invent figures, names or testimonials to fill a slot.
- **Don't** set gold text on a light ground, and don't use gold as a section background.
- **Don't** use a cream or neutral grey ground.
- **Don't** use bordered boxes or uniform pill radii for content panels. Panels are filled and sepal-cornered, and rows use hairlines.
- **Don't** add letter-spacing or uppercase to Arabic text.
- **Don't** put a wide-tracked label as an eyebrow above a section heading.
- **Don't** add timed entrance animations below the first viewport. Below the fold, motion comes from scroll position.
- **Don't** add resting shadows to cards or panels.
