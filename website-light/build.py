#!/usr/bin/env python3
"""Kalyx, second look ("light"): same copy and the same 44 pages as ../website, a different design.

    python3 build.py            build into this folder
    python3 -m http.server 8141 preview at http://localhost:8141

It reuses the generator in ../website/build.py (copy in ../website/content) and replaces
only the parts that carry the look: the header, the drawings, and the home, services and
how-we-work pages. Every other page keeps its structure and gets this folder's stylesheet.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "website"))
import build as base  # noqa: E402
from build import ARROW, a, t  # noqa: E402

base.ROOT = HERE
base.FONTS = "https://fonts.googleapis.com/css2?family=Rubik:wght@300..800&display=swap"

# One arm pair of the logo's y, closed into a chevron. Three of them stand for the three levels.
CHEV = ("M-207.4 0L-19.5 125.3C-6.5 135.8 6.5 135.8 19.5 125.3L207.4 0V82.5"
        "C207.4 95 201.6 106.3 190.1 116.3L19.5 231.3C6.5 241.8-6.5 241.8-19.5 231.3"
        "L-190.1 116.3C-201.6 106.3-207.4 95-207.4 82.5Z")


# ── drawings ────────────────────────────────────────────────────────────────
def chevrons(cls=""):
    parts = "".join(f'<g transform="translate(0 {(k - 1) * 118})"><path class="chev c{k}" d="{CHEV}"/></g>' for k in (1, 2, 3))
    return f'<svg class="chevrons {cls}" viewBox="-215 -8 430 494" aria-hidden="true" focusable="false">{parts}</svg>'


def glyph(P, mode="links", current=None, lit=(), cls=""):
    """The eight service areas as a 4 x 2 block: one column per group. Same modes as the first look's wheel."""
    d = P.d
    rtl = d["dir"] == "rtl"
    out = []
    for ar in d["areas"]:
        k = ar["id"]
        col, row = (k - 1) // 2, (k - 1) % 2
        x, y = (3 - col if rtl else col) * 66, row * 66
        state = " is-current" if k == current else (" is-lit" if k in lit else "")
        klass = f'cell g{ar["group"]}{state}'
        shape = f'<rect x="{x}" y="{y}" width="56" height="56" rx="15"/>'
        num = f'<text x="{x + 28}" y="{y + 29}">{k}</text>'
        if mode == "links":
            cur = ' aria-current="page"' if k == current else ""
            out.append(f'<a class="{klass}" href="{P.to("services/" + ar["slug"] + ".html")}" data-area="{k}" aria-label="{a(ar["name"])}"{cur}>{shape}{num}</a>')
        elif mode == "filter":
            out.append(f'<a class="{klass}" href="#cases" role="button" aria-pressed="false" data-filter="{k}" aria-label="{a(ar["name"])}">{shape}{num}</a>')
        else:
            out.append(f'<g class="{klass}">{shape}</g>')
    aria = 'aria-hidden="true"' if mode == "glyph" else f'role="group" aria-label="{a(d["home"]["areas"]["heading"])}"'
    return f'<svg class="glyph glyph--{mode} {cls}" viewBox="-4 -6 262 134" {aria} focusable="false">{"".join(out)}</svg>'


# ── shared parts ────────────────────────────────────────────────────────────
def header(P, active):
    s, nav = P.d["site"], P.d["site"]["nav"]
    links = [("home", "index.html"), ("about", "about.html"), ("services", "services.html"),
             ("how", "how-we-work.html"), ("work", "work.html"), ("contact", "contact.html")]
    items = "".join(
        f'<li><a class="nav-link" href="{P.to(h)}"{" aria-current=\"page\"" if k == active else ""}>{t(nav[k])}</a></li>'
        for k, h in links)
    return f'''<a class="skip" href="#main">{t(P.d["ui"]["skip"])}</a>
<header class="site-head" data-head>
<div class="wrap head-row">
<a class="brand" href="{P.to("index.html")}" aria-label="{a(s["name"])}"><img src="{P.asset("logo-on-light.svg")}" alt="" width="121" height="36"></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" data-menu><span class="menu-lines" aria-hidden="true"></span><span class="vh" data-open="{a(P.d["ui"]["menu"])}" data-close="{a(P.d["ui"]["close"])}">{t(P.d["ui"]["menu"])}</span></button>
<nav class="nav" id="nav" aria-label="{a(P.d["ui"]["menu"])}">
<ul>{items}</ul>
<a class="lang" href="{P.alt()}" lang="{P.other}" hreflang="{P.other}">{t(s["langSwitch"])}</a>
<a class="btn btn--burgundy nav-cta" href="{P.request}">{t(s["cta"])}</a>
</nav>
</div>
</header>'''


def cta_band(P, headline, text=None, buttons=None):
    """Closing band: a gold tile. Buttons that are gold elsewhere become burgundy here."""
    buttons = buttons or [(P.d["site"]["cta"], P.request, "gold")]
    kind = {"gold": "burgundy", "ghost": "line"}
    btns = "".join(f'<a class="btn btn--{kind.get(style, style)}" href="{h}">{t(label)}</a>' for label, h, style in buttons)
    body = f'<p class="lead">{t(text)}</p>' if text else ""
    return (f'<section class="cta"><div class="wrap"><div class="cta-tile"><div class="cta-copy"><h2>{t(headline)}</h2>{body}'
            f'<div class="actions">{btns}</div></div>{chevrons("motif")}</div></div></section>')


def words(text):
    """A paragraph whose words darken one by one as it scrolls into reading position."""
    ws = text.split(" ")
    spans = " ".join(f'<span style="--i:{i}">{t(w)}</span>' for i, w in enumerate(ws))
    return f'<p class="statement reveal" style="--n:{len(ws)}">{spans}</p>'


# ── pages that differ from the first look ───────────────────────────────────
def home(P):
    d, h = P.d, P.d["home"]
    qa, qb = h["philosophy"]["quote"].split(". ", 1)
    qa += "."
    descriptor = [x for x in d["site"]["footerBlurb"].split(". ") if x][-2].rstrip(".")
    by_id = {x["id"]: x for x in d["areas"]}
    cases = {c["id"]: c for c in d["cases"]}
    cards = "".join(base.case_card(P, cases[i]) for i in h["work"]["selected"])
    lv = "".join(f'<li class="lv"><span class="lv-n" aria-hidden="true">{i}</span><h3>{t(x["name"])}</h3><p>{t(x["text"])}</p></li>'
                 for i, x in enumerate(d["levels"], 1))
    panels = ""
    for g in d["groups"]:
        rows = ""
        for k in g["areas"]:
            ar = by_id[k]
            rows += (f'<li><a class="area-card" href="{P.to("services/" + ar["slug"] + ".html")}"><span class="area-n" aria-hidden="true">{k}</span>'
                     f'<span class="area-name">{t(ar["name"])}</span><span class="area-short">{t(ar["short"])}</span>'
                     f'<span class="area-go">{t(d["ui"]["viewArea"])} {ARROW}</span></a></li>')
        panels += f'<li class="group-panel"><h3>{t(g["name"])}</h3><ul>{rows}</ul></li>'
    why = "".join(f'<div class="why-card" style="--i:{i}"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>'
                  for i, x in enumerate(h["why"]["items"]))
    body = f'''<section class="hero"><div class="wrap hero-grid">
<div class="hero-copy"><h1>{t(h["hero"]["headline"])}</h1><p class="lead">{t(h["hero"]["text"])}</p>
<div class="actions"><a class="btn btn--burgundy" href="{P.request}">{t(h["hero"]["primary"])}</a><a class="btn btn--line" href="{P.to("services.html")}">{t(h["hero"]["secondary"])}</a></div></div>
<div class="hero-tile" data-scene="exit" data-ranges="lift:0:1">{chevrons()}<p class="hero-tag label">{t(descriptor)}</p></div>
</div></section>

<section class="sec brief" data-scene="pass" data-ranges="read:0:1"><div class="wrap">
<h2 class="label">{t(h["brief"]["heading"])}</h2>
{words(h["brief"]["text"])}
<a class="more" href="{P.to("about.html")}">{t(h["brief"]["link"])} {ARROW}</a>
</div></section>

<section class="philo" data-scene="pass" data-ranges="meet:0:1" aria-labelledby="philo-h"><div class="wrap"><div class="philo-tile">
<h2 class="vh" id="philo-h">{t(h["philosophy"]["quote"])}</h2>
<p class="philo-line philo-a" aria-hidden="true">{t(qa)}</p>
<p class="philo-line philo-b" aria-hidden="true">{t(qb)}</p>
<div class="philo-note"><p>{t(h["philosophy"]["text"])}</p><a class="more" href="{P.to("about.html#story")}">{t(h["philosophy"]["link"])} {ARROW}</a></div>
</div></div></section>

<section class="levels-scene" data-scene="pin" data-ranges="l1:.04:.26,l2:.36:.58,l3:.68:.9"><div class="wrap levels-stage">
<div class="levels-head"><h2>{t(h["levels"]["heading"])}</h2><p>{t(h["levels"]["intro"])}</p></div>
<div class="levels-fig">{chevrons()}</div>
<ol class="lv-list">{lv}</ol>
</div></section>

<section class="track-scene" data-scene="pin" data-ranges="slide:.03:.97"><div class="track-stage">
<div class="wrap track-head"><h2>{t(h["areas"]["heading"])}</h2><p>{t(h["areas"]["intro"])}</p></div>
<ol class="track" style="--n:{len(d["groups"])}">{panels}</ol>
<div class="wrap"><div class="track-bar" aria-hidden="true"><span></span></div></div>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(h["why"]["heading"])}</h2>
<dl class="deck-why">{why}</dl>
</div></section>

<section class="sec"><div class="wrap">
<h2 class="sec-title">{t(h["numbers"]["heading"])}</h2>
{base.figures(h["numbers"]["items"])}
</div></section>

<section class="sec sec--tint"><div class="wrap">
<div class="sec-head sec-head--row"><h2>{t(h["work"]["heading"])}</h2><a class="more" href="{P.to("work.html")}">{t(h["work"]["button"])} {ARROW}</a></div>
<ul class="cases cases--3">{cards}</ul>
</div></section>

<section class="sec"><div class="wrap"><h2 class="vh">{t(h["testimonial"]["heading"])}</h2>{base.quote_slot(h["testimonial"]["text"])}</div></section>

{cta_band(P, h["cta"]["headline"], h["cta"]["text"], [(h["cta"]["button"], P.request, "gold")])}'''
    return base.render(P, h["title"], h["description"], body, "home", "page-home")


def services(P):
    d, sv, h = P.d, P.d["services"], P.d["home"]
    by_id = {x["id"]: x for x in d["areas"]}
    level_names = [x["name"] for x in d["levels"]]
    head = "".join(f'<th scope="col">{t(n)}</th>' for n in level_names)
    rows = ""
    for g in d["groups"]:
        rows += f'<tr class="mx-group"><th colspan="4" scope="colgroup">{t(g["name"])}</th></tr>'
        for k in g["areas"]:
            ar = by_id[k]
            cells = "".join(f'<td data-label="{a(level_names[i])}">{t(x["text"])}</td>' for i, x in enumerate(ar["how"]))
            rows += (f'<tr><th scope="row"><a href="{P.to("services/" + ar["slug"] + ".html")}"><span class="mx-n" aria-hidden="true">{k}</span>'
                     f'<span class="mx-name">{t(ar["name"])}</span><span class="mx-go">{t(d["ui"]["viewArea"])} {ARROW}</span></a></th>{cells}</tr>')
    who = "".join(f'<div class="who-row"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in sv["who"]["items"])
    body = f'''{base.page_head(P, d["site"]["nav"]["services"], sv["intro"])}
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(sv["levels"]["heading"])}</h2><p>{t(sv["levels"]["intro"])}</p></div>
{base.levels(P, d["levelsLong"])}
</div></section>

<section class="sec sec--tint"><div class="wrap">
<div class="sec-head"><h2>{t(h["areas"]["heading"])}</h2><p>{t(h["areas"]["intro"])}</p></div>
<table class="matrix"><thead><tr><td></td>{head}</tr></thead><tbody>{rows}</tbody></table>
</div></section>

<section class="sec"><div class="wrap split">
<h2 class="split-h">{t(sv["who"]["heading"])}</h2>
<div><dl class="who">{who}</dl><p class="sectors"><strong>{t(sv["sectors"]["label"])}:</strong> {t(sv["sectors"]["value"])}</p></div>
</div></section>

{cta_band(P, h["cta"]["headline"], h["cta"]["text"])}'''
    return base.render(P, sv["title"], sv["description"], body, "services")


def how(P):
    d, hw = P.d, P.d["how"]
    stages = "".join(f'<li class="stage" data-stage="{i}" style="--i:{i - 1}"><span class="stage-n" aria-hidden="true">{i}</span><div><h3>{t(x["name"])}</h3><p>{t(x["text"])}</p></div></li>'
                     for i, x in enumerate(hw["stages"], 1))
    faq = "".join(f'<details class="faq" name="faq"><summary><span>{t(x["q"])}</span></summary><div class="faq-a"><p>{t(x["a"])}</p></div></details>' for x in hw["faq"])
    body = f'''{base.page_head(P, d["site"]["nav"]["how"], hw["intro"])}
<section class="sec"><div class="wrap split">
<h2 class="split-h">{t(hw["stagesHeading"])}</h2>
<ol class="deck">{stages}</ol>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(hw["faqHeading"])}</h2>
<div class="faqs">{faq}</div>
</div></section>

{cta_band(P, hw["cta"]["text"], None, [(hw["cta"]["button"], P.request, "gold")])}'''
    return base.render(P, hw["title"], hw["description"], body, "how")


base.header = header
base.cta_band = cta_band
base.y_mark = lambda: chevrons("motif")
base.wheel = glyph
base.home = home
base.services = services
base.how = how

if __name__ == "__main__":
    base.main()
