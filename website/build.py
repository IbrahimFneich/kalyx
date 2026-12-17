#!/usr/bin/env python3
"""Builds the Kalyx site (en/ and ar/) from content/en.json and content/ar.json.

    python3 build.py            build every page, list the placeholders still open
    python3 -m http.server 8140 preview at http://localhost:8140

Copy lives only in content/*.json. Text in [square brackets] is a placeholder
for real data: it is drawn as a highlighted slot until it is replaced.
"""
import datetime
import html
import json
import math
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
CONTENT = ROOT / "content"  # a second look (../website-light) builds from this same copy
YEAR = str(datetime.date.today().year)
FONTS = "https://fonts.googleapis.com/css2?family=Alexandria:wght@200..800&display=swap"
SLOT = re.compile(r"\[[^\]]+\]")
open_slots = {}  # placeholder text -> pages it appears on
CUR = {"page": "", "pending": ""}

# The gold "y" of the logo, centred on x=0 with its top at y=0. It is the calyx.
Y_PATH = ("M-207.4 0L-19.5 125.3C-6.5 135.8 6.5 135.8 19.5 125.3L207.4 0V82.5"
          "C207.4 95 201.6 106.3 190.1 116.3L45.75 213.8V375H-45.75V213.8"
          "L-190.1 116.3C-201.6 106.3-207.4 95-207.4 82.5Z")
Y_LONG = Y_PATH.replace("V375H-45.75V213.8", "V3000H-45.75V213.8")  # the stem runs on downwards
SEPAL = "M0-54C36-80 52-132 0-200C-52-132-36-80 0-54Z"
ARROW = ('<svg class="ico ico-arrow" viewBox="0 0 24 24" aria-hidden="true">'
         '<path d="M4 12h15M13 6l6 6-6 6"/></svg>')


# ── text helpers ────────────────────────────────────────────────────────────
def a(s):
    """Attribute-safe text."""
    return html.escape(s, quote=True)


def t(s):
    """Body text. Bracketed placeholders become visible slots and are counted."""
    out, last = [], 0
    for m in SLOT.finditer(s):
        out.append(html.escape(s[last:m.start()], quote=False))
        open_slots.setdefault(m.group(0), set()).add(CUR["page"])
        out.append(f'<span class="slot" title="{a(CUR["pending"])}">{html.escape(m.group(0))}</span>')
        last = m.end()
    out.append(html.escape(s[last:], quote=False))
    return "".join(out)


class Page:
    """One output page: knows its language and how to link from where it sits."""

    def __init__(self, d, path):
        self.d, self.path, self.lang = d, path, d["lang"]
        self.up = "../" * path.count("/")
        self.other = "ar" if self.lang == "en" else "en"

    def to(self, target):
        return self.up + target

    def asset(self, name):
        return f"{self.up}../assets/{name}"

    def alt(self):
        return f"{self.up}../{self.other}/{self.path}"

    @property
    def request(self):
        return self.to("contact.html#request")


# ── drawings ────────────────────────────────────────────────────────────────
def petal(h, w):
    return (f"M0 0C{-w} {-.30 * h:.0f} {-.92 * w:.0f} {-.78 * h:.0f} 0 {-h}"
            f"C{.92 * w:.0f} {-.78 * h:.0f} {w} {-.30 * h:.0f} 0 0Z")


def petals():
    """The bloom: back petals, stamens, front petals. --a is the open angle, --d the delay."""
    def p(angle, h, w, tone, delay):
        return f'<path class="petal {tone}" style="--a:{angle}deg;--d:{delay}" d="{petal(h, w)}"/>'

    back = p(0, 338, 112, "t2", .30) + p(-41, 324, 106, "t3", .14) + p(41, 324, 106, "t3", .14)
    stamens = "".join(
        f'<g class="stamen" style="--a:{ang}deg"><line y2="{-ln}"/><circle cy="{-ln}" r="8"/></g>'
        for ang, ln in ((-24, 222), (-11, 252), (2, 262), (14, 246), (26, 218)))
    front = (p(-73, 292, 98, "t4", 0) + p(73, 292, 98, "t4", 0)
             + p(-35, 226, 98, "t1b", .2) + p(35, 226, 98, "t1b", .2) + p(0, 184, 94, "t1", .36))
    return f'<g class="petals" transform="translate(0 136)">{back}<g class="stamens">{stamens}</g>{front}</g>'


def flower(cls="", label=None):
    """The logo's y as a calyx holding a bud. The stem runs on below the drawing."""
    aria = f'role="img" aria-label="{a(label)}"' if label else 'aria-hidden="true"'
    return (f'<svg class="flower {cls}" viewBox="-330 -240 660 700" {aria} focusable="false">'
            f'{petals()}<path class="calyx" d="{Y_LONG}"/></svg>')


def wheel(P, mode="links", current=None, lit=(), cls=""):
    """The eight service areas as the sepals of a calyx seen from above.
    mode: links (to area pages) | filter (buttons) | glyph (decorative)."""
    d = P.d
    sign = -1 if d["dir"] == "rtl" else 1
    out = []
    for ar in d["areas"]:
        k = ar["id"]
        th = sign * ((k - 1) * 45 + 22.5)
        x, y = 140 * math.sin(math.radians(th)), -140 * math.cos(math.radians(th))
        state = " is-current" if k == current else (" is-lit" if k in lit else "")
        klass = f'sepal g{ar["group"]}{state}'
        shape = f'<g transform="rotate({th})"><path class="sepal-shape" d="{SEPAL}"/></g>'
        num = f'<text x="{x:.1f}" y="{y:.1f}">{k}</text>'
        if mode == "links":
            cur = ' aria-current="page"' if k == current else ""
            out.append(f'<a class="{klass}" href="{P.to("services/" + ar["slug"] + ".html")}" '
                       f'data-area="{k}" style="--i:{k}" aria-label="{a(ar["name"])}"{cur}>{shape}{num}</a>')
        elif mode == "filter":
            out.append(f'<a class="{klass}" href="#cases" role="button" aria-pressed="false" '
                       f'data-filter="{k}" style="--i:{k}" aria-label="{a(ar["name"])}">{shape}{num}</a>')
        else:
            out.append(f'<g class="{klass}">{shape}</g>')
    aria = 'aria-hidden="true"' if mode == "glyph" else f'role="group" aria-label="{a(d["ui"]["wheelAlt"])}"'
    bud = '<g class="wheel-bud"><circle r="42"/><circle r="28" cx="4" cy="-3"/><circle r="13" cx="-2" cy="3"/></g>'
    return (f'<svg class="wheel wheel--{mode} {cls}" viewBox="-212 -212 424 424" {aria} focusable="false">'
            f'{"".join(out)}{bud}</svg>')


def plant(P):
    """How We Work: seed, plan, roots, sprout, stem, calyx, bloom. Each part has a stage --k."""
    leaf_l = "M0 0C-30-4-86-22-104-78C-58-84-14-52 0 0Z"
    leaf_r = "M0 0C30-4 86-22 104-78C58-84 14-52 0 0Z"
    roots = "".join(f'<path pathLength="1" d="{p}"/>' for p in (
        "M210 652V770", "M210 650C208 690 196 720 168 758", "M210 650C214 700 232 724 262 752",
        "M206 646C180 664 150 668 116 700", "M214 646C244 660 276 668 308 706"))
    return f'''<svg class="plant" viewBox="0 0 420 780" role="img" aria-label="{a(P.d["ui"]["plantAlt"])}" focusable="false">
<rect class="soil" x="-2000" y="600" width="4420" height="600"/>
<line class="ground" x1="-2000" y1="600" x2="2420" y2="600"/>
<g class="gp gp-plan" style="--k:1"><path transform="translate(210 150) scale(.42)" d="{Y_PATH.replace("V375H-45.75V213.8", "V1071H-45.75V213.8")}"/></g>
<g class="gp gp-root" style="--k:2">{roots}</g>
<ellipse class="gp gp-seed" style="--k:0" cx="210" cy="634" rx="17" ry="23"/>
<g class="gp" style="--k:3"><g transform="translate(190.8 520) scale(.55)"><path class="leaf leaf-l" style="--at:.55" d="{leaf_l}"/></g><g transform="translate(229.2 520) scale(.55)"><path class="leaf leaf-r" style="--at:.7" d="{leaf_r}"/></g></g>
<g class="gp" style="--k:4"><g transform="translate(190.8 440)"><path class="leaf leaf-l" style="--at:.3" d="{leaf_l}"/></g><g transform="translate(229.2 378)"><path class="leaf leaf-r" style="--at:.6" d="{leaf_r}"/></g></g>
<g transform="translate(210 150) scale(.42)">{petals()}<path class="gp-calyx" d="{Y_PATH.replace("V375H-45.75V213.8", "V1110H-45.75V213.8")}"/></g>
</svg>'''


def y_mark():
    return f'<svg class="y-mark" viewBox="-215 -8 430 2400" aria-hidden="true" focusable="false"><path d="{Y_LONG}"/></svg>'


# ── shared page parts ───────────────────────────────────────────────────────
def header(P, active):
    s, nav = P.d["site"], P.d["site"]["nav"]
    links = [("home", "index.html"), ("about", "about.html"), ("services", "services.html"),
             ("how", "how-we-work.html"), ("work", "work.html"), ("contact", "contact.html")]
    items = "".join(
        f'<li><a class="nav-link" href="{P.to(h)}"{" aria-current=\"page\"" if k == active else ""}>{t(nav[k])}</a></li>'
        for k, h in links)
    return f'''<a class="skip" href="#main">{t(P.d["ui"]["skip"])}</a>
<header class="site-head on-dark" data-head>
<div class="wrap head-row">
<a class="brand" href="{P.to("index.html")}" aria-label="{a(s["name"])}"><img src="{P.asset("logo-on-dark.svg")}" alt="" width="121" height="36"></a>
<button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" data-menu><span class="menu-lines" aria-hidden="true"></span><span class="vh" data-open="{a(P.d["ui"]["menu"])}" data-close="{a(P.d["ui"]["close"])}">{t(P.d["ui"]["menu"])}</span></button>
<nav class="nav" id="nav" aria-label="{a(P.d["ui"]["menu"])}">
<ul>{items}</ul>
<a class="lang" href="{P.alt()}" lang="{P.other}" hreflang="{P.other}">{t(s["langSwitch"])}</a>
<a class="btn btn--gold nav-cta" href="{P.request}">{t(s["cta"])}</a>
</nav>
</div>
</header>'''


def footer(P):
    s, nav, det = P.d["site"], P.d["site"]["nav"], P.d["contact"]["details"]
    links = [("home", "index.html"), ("about", "about.html"), ("services", "services.html"),
             ("how", "how-we-work.html"), ("work", "work.html"), ("contact", "contact.html")]
    items = "".join(f'<li><a href="{P.to(h)}">{t(nav[k])}</a></li>' for k, h in links)
    contact = "".join(f'<li><span class="vh">{t(det[i]["label"])}: </span>{t(det[i]["value"])}</li>' for i in (1, 3, 0))
    copy = s["copyright"].replace("[year]", YEAR).replace("[السنة]", YEAR)
    return f'''<footer class="site-foot on-dark">
<div class="wrap foot-grid">
<div class="foot-brand"><img src="{P.asset("logo-on-dark.svg")}" alt="{a(s["name"])}" width="161" height="48"><p>{t(s["footerBlurb"])}</p></div>
<nav aria-label="{a(nav["home"])}"><ul class="foot-nav">{items}</ul></nav>
<div><h2 class="label">{t(P.d["contact"]["detailsHeading"])}</h2><ul class="foot-contact">{contact}</ul></div>
</div>
<div class="wrap"><div class="foot-base"><p>{t(copy)}</p><a class="lang" href="{P.alt()}" lang="{P.other}" hreflang="{P.other}">{t(s["langSwitch"])}</a></div></div>
</footer>'''


def render(P, title, desc, body, active, body_class=""):
    d = P.d
    return f'''<!doctype html>
<html lang="{P.lang}" dir="{d["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{a(title)}</title>
<meta name="description" content="{a(desc)}">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#6B1E33">
<link rel="alternate" hreflang="{P.other}" href="{P.alt()}">
<link rel="icon" href="{P.asset("favicon.svg")}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{P.asset("styles.css")}">
<script>document.documentElement.classList.add("js");try{{localStorage.setItem("kalyx-lang","{P.lang}")}}catch(e){{}}if(!matchMedia("(prefers-reduced-motion: reduce)").matches)document.documentElement.classList.add("fx")</script>
</head>
<body class="{body_class}">
{header(P, active)}
<main id="main">
{body}
</main>
{footer(P)}
<script src="{P.asset("app.js")}" defer></script>
</body>
</html>
'''


def page_head(P, h1, lead=None, crumbs=None, extra="", aside=""):
    crumb = ""
    if crumbs:
        crumb = '<nav class="crumbs" aria-label="Breadcrumb">' + " <span aria-hidden=\"true\">/</span> ".join(
            f'<a href="{P.to(h)}">{t(n)}</a>' if h else f"<span>{t(n)}</span>" for n, h in crumbs) + "</nav>"
    lead_html = f'<p class="lead">{t(lead)}</p>' if lead else ""
    side = f'<div class="head-aside">{aside}</div>' if aside else y_mark()
    return f'''<section class="page-head on-dark{" has-aside" if aside else ""}">
<div class="wrap head-grid"><div class="head-copy">{crumb}<h1>{t(h1)}</h1>{lead_html}{extra}</div>{side}</div>
</section>'''


def levels(P, items):
    rows = "".join(f'<li class="level"><span class="level-n" aria-hidden="true">{i}</span><h3>{t(x["name"])}</h3><p>{t(x["text"])}</p></li>'
                   for i, x in enumerate(items, 1))
    return f'<ol class="levels">{rows}</ol>'


def areas_block(P, current=None):
    d, by_id = P.d, {x["id"]: x for x in P.d["areas"]}
    groups = ""
    for g in d["groups"]:
        rows = ""
        for k in g["areas"]:
            ar = by_id[k]
            cur = ' aria-current="page"' if k == current else ""
            rows += (f'<li><a class="area-link" href="{P.to("services/" + ar["slug"] + ".html")}" data-area="{k}"{cur}>'
                     f'<span class="area-n" aria-hidden="true">{k}</span><span class="area-name">{t(ar["name"])}</span>'
                     f'<span class="area-short">{t(ar["short"])}</span></a></li>')
        groups += f'<div class="area-group"><h3 class="label">{t(g["name"])}</h3><ul>{rows}</ul></div>'
    return f'<div class="areas" data-areas data-scene="enter" data-ranges="open:0:1"><div class="wheel-wrap">{wheel(P, "links", current)}</div><div class="area-groups">{groups}</div></div>'


def level_dots(P, case):
    names = [x["name"] for x in P.d["levels"]]
    dots = "".join(f'<span class="dot{" on" if i in case["levels"] else ""}" title="{a(n)}"></span>' for i, n in enumerate(names, 1))
    return f'<span class="case-levels"><span class="dots" aria-hidden="true">{dots}</span>{t(case["levelsText"])}</span>'


def case_card(P, c, tag="h3"):
    return f'''<li class="case" data-case-areas="{" ".join(map(str, c["areas"]))}">
<a class="case-link" href="{P.to("work/" + c["slug"] + ".html")}">
{wheel(P, "glyph", lit=c["areas"])}
<{tag}>{t(c["name"])}</{tag}>
<p class="case-areas">{t(c["areasText"])}</p>
<p class="case-result">{t(c["resultLine"])}</p>
{level_dots(P, c)}
<span class="more">{t(P.d["ui"]["viewCase"])} {ARROW}</span>
</a></li>'''


def cta_band(P, headline, text=None, buttons=None):
    buttons = buttons or [(P.d["site"]["cta"], P.request, "gold")]
    btns = "".join(f'<a class="btn btn--{style}" href="{h}">{t(label)}</a>' for label, h, style in buttons)
    body = f'<p class="lead">{t(text)}</p>' if text else ""
    return f'''<section class="cta on-dark"><div class="wrap cta-row"><h2>{t(headline)}</h2>{body}<div class="actions">{btns}</div></div>{y_mark()}</section>'''


def figures(items):
    return '<dl class="figures">' + "".join(
        f'<div class="fig"><dt>{t(x["label"])}</dt><dd>{t(x["value"])}</dd></div>' for x in items) + "</dl>"


def quote_slot(text):
    m = re.match(r'^["“](.*)["”]\s*-\s*(.*)$', text)
    body, who = (m.group(1), m.group(2)) if m else (text, "")
    return f'<figure class="quote"><blockquote><p>{t(body)}</p></blockquote><figcaption>{t(who)}</figcaption></figure>'


# ── pages ───────────────────────────────────────────────────────────────────
def home(P):
    d, h = P.d, P.d["home"]
    qa, qb = h["philosophy"]["quote"].split(". ", 1)
    qa += "."
    descriptor = [x for x in d["site"]["footerBlurb"].split(". ") if x][-2].rstrip(".")
    cases = {c["id"]: c for c in d["cases"]}
    cards = "".join(case_card(P, cases[i]) for i in h["work"]["selected"])
    why = "".join(f'<div class="why-row"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in h["why"]["items"])
    body = f'''<section class="hero on-dark" data-scene="exit" data-ranges="tease:0:1">
<div class="wrap hero-grid">
<div class="hero-copy"><h1>{t(h["hero"]["headline"])}</h1><p class="lead">{t(h["hero"]["text"])}</p>
<div class="actions"><a class="btn btn--gold" href="{P.request}">{t(h["hero"]["primary"])}</a><a class="btn btn--ghost" href="{P.to("services.html")}">{t(h["hero"]["secondary"])}</a></div></div>
<div class="hero-fig">{flower()}</div>
</div>
<p class="wrap hero-foot"><span class="label">{t(descriptor)}</span></p>
</section>

<section class="sec brief"><div class="wrap split">
<h2 class="split-h">{t(h["brief"]["heading"])}</h2>
<div><p class="statement">{t(h["brief"]["text"])}</p><a class="more" href="{P.to("about.html")}">{t(h["brief"]["link"])} {ARROW}</a></div>
</div></section>

<section class="bloom on-dark" data-scene="pin" data-ranges="a:0:.07,bloom:.07:.5,recede:.56:.74,b:.56:.72,end:.78:.92" aria-labelledby="bloom-h">
<h2 class="vh" id="bloom-h">{t(h["philosophy"]["quote"])}</h2>
<div class="bloom-stage">
<p class="bloom-line bloom-a" aria-hidden="true">{t(qa)}</p>
<div class="bloom-fig">{flower(label=d["ui"]["bloomAlt"])}</div>
<p class="bloom-line bloom-b" aria-hidden="true">{t(qb)}</p>
<div class="bloom-note"><p>{t(h["philosophy"]["text"])}</p><a class="more" href="{P.to("about.html#story")}">{t(h["philosophy"]["link"])} {ARROW}</a></div>
</div>
</section>

<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(h["levels"]["heading"])}</h2><p>{t(h["levels"]["intro"])}</p></div>
{levels(P, d["levels"])}
</div></section>

<section class="sec sec--tint"><div class="wrap">
<div class="sec-head"><h2>{t(h["areas"]["heading"])}</h2><p>{t(h["areas"]["intro"])}</p></div>
{areas_block(P)}
</div></section>

<section class="sec sec--deep on-dark"><div class="wrap split">
<h2 class="split-h">{t(h["why"]["heading"])}</h2>
<dl class="why">{why}</dl>
</div></section>

<section class="sec"><div class="wrap">
<h2 class="sec-title">{t(h["numbers"]["heading"])}</h2>
{figures(h["numbers"]["items"])}
</div></section>

<section class="sec sec--tint"><div class="wrap">
<div class="sec-head sec-head--row"><h2>{t(h["work"]["heading"])}</h2><a class="more" href="{P.to("work.html")}">{t(h["work"]["button"])} {ARROW}</a></div>
<ul class="cases cases--3">{cards}</ul>
</div></section>

<section class="sec"><div class="wrap"><h2 class="vh">{t(h["testimonial"]["heading"])}</h2>{quote_slot(h["testimonial"]["text"])}</div></section>

{cta_band(P, h["cta"]["headline"], h["cta"]["text"], [(h["cta"]["button"], P.request, "gold")])}'''
    return render(P, h["title"], h["description"], body, "home", "page-home")


def about(P):
    d, ab = P.d, P.d["about"]
    side = -1 if d["dir"] == "rtl" else 1
    m = d["ui"]["meanings"]

    def call(x1, y1, x2, y2, label, right):
        anchor = "start" if (right and side == 1) or (not right and side == -1) else "end"
        tx = x2 + (14 if right else -14)
        return (f'<path class="lead-line" d="M{x1} {y1}L{x2} {y2}"/><circle class="lead-dot" cx="{x1}" cy="{y1}" r="6"/>'
                f'<text x="{tx}" y="{y2}" text-anchor="{anchor}">{html.escape(label)}</text>')

    diagram = (f'<svg class="anatomy" viewBox="-420 -260 840 760" role="img" aria-label="{a(d["ui"]["bloomAlt"])}" focusable="false">'
               f'{petals()}<path class="calyx" d="{Y_LONG}"/>'
               f'{call(-18, -40, -250, -150, m[1], False)}{call(150, 70, 268, 10, m[0], True)}{call(0, 330, -250, 330, m[2], False)}</svg>')
    story = "".join(f"<p>{t(x)}</p>" for x in ab["story"]["paragraphs"])
    v = ab["vmv"]
    values = "".join(f'<div class="value"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in v["values"])
    specs = "".join(f"<li>{t(x)}</li>" for x in ab["team"]["specs"])
    body = f'''{page_head(P, ab["heading"], ab["paragraphs"][0])}
<section class="sec"><div class="wrap"><p class="statement statement--wide">{t(ab["paragraphs"][1])}</p></div></section>

<section class="sec sec--tint" id="story"><div class="wrap story">
<figure class="panel story-fig">{diagram}</figure>
<div class="story-copy"><h2>{t(ab["story"]["heading"])}</h2>{story}<p class="pull">{t(ab["story"]["quote"])}</p></div>
</div></section>

<section class="sec"><div class="wrap">
<h2 class="sec-title">{t(v["heading"])}</h2>
<div class="vm"><div><h3 class="label">{t(v["visionLabel"])}</h3><p class="statement">{t(v["vision"])}</p></div><div><h3 class="label">{t(v["missionLabel"])}</h3><p class="statement">{t(v["mission"])}</p></div></div>
<h3 class="label values-label">{t(v["valuesLabel"])}</h3>
<dl class="values">{values}</dl>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(ab["team"]["heading"])}</h2>
<div><p class="statement">{t(ab["team"]["text"])}</p>
<h3 class="label team-label">{t(ab["team"]["specLabel"])}</h3><ul class="ticks ticks--2">{specs}</ul>
<h3 class="label team-label">{t(ab["team"]["numbersLabel"])}</h3>{figures(ab["team"]["numbers"])}</div>
</div></section>

{cta_band(P, ab["cta"]["text"], None, [(ab["cta"]["primary"], P.to("services.html"), "gold"), (ab["cta"]["secondary"], P.request, "ghost")])}'''
    return render(P, ab["title"], ab["description"], body, "about")


def services(P):
    d, sv, h = P.d, P.d["services"], P.d["home"]
    who = "".join(f'<div class="who-row"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in sv["who"]["items"])
    body = f'''{page_head(P, d["site"]["nav"]["services"], sv["intro"])}
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>{t(sv["levels"]["heading"])}</h2><p>{t(sv["levels"]["intro"])}</p></div>
{levels(P, d["levelsLong"])}
</div></section>

<section class="sec sec--tint"><div class="wrap">
<div class="sec-head"><h2>{t(h["areas"]["heading"])}</h2><p>{t(h["areas"]["intro"])}</p></div>
{areas_block(P)}
</div></section>

<section class="sec"><div class="wrap split">
<h2 class="split-h">{t(sv["who"]["heading"])}</h2>
<div><dl class="who">{who}</dl><p class="sectors"><strong>{t(sv["sectors"]["label"])}:</strong> {t(sv["sectors"]["value"])}</p></div>
</div></section>

{cta_band(P, h["cta"]["headline"], h["cta"]["text"])}'''
    return render(P, sv["title"], sv["description"], body, "services")


def area(P, ar):
    d = P.d
    group = d["groups"][ar["group"] - 1]["name"]
    prev_a, next_a = d["areas"][ar["id"] - 2], d["areas"][ar["id"] % 8]
    when = "".join(f"<li>{t(x)}</li>" for x in ar["when"])
    what = "".join(f"<li>{t(x)}</li>" for x in ar["what"])
    how = "".join(f'<div class="how-row"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in ar["how"])
    note = f'<p class="note">{t(ar["note"])}</p>' if ar["note"] else ""
    crumbs = [(d["site"]["nav"]["services"], "services.html"), (group, None)]
    body = f'''{page_head(P, ar["name"], ar["intro"], crumbs, aside=wheel(P, "links", ar["id"]))}
<section class="sec"><div class="wrap">
<h2 class="sec-title">{t(ar["whenLabel"])}</h2>
<ul class="signs">{when}</ul>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(ar["whatLabel"])}</h2>
<ul class="ticks ticks--big">{what}</ul>
</div></section>

<section class="sec"><div class="wrap split">
<h2 class="split-h">{t(ar["howLabel"])}</h2>
<div><dl class="how">{how}</dl>{note}</div>
</div></section>

{cta_band(P, d["areaCta"]["text"], None, [(d["areaCta"]["button"], P.request, "gold")])}
<nav class="pager" aria-label="{a(d["home"]["areas"]["heading"])}"><div class="wrap pager-row">
<a class="pager-link" href="{P.to("services/" + prev_a["slug"] + ".html")}"><span class="label">{t(d["ui"]["prevArea"])}</span><span class="pager-name">{t(prev_a["name"])}</span></a>
<a class="pager-link pager-next" href="{P.to("services/" + next_a["slug"] + ".html")}"><span class="label">{t(d["ui"]["nextArea"])}</span><span class="pager-name">{t(next_a["name"])}</span></a>
</div></nav>'''
    return render(P, ar["name"] + d["site"]["titleSuffix"], ar["intro"], body, "services")


def how(P):
    d, hw = P.d, P.d["how"]
    stages = "".join(f'<li class="stage" data-stage="{i}"><span class="stage-n" aria-hidden="true">{i}</span><div><h3>{t(x["name"])}</h3><p>{t(x["text"])}</p></div></li>'
                     for i, x in enumerate(hw["stages"], 1))
    faq = "".join(f'<details class="faq" name="faq"><summary><span>{t(x["q"])}</span></summary><div class="faq-a"><p>{t(x["a"])}</p></div></details>' for x in hw["faq"])
    body = f'''{page_head(P, d["site"]["nav"]["how"], hw["intro"])}
<section class="sec"><div class="wrap">
<h2 class="sec-title">{t(hw["stagesHeading"])}</h2>
<div class="grow" data-scene="center">
<figure class="panel grow-fig">{plant(P)}<figcaption class="grow-count label" data-count="{a(d["ui"]["stageOf"])}" aria-hidden="true"></figcaption></figure>
<ol class="grow-list" data-scene-track>{stages}</ol>
</div>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(hw["faqHeading"])}</h2>
<div class="faqs">{faq}</div>
</div></section>

{cta_band(P, hw["cta"]["text"], None, [(hw["cta"]["button"], P.request, "gold")])}'''
    return render(P, hw["title"], hw["description"], body, "how")


def work(P):
    d, wk = P.d, P.d["work"]
    cards = "".join(case_card(P, c, "h2") for c in d["cases"])
    names = "".join(f'<li><button type="button" class="chip" data-filter="{x["id"]}" aria-pressed="false"><span aria-hidden="true">{x["id"]}</span> {t(x["name"])}</button></li>' for x in d["areas"])
    body = f'''{page_head(P, d["site"]["nav"]["work"], wk["intro"])}
<section class="sec"><div class="wrap work" data-filterable>
<aside class="work-filter" aria-label="{a(d["ui"]["filter"])}">
{wheel(P, "filter")}
<ul class="chips"><li><button type="button" class="chip chip--all" data-filter="all" aria-pressed="true">{t(d["ui"]["all"])}</button></li>{names}</ul>
</aside>
<div><ul class="cases cases--2" id="cases">{cards}</ul><p class="empty" hidden>{t(d["ui"]["noCases"])}</p></div>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(wk["clients"]["heading"])}</h2>
<p class="statement">{t(wk["clients"]["value"])}</p>
</div></section>

{cta_band(P, wk["cta"]["text"], None, [(wk["cta"]["button"], P.request, "gold")])}'''
    return render(P, wk["title"], wk["description"], body, "work")


def case(P, c):
    d, lab = P.d, P.d["caseLabels"]
    prev_c, next_c = d["cases"][c["id"] - 2], d["cases"][c["id"] % 8]
    crumbs = [(d["site"]["nav"]["work"], "work.html")]
    extra = f'<p class="head-meta">{t(c["areasText"])}</p>'
    body = f'''{page_head(P, c["name"], None, crumbs, extra, aside=wheel(P, "glyph", lit=c["areas"]))}
<section class="sec"><div class="wrap">
<dl class="case-facts">
<div class="fact"><dt>{t(lab["client"])}</dt><dd>{t(c["client"])}</dd></div>
<div class="fact"><dt>{t(lab["challenge"])}</dt><dd class="statement">{t(c["challenge"])}</dd></div>
<div class="fact"><dt>{t(lab["delivered"])}</dt><dd>{t(c["delivered"])}</dd></div>
<div class="fact"><dt>{t(lab["levels"])}</dt><dd>{level_dots(P, c)}</dd></div>
<div class="fact fact--result"><dt>{t(lab["result"])}</dt><dd class="statement">{t(c["result"])}</dd></div>
</dl>
</div></section>

<section class="sec sec--tint"><div class="wrap"><h2 class="vh">{t(lab["testimonial"])}</h2>{quote_slot(c["testimonial"])}</div></section>

{cta_band(P, d["work"]["cta"]["text"], None, [(d["work"]["cta"]["button"], P.request, "gold")])}
<nav class="pager" aria-label="{a(d["site"]["nav"]["work"])}"><div class="wrap pager-row">
<a class="pager-link" href="{P.to("work/" + prev_c["slug"] + ".html")}"><span class="label">{t(d["ui"]["prevCase"])}</span><span class="pager-name">{t(prev_c["name"])}</span></a>
<a class="pager-link pager-next" href="{P.to("work/" + next_c["slug"] + ".html")}"><span class="label">{t(d["ui"]["nextCase"])}</span><span class="pager-name">{t(next_c["name"])}</span></a>
</div></nav>'''
    return render(P, c["name"] + d["site"]["titleSuffix"], c["challenge"], body, "work")


def contact(P):
    d, ct, ui = P.d, P.d["contact"], P.d["ui"]
    f, fl = ct["form"], ct["form"]["fields"]

    def field(name, kind, required, auto="", options=None):
        opt = "" if required else f' <span class="opt">{t(ui["optional"])}</span>'
        req = f' required aria-required="true" data-msg="{a(ui["errors"][name])}"' if required else ""
        ac = f' autocomplete="{auto}"' if auto else ""
        if kind == "select":
            choices = "".join(f"<option>{t(o)}</option>" for o in options)
            ctrl = f'<select id="f-{name}" name="{name}"{req}><option value="">{t(ui["select"])}</option>{choices}</select>'
        elif kind == "textarea":
            ctrl = f'<textarea id="f-{name}" name="{name}" rows="5"{req}></textarea>'
        else:
            ctrl = f'<input id="f-{name}" name="{name}" type="{kind}"{ac}{req}>'
        wide = " field--wide" if kind == "textarea" else ""
        return (f'<div class="field{wide}"><label for="f-{name}">{t(fl[name])}{opt}</label>{ctrl}'
                f'<p class="err" id="e-{name}"></p></div>')

    area_opts = [x["name"] for x in d["areas"]] + [f["notSure"]]
    level_opts = [x["name"] for x in d["levels"]] + [f["notSure"]]
    fields = (field("name", "text", True, "name") + field("company", "text", False, "organization")
              + field("email", "email", True, "email") + field("phone", "tel", True, "tel")
              + field("area", "select", True, options=area_opts) + field("level", "select", False, options=level_opts)
              + field("needs", "textarea", True))
    details = "".join(f'<div class="detail"><dt>{t(x["label"])}</dt><dd>{t(x["value"])}</dd></div>' for x in ct["details"])
    body = f'''{page_head(P, d["site"]["nav"]["contact"], ct["intro"], extra=f'<p class="head-meta">{t(ct["response"])}</p>')}
<section class="sec"><div class="wrap contact">
<form class="form" id="request" method="post" action="{a(d["site"]["formEndpoint"])}" data-endpoint="{a(d["site"]["formEndpoint"])}" data-err-email="{a(ui["errEmail"])}" data-err-phone="{a(ui["errPhone"])}">
<h2>{t(f["heading"])}</h2>
<div class="fields">{fields}</div>
<div class="form-foot"><button class="btn btn--burgundy" type="submit" data-sending="{a(ui["sending"])}">{t(f["submit"])}</button><p class="privacy">{t(f["privacy"])}</p></div>
<div class="form-status" role="status" aria-live="polite" tabindex="-1"></div>
<template data-msg="ok"><p class="msg msg--ok">{t(f["confirm"])}</p></template>
<template data-msg="preview"><p class="msg msg--ok">{t(f["confirm"])}</p><p class="msg-note">{t(ui["preview"])}</p></template>
<template data-msg="fail"><p class="msg msg--fail">{t(f["error"])}</p></template>
</form>
<aside class="details"><h2>{t(ct["detailsHeading"])}</h2><dl>{details}</dl></aside>
</div></section>'''
    return render(P, ct["title"], ct["description"], body, "contact")


def not_found(data):
    blocks = ""
    for lang in ("en", "ar"):
        d = data[lang]
        CUR.update(page="404.html", pending=d["ui"]["pending"])
        blocks += (f'<div lang="{lang}" dir="{d["dir"]}"><h1>{t(d["ui"]["notFoundTitle"])}</h1><p>{t(d["site"]["notFound"])}</p>'
                   f'<p class="actions"><a class="btn btn--gold" href="/{lang}/index.html">{t(d["ui"]["goHome"])}</a>'
                   f'<a class="btn btn--ghost" href="/{lang}/contact.html">{t(d["site"]["nav"]["contact"])}</a></p></div>')
    return f'''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | Kalyx</title><meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{FONTS}"><link rel="stylesheet" href="/assets/styles.css"></head>
<body class="lost on-dark"><main class="lost-main"><a href="/"><img src="/assets/logo-on-dark.svg" alt="Kalyx" width="161" height="48"></a>{blocks}</main></body>
</html>
'''


GATE = '''<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Kalyx</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>var l;try{l=localStorage.getItem("kalyx-lang")}catch(e){}if(!l)l=/^ar/i.test(navigator.language||"")?"ar":"en";location.replace(l+"/index.html")</script>
<noscript><meta http-equiv="refresh" content="0; url=en/index.html"></noscript></head>
<body><p><a href="en/index.html">English</a> · <a href="ar/index.html" lang="ar">العربية</a></p></body>
</html>
'''


def main():
    data = {lang: json.loads((CONTENT / f"{lang}.json").read_text(encoding="utf-8")) for lang in ("en", "ar")}
    count = 0
    for lang, d in data.items():
        out = ROOT / lang
        if out.exists():
            shutil.rmtree(out)
        pages = [("index.html", home, None), ("about.html", about, None), ("services.html", services, None),
                 ("how-we-work.html", how, None), ("work.html", work, None), ("contact.html", contact, None)]
        pages += [(f'services/{x["slug"]}.html', area, x) for x in d["areas"]]
        pages += [(f'work/{x["slug"]}.html', case, x) for x in d["cases"]]
        for path, fn, arg in pages:
            CUR.update(page=f"{lang}/{path}", pending=d["ui"]["pending"])
            P = Page(d, path)
            target = out / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(fn(P, arg) if arg else fn(P), encoding="utf-8")
            count += 1
    (ROOT / "404.html").write_text(not_found(data), encoding="utf-8")
    (ROOT / "index.html").write_text(GATE, encoding="utf-8")
    print(f"built {count} pages + index.html + 404.html")
    print(f"{len(open_slots)} placeholders still open (replace them in content/*.json):")
    for slot in sorted(open_slots, key=lambda s: (-len(open_slots[s]), s)):
        print(f"  {slot}  ({len(open_slots[slot])} pages)")


if __name__ == "__main__":
    main()
