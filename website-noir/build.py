#!/usr/bin/env python3
"""Kalyx, third look: same copy and the same 44 pages as ../website, a paper-and-ink design
built around a field of dots that regroups into a new figure for each chapter.
(The folder is still called website-noir from its first, near-black inking.)

    python3 build.py            build into this folder
    python3 -m http.server 8142 preview at http://localhost:8142

It reuses the generator in ../website/build.py (copy in ../website/content) and replaces
the home and how-we-work pages and the page heads. Other pages keep their structure and
get this folder's stylesheet. The dot field itself is in assets/app.js.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "website"))
import build as base  # noqa: E402
from build import ARROW, t  # noqa: E402

base.ROOT = HERE
base.FONTS = ("https://fonts.googleapis.com/css2?family=Noto+Naskh+Arabic:wght@400..700"
              "&family=Noto+Serif+Display:wght@300..600&family=Readex+Pro:wght@300..600&display=swap")

# Which figure the dots form in the head of each page.
HEAD_FORMS = {"about.html": "bloom", "services.html": "eight", "how-we-work.html": "seven",
              "work.html": "grid", "contact.html": "meet"}
_head = {"form": None}


def field(form=None):
    attr = f' data-form="{form}"' if form else ""
    return f'<canvas data-field{attr}></canvas>'


def page_head(P, *args, **kwargs):
    """The shared page head, with the dot field where the first look has its outlined y."""
    _head["form"] = HEAD_FORMS.get(P.path, "scatter")
    try:
        return _base_page_head(P, *args, **kwargs)
    finally:
        _head["form"] = None


def y_mark():
    return f'<div class="head-fig" aria-hidden="true">{field(_head["form"])}</div>' if _head["form"] else ""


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
            rows += (f'<li><a class="area-link" href="{P.to("services/" + ar["slug"] + ".html")}"><span class="area-n" aria-hidden="true">{k}</span>'
                     f'<span class="area-name">{t(ar["name"])}</span><span class="area-short">{t(ar["short"])}</span></a></li>')
        groups += f'<div class="area-group"><h3 class="label">{t(g["name"])}</h3><ul>{rows}</ul></div>'
    why = "".join(f'<div class="why-row"><dt>{t(x["name"])}</dt><dd>{t(x["text"])}</dd></div>' for x in h["why"]["items"])

    def chapter(form, inner, cls=""):
        return f'<section class="ch {cls}" data-form="{form}"><div class="wrap"><div class="ch-copy">{inner}</div></div></section>'

    body = f'''<div class="field-wrap" aria-hidden="true">{field()}</div>
{chapter("y", f"""<h1>{t(h["hero"]["headline"])}</h1><p class="lead">{t(h["hero"]["text"])}</p>
<div class="actions"><a class="btn btn--gold" href="{P.request}">{t(h["hero"]["primary"])}</a><a class="btn btn--ghost" href="{P.to("services.html")}">{t(h["hero"]["secondary"])}</a></div>
<p class="label ch-tag">{t(descriptor)}</p>""", "ch-hero")}

{chapter("bud", f"""<h2 class="label">{t(h["brief"]["heading"])}</h2><p class="statement">{t(h["brief"]["text"])}</p>
<a class="more" href="{P.to("about.html")}">{t(h["brief"]["link"])} {ARROW}</a>""")}

{chapter("bloom", f"""<h2 class="vh">{t(h["philosophy"]["heading"])}</h2>
<p class="quote-line"><span class="quote-a">{t(qa)}</span> <span class="quote-b">{t(qb)}</span></p>
<p class="ch-text">{t(h["philosophy"]["text"])}</p>
<a class="more" href="{P.to("about.html#story")}">{t(h["philosophy"]["link"])} {ARROW}</a>""", "ch-quote")}

{chapter("three", f"""<h2>{t(h["levels"]["heading"])}</h2><p class="ch-text">{t(h["levels"]["intro"])}</p>
<ol class="lv-list">{lv}</ol>""")}

{chapter("eight", f"""<h2>{t(h["areas"]["heading"])}</h2><p class="ch-text">{t(h["areas"]["intro"])}</p>
<div class="area-groups">{groups}</div>""")}

{chapter("grid", f"""<h2>{t(h["why"]["heading"])}</h2><dl class="why">{why}</dl>""")}

{chapter("bars", f"""<h2>{t(h["numbers"]["heading"])}</h2>{base.figures(h["numbers"]["items"])}""")}

{chapter("scatter", f"""<div class="ch-row"><h2>{t(h["work"]["heading"])}</h2><a class="more" href="{P.to("work.html")}">{t(h["work"]["button"])} {ARROW}</a></div>
<ul class="cases">{cards}</ul>
<h2 class="vh">{t(h["testimonial"]["heading"])}</h2>{base.quote_slot(h["testimonial"]["text"])}""")}

{chapter("meet", f"""<h2 class="ch-close">{t(h["cta"]["headline"])}</h2><p class="lead">{t(h["cta"]["text"])}</p>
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


def header(P, active):
    """The shared header with both logo files; the stylesheet shows the one that suits the palette."""
    one = f'<img src="{P.asset("logo-on-dark.svg")}" alt="" width="121" height="36">'
    both = (f'<img class="logo-dark" src="{P.asset("logo-on-dark.svg")}" alt="" width="121" height="36">'
            f'<img class="logo-light" src="{P.asset("logo-on-light.svg")}" alt="" width="121" height="36">')
    out = _base_header(P, active)
    assert one in out
    return out.replace(one, both)


# Lets ?palette=wine or ?palette=rose preview another inking before the first paint.
PALETTE = ('<script>try{var p=new URLSearchParams(location.search).get("palette")||sessionStorage.getItem("kalyx-palette");'
           'if(p){document.documentElement.dataset.palette=p;sessionStorage.setItem("kalyx-palette",p)}}catch(e){}</script>')


def render(P, *args, **kwargs):
    return _base_render(P, *args, **kwargs).replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + PALETTE, 1)


_base_page_head = base.page_head
_base_header = base.header
_base_render = base.render
base.header = header
base.render = render
base.page_head = page_head
base.y_mark = y_mark
base.home = home
base.how = how

if __name__ == "__main__":
    base.main()
