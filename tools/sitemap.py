"""Builds sitemap.xml (and the sitemap-violet.xml copy, sitemap.txt) from the pages themselves.

A page is listed when it has a canonical URL pointing to itself and no robots noindex.
Alternates come from the page's own hreflang links.
"""
import glob
import os
import re
import subprocess
import sys

ROOT = sys.argv[1]
TODAY = sys.argv[2] if len(sys.argv) > 2 else None
BASE = "https://violetumleditor.github.io"
os.chdir(ROOT)

changed = set(subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.split())


def lastmod(path):
    if TODAY and path in changed or any(path.startswith(c) for c in changed if c.endswith("/")):
        return TODAY
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], capture_output=True, text=True).stdout.strip()
    return out or TODAY


entries = []
for path in sorted(glob.glob("**/*.html", recursive=True)):
    html = open(path, encoding="utf-8").read()
    if re.search(r'<meta name="robots" content="[^"]*noindex', html):
        continue
    m = re.search(r'<link rel="canonical" href="([^"]+)">', html)
    if not m:
        continue
    canon = m.group(1)
    expected = BASE + "/" + (path[:-len("index.html")] if path.endswith("index.html") else path)
    if canon != expected:
        print("skip (canonical elsewhere):", path, canon)
        continue
    alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', html)
    entries.append((canon, lastmod(path), alts))

# Home first, then by URL
entries.sort(key=lambda e: (e[0] != BASE + "/", e[0]))

lines = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for loc, mod, alts in entries:
    lines.append("  <url>")
    lines.append(f"    <loc>{loc}</loc>")
    lines.append(f"    <lastmod>{mod}</lastmod>")
    for lang, href in alts:
        lines.append(f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{href}"/>')
    lines.append("  </url>")
lines.append("</urlset>")
xml = "\n".join(lines) + "\n"
for name in ("sitemap.xml", "sitemap-violet.xml"):
    with open(name, "w", encoding="utf-8") as f:
        f.write(xml)
with open("sitemap.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(e[0] for e in entries) + "\n")
print(len(entries), "URLs")
