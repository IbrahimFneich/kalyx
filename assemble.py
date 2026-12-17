#!/usr/bin/env python3
"""Builds the four looks and assembles the public site into _site/.

    python3 assemble.py                 site meant for the root of a domain
    python3 assemble.py --base /kalyx/  site meant for a sub-folder (GitHub Pages)

_site/ holds the gallery page at its root and each look in its own folder:
calyx/, light/, paper/ and 3d/. Used by .github/workflows/deploy.yml.
For day-to-day previews use prototypes/ instead (python3 -m http.server 8150 there).
"""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
LOOKS = {"calyx": "website", "light": "website-light", "paper": "website-noir", "3d": "website-3d"}
base = sys.argv[sys.argv.index("--base") + 1] if "--base" in sys.argv else "/"
if not base.endswith("/"):
    base += "/"

out = ROOT / "_site"
shutil.rmtree(out, ignore_errors=True)
out.mkdir()
for key, folder in LOOKS.items():
    subprocess.run([sys.executable, "build.py"], cwd=ROOT / folder, check=True, stdout=subprocess.DEVNULL)
    for name in ("en", "ar", "assets"):
        shutil.copytree(ROOT / folder / name, out / key / name)
    shutil.copy2(ROOT / folder / "index.html", out / key / "index.html")  # sends the visitor to en/ or ar/
shutil.copy2(ROOT / "prototypes" / "index.html", out / "index.html")
shutil.copytree(ROOT / "prototypes" / "shots", out / "shots")
(out / ".nojekyll").touch()
(out / "404.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found · Kalyx</title><meta name="robots" content="noindex">
<style>body{{margin:0;min-height:100vh;display:grid;place-content:center;gap:16px;padding:32px;font:1.1rem/1.6 system-ui,sans-serif;color:#FBEFF1;background:#6B1E33;text-align:center}}a{{color:#E3B23C}}</style></head>
<body><h1>We couldn't find this page.</h1><p><a href="{base}">Back to the four looks</a></p></body></html>
""", encoding="utf-8")
pages = sum(1 for _ in out.rglob("*.html"))
print(f"assembled _site/ for base {base}: {pages} pages, {sum(f.stat().st_size for f in out.rglob('*') if f.is_file()) / 1e6:.1f} MB")
