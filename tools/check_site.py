#!/usr/bin/env python3
"""Checks the built site in docs/. Run after tools/build_pages.py:  python3 tools/check_site.py

For every page in every language: the file exists, the HTML is well nested, every local link,
image, stylesheet and CSS/JS url() points to a file that exists (and #anchors to an id), the
canonical and hreflang links are right and reciprocal, the JSON-LD parses, the translated page has
the same tags as the English one, and no English text is left in it. Also checks sitemap.xml.
Exits with 1 if anything is wrong. Add --english to list the texts left the same as in English.
"""
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

import content_en
import content_es
import content_pt
from site_common import SITE

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
LANGS = [content_en, content_es, content_pt]
PATHS = [""] + [p["path"] for p in content_en.PAGES]
VOID = {"meta", "link", "img", "br", "hr", "input", "source", "circle", "path", "stop"}
TEXT_ATTRS = ("alt", "aria-label", "title", "placeholder")
# Texts that are the same in every language: names, codes, numbers, symbols.
SAME = re.compile(
    r"^(Lumos( Maxima| Setup| TV launcher)?|umos|Stremio( Origin)?|Trakt|Simkl|Nuvio|GitHub|Projectivy( Launcher)?|Plume( Launcher)?|"
    r"Netflix|Prime Video|Disney\+|Apple TV|Hulu|YouTube|Downloader|Play Store|Monet( Launcher)?\.?|PCWorld|Widgets|AT4K|Arc|FLauncher|LTvLauncher|Kyu|Lumos|Lumos TV|Lumos Launcher|lumostv\.app|Instant Play|INSTANT PLAY|The Boys|Minority Report|"
    r"Voicemails for Isabelle|Chappie|Alive|Google Play Store\.?|Conectado|Comparar|Principal|No\.?|0 rastreadores|"
    r"Android TV 9\.0\+, Google TV|EntertainmentApplication|SoftwareApplication|4K|HDR|5\.1|P|dev\.lumos\.launcher|"
    r"adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow|lumostv\.app/LumosSetup\.apk|"
    r"AVPasión|Lumos · Sync|Maxima|Lumos Ambient|Wrapped|Input|Source|Apps|Never|Settings › Profiles › Ask for PIN again after|Bug report|Feature request|Trailers|Feedback|[\W\d_]*)$")   # last: a source's name, what Stremio and remotes say in English, GitHub's form names, and shared words
problems, same_as_english = [], []


def prefix(lang):
    return "" if lang is content_en else lang.LANG + "/"


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.tags, self.texts, self.attrs, self.refs, self.ids, self.ld, self.links = [], [], [], [], set(), [], []
        self.stack, self.errors, self.raw, self.lang, self.in_langs = [], [], None, None, False
        self.feed(text)
        self.close()
        if self.stack:
            self.errors.append("unclosed tags: %s" % self.stack)
        for m in re.finditer(r"url\(([^)]+)\)", text):
            self.refs.append(m.group(1).strip("'\""))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "nav" and a.get("class") == "langs":
            self.in_langs = True      # the switcher differs per language by design
        if not self.in_langs:
            self.tags.append(tag)
        if tag not in VOID:
            self.stack.append(tag)
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            self.ids.add(a["id"])
        if tag == "link" and a.get("rel") in ("canonical", "alternate"):
            self.links.append((a.get("rel"), a.get("hreflang"), a.get("href")))
        for k in ("href", "src"):
            if a.get(k) is not None and not (tag == "link" and a.get("rel") in ("canonical", "alternate", "preconnect")):
                self.refs.append(a[k])
        for part in (a.get("srcset") or "").split(","):
            if part.strip():
                self.refs.append(part.split()[0])
        for k in TEXT_ATTRS:
            if a.get(k):
                self.attrs.append(a[k])
        if tag == "meta" and (a.get("name") in ("description", "twitter:title", "twitter:description")
                              or a.get("property") in ("og:title", "og:description", "og:image:alt")):
            self.attrs.append(a.get("content", ""))
        if tag in ("script", "style"):
            self.raw = (tag, a.get("type"))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append("</%s> closes %s" % (tag, self.stack[-1:] or "nothing"))
        else:
            self.stack.pop()
        self.raw = None
        if tag == "nav":
            self.in_langs = False

    def handle_data(self, data):
        if self.raw == ("script", "application/ld+json"):
            try:
                self.ld.append(json.loads(data))
            except ValueError as e:
                self.errors.append("JSON-LD does not parse: %s" % e)
        elif self.raw is None and data.strip() and not self.in_langs:
            self.texts.append(" ".join(data.split()))


def ld_strings(x, key=None):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from ld_strings(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from ld_strings(v, key)
    elif isinstance(x, str) and not key.startswith("@") and not x.startswith("http") and key not in ("dateModified", "datePublished", "softwareVersion", "price", "priceCurrency", "inLanguage"):
        yield x


def check_ref(where, file, ref, page):
    if re.match(r"^(https?:|mailto:|data:)", ref) or "${" in ref:
        return
    target, _, frag = ref.partition("#")
    dest = (file.parent / target).resolve() if target else file
    if dest.is_dir():
        dest = dest / "index.html"
    if not dest.is_file() or DOCS.resolve() not in dest.parents:
        problems.append("%s: %r does not resolve" % (where, ref))
    elif frag and dest.suffix == ".html":
        ids = page.ids if dest == file.resolve() or dest == file else Page(dest.read_text()).ids
        if frag not in ids:
            problems.append("%s: no id=%r in %s" % (where, frag, dest.relative_to(DOCS.resolve())))


pages = {}
for lang in LANGS:
    for path in PATHS:
        where = prefix(lang) + path + "index.html"
        file = DOCS / where
        if not file.is_file():
            problems.append("%s: missing" % where)
            continue
        text = file.read_text()
        pg = pages[lang.LANG, path] = Page(text)
        problems += ["%s: %s" % (where, e) for e in pg.errors]
        if pg.lang != lang.HTML_LANG:
            problems.append("%s: <html lang=%r>, expected %r" % (where, pg.lang, lang.HTML_LANG))
        if not pg.ld:
            problems.append("%s: no JSON-LD" % where)
        for ref in pg.refs:
            check_ref(where, file, ref, pg)
        for n in re.findall(r"\['rec-1'.*?\]", text):          # image names the script builds
            for name in re.findall(r"'([\w-]+)'", n):
                check_ref(where, file, ("" if lang is content_en else "../") + "assets/v3/%s.webp" % name, pg)
        # canonical + hreflang: the same full set on every language version
        want = [("canonical", None, SITE + prefix(lang) + path)]
        want += [("alternate", l.HTML_LANG, SITE + prefix(l) + path) for l in LANGS] + [("alternate", "x-default", SITE + path)]
        if pg.links != want:
            problems.append("%s: canonical/hreflang are %s, expected %s" % (where, pg.links, want))
        og = re.search(r'property="og:url" content="([^"]*)"', text)
        if not og or og.group(1) != SITE + prefix(lang) + path:
            problems.append("%s: og:url is %s" % (where, og and og.group(1)))
        # language switcher: one entry per language, the others link to the same page
        nav = re.search(r'<nav class="langs".*?</nav>', text, re.S)
        if not nav:
            problems.append("%s: no language switcher" % where)
        else:
            hrefs = re.findall(r'<a href="([^"]*)" lang="([^"]*)"', nav.group(0))
            for l in LANGS:
                if l is lang:
                    continue
                hit = [h for h, code in hrefs if code == l.HTML_LANG]
                dest = (file.parent / hit[0]).resolve() / "index.html" if hit else None
                if dest != (DOCS / prefix(l) / path / "index.html").resolve():
                    problems.append("%s: the switcher's %s link goes to %s" % (where, l.NAME, hit))

# translated pages against the English one
for lang in LANGS[1:]:
    for path in PATHS:
        en, tr = pages.get(("en", path)), pages.get((lang.LANG, path))
        if not en or not tr:
            continue
        where = prefix(lang) + path + "index.html"
        if en.tags != tr.tags:
            problems.append("%s: its tags differ from the English page's" % where)
            continue
        en_ld = [s for x in en.ld for s in ld_strings(x)]
        tr_ld = [s for x in tr.ld for s in ld_strings(x)]
        if len(en.texts) != len(tr.texts) or len(en.attrs) != len(tr.attrs) or len(en_ld) != len(tr_ld):
            problems.append("%s: a different number of texts than the English page" % where)
            continue
        for kind, a, b in [("text", en.texts, tr.texts), ("attribute", en.attrs, tr.attrs), ("JSON-LD", en_ld, tr_ld)]:
            for x, y in zip(a, b):
                if x == y:
                    same_as_english.append("%s: %s %r" % (where, kind, x))
                    if not SAME.match(re.sub(r"^/ |\.$", "", x)):
                        problems.append("%s: %s left in English: %r" % (where, kind, x[:90]))

# sitemap: every page once, each with the full hreflang set
ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
urls = {}
for u in ET.parse(DOCS / "sitemap.xml").getroot().findall("s:url", ns):
    urls[u.find("s:loc", ns).text] = {(x.get("hreflang"), x.get("href")) for x in u.findall("x:link", ns)}
for lang in LANGS:
    for path in PATHS:
        want = {(l.HTML_LANG, SITE + prefix(l) + path) for l in LANGS} | {("x-default", SITE + path)}
        if urls.pop(SITE + prefix(lang) + path, None) != want:
            problems.append("sitemap.xml: %s is missing or has the wrong alternates" % (prefix(lang) + path))
if urls:
    problems.append("sitemap.xml: unexpected urls %s" % sorted(urls))

if "--english" in sys.argv:
    print("Texts that are the same as in English (%d):" % len(same_as_english))
    for x in sorted(set(s.split(": ", 1)[1] for s in same_as_english)):
        print("  ", x)
print("checked %d pages in %d languages: %s" % (len(PATHS), len(LANGS), "%d problems" % len(problems) if problems else "all good"))
for x in problems:
    print("PROBLEM:", x)
sys.exit(1 if problems else 0)
