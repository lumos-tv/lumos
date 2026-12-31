# Privacy Policy — Lumos for Android TV

**Last updated:** December 31, 2026

Lumos is built from the ground up with privacy as a core principle. **Lumos does not collect, store, sell, or transmit your personal data to any Lumos server.** There is no Lumos backend, no analytics SDK, no advertising SDK, and no automatic crash or usage telemetry. The one count Lumos takes is an anonymous download, described in section 2, that tells how many TVs use Lumos and carries nothing about your TV.

## 1. Information Stored Locally on Your TV

Any settings, accounts, or preferences you configure remain strictly inside your television's local app storage:

- Account sign-in tokens for watch-tracking services you explicitly choose to connect (such as **Stremio**, **Trakt**, or **Simkl**), and for **YouTube** if you connect it.
- Each profile's name, picture, settings, history and recommendations, and, for a child's profile, the age you chose, the apps and titles you allowed, and the time used that day. A profile's PIN is kept only on the TV.
- Which Stremio profile each Lumos profile is linked to, if you link them, with its sign-in.
- Subtitles that Lumos put in time with a video, for a while, so the player can read them.
- Optional API keys and preferences you enter through the local Phone Setup screen.
- Local layout choices (pinned apps, row order, weather city and temperature unit, screensaver preferences) and your on-device recommendation preferences.
- An optional rolling diagnostic log stored only on your TV, automatically scrubbed of keys, tokens, and authorization headers.

You can sign out of any connected service, clear local diagnostic logs, or uninstall Lumos at any time to permanently remove all locally stored data.

## 2. Direct Third-Party Connections

When you enable a feature or sign in to a connected service, your TV communicates directly over encrypted HTTPS with that provider under their own privacy policy:

- **Trakt**: Used only if you explicitly sign in, to sync your watch progress, history, and watched status across devices. What a profile plays goes to the account that profile uses, a child's too if you signed one in. *Lumos uses Trakt but is not endorsed or certified by Trakt.*
- **TMDB**: Used to fetch movie and TV show metadata, artwork, trailers and, for children's profiles, the age ratings of each country. *This product uses the TMDB API but is not endorsed or certified by TMDB.*
- **Stremio & Simkl**: Used only if you explicitly connect your account to sync watch progress and library items.
- **Stremio metadata (Cinemeta, metahub)**: Used to fetch catalog metadata and artwork. Stremio's own services also tell Lumos where a title can be watched (WatchHub) and, if you connected Stremio, which titles you liked there.
- **Your Stremio addons**: If you connect Stremio, Lumos asks the addons you have there for streams and subtitles, as Stremio itself does.
- **OpenSubtitles (through Stremio's addon)**: Used for subtitles in sync, when your own subtitle addons have none that fits. The title, the episode and the video file's name, size and fingerprint are sent, as Stremio's player does.
- **MDBList**: Used only if you add your own MDBList key, to show IMDb, Rotten Tomatoes, Metacritic and Letterboxd ratings.
- **JustWatch**: Used to show which of your streaming services carry a title.
- **Wikidata**: Used to group titles into franchises and universes, and for awards.
- **TVmaze**: Used to look up the time an episode airs. Only the series' identifier is sent.
- **IMDb's Parents Guide (through tiffara.com)**: Used for the content notice at the start of a title and to help work out what's right for a child's age. Only the title's identifier is sent.
- **Intro and recap databases (TheIntroDB, IntroDB, SkipDB)**: Used during playback to look up skip timestamps for the episode being played. Only the title and episode identifiers and the length of the video are sent.
- **YouTube**: Used to play trailers and previews, using the privacy-enhanced `youtube-nocookie.com` player where possible, and for the YouTube tab, which asks YouTube for the channels and interests you chose there.
- **Your YouTube account**: Used only if you connect it, separately for each profile. You approve it on your phone, on Google's own page; Lumos never sees your password. It isn't an official YouTube connection: Google shows it as "YouTube on TV" and the permission covers the whole account, because YouTube offers no narrower one for this. Lumos reads your recommendations, subscriptions, watch history, Watch later and liked videos. It writes two things. The likes and dislikes you give a video from its card go to your account, and only when you press them. The videos you watch in Lumos, and how far you get, go into your YouTube history, as in any YouTube app. You can turn the history off in **Settings › Accounts and apps › More options › Update your history**. Videos that play behind Home are added after a minute, and Shorts once you've seen nearly all of them. What it reads stays on your TV, where it fills the YouTube tab and shapes your YouTube rows, and is sent to nobody else. Signing out in Lumos deletes it from the TV and cancels the permission; you can also remove it from your Google Account.
- **Spelling (Google and Wikipedia)**: When a search in Lumos finds nothing, what you typed is sent to Google's search suggestions, and to Wikipedia if those don't help, to correct the spelling.
- **Letterboxd**: Used only if you ask Lumos to bring your public ratings. Lumos reads the public feed of the username you type.
- **LRCLIB**: Used to fetch synced lyrics for the song currently playing, if you enable lyrics. The song's title and artist are sent.
- **Open-Meteo**: Used to show the weather in Ambient mode. If you don't set a city, an approximate location is looked up from your IP address (ipwho.is or GeoJS) and kept only on your TV.
- **Polar.sh**: Our payment provider for Lumos Maxima. When you activate a license key, your TV sends the key and your TV's brand and model name to Polar to check it, then re-checks it about once a week. Purchases happen on Polar's checkout page, under Polar's own privacy policy; Lumos never sees your payment details.
- **GitHub Releases**: Used when checking for or downloading app updates, and to download more profile pictures if you ask for them.
- **Usage count (GitHub)**: Now and then Lumos downloads an empty file from GitHub, whose download count tells us roughly how many TVs use Lumos and on which plan (Basic, the Maxima trial, or Maxima, bought or unlocked with a code). No identifier and nothing about your TV or what you watch is sent; GitHub sees your IP address, as it does when Lumos checks for updates.
- **Website ad downloads (GitHub)**: The Lumos website has no cookies or analytics. If you arrive from a Lumos ad, pressing a download button also downloads an empty file from GitHub, whose download count tells us how many downloads the ads brought. Nothing about you is recorded.

## 3. Local Wi-Fi Companion Features

Features such as **Phone Setup**, **Maxima activation**, **Wrapped Poster Share**, and **Share Debug Report** start a temporary web page accessible solely on your home Wi-Fi network while the QR code dialog is open on your TV, and shut down immediately when you close the dialog. Nothing is uploaded to the internet. The page's address ends in a code that only the TV's screen shows, new each time. Your phone loads the page's typeface from Google Fonts.

**Report a Problem** also opens on your phone. It prepares an email to lumosm.tv@gmail.com with your TV's model, its Lumos version and the last part of the diagnostic log already in it. Nothing is sent unless you send that email yourself, from your own address, and you can read and change it first.

## 4. Optional Device Permissions

None of these permissions send anything off your TV. What they see is used on the spot and is not stored or logged.

- **Accessibility (Home button and player controls)** *(optional)*: Lets Lumos react to a few remote keys and know which app is in front. It cannot read anything on screen (`canRetrieveWindowContent` is off) and never sees passwords or text you type.
  - **Keys it acts on:** Home (to open Lumos); and, only while Lumos's own skip button or "Opening…" screen is showing over another app: OK, Back, Left and Right (to press Skip, close it, or go back to Lumos). While a player is open, Lumos also notices *that* a key was pressed (not which, apart from volume, Home and power, which are ignored) so it can move its skip button out of the way of the player's controls, and any key closes the "Opening…" screen. Every key is passed on to your TV as normal unless Lumos uses it.
  - **Which app is open:** the name of the app that comes to the front, so Lumos can send Home back to Lumos and know when Stremio's player opens or closes.
- **Notification Access (Now Playing and player)** *(optional)*: Reads what's playing through Android's media controls: song title, artist, artwork and playback state for Ambient mode and lyrics, and the position in the episode playing in Stremio so Lumos can show Skip intro, Skip recap and Next episode. From YouTube apps it reads the title, the channel and the position, to learn what you like and to pick up a long video where you left it; to find that video, its title and channel are searched on YouTube. You can turn that off in Settings › Your taste › Learn from YouTube apps. It also pauses Lumos's trailers when another app starts playing. Regular notifications are ignored.
- **Install App Updates** *(optional)*: Lets Lumos install its own updates from GitHub Releases. **Automatic updates are on by default**: when a new release is out, Lumos downloads it and installs it while you're not using it. You can turn this off in **Settings › Help and backup › Automatic updates**, and then Lumos only installs an update when you choose it.

## 5. How Lumos Is Built

Lumos is made by one independent developer with the help of AI coding tools (such as Cursor and Claude). Every feature is designed, reviewed and tested on real TVs by a person before it ships. If anything in this policy doesn't match what the app does, please tell us and we'll fix whichever one is wrong.

## 6. Contact

If you have questions about this Privacy Policy, write to [lumosm.tv@gmail.com](mailto:lumosm.tv@gmail.com) or open an issue at [github.com/lumos-tv/lumos/issues](https://github.com/lumos-tv/lumos/issues).
