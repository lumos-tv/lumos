<div align="center">

<img src="assets/lumos-mark.png" alt="Lumos" width="84" />

# Lumos for Android TV

**A fast, cinematic, privacy-respecting home screen launcher for Android TV & Google TV.**

[![Latest Release](https://img.shields.io/github/v/release/lumos-tv/lumos?style=for-the-badge&color=f5cf76&labelColor=14161d&logo=android)](https://github.com/lumos-tv/lumos/releases/latest)
[![Android TV 9+](https://img.shields.io/badge/Android%20TV-9.0%2B-14161d?style=for-the-badge&logo=android&logoColor=f5cf76)](https://github.com/lumos-tv/lumos/releases/latest)
[![Zero Telemetry](https://img.shields.io/badge/Telemetry-Zero-14161d?style=for-the-badge&labelColor=14161d&color=81c995)](PRIVACY.md)

[Download APK](https://github.com/lumos-tv/lumos/releases/latest) · [Website](https://lumostv.app-releases/) · [Privacy Policy](PRIVACY.md) · [Trakt Notice](#third-party-notices)

</div>

<br />

![Lumos Hero Showcase](assets/hero-showcase.png)

---

## Why Lumos?

Lumos replaces cluttered, ad-heavy TV home screens with full-bleed artwork, on-device recommendations, unified watch-progress sync across **Stremio**, **Trakt**, and **Simkl**, an interactive **Discover** hub, **Lumos Ambient** screensaver, and **Lumos Wrapped** — engineered to run smoothly even on 2 GB RAM TVs, with **zero ADB required** and **zero telemetry**.

### SmartRecs & Interactive Discover
Filter movies and series by **Mood**, **Genre**, **People**, **Decade**, **Rating**, **Runtime**, or **For you** match score — plus one-click **Pick random**. The `SmartRecs` engine learns locally from your watch history on-device with zero cloud profiling.

![SmartRecs & Interactive Discover](assets/feature-discover-recs.png)

### Rich Details & Multi-Service Watch Sync
View IMDb, TMDB, and MDBList ratings, Emmy & Oscar awards, full episode guides, inline trailer previews, and **Instant Play**. Connect **Stremio**, **Trakt**, and **Simkl** via QR Device Code from your phone — Lumos merges and deduplicates your Continue Watching automatically and fans out watch marks to all connected trackers.

![Rich Details & Multi-Service Watch Sync](assets/feature-details-sync.png)

### Lumos Ambient & Yearly Wrapped
- **Lumos Ambient**: Full-bleed artwork slideshow with live weather (°C / °F), glass clock, optional seasonal effects, and **synced lyrics** while music plays — works automatically on idle or double-Back with **zero ADB**.
- **Lumos Wrapped**: Interactive year-in-review stories, viewing stats, quizzes, and shareable posters downloadable over local Wi-Fi QR.

![Lumos Ambient & Lumos Wrapped](assets/feature-ambient-wrapped.png)

---

## Installation (Zero ADB Required)

1. Download the latest `lumos-vX.Y.apk` from [**GitHub Releases**](https://github.com/lumos-tv/lumos/releases/latest) (or via Downloader / Send Files to TV on your Android TV).
2. Install the APK and open **Lumos**.
3. Follow the built-in **Welcome Flow** to scan a QR code on your phone and configure your optional API keys, addons, and trackers (Stremio, Trakt, Simkl).
4. *(Optional)* Make Lumos your default Home button via **Settings › Home › Lumos as Home**, and allow music access for synced lyrics via **Settings › Screensaver › Music & lyrics access** — all with your TV remote, no computer or ADB needed.
5. Future updates can be installed directly from **Settings › About › Check for updates**.

---

## Privacy & Diagnostics

Lumos collects **zero analytics, zero telemetry, and runs no backend server**. See our full [**Privacy Policy**](PRIVACY.md) for details.

- All API keys, OAuth tokens, preferences, and watch-taste models remain strictly on your TV.
- If you ever need to report a bug, **Settings › About › Share debug report** generates a sanitized, 100% local `lumos-debug-report.txt` over your home Wi-Fi QR — never uploaded automatically.

![Lumos Settings About & Trakt Notice](assets/settings-about-trakt.png)

---

## Third-Party Notices

- **Trakt**: *Lumos uses Trakt but is not endorsed or certified by Trakt.*
- **TMDB**: *This product uses the TMDB API but is not endorsed or certified by TMDB.*
- **Simkl**: *Lumos uses the Simkl API but is not endorsed or certified by Simkl.*
- Additional data & media services used directly by your TV when enabled: Stremio, Cinemeta, MDBList, Wikidata, Open-Meteo (CC BY 4.0), and LRCLIB.
