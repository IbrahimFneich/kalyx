#!/usr/bin/env python3
"""Kalyx, fourth look ("3d"): same copy and the same 44 pages as ../website, built around a
three.js scene: the logo's y as a gold sculpture that holds a flower, with a camera that
moves chapter by chapter.

    python3 build.py            build into this folder
    python3 -m http.server 8143 preview at http://localhost:8143

It reuses the generator in ../website/build.py (copy in ../website/content) and replaces
the home and how-we-work pages, the header and the page heads. The scene is in
assets/scene.js; three.js itself is in assets/vendor/three (no network needed).
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "website"))
import build as base  # noqa: E402
from build import ARROW, t  # noqa: E402

base.ROOT = HERE
base.FONTS = "https://fonts.googleapis.com/css2?family=Beiruti:wght@200..900&display=swap"

# What the scene shows in the head of each page (see POSES in assets/scene.js).
HEAD_POSES = {"about.html": "bloom", "services.html": "orbs", "how-we-work.html": "rings",
              "work.html": "orbs", "contact.html": "bud"}
_head = {"pose": None}


def stage(pose=None):
    attr = f' data-pose="{pose}"' if pose else ""
    return f'<canvas data-stage3d{attr}></canvas>'


def page_head(P, *args, **kwargs):
    """The shared page head, with the 3D sculpture where the first look has its outlined y."""
    _head["pose"] = HEAD_POSES.get(P.path, "bloom")
    try:
        return _base_page_head(P, *args, **kwargs)
    finally:
        _head["pose"] = None


def y_mark():
    return f'<div class="head-fig" aria-hidden="true">{stage(_head["pose"])}</div>' if _head["pose"] else ""


def wheel(P, mode="links", current=None, lit=(), cls=""):
    """The eight-sepal wheel. Where it is a control (the Our Work filter, the Services list) it
    becomes a 3D dial (dial() in assets/scene.js); the flat drawing stays inside it as the fallback."""
    flat = _base_wheel(P, mode, current, lit, cls)
    if mode == "glyph" or current:
        return flat
    return (f'<div class="wheel3d"><canvas data-wheel3d aria-hidden="true"></canvas>'
            f'<div class="wheel3d-labels" aria-hidden="true"></div>{flat}</div>')


def header(P, active):
    """The shared header with both logo files; they cross-fade as the page tone changes."""
    one = f'<img src="{P.asset("logo-on-dark.svg")}" alt="" width="121" height="36">'
    both = (f'<img class="logo-dark" src="{P.asset("logo-on-dark.svg")}" alt="" width="121" height="36">'
            f'<img class="logo-light" src="{P.asset("logo-on-light.svg")}" alt="" width="121" height="36">')
    out = _base_header(P, active)
    assert one in out
    return out.replace(one, both)


def render(P, title, desc, body, active, body_class=""):
    """Adds the page tone and loads three.js (import map first) and the scene module."""
    out = _base_render(P, title, desc, body, active, body_class)
    tone = "wine" if body_class == "page-home" else "paper"
    out = out.replace('<body class="', f'<body data-tone="{tone}" class="', 1)
    app = f'<script src="{P.asset("app.js")}" defer></script>'
    assert app in out
    three = (f'<script type="importmap">{{"imports":{{"three":"{P.asset("vendor/three/three.module.js")}"}}}}</script>\n'
             f'<script type="module" src="{P.asset("scene.js")}"></script>\n')
    return out.replace(app, three + app)


def home(P):
    d, h = P.d, P.d["home"]
    qa, qb = h["philosophy"]["quote"].split(". ", 1)
    qa += "."
    descriptor = [x for x in d["site"]["footerBlurb"].split(". ") if x][-2].rstrip(".")
    by_id = {x["id"]: x for x in d["areas"]}
    cases = {c["id"]: c for c in d["cases"]}
    cards = "".join(base.case_card(P, cases[i]) for i in h["work"]["selected"])
    lv = "".join(f'<li class="lv"><span class="lv-n" aria-hidden="true">{i}</span><div><h3>{t(x["name"])}</h3><p>{t(x["text"])}</p></div></li>'
                 for i, x in enumerate(d["levels"], 1))
    groups = ""
    for g in d["groups"]:
        rows = ""
        for k in g["areas"]:
            ar = by_id[k]
            rows += (f'<li><a class="area-link" href="{P.to("services/" + ar["slug"] + ".html")}" data-area="{k}"><span class="area-n" aria-hidden="true">{k}</span>'
                     f'<span class="area-name">{t(ar["name"])}</span><span class="area-short">{t(ar["short"])}</span></a></li>')
        groups += f'<div class="area-group"><h3 class="label">{t(g["name"])}</h3><ul>{rows}</ul></div>'
    why = "".join(f'<div class="why-row"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in h["why"]["items"])

    def chapter(tone, inner, cls=""):
        return f'<section class="ch {cls}" data-tone="{tone}"><div class="wrap"><div class="ch-copy">{inner}</div></div></section>'

    # The order of the chapters is the order of the camera poses in assets/scene.js.
    body = f'''<div class="stage3d" aria-hidden="true">{stage()}</div>
{chapter("wine", f"""<h1>{t(h["hero"]["headline"])}</h1><p class="lead">{t(h["hero"]["text"])}</p>
<div class="actions"><a class="btn btn--gold" href="{P.request}">{t(h["hero"]["primary"])}</a><a class="btn btn--ghost" href="{P.to("services.html")}">{t(h["hero"]["secondary"])}</a></div>
<p class="label ch-tag">{t(descriptor)}</p>""", "ch-hero")}

{chapter("wine", f"""<h2 class="label">{t(h["brief"]["heading"])}</h2><p class="statement">{t(h["brief"]["text"])}</p>
<a class="more" href="{P.to("about.html")}">{t(h["brief"]["link"])} {ARROW}</a>""")}

{chapter("rose", f"""<h2 class="vh">{t(h["philosophy"]["heading"])}</h2>
<p class="quote-line"><span class="quote-a">{t(qa)}</span> <span class="quote-b">{t(qb)}</span></p>
<p class="ch-text">{t(h["philosophy"]["text"])}</p>
<a class="more" href="{P.to("about.html#story")}">{t(h["philosophy"]["link"])} {ARROW}</a>""", "ch-quote")}

{chapter("paper", f"""<h2>{t(h["levels"]["heading"])}</h2><p class="ch-text">{t(h["levels"]["intro"])}</p>
<ol class="lv-list">{lv}</ol>""")}

{chapter("paper", f"""<h2>{t(h["areas"]["heading"])}</h2><p class="ch-text">{t(h["areas"]["intro"])}</p>
<div class="area-groups">{groups}</div>""")}

{chapter("rose", f"""<h2>{t(h["why"]["heading"])}</h2><dl class="why">{why}</dl>""")}

{chapter("paper", f"""<h2>{t(h["numbers"]["heading"])}</h2>{base.figures(h["numbers"]["items"])}""")}

{chapter("paper", f"""<div class="ch-row"><h2>{t(h["work"]["heading"])}</h2><a class="more" href="{P.to("work.html")}">{t(h["work"]["button"])} {ARROW}</a></div>
<ul class="cases">{cards}</ul>
<h2 class="vh">{t(h["testimonial"]["heading"])}</h2>{base.quote_slot(h["testimonial"]["text"])}""")}

{chapter("wine", f"""<h2 class="ch-close">{t(h["cta"]["headline"])}</h2><p class="lead">{t(h["cta"]["text"])}</p>
<div class="actions"><a class="btn btn--gold" href="{P.request}">{t(h["cta"]["button"])}</a></div>""", "ch-end")}'''
    return base.render(P, h["title"], h["description"], body, "home", "page-home")


def how(P):
    d, hw = P.d, P.d["how"]
    stages = "".join(f'<li class="stage" data-stage="{i}"><span class="stage-n" aria-hidden="true">{i}</span><div><h3>{t(x["name"])}</h3><p>{t(x["text"])}</p></div></li>'
                     for i, x in enumerate(hw["stages"], 1))
    faq = "".join(f'<details class="faq" name="faq"><summary><span>{t(x["q"])}</span></summary><div class="faq-a"><p>{t(x["a"])}</p></div></details>' for x in hw["faq"])
    body = f'''{base.page_head(P, d["site"]["nav"]["how"], hw["intro"])}
<section class="sec"><div class="wrap split">
<h2 class="split-h">{t(hw["stagesHeading"])}</h2>
<ol class="rail" data-scene="center">{stages}</ol>
</div></section>

<section class="sec sec--tint"><div class="wrap split">
<h2 class="split-h">{t(hw["faqHeading"])}</h2>
<div class="faqs">{faq}</div>
</div></section>

{base.cta_band(P, hw["cta"]["text"], None, [(hw["cta"]["button"], P.request, "gold")])}'''
    return base.render(P, hw["title"], hw["description"], body, "how")


_base_page_head = base.page_head
_base_header = base.header
_base_render = base.render
_base_wheel = base.wheel
base.wheel = wheel
base.page_head = page_head
base.header = header
base.render = render
base.y_mark = y_mark
base.home = home
base.how = how

if __name__ == "__main__":
    base.main()
