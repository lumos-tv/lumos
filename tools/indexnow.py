#!/usr/bin/env python3
"""Tells Bing, and the other search engines that read IndexNow, which pages changed.

Run it after pushing, once GitHub Pages has published:  python3 tools/indexnow.py
It sends the pages whose <lastmod> in docs/sitemap.xml is the newest one; --all sends every page.
--dry only prints them. Google doesn't read IndexNow: for Google it's the sitemap in Search Console.
The key is public by design: the file docs/<key>.txt proves that whoever sends the list owns the site.
"""
import json
import pathlib
import re
import sys
import urllib.request

from site_common import SITE

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
KEY = next(p.stem for p in DOCS.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))

pages = re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", (DOCS / "sitemap.xml").read_text())
newest = max(day for _, day in pages)
urls = [url for url, day in pages if "--all" in sys.argv or day == newest]
print("%d pages, changed on %s" % (len(urls), newest))
if "--dry" in sys.argv:
    print("\n".join(urls))
    sys.exit()
key_url = "%s%s.txt" % (SITE, KEY)
if urllib.request.urlopen(key_url, timeout=20).read().decode().strip() != KEY:
    sys.exit("The key isn't online yet: " + key_url)
body = {"host": SITE.split("/")[2], "key": KEY, "keyLocation": key_url, "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps(body).encode(),
                             {"Content-Type": "application/json; charset=utf-8"})
print("IndexNow answered", urllib.request.urlopen(req, timeout=20).status, "(200 or 202 is fine)")
