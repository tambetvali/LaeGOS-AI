"""Sheep Counter HTML: one self-contained file, or separate HTML / CSS / JS."""
import re
from .datastore import fetch

REPO, BASE = "Laegna-Sheep-Counters", "SheepCounter1/"
PAGES = {"counter": "sheepiotae.html", "index": "index.html", "manual": "manual.html"}


def sheep_html(page="counter", mode="single"):
    html = fetch(REPO, BASE + PAGES[page])
    js = fetch(REPO, BASE + "sheepcounter.js")
    has_js = 'src="sheepcounter.js"' in html
    styles = re.findall(r"(?is)<style[^>]*>(.*?)</style>", html)
    if mode == "single":
        if has_js:
            html = re.sub(r'<script src="sheepcounter.js"[^>]*>\s*</script>',
                          lambda m: "<script>\n" + js + "\n</script>", html)
        return {"mode": "single", "files": {f"sheep_{page}.html": html}}
    css = "\n".join(styles)
    page_html = re.sub(r"(?is)<style[^>]*>.*?</style>", '<link rel="stylesheet" href="sheep.css">', html, count=1)
    page_html = re.sub(r"(?is)<style[^>]*>.*?</style>", "", page_html)
    files = {f"sheep_{page}.html": page_html, "sheep.css": css}
    if has_js:
        files["sheepcounter.js"] = js
    return {"mode": "split", "files": files}
