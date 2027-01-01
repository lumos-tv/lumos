"""Things every language shares."""
SITE = "https://lumostv.app/"
# Download buttons point at Lumos Setup in its own GitHub release (tag "setup", a prerelease, so updates that
# read /releases/latest never see it): GitHub counts those downloads. The copy at SITE + "LumosSetup.apk" stays
# for the Downloader code, typed addresses and older Lumos versions.
SETUP_DL = "https://github.com/lumos-tv/lumos/releases/download/setup/LumosSetup.apk"
UPDATED = "2026-12-30"
# Pages written or checked again after that date. Their text says which month ("UPDATED_ON" in each language).
UPDATED_ON = {p: "2027-01-01" for p in (
    "", "compare/", "compare/projectivy-launcher/", "compare/monet-launcher/", "compare/plume-launcher/", "guides/",
    "guides/stremio-android-tv-home-screen/", "guides/skip-intro-stremio-android-tv/", "guides/best-android-tv-launchers/",
)}
# The day each page first went online. Pages not listed here: PUBLISHED_FIRST.
PUBLISHED_FIRST = "2026-12-16"
PUBLISHED_ON = {
    "guides/best-android-tv-launchers/": "2026-12-24", "guides/skip-intro-stremio-android-tv/": "2026-12-24",
    "features/": "2026-12-30", "guides/android-tv-kids-profile/": "2026-12-30", "guides/android-tv-profiles/": "2026-12-30",
    "guides/hdmi-inputs-android-tv-home-screen/": "2026-12-30", "guides/stremio-subtitles-out-of-sync/": "2026-12-30",
    "compare/monet-launcher/": "2027-01-01",
}
ISSUES = "https://github.com/lumos-tv/lumos/issues/new/choose"


def collector():
    """Returns (PAGES, page): each content module lists its pages with page(...)."""
    pages = []

    def page(path, title, h1, desc, body, crumbs, faq=None, kind="Article"):
        pages.append(dict(path=path, title=title, h1=h1, desc=desc, body=body, crumbs=crumbs, faq=faq or [], kind=kind))

    return pages, page
