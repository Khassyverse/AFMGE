import os, shutil, urllib.parse, xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

BASE = "https://documentkhassyverse.cantiknaira050.workers.dev"
SRC, OUT = Path("SRC/MAIN"), Path("dist")
MAIN_OUT = OUT / "main"
EXTS = {".md", ".txt", ".html", ".htm", ".json", ".yaml", ".yml"}

shutil.rmtree(OUT, ignore_errors=True)
MAIN_OUT.mkdir(parents=True, exist_ok=True)

entries = []
for r, _, fs in os.walk(SRC):
    for f in sorted(fs):
        p = Path(r) / f
        if p.suffix.lower() not in EXTS:
            continue
        rel = p.relative_to(SRC)
        dst = MAIN_OUT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)
        enc = urllib.parse.quote(f"main/{rel.as_posix()}")
        entries.append((rel.as_posix(), f"{BASE}/{enc}", f"/{enc}"))

(OUT / "llms.txt").write_text(
    "# Khassyverse AFMGE MAIN\n\n" + "\n".join(f"- [{l}]({u})" for l, u, _ in entries) + "\n",
    encoding="utf-8",
)

root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
today = date.today().isoformat()
for _, full, _ in entries:
    el = ET.SubElement(root, "url")
    ET.SubElement(el, "loc").text = full
    ET.SubElement(el, "lastmod").text = today
ET.ElementTree(root).write(OUT / "sitemap.xml", encoding="utf-8", xml_declaration=True)

(OUT / "index.html").write_text(
    "<!doctype html><meta charset=utf-8><title>AFMGE MAIN</title>"
    "<h1>AFMGE MAIN</h1><p><a href=/llms.txt>llms.txt</a> | <a href=/sitemap.xml>sitemap.xml</a></p><ul>"
    + "\n".join(f'<li><a href="{ru}">{l}</a></li>' for l, _, ru in entries)
    + "</ul>",
    encoding="utf-8",
)
