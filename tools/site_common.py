"""Things every language shares."""
SITE = "https://lumos-tv.github.io/lumos/"
UPDATED = "2026-12-16"
ISSUES = "https://github.com/lumos-tv/lumos/issues/new/choose"


def collector():
    """Returns (PAGES, page): each content module lists its pages with page(...)."""
    pages = []

    def page(path, title, h1, desc, body, crumbs, faq=None, kind="Article"):
        pages.append(dict(path=path, title=title, h1=h1, desc=desc, body=body, crumbs=crumbs, faq=faq or [], kind=kind))

    return pages, page
