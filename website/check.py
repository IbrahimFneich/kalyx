#!/usr/bin/env python3
"""Checks the built site: python3 check.py [folder] (after python3 build.py).
Every link and file reference resolves, every page exists in both languages,
every page has one h1, a title and a description, and no placeholder escaped its slot."""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent
pages = sorted(p for lang in ("en", "ar") for p in (ROOT / lang).rglob("*.html"))
problems = []

for page in pages:
    src = page.read_text(encoding="utf-8")
    rel = page.relative_to(ROOT)
    lang = rel.parts[0]
    twin = ROOT / ("ar" if lang == "en" else "en") / pathlib.Path(*rel.parts[1:])
    if not twin.exists():
        problems.append(f"{rel}: no page in the other language")
    if len(re.findall(r"<h1[ >]", src)) != 1:
        problems.append(f"{rel}: expected exactly one h1")
    if not re.search(r"<title>[^<]+</title>", src) or not re.search(r'<meta name="description" content="[^"]+">', src):
        problems.append(f"{rel}: missing title or description")
    if f'<html lang="{lang}" dir="{"rtl" if lang == "ar" else "ltr"}">' not in src:
        problems.append(f"{rel}: wrong lang or dir")
    for ref in re.findall(r'(?:href|src)="([^"]+)"', src):
        if ref.startswith(("http", "mailto:", "tel:", "data:")):
            continue
        path, _, frag = ref.partition("#")
        target = (page.parent / path).resolve() if path else page
        if not target.is_file():
            problems.append(f"{rel}: broken reference {ref}")
        elif frag and target.suffix == ".html" and f'id="{frag}"' not in target.read_text(encoding="utf-8"):
            problems.append(f"{rel}: no #{frag} in {path or rel.name}")
    bare = re.sub(r'<span class="slot"[^>]*>.*?</span>', "", src)
    bare = re.sub(r"<script.*?</script>", "", bare, flags=re.S)
    leaked = re.findall(r">[^<]*(\[[^\]<]+\])", bare)
    if leaked:
        problems.append(f"{rel}: placeholder outside a slot {leaked[:2]}")
    if re.search(r"\{[a-zA-Z_]+[\[(]|>None<", src):
        problems.append(f"{rel}: template text leaked into the page")

print(f"checked {len(pages)} pages")
if problems:
    print("\n".join(problems))
    sys.exit(1)
print("ok: links, language twins, headings, titles and placeholders")
