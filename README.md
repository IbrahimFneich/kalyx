# Kalyx website prototypes

Four looks for the Kalyx website (business development and executive consulting), with the same
44 pages and the same English and Arabic copy in each.

| Look | Folder | Idea |
|:--|:--|:--|
| 1 · Calyx | `website/` | The logo's gold "y" holds a bud that blooms as you scroll |
| 2 · Light | `website-light/` | White page, heavy type, chevrons and panels that slide sideways |
| 3 · Paper | `website-noir/` | Serif headlines and dots that regroup into a figure per chapter |
| 4 · 3D | `website-3d/` | The "y" as a gold three.js sculpture; the page changes colour with the flower |

`prototypes/` is the gallery page that gathers the four and lets you switch between them on the same page.

## Work on it

- The copy lives once, in `website/content/en.json` and `website/content/ar.json`. Text in
  `[square brackets]` is a placeholder for real data.
- Build a look: `python3 build.py` inside its folder (Python 3.12 or newer). Looks 2 to 4 reuse
  the generator in `website/build.py`, so the folders stay side by side.
- Check a look: `python3 website/check.py <folder>`.
- Preview everything: `cd prototypes && python3 -m http.server 8150`, then open `http://localhost:8150`.

## Publish

A push to `main` runs `.github/workflows/deploy.yml`: it builds the four looks, checks them,
assembles `_site/` with `assemble.py` and publishes it with GitHub Pages.
