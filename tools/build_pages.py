#!/usr/bin/env python3
"""Builds the site's generated pages into docs/, in every language.

Run from the repo root:  python3 tools/build_pages.py

What it writes:
  - the comparison and guide pages, from tools/content_en.py, content_es.py and content_pt.py
    (English at docs/, Spanish at docs/es/, Portuguese at docs/pt/);
  - docs/es/index.html and docs/pt/index.html, from the hand-written docs/index.html plus the
    translations in tools/home_i18n.py;
  - docs/sitemap.xml, with every page in every language.

docs/index.html (English home page) and docs/llms.txt are written by hand and never touched here.
Edit the text in the content files, run the script, check with tools/check_site.py, commit docs/.
"""
import json
import pathlib
import re
import sys

import content_en
import content_es
import content_pt
import home_i18n
from site_common import PUBLISHED_FIRST, PUBLISHED_ON, SETUP_DL, SITE, UPDATED, UPDATED_ON

DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
LANGS = [content_en, content_es, content_pt]   # the first one is the default (x-default) and lives at docs/
DEFAULT = LANGS[0]
OWNER = "Lumos"   # the same name every page shows in its footer

WORDMARK = (
    '<svg width="13" height="35" viewBox="0 0 44 118" fill="none" aria-hidden="true" style="margin-top:-2px;overflow:visible">'
    '<defs><radialGradient id="ng" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#FFFDF5" stop-opacity=".95"/>'
    '<stop offset="30%" stop-color="#FFEAA6" stop-opacity=".55"/><stop offset="100%" stop-color="#F5CF76" stop-opacity="0"/></radialGradient></defs>'
    '<circle cx="27" cy="20" r="36" fill="url(#ng)"/><path d="M23.5 24 L30.5 24 L32.2 102 L21.8 102 Z" fill="#fff"/>'
    '<circle cx="27" cy="102" r="5.2" fill="#fff"/><circle cx="27" cy="20" r="5.6" fill="#FFFDF5"/></svg><span>umos</span>'
)



def prefix(lang):
    """Folder of a language under docs/: "" for English, "es/", "pt/"."""
    return "" if lang is DEFAULT else lang.LANG + "/"


def hreflang_links(path, indent=""):
    """<link rel="alternate"> lines for one page: every language plus x-default. The same on all of them."""
    rows = [(lang.HTML_LANG, SITE + prefix(lang) + path) for lang in LANGS] + [("x-default", SITE + path)]
    return "\n".join('%s<link rel="alternate" hreflang="%s" href="%s" />' % (indent, code, url) for code, url in rows)


def switcher(lang, path, site_root, indent="  "):
    """The language links in the footer. The current language is plain text, the others are links."""
    rows = ['%s<nav class="langs" aria-label="%s">' % (indent, lang.UI["lang_aria"])]
    for other in LANGS:
        if other is lang:
            rows.append('%s  <span aria-current="true">%s</span>' % (indent, other.NAME))
        else:
            rows.append('%s  <a href="%s%s%s" lang="%s" hreflang="%s">%s</a>'
                        % (indent, site_root, prefix(other), path, other.HTML_LANG, other.HTML_LANG, other.NAME))
    rows.append("%s</nav>" % indent)
    return "\n".join(rows)


# --------------------------------------------------------------------------- comparison and guide pages
def page_picture(body):
    """The picture a page is shared with: its first one, in full size, or Lumos's own when it has none."""
    m = re.search(r'src="\{site\}(assets/v3/[\w-]+?)(-960)?\.webp"', body)
    for name in ([m.group(1) + ".webp", m.group(1) + "-960.webp"] if m else []):
        if (DOCS / name).exists():
            return name
    return "assets/v3/og-image.jpg"


def render(lang, p):
    ui = lang.UI
    depth = p["path"].count("/")
    root = "../" * depth                                    # this language's home page
    site = root + ("" if lang is DEFAULT else "../")        # top of the site: assets and the APK
    home = SITE + prefix(lang)
    url = home + p["path"]
    picture = SITE + page_picture(p["body"])
    crumbs_html = '<a href="%s">Lumos</a>' % root
    ld_items = [{"@type": "ListItem", "position": 1, "name": "Lumos", "item": home}]
    for i, (name, href) in enumerate(p["crumbs"], start=2):
        if href:
            crumbs_html += ' / <a href="%s%s">%s</a>' % (root, href, name)
            ld_items.append({"@type": "ListItem", "position": i, "name": name, "item": home + href})
        else:
            crumbs_html += " / " + name
            ld_items.append({"@type": "ListItem", "position": i, "name": name, "item": url})
    ld = [
        {
            "@context": "https://schema.org", "@type": p["kind"], "headline": p["h1"], "description": p["desc"],
            "url": url, "mainEntityOfPage": url, "dateModified": UPDATED_ON.get(p["path"], UPDATED), "datePublished": PUBLISHED_ON.get(p["path"], PUBLISHED_FIRST), "inLanguage": lang.HTML_LANG,
            "image": picture,
            "author": {"@type": "Person", "name": OWNER, "url": "https://github.com/lumos-tv"},
            "publisher": {"@type": "Organization", "name": "Lumos", "url": SITE, "logo": SITE + "assets/lumos-mark.png", "sameAs": ["https://github.com/lumos-tv/lumos"]},
        },
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld_items},
    ]
    faq_html = ""
    if p["faq"]:
        ld.append({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
        })
        faq_html = "<h2>%s</h2>\n" % ui["short_answers"] + "\n".join("<h3>%s</h3>\n<p>%s</p>" % (q, a) for q, a in p["faq"])
    ld_html = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    is_hub = p["kind"] == "CollectionPage"
    by = "" if is_hub else '<p class="by">%s</p>' % (ui["by"] % lang.UPDATED_ON_TEXT.get(p["path"], lang.UPDATED_TEXT))
    body = p["body"].replace("{root}", root).replace("{site}", site)
    get = "" if is_hub else lang.GET.replace("{root}", root).replace("{site}", site)
    esc = lambda t: t.replace("&", "&amp;").replace('"', "&quot;")
    html = f"""<!doctype html>
<html lang="{lang.HTML_LANG}">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}" />
<link rel="canonical" href="{url}" />
{hreflang_links(p['path'])}
<meta name="robots" content="index, follow, max-image-preview:large" />
<meta name="theme-color" content="#0b0b0d" />
<meta name="color-scheme" content="dark" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Lumos" />
<meta property="og:title" content="{esc(p['h1'])}" />
<meta property="og:description" content="{esc(p['desc'])}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{picture}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" type="image/png" sizes="512x512" href="{site}assets/lumos-mark.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{site}assets/pages.css" />
{ld_html}
</head>
<body>
<header class="bar">
  <a class="wm" href="{root}" aria-label="{ui['home_aria']}">{WORDMARK}</a>
  <nav class="links" aria-label="{ui['nav_aria']}">
    <a href="{root}features/">{ui['features']}</a>
    <a href="{root}#stremio">Stremio</a>
    <a href="{root}compare/">{ui['compare']}</a>
    <a href="{root}guides/">{ui['guides']}</a>
    <a href="{root}#faq">{ui['faq']}</a>
    <a class="btn" href="{site}LumosSetup.apk">{ui['download']}</a>
  </nav>
</header>
<main>
<p class="crumbs">{crumbs_html}</p>
<h1>{p['h1']}</h1>
{by}
{body.strip()}
{faq_html}
{get}
</main>
<footer>
  <nav aria-label="{ui['footer_aria']}">
    <a href="{root}">{ui['home']}</a>
    <a href="{root}compare/">{ui['compare']}</a>
    <a href="{root}guides/">{ui['guides']}</a>
    <a href="https://github.com/lumos-tv/lumos/releases">{ui['releases']}</a>
    <a href="https://github.com/lumos-tv/lumos/blob/main/PRIVACY.md">{ui['privacy']}</a>
    <a href="https://github.com/lumos-tv/lumos">GitHub</a>
  </nav>
{switcher(lang, p['path'], site)}
  <p class="owner">{ui['owner']}</p>
  <p>{ui['legal']}</p>
</footer>
</body>
</html>
"""
    out = DOCS / prefix(lang) / p["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(counted_downloads(localize_assets(html, lang)))
    return p["path"]


# --------------------------------------------------------------------------- screenshots
# A language can have its own screenshots (the TV in that language) in docs/assets/v3/<lang>/, under the
# same names; its pages use those, and the English ones for anything it doesn't have.
ASSET_RE = re.compile(r'assets/v3/([A-Za-z0-9_-]+\.(?:webp|jpg|png))')


SETUP_HREF_RE = re.compile(r'href="(?:[./]*|https://lumos-tv\.github\.io/lumos/)LumosSetup\.apk"')


def counted_downloads(html):
    """Download buttons and the JSON-LD downloadUrl go through the counted GitHub release (see SETUP_DL)."""
    html = SETUP_HREF_RE.sub('href="%s"' % SETUP_DL, html)
    return html.replace('"downloadUrl": "%sLumosSetup.apk"' % SITE, '"downloadUrl": "%s"' % SETUP_DL)


def localize_assets(html, lang):
    if lang is DEFAULT:
        return html
    def swap(m):
        own = DOCS / "assets" / "v3" / lang.LANG / m.group(1)
        return "assets/v3/%s/%s" % (lang.LANG, m.group(1)) if own.exists() else m.group(0)
    return ASSET_RE.sub(swap, html)


# --------------------------------------------------------------------------- home page
# docs/index.html is the English home page, written by hand. The other languages are that same file
# with each English text swapped for its translation (tools/home_i18n.py), the paths pointed one
# folder up, and the language-specific tags (lang, canonical, switcher, JSON-LD) rewritten.
LD_RE = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
LANGS_NAV_RE = re.compile(r'^([ \t]*)<nav class="langs".*?</nav>', re.S | re.M)
TEXT_ATTRS = "alt|aria-label|content|title|placeholder"


def translate_home(src, lang):
    col = home_i18n.COLUMNS.index(lang.LANG)
    table = {row[0]: row[col] for row in home_i18n.HOME}
    problems = []

    # JSON-LD: translate the string values, then print it again
    used = set()

    def walk(x):
        if isinstance(x, dict):
            return {k: walk(v) for k, v in x.items()}
        if isinstance(x, list):
            return [walk(v) for v in x]
        if isinstance(x, str) and x in table:
            used.add(x)
            return table[x]
        return x

    def ld(m):
        data = walk(json.loads(m.group(2)))
        if data.get("url") == SITE:
            data["url"] = SITE + prefix(lang)
        if data.get("@type") == "SoftwareApplication":
            data["inLanguage"] = lang.HTML_LANG
        text = json.dumps(data, ensure_ascii=False, indent=2).replace("\n", "\n  ")
        return m.group(1) + "\n  " + text + "\n  " + m.group(3)

    out = LD_RE.sub(ld, src)

    # Visible text and text attributes. A text only matches when it is everything between two tags
    # (or the whole attribute value), so "Download" never touches "Download for free".
    for en in sorted(table, key=len, reverse=True):
        tr = table[en]
        as_text = re.compile(r"(>\s*)" + re.escape(en) + r"(\s*<)")
        as_attr = re.compile(r'((?:%s)=")' % TEXT_ATTRS + re.escape(en) + r'(")')
        out, n1 = as_text.subn(lambda m: m.group(1) + tr + m.group(2), out)
        out, n2 = as_attr.subn(lambda m: m.group(1) + tr.replace('"', "&quot;") + m.group(2), out)
        if not (n1 or n2 or en in used):
            problems.append("home_i18n.py has a text that is no longer in docs/index.html: %r" % en[:70])

    # language-specific tags
    home = SITE + prefix(lang)
    out = out.replace('<html lang="%s">' % DEFAULT.HTML_LANG, '<html lang="%s">' % lang.HTML_LANG, 1)
    out = out.replace('<link rel="canonical" href="%s" />' % SITE, '<link rel="canonical" href="%s" />' % home, 1)
    out = out.replace('<meta property="og:url" content="%s" />' % SITE, '<meta property="og:url" content="%s" />' % home, 1)
    out, n = LANGS_NAV_RE.subn(lambda m: switcher(lang, "", "../", m.group(1)), out)
    if n != 1:
        problems.append("docs/index.html should have exactly one <nav class=\"langs\">, found %d" % n)

    # one folder deeper: images, the icon and the APK are at the top of the site
    out = re.sub(r"(?<![\w/.-])assets/", "../assets/", out)
    out = out.replace('href="LumosSetup.apk"', 'href="../LumosSetup.apk"')
    return out, problems


def build_home(lang):
    src = (DOCS / "index.html").read_text()
    out, problems = translate_home(src, lang)
    if hreflang_links("", "  ") not in src:
        problems.append("docs/index.html is missing the hreflang links; they should be:\n" + hreflang_links("", "  "))
    target = DOCS / prefix(lang) / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(counted_downloads(localize_assets(out, lang)))
    return problems


# --------------------------------------------------------------------------- sitemap
def sitemap(paths):
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for lang in LANGS:
        for path in [""] + paths:
            sm.append("  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority>"
                      % (SITE + prefix(lang) + path, UPDATED_ON.get(path, UPDATED), "0.7" if path else "1.0"))
            sm.append(hreflang_links(path, "    ").replace('<link rel=', '<xhtml:link rel='))
            sm.append("  </url>")
    sm.append("</urlset>")
    (DOCS / "sitemap.xml").write_text("\n".join(sm) + "\n")


def main():
    paths = [p["path"] for p in DEFAULT.PAGES]
    problems = []
    for lang in LANGS:
        if [p["path"] for p in lang.PAGES] != paths:
            sys.exit("content_%s.py must have the same pages, in the same order, as content_%s.py" % (lang.LANG, DEFAULT.LANG))
        for p in lang.PAGES:
            render(lang, p)
        if lang is not DEFAULT:
            problems += ["[%s] %s" % (lang.LANG, x) for x in build_home(lang)]
    sitemap(paths)
    print("built", len(paths), "pages and the home page in", len(LANGS), "languages:", ", ".join(l.LANG for l in LANGS))
    for x in problems:
        print("WARNING:", x)
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
