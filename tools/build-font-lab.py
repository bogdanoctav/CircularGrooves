#!/usr/bin/env python3
"""Build build/font-lab.html: a copy of the app with the font lab panel added.

The app itself (index.html) is not changed. Run from anywhere:

    python3 tools/build-font-lab.py
"""
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
app = (root / "index.html").read_text(encoding="utf-8")
lab = (root / "tools" / "font-lab.inc.html").read_text(encoding="utf-8")
assert "</body>" in app, "index.html has no </body>"
page = app.replace("<title>Circular Grooves</title>", "<title>Circular Grooves Font Lab</title>", 1)
page = page.replace("</body>", lab + "\n</body>", 1)
# its own search description
LAB_SEARCH = 'content="The Circular Grooves rhythm wheel with a font lab panel for comparing typefaces on the app\'s labels and controls. Pick fonts and sizes and see the wheel, pads and menus update. Dark interface; a type specimen board inside a drum machine."'
import re
page = re.sub(r'(<meta name="claude:search" )content="[^"]*"', lambda m: m.group(1) + LAB_SEARCH, page, count=1)
out = root / "build" / "font-lab.html"
out.parent.mkdir(exist_ok=True)
out.write_text(page, encoding="utf-8")
print(f"wrote {out}")
# the page source used for the claude.ai preview (no document skeleton), if present
src = root / "app.html"
if src.exists():
    art = src.read_text(encoding="utf-8").replace("<title>Circular Grooves</title>", "<title>Circular Grooves Font Lab</title>", 1) + "\n" + lab
    (root / "build" / "font-lab.artifact.html").write_text(art, encoding="utf-8")
    print(f"wrote {root / 'build' / 'font-lab.artifact.html'}")
