# Privacy Policy — Lumos for Android TV

**Last updated:** December 6, 2026

Lumos is a privacy-first Android TV launcher. **Lumos does not collect, store, sell, or transmit your personal data to any Lumos server.** There is no Lumos backend, no analytics SDK, no advertising SDK, and no crash telemetry upload.

## 1. Data Stored Locally on Your TV

All settings and credentials you choose to configure stay strictly inside your TV's private app storage (`SharedPreferences` / local cache):

- Optional API keys you enter via Phone Setup (such as TMDB or MDBList keys).
- OAuth access/refresh tokens for watch-tracking services you explicitly connect (**Stremio**, **Trakt**, **Simkl**).
- Local UI preferences (pinned apps, row order, weather city & units, screensaver preferences) and your on-device recommendation model (`SmartRecs`).
- A rolling local diagnostic log and last-crash stacktrace stored only on your TV's storage, automatically scrubbed of API keys, tokens, and authorization headers.

You can disconnect any account, clear local logs, or uninstall Lumos at any time to permanently erase all locally stored data.

## 2. Direct Third-Party API Connections

When you enable a feature or connect an account, your TV communicates **directly over HTTPS** with that third-party service under their respective privacy policies:

- **Trakt** (`api.trakt.tv`) — only if you sign in via Device Code, to sync your watch history, Continue Watching, and watched marks. *Lumos uses Trakt but is not endorsed or certified by Trakt.*
- **TMDB** (`api.themoviedb.org`) — metadata, artwork, logos, trailers, and discovery filters. *This product uses the TMDB API but is not endorsed or certified by TMDB.*
- **Stremio / Cinemeta** — only if you sign in or configure addon URLs.
- **Simkl** (`api.simkl.com`) — only if you sign in via Device Code.
- **MDBList** — only if you provide your own MDBList API key.
- **Open-Meteo** — weather forecasts for your selected city.
- **Wikidata** — film/TV awards metadata.
- **LRCLIB** — synced lyrics lookup for the currently playing song in Ambient mode.
- **GitHub Releases** (`api.github.com`) — optional version checks for app updates.

## 3. Local Wi-Fi Features

Phone Setup, Wrapped Poster Share, and Local Debug Report start temporary HTTP servers bound strictly to your home Wi-Fi network while their QR dialog is open on screen and shut down immediately when closed. Nothing is uploaded to the internet.

## 4. Permissions

- **Accessibility Service (`HomeButtonService`)** *(optional)*: Used solely to detect the remote's Home key and return to Lumos. It never reads screen content, passwords, or text input.
- **Notification Listener (`MediaListener`)** *(optional)*: Used solely to read active media session metadata (song title, artist, album art, playback state) for Ambient mode synced lyrics. Regular notifications are ignored.
- **Install Unknown Apps (`REQUEST_INSTALL_PACKAGES`)** *(optional)*: Used only when you manually choose to install a newer release from GitHub Releases.

## 5. Contact

For questions or privacy requests, open an issue at [github.com/lumos-tv/lumos/issues](https://github.com/lumos-tv/lumos/issues).
