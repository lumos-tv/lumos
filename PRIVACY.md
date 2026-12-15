# Privacy Policy — Lumos for Android TV

**Last updated:** December 14, 2026

Lumos is built from the ground up with privacy as a core principle. **Lumos does not collect, store, sell, or transmit your personal data to any Lumos server.** There is no Lumos backend, no analytics SDK, no advertising SDK, and no automatic crash or usage telemetry.

## 1. Information Stored Locally on Your TV

Any settings, accounts, or preferences you configure remain strictly inside your television's local app storage:

- Account sign-in tokens for watch-tracking services you explicitly choose to connect (such as **Stremio**, **Trakt**, or **Simkl**).
- Optional API keys and preferences you enter through the local Phone Setup screen.
- Local layout choices (pinned apps, row order, weather city and temperature unit, screensaver preferences) and your on-device recommendation preferences.
- An optional rolling diagnostic log stored only on your TV, automatically scrubbed of keys, tokens, and authorization headers.

You can sign out of any connected service, clear local diagnostic logs, or uninstall Lumos at any time to permanently remove all locally stored data.

## 2. Direct Third-Party Connections

When you enable a feature or sign in to a connected service, your TV communicates directly over encrypted HTTPS with that provider under their own privacy policy:

- **Trakt**: Used only if you explicitly sign in, to sync your watch progress, history, and watched status across devices. *Lumos uses Trakt but is not endorsed or certified by Trakt.*
- **TMDB**: Used to fetch movie and TV show metadata, artwork, and trailers. *This product uses the TMDB API but is not endorsed or certified by TMDB.*
- **Stremio & Simkl**: Used only if you explicitly connect your account to sync watch progress and library items.
- **Stremio metadata (Cinemeta, metahub)**: Used to fetch catalog metadata and artwork.
- **MDBList**: Used only if you add your own MDBList key, to show IMDb, Rotten Tomatoes, Metacritic and Letterboxd ratings.
- **JustWatch**: Used to show which of your streaming services carry a title.
- **Wikidata**: Used to group titles into franchises and universes.
- **Intro and recap databases (TheIntroDB, IntroDB, SkipDB)**: Used during playback to look up skip timestamps for the episode being played. Only the title and episode identifiers are sent.
- **YouTube**: Used to play trailers and previews, using the privacy-enhanced `youtube-nocookie.com` player where possible.
- **LRCLIB**: Used to fetch synced lyrics for the song currently playing, if you enable lyrics.
- **Open-Meteo**: Used to show the weather in Ambient mode. If you don't set a city, an approximate location is looked up from your IP address (ipwho.is or GeoJS) and kept only on your TV.
- **Polar.sh**: Our payment provider for Lumos Maxima. When you activate a license key, your TV sends the key and your TV's brand and model name to Polar to check it, then re-checks it about once a week. Purchases happen on Polar's checkout page, under Polar's own privacy policy; Lumos never sees your payment details.
- **GitHub Releases**: Used when checking for or downloading app updates.

## 3. Local Wi-Fi Companion Features

Features such as **Phone Setup**, **Maxima activation**, **Wrapped Poster Share**, and **Share Debug Report** start a temporary web page accessible solely on your home Wi-Fi network while the QR code dialog is open on your TV, and shut down immediately when you close the dialog. Nothing is uploaded to the internet.

## 4. Optional Device Permissions

- **Accessibility (Home button)** *(optional)*: Used solely to detect the remote's Home key so pressing Home returns to Lumos. It never reads on-screen text, passwords, or other keys.
- **Notification Access (Now Playing)** *(optional)*: Used solely to read currently playing song metadata (title, artist, album artwork, playback state) for Ambient mode. Regular notifications are ignored.
- **Install App Updates** *(optional)*: Used only when you manually choose to install a newer Lumos release from Settings › About.

## 5. Contact

If you have questions about this Privacy Policy, please open an issue at [github.com/lumos-tv/lumos/issues](https://github.com/lumos-tv/lumos/issues).
