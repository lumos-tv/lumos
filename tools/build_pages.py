#!/usr/bin/env python3
"""Builds the comparison and guide pages into docs/.

Run from the repo root:  python3 tools/build_pages.py
Each page is plain HTML. Edit the text below, run the script, commit docs/.
"""
import json
import pathlib

SITE = "https://lumos-tv.github.io/lumos/"
UPDATED = "2026-12-16"
UPDATED_TEXT = "December 2026"
DOCS = pathlib.Path(__file__).resolve().parent.parent / "docs"
ISSUES = "https://github.com/lumos-tv/lumos/issues/new/choose"

WORDMARK = (
    '<svg width="13" height="35" viewBox="0 0 44 118" fill="none" aria-hidden="true" style="margin-top:-2px">'
    '<defs><radialGradient id="ng" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#FFFDF5" stop-opacity=".95"/>'
    '<stop offset="30%" stop-color="#FFEAA6" stop-opacity=".55"/><stop offset="100%" stop-color="#F5CF76" stop-opacity="0"/></radialGradient></defs>'
    '<circle cx="27" cy="20" r="36" fill="url(#ng)"/><path d="M23.5 24 L30.5 24 L32.2 102 L21.8 102 Z" fill="#fff"/>'
    '<circle cx="27" cy="102" r="5.2" fill="#fff"/><circle cx="27" cy="20" r="5.6" fill="#FFFDF5"/></svg><span>umos</span>'
)

GET = """
<section class="get">
  <h2>If you want to try Lumos</h2>
  <p>On your TV, open the <b>Downloader</b> app and enter <b class="code">5170614</b>. That downloads Lumos Setup, which installs Lumos. The basic home screen is free and every install starts with seven days of everything. The <a href="{root}#install">install steps</a> are on the home page.</p>
  <p><a class="btn" href="{root}LumosSetup.apk">Download Lumos Setup</a></p>
</section>
"""

CORRECTIONS = (
    '<div class="note"><p>I make Lumos, so read this with that in mind. I checked the facts about the other '
    'launchers in ' + UPDATED_TEXT + '. If something here is wrong or out of date, '
    '<a href="' + ISSUES + '">tell me</a> and I will fix it.</p></div>'
)

PAGES = []


def page(path, title, h1, desc, body, crumbs, faq=None, kind="Article"):
    PAGES.append(dict(path=path, title=title, h1=h1, desc=desc, body=body, crumbs=crumbs, faq=faq or [], kind=kind))


# --------------------------------------------------------------------------- compare hub
page(
    "compare/",
    "Lumos compared with Projectivy, Plume and the Google TV home screen",
    "Lumos compared with other Android TV launchers",
    "An honest comparison of Lumos with Projectivy Launcher, Plume Launcher and the stock Google TV home screen: price, ads, recommendations, Stremio support and setup.",
    """
<p class="lede">There are several good launchers for Android TV and Google TV. They are built for different people, and Lumos is not the right one for everybody. This page shows the differences so you can choose.</p>
""" + CORRECTIONS + """
<h2>The short version</h2>
<ul>
  <li><b>Projectivy Launcher</b> is the one to get if you want to customize everything: wallpapers, icons, categories, HDMI inputs. It is on the Play Store and most of it is free.</li>
  <li><b>Plume Launcher</b> is the one to get if you want something tiny and open source that shows your apps and your next episode, and nothing else.</li>
  <li><b>Lumos</b> is for people who want the home screen to be about films and series: recommendations, a page for every title, and extras for Stremio. It is closed source, and most features need a one-time upgrade.</li>
  <li><b>The Google TV home screen</b> is still the simplest choice if you don't mind the ads, or if you use profiles for children.</li>
</ul>

<h2>Side by side</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy</th><th>Plume</th><th>Google TV home</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free basic version. $9.99 once for everything.</td><td>Free. Optional one-time premium.</td><td>Free.</td><td>Included with the TV.</td></tr>
<tr><th>Ads on the home screen</th><td>None.</td><td>None.</td><td>None.</td><td>Yes: sponsored titles and promotions.</td></tr>
<tr><th>Where you get it</th><td>A file you download to the TV.</td><td>Google Play Store.</td><td>A file you download. A Play Store version is in testing.</td><td>Already there.</td></tr>
<tr><th>Open source</th><td>No.</td><td>No.</td><td>Yes (GPL).</td><td>No.</td></tr>
<tr><th>Main idea</th><td>Films and series first, apps second.</td><td>Apps first, with deep customization.</td><td>Apps and your next episode, as light as possible.</td><td>Google's recommendations across your services.</td></tr>
<tr><th>Recommendations</th><td>Computed on the TV from what you watch.</td><td>Shows the rows that your apps publish.</td><td>None.</td><td>From your Google account.</td></tr>
<tr><th>Continue watching</th><td>From Stremio, Trakt and Simkl, merged into one row.</td><td>From apps that publish it to Android TV.</td><td>From apps that publish it to Android TV.</td><td>From apps that publish it to Android TV.</td></tr>
<tr><th>Stremio</th><td>One-press play, skip intro and recap, next episode.</td><td>Opens it as an app.</td><td>Opens it as an app, and shows its Continue watching.</td><td>Opens it as an app.</td></tr>
<tr><th>Customization</th><td>Rows and their order, pinned apps.</td><td>The most of any launcher.</td><td>Very little, on purpose.</td><td>Very little.</td></tr>
<tr><th>Languages</th><td>English only.</td><td>Many.</td><td>Several.</td><td>Many.</td></tr>
</tbody></table></div>

<h2>Read more</h2>
<div class="list">
  <a href="projectivy-launcher/"><b>Lumos vs Projectivy Launcher</b><span>Customization against recommendations</span></a>
  <a href="plume-launcher/"><b>Lumos vs Plume Launcher</b><span>A 0.5 MB launcher against a full one</span></a>
  <a href="google-tv-home/"><b>Lumos vs the Google TV home screen</b><span>What you gain and what you give up</span></a>
</div>
""",
    [("Compare", None)],
)

# --------------------------------------------------------------------------- projectivy
page(
    "compare/projectivy-launcher/",
    "Lumos vs Projectivy Launcher: which Android TV launcher fits you",
    "Lumos vs Projectivy Launcher",
    "Projectivy Launcher is the most customizable Android TV launcher. Lumos is built around recommendations and Stremio. Here is how they differ, and when Projectivy is the better choice.",
    """
<p class="lede">Projectivy is the launcher most people recommend, and for good reason. If you are deciding between the two, the question is simple: do you want a home screen you can shape in every detail, or one that tells you what to watch?</p>
""" + CORRECTIONS + """
<h2>Choose Projectivy if</h2>
<ul>
  <li>You want to install from the Play Store and be done in a minute.</li>
  <li>You want to control how everything looks: wallpapers, icon shapes, categories, spacing.</li>
  <li>You want your HDMI inputs on the home screen.</li>
  <li>You want it in your own language. Lumos is English only for now.</li>
  <li>You want to pay nothing. Most of Projectivy is free.</li>
</ul>

<h2>Choose Lumos if</h2>
<ul>
  <li>You want the home screen to suggest things, based on what you finish and what you drop. Lumos computes this on the TV, with no account.</li>
  <li>You use Stremio. Lumos starts a stream that fits your quality and language in one press, and shows Skip intro and Next episode over Stremio's player.</li>
  <li>You want a full page for each film or series, with ratings from four sites, trailers and season recaps.</li>
  <li>You want one Continue watching row from Stremio, Trakt and Simkl together.</li>
</ul>

<figure><img src="{root}assets/v3/home-recs-960.webp" alt="The Lumos home screen showing a Because you watched row" width="960" height="540" loading="lazy" /><figcaption>Lumos Home. The row comes from what was watched on this TV.</figcaption></figure>

<h2>Where they differ</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy Launcher</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free basic version. $9.99 once unlocks recommendations, Discover and the Stremio features.</td><td>Free. An optional one-time purchase unlocks extra options.</td></tr>
<tr><th>Install</th><td>Download Lumos Setup to the TV. It installs Lumos.</td><td>Google Play Store.</td></tr>
<tr><th>What the home screen shows</th><td>A large view of the title in focus, then rows of films and series, then apps.</td><td>Your apps in categories, plus the rows that apps publish.</td></tr>
<tr><th>Recommendations</th><td>Its own, computed on the TV.</td><td>Whatever your apps publish to Android TV.</td></tr>
<tr><th>Customization</th><td>Which rows, their order, pinned apps.</td><td>Almost everything.</td></tr>
<tr><th>HDMI inputs</th><td>No.</td><td>Yes.</td></tr>
<tr><th>Languages</th><td>English.</td><td>Many.</td></tr>
<tr><th>Track record</th><td>New. Still at version 0.9.</td><td>Several years old, with a large user base.</td></tr>
</tbody></table></div>

<h2>The Home button</h2>
<p>Neither launcher can truly replace the system one, because Google TV does not let you pick a default home app. Both use an accessibility service that notices the Home key and opens the launcher.</p>
<p>The difference is in how you get there. Projectivy comes from the Play Store, so Android lets you turn its service on. Lumos comes from a downloaded file, and Android 13 and newer block the accessibility switch for apps installed that way. Lumos Setup exists to get around this: it installs Lumos the way a store does. There is a <a href="{root}guides/android-tv-home-button-launcher/">separate guide</a> about this problem.</p>

<h2>Can I keep both?</h2>
<p>Yes. They are normal apps and can both be installed. Only one should handle the Home button at a time, so turn the accessibility service on for the one you want.</p>
""",
    [("Compare", "compare/"), ("Projectivy Launcher", None)],
    faq=[
        ("Is Lumos a Projectivy alternative?", "Yes, but with a different focus. Projectivy is built around apps and customization. Lumos is built around films and series: recommendations computed on the TV, title pages, and extras for Stremio."),
        ("Is Projectivy free?", "Most of Projectivy Launcher is free. An optional one-time purchase unlocks extra options. Lumos has a free basic version and a $9.99 one-time upgrade."),
        ("Can I install Lumos and Projectivy at the same time?", "Yes. Both are normal apps. Turn on the accessibility service only for the one that should open with the Home button."),
    ],
)

# --------------------------------------------------------------------------- plume
page(
    "compare/plume-launcher/",
    "Lumos vs Plume Launcher: a small launcher or a full one",
    "Lumos vs Plume Launcher",
    "Plume Launcher is a 0.5 MB open-source launcher that shows your apps and your next episode. Lumos adds recommendations, title pages and Stremio playback. Here is when each one makes sense.",
    """
<p class="lede">Plume and Lumos start from the same complaint, that the Google TV home screen is full of things you didn't ask for. They answer it in opposite ways. Plume removes almost everything. Lumos replaces it with its own catalog.</p>
""" + CORRECTIONS + """
<h2>Choose Plume if</h2>
<ul>
  <li>You want the lightest launcher you can get. Plume is about half a megabyte.</li>
  <li>You care that the code is open. Plume is GPL and on GitHub. Lumos is closed source.</li>
  <li>You only want your apps and a Continue watching row, and you know what you are going to watch.</li>
  <li>You want it free, with nothing to unlock.</li>
  <li>You want aerial video screensavers.</li>
</ul>

<h2>Choose Lumos if</h2>
<ul>
  <li>You often don't know what to watch. Lumos recommends titles, and has a Discover screen with moods and filters.</li>
  <li>You want to press Play on the home screen and have Stremio start the right stream, then skip the intro.</li>
  <li>You want to read about a title before you start it: ratings, cast, trailer, where it's streaming.</li>
</ul>

<figure><img src="{root}assets/v3/discover-960.webp" alt="The Lumos Discover screen with moods and a match score" width="960" height="540" loading="lazy" /><figcaption>Discover in Lumos. Plume has nothing like this, by design.</figcaption></figure>

<h2>Where they differ</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Plume Launcher</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free basic version. $9.99 once for everything.</td><td>Free.</td></tr>
<tr><th>Source code</th><td>Closed.</td><td>Open (GPL).</td></tr>
<tr><th>Size</th><td>About 7 MB.</td><td>About 0.5 MB.</td></tr>
<tr><th>Home screen</th><td>Artwork of the title in focus, rows of films and series, apps.</td><td>Your favorite apps and your next episode.</td></tr>
<tr><th>Continue watching</th><td>Read from your Stremio, Trakt and Simkl accounts.</td><td>Read from Android TV's own Watch Next list, which includes Stremio and Nuvio.</td></tr>
<tr><th>Recommendations and search</th><td>Yes, both its own.</td><td>No.</td></tr>
<tr><th>Network use</th><td>Fetches artwork and ratings, and talks to the services you connect.</td><td>Very little.</td></tr>
<tr><th>Home button on Android 13+</th><td>Lumos Setup handles it. No computer needed.</td><td>Needs a permission granted by adb, or the allow option in Settings where the TV has one.</td></tr>
<tr><th>Languages</th><td>English.</td><td>Several, including Spanish.</td></tr>
</tbody></table></div>

<h2>About memory and speed</h2>
<p>Plume will always use less memory than Lumos. It draws a few icons, and Lumos draws artwork and plays trailers. On a TV that struggles with its own launcher, Plume is the safer choice.</p>
<p>Lumos is still usable on modest hardware. I test every release on a TCL TV with 2.4 GB of memory.</p>
""",
    [("Compare", "compare/"), ("Plume Launcher", None)],
    faq=[
        ("Is Plume Launcher open source?", "Yes. Plume Launcher is released under the GPL and its code is on GitHub. Lumos is closed source."),
        ("Which is lighter, Plume or Lumos?", "Plume. It is about 0.5 MB and draws very little. Lumos is about 7 MB and shows artwork, trailers and recommendations."),
        ("Does Plume show Stremio's Continue watching?", "Yes, through Android TV's Watch Next list. Lumos reads it from your Stremio account and can also start the stream and show Skip intro."),
    ],
)

# --------------------------------------------------------------------------- stock
page(
    "compare/google-tv-home/",
    "Lumos vs the Google TV home screen: what you gain and what you lose",
    "Lumos vs the Google TV home screen",
    "What changes when you replace the stock Google TV home screen with Lumos: no ads and local recommendations, but no kids profiles and no Live tab. The stock launcher stays installed.",
    """
<p class="lede">The Google TV home screen works, and for many people it is fine. The usual reasons to replace it are the sponsored banner at the top, rows you can't remove, and the feeling that it gets slower with every update.</p>

<h2>What you gain</h2>
<ul>
  <li><b>No ads.</b> Lumos has no sponsored titles and nobody can buy a place on your screen.</li>
  <li><b>Recommendations that stay on the TV.</b> Google's come from your Google account. Lumos computes its own from what you watch on this TV and does not upload anything.</li>
  <li><b>Rows you control.</b> You choose which rows exist and in what order.</li>
  <li><b>Stremio as a first-class source.</b> Google TV treats Stremio as just another app.</li>
</ul>

<h2>What you give up</h2>
<p>Be sure these don't matter to you before you switch.</p>
<ul>
  <li><b>Profiles and kids profiles.</b> Lumos has one history per TV and no parental controls.</li>
  <li><b>The Live tab and free channels.</b> Lumos does not show live TV.</li>
  <li><b>Your Google watchlist</b> on the home screen. Lumos uses Stremio, Trakt or Simkl lists.</li>
  <li><b>Recommendations inside paid services.</b> Google knows more about what Netflix or Disney+ are promoting. Lumos shows what is new on your services and opens titles in their apps, but its picks come from your history.</li>
  <li><b>Support.</b> The stock home screen is maintained by Google. Lumos is maintained by one person.</li>
</ul>

<figure><img src="{root}assets/v3/details-960.webp" alt="A title page in Lumos with ratings, seasons and cast" width="960" height="540" loading="lazy" /><figcaption>A title page in Lumos.</figcaption></figure>

<h2>Nothing is removed</h2>
<p>Lumos does not delete or disable the Google TV home screen. It is installed next to it, and the Home button opens Lumos while its accessibility service is on. Turn the service off, or uninstall Lumos, and the TV behaves as before.</p>
<p>Some guides tell you to disable Google's launcher with adb. I would not. Parts of Settings and voice search depend on it on some TVs, and a system update can leave you with no home screen at all.</p>

<h2>If you only want fewer ads</h2>
<p>You may not need a launcher. Google TV has an apps-only mode that removes most recommendations. The guide on <a href="{root}guides/remove-google-tv-ads/">removing ads from the Google TV home screen</a> explains it, with what you lose.</p>
""",
    [("Compare", "compare/"), ("Google TV home screen", None)],
    faq=[
        ("Does Lumos delete the Google TV launcher?", "No. The stock home screen stays installed and untouched. Turn off Lumos's accessibility service or uninstall Lumos to go back."),
        ("Does Lumos have kids profiles?", "No. Lumos keeps one history per TV and has no parental controls. If you rely on Google TV kids profiles, keep the stock home screen."),
    ],
)

# --------------------------------------------------------------------------- guides hub
page(
    "guides/",
    "Guides for Android TV and Google TV home screens",
    "Guides",
    "Practical guides about Android TV and Google TV home screens: removing ads, making the Home button open another launcher, and putting Stremio on the home screen.",
    """
<p class="lede">Notes on problems I ran into while building a launcher. Most of them apply to any launcher, not only Lumos.</p>
<div class="list">
  <a href="remove-google-tv-ads/"><b>How to remove ads from the Google TV home screen</b><span>Apps-only mode, or a different launcher</span></a>
  <a href="android-tv-home-button-launcher/"><b>Why the Home button ignores your new launcher</b><span>Restricted settings on Android 13 and newer, and three ways around them</span></a>
  <a href="stremio-android-tv-home-screen/"><b>Stremio on your TV's home screen</b><span>Continue watching, one-press play and skip intro</span></a>
</div>
<h2>Comparisons</h2>
<div class="list">
  <a href="{root}compare/"><b>Lumos compared with other launchers</b><span>Projectivy, Plume and the Google TV home screen, side by side</span></a>
</div>
""",
    [("Guides", None)],
    kind="CollectionPage",
)

# --------------------------------------------------------------------------- remove ads
page(
    "guides/remove-google-tv-ads/",
    "How to remove ads from the Google TV home screen (2026)",
    "How to remove ads from the Google TV home screen",
    "Two ways to get rid of ads and sponsored rows on Google TV: apps-only mode in Settings, or a different launcher such as Projectivy, Plume or Lumos. What each one costs you.",
    """
<p class="lede">You can't switch off the ads on the Google TV home screen with a single setting. There are two real options. One is built in and takes a minute. The other is to use a different home screen.</p>

<h2>Option 1: apps-only mode</h2>
<p>This is Google's own setting. It hides the recommendation rows and leaves your apps.</p>
<ol>
  <li>Open <b>Settings</b> on the TV.</li>
  <li>Go to <b>Accounts &amp; sign-in</b> and select your account.</li>
  <li>Turn on <b>Apps-only mode</b> and confirm.</li>
</ol>
<p>What you lose:</p>
<ul>
  <li>Google's recommendations and the Continue watching row.</li>
  <li>Your watchlist, and films you bought from Google, on the home screen.</li>
  <li>Voice search results from Google Assistant.</li>
</ul>
<p>The home screen becomes a featured banner and a row of apps. On some TVs the banner still shows promoted titles, so this reduces ads and does not always remove them.</p>

<h3>On older Android TV (not Google TV)</h3>
<p>Go to <b>Settings › Device Preferences › Home screen</b>. There you can turn off video and audio previews and remove channels from apps you don't use. The sponsored row at the top usually stays.</p>

<h2>Option 2: a different launcher</h2>
<p>A launcher is an app that draws its own home screen. The ads belong to Google's home screen, so they are not there on another one. Your apps, your accounts and your settings stay the same.</p>
<p>Three that are worth a look:</p>
<ul>
  <li><b>Projectivy Launcher.</b> On the Play Store, mostly free, and very customizable. A good default choice.</li>
  <li><b>Plume Launcher.</b> Open source and about half a megabyte. It shows your apps and your next episode.</li>
  <li><b>Lumos.</b> The one I make. It shows recommendations computed on the TV and has extras for Stremio. The basic version is free.</li>
</ul>
<p>The <a href="{root}compare/">comparison page</a> puts them side by side.</p>

<h3>The catch: the Home button</h3>
<p>Google TV has no setting for a default home app. A launcher opens with the Home button only through an accessibility service, and on Android 13 and newer that switch can be blocked for apps you installed from a file. If your launcher keeps losing to Google's when you press Home, read <a href="{root}guides/android-tv-home-button-launcher/">why the Home button ignores your new launcher</a>.</p>

<h2>What I would not do</h2>
<p>Some guides suggest disabling Google's launcher package with adb. It works until it doesn't. On some TVs parts of Settings and voice search stop working, and after a system update you can end up with a black screen where the home screen was. A launcher that sits on top is safer, because you can always go back.</p>
<p>Blocking ad servers on your router helps with ads inside some apps. It does little for the home screen, because the promoted titles come from the same servers as the rest of the content.</p>
""",
    [("Guides", "guides/"), ("Remove Google TV ads", None)],
    faq=[
        ("Can you turn off ads on Google TV?", "Not completely with a setting. Apps-only mode (Settings, Accounts & sign-in, your account) removes the recommendation rows, though a featured banner can remain. A different launcher such as Projectivy, Plume or Lumos has no Google ads at all."),
        ("What do you lose in Google TV apps-only mode?", "Google's recommendations, the Continue watching row, your watchlist and purchased films on the home screen, and Assistant voice search results."),
        ("Is it safe to disable the Google TV launcher with adb?", "It is risky. Parts of Settings and voice search depend on it on some TVs, and a system update can leave the TV without a home screen. Using another launcher on top is safer."),
    ],
)

# --------------------------------------------------------------------------- home button
page(
    "guides/android-tv-home-button-launcher/",
    "Why the Home button ignores your new Android TV launcher, and how to fix it",
    "Why the Home button ignores your new launcher",
    "On Android 13 and newer TVs, the accessibility switch a launcher needs is blocked for sideloaded apps (restricted settings). Three fixes: allow restricted settings, one adb command, or a store-style installer.",
    """
<p class="lede">You installed a launcher on your Google TV, opened it, liked it, and pressed Home. Google's home screen came back. This is the most common problem with launchers on newer TVs, and it has a specific cause.</p>

<h2>Why it happens</h2>
<p>Phones let you choose a default home app. Most Android TV and Google TV devices don't. So launchers use a workaround: an <b>accessibility service</b> that notices when you press Home and opens the launcher instead.</p>
<p>Since Android 13, the system blocks that switch for apps installed from a downloaded file. When you try to turn the service on, it is greyed out, or you see <b>Restricted setting: for your security, this setting is currently unavailable</b>. Google added this to stop malware on phones. On a TV, it mostly stops launchers.</p>
<p>Apps installed from the Play Store are not restricted. That is why a Play Store launcher works on the first try and a sideloaded one doesn't.</p>

<h2>Fix 1: allow restricted settings</h2>
<ol>
  <li>Try to turn on the launcher's accessibility service once, so the warning appears. Android only offers the next step after that.</li>
  <li>Open <b>Settings › Apps</b>, choose the launcher, and look for <b>Allow restricted settings</b>. On phones it is in the three-dot menu at the top right.</li>
  <li>Go back to <b>Accessibility</b> and turn the service on.</li>
</ol>
<p>Many TVs don't show this option at all, because the TV version of Settings has no three-dot menu. If you can't find it, use one of the next two fixes.</p>

<h2>Fix 2: one adb command</h2>
<p>If you have a computer with adb, and developer options and network debugging are on, run this with the launcher's package name:</p>
<p><code>adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow</code></p>
<p>For Lumos the package name is <code>dev.lumos.launcher</code>. After that the accessibility switch works normally. This is for Android 13 and 14. You have to run it again if you uninstall and reinstall the app.</p>

<h2>Fix 3: install it the way a store does</h2>
<p>The restriction depends on <i>how</i> the app was installed. An app that arrives through a proper installer session, which is what app stores use, is not restricted.</p>
<p>This is what <b>Lumos Setup</b> does. It is a small app whose only job is to download Lumos and install it that way, so the Home button works with no computer and no hidden menu. It does nothing in the background and you can uninstall it afterwards.</p>

<h2>It worked, then stopped</h2>
<p>If the Home button opened your launcher for a while and then went back to Google's, the accessibility service was probably stopped. Check these:</p>
<ul>
  <li><b>After a restart or an app update.</b> Some brands, TCL among them, stop apps from starting on their own, so the service never comes back. Look in the TV's app settings for an <b>auto-start</b> permission and allow it for the launcher.</li>
  <li><b>After a system update.</b> A Google TV update can reset accessibility services. Turn it back on.</li>
</ul>

<h2>Is the accessibility service safe?</h2>
<p>It is fair to ask, because accessibility services can be powerful. A launcher needs very little: to know that Home was pressed and which app is in front. Check what the launcher you use declares. Lumos's service cannot read what is on screen and never sees text you type. The details are in its <a href="https://github.com/lumos-tv/lumos/blob/main/PRIVACY.md">privacy policy</a>.</p>
""",
    [("Guides", "guides/"), ("Home button and launchers", None)],
    faq=[
        ("Why does the Home button still open Google TV after I install a launcher?", "Google TV has no default home app setting. Launchers use an accessibility service to catch the Home key, and on Android 13 and newer that switch is blocked for apps installed from a file until you allow restricted settings."),
        ("How do I allow restricted settings on Android TV?", "Try to enable the accessibility service once, then open Settings, Apps, the launcher, and choose Allow restricted settings. If your TV does not show it, run: adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow."),
        ("Why does a Play Store launcher work when a sideloaded one does not?", "The restricted settings rule only applies to apps installed from a downloaded file. Apps installed by a store, or by an installer that uses the same method such as Lumos Setup, are not restricted."),
    ],
)

# --------------------------------------------------------------------------- stremio
page(
    "guides/stremio-android-tv-home-screen/",
    "Stremio on your TV's home screen: Continue watching, one-press play, skip intro",
    "Stremio on your TV's home screen",
    "How to get Stremio's Continue watching on the Android TV or Google TV home screen, start the right stream in one press, and skip intros. What Lumos does, how it works and where it falls short.",
    """
<p class="lede">Stremio on a TV is good at finding things and less good at the daily routine. To continue a series you open the app, find the show, pick the episode, pick a stream and wait. This page explains how to shorten that, and how Lumos does it.</p>

<h2>Continue watching on the home screen</h2>
<p>There are two ways to get it there.</p>
<ul>
  <li><b>Through Android TV.</b> Apps can publish what you were watching to a system list called Watch Next. A launcher that reads that list, such as Plume or the Google TV home screen, shows whatever the app published.</li>
  <li><b>Through your Stremio account.</b> Lumos signs in to Stremio with a code from your phone and reads your library directly. It then shows the same Continue watching you see inside Stremio, with progress, on any TV where you are signed in.</li>
</ul>
<p>If you also use Trakt or Simkl, Lumos merges the three into one row and removes the duplicates.</p>

<h2>One-press play</h2>
<p>Stremio asks you to pick a stream each time. Lumos has a feature called Instant Play that does the picking. You set your preferred quality and language once. When you press Play, Lumos asks your Stremio addons for streams, chooses the best match and hands it to Stremio's player.</p>
<p>It only uses the addons you already have in Stremio. Lumos does not provide streams or addons of its own. If you prefer to choose, a setting makes Play always open the stream list instead.</p>

<figure><img src="{root}assets/v3/home-hawkeye-960.webp" alt="Lumos Home with a series in focus and a Continue watching row" width="960" height="540" loading="lazy" /><figcaption>Continue watching on Lumos Home, read from the Stremio library.</figcaption></figure>

<h2>Skip intro, skip recap and next episode</h2>
<p>While Stremio is playing, Lumos shows a small Skip button over the player at the right moment. This is how it works:</p>
<ul>
  <li>The timestamps come from community databases of intro and recap times (TheIntroDB, IntroDB and SkipDB). Lumos sends them only the title and episode identifiers.</li>
  <li>Lumos reads the playback position through Android's media controls. That is why it asks for notification access.</li>
  <li>When you press Skip, it seeks Stremio's player to the end of the intro.</li>
</ul>
<p>The limit is coverage. Popular series are well covered and obscure ones often are not. When no timestamp exists, no button appears.</p>

<h2>Stremio Origin and Nuvio</h2>
<p>Lumos also works with the two alternative clients, with differences.</p>
<ul>
  <li><b>Stremio Origin.</b> Play opens the title straight in Origin. It resumes the stream you had, or starts the best one if you turned on "Play the best stream automatically" in Origin. Origin shows its own Skip intro and Next episode, so Lumos stays out of the way. Turn off Profiles › Ask at start in Origin, or every launch stops at the profile picker.</li>
  <li><b>Nuvio.</b> Play opens the exact film or episode on Nuvio's stream list. Turn on stream auto-play in Nuvio for instant playback. Connect Trakt in both to keep your history in sync.</li>
</ul>

<h2>What Lumos does not do</h2>
<ul>
  <li>It is not a Stremio client. You still need Stremio, Origin or Nuvio installed to play anything.</li>
  <li>It does not come with addons or content.</li>
  <li>Instant Play and skipping are part of the paid upgrade. They are included in the seven-day trial.</li>
</ul>
""",
    [("Guides", "guides/"), ("Stremio on the home screen", None)],
    faq=[
        ("How do I get Stremio's Continue watching on the Google TV home screen?", "Use a launcher that shows it. Launchers such as Plume read Android TV's Watch Next list. Lumos signs in to your Stremio account and shows your library's Continue watching directly, merged with Trakt and Simkl if you use them."),
        ("Can you skip intros in Stremio on Android TV?", "With Lumos, yes for episodes covered by community intro databases. Lumos shows a Skip button over Stremio's player and seeks past the intro. Stremio Origin has its own skip button."),
        ("Does Lumos provide streams or addons?", "No. Lumos uses the addons already installed in your Stremio account and plays through Stremio, Stremio Origin or Nuvio."),
    ],
)


# --------------------------------------------------------------------------- render
def render(p):
    depth = p["path"].count("/")
    root = "../" * depth
    url = SITE + p["path"]
    crumbs_html = '<a href="%s">Lumos</a>' % root
    ld_items = [{"@type": "ListItem", "position": 1, "name": "Lumos", "item": SITE}]
    for i, (name, href) in enumerate(p["crumbs"], start=2):
        if href:
            crumbs_html += ' / <a href="%s%s">%s</a>' % (root, href, name)
            ld_items.append({"@type": "ListItem", "position": i, "name": name, "item": SITE + href})
        else:
            crumbs_html += " / " + name
            ld_items.append({"@type": "ListItem", "position": i, "name": name, "item": url})
    ld = [
        {
            "@context": "https://schema.org", "@type": p["kind"], "headline": p["h1"], "description": p["desc"],
            "url": url, "mainEntityOfPage": url, "dateModified": UPDATED, "datePublished": UPDATED, "inLanguage": "en",
            "image": SITE + "assets/v3/og-image.jpg",
            "author": {"@type": "Person", "name": "The Lumos developer", "url": "https://github.com/lumos-tv"},
            "publisher": {"@type": "Organization", "name": "Lumos", "url": SITE},
        },
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld_items},
    ]
    faq_html = ""
    if p["faq"]:
        ld.append({
            "@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]],
        })
        faq_html = "<h2>Short answers</h2>\n" + "\n".join("<h3>%s</h3>\n<p>%s</p>" % (q, a) for q, a in p["faq"])
    ld_html = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    is_hub = p["kind"] == "CollectionPage"
    by = "" if is_hub else '<p class="by">By the developer of Lumos · Updated %s</p>' % UPDATED_TEXT
    body = p["body"].replace("{root}", root)
    get = "" if is_hub else GET.replace("{root}", root)
    esc = lambda t: t.replace("&", "&amp;").replace('"', "&quot;")
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}" />
<link rel="canonical" href="{url}" />
<meta name="robots" content="index, follow, max-image-preview:large" />
<meta name="theme-color" content="#0b0b0d" />
<meta name="color-scheme" content="dark" />
<meta property="og:type" content="article" />
<meta property="og:site_name" content="Lumos" />
<meta property="og:title" content="{esc(p['h1'])}" />
<meta property="og:description" content="{esc(p['desc'])}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE}assets/v3/og-image.jpg" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" type="image/png" sizes="512x512" href="{root}assets/lumos-mark.png" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600&display=swap" rel="stylesheet" />
<link rel="stylesheet" href="{root}assets/pages.css" />
{ld_html}
</head>
<body>
<header class="bar">
  <a class="wm" href="{root}" aria-label="Lumos home">{WORDMARK}</a>
  <nav class="links" aria-label="Main">
    <a href="{root}#why">Features</a>
    <a href="{root}compare/">Compare</a>
    <a href="{root}guides/">Guides</a>
    <a class="btn" href="{root}LumosSetup.apk">Download</a>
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
  <nav aria-label="Footer">
    <a href="{root}">Home</a>
    <a href="{root}compare/">Compare</a>
    <a href="{root}guides/">Guides</a>
    <a href="https://github.com/lumos-tv/lumos/releases">Releases</a>
    <a href="https://github.com/lumos-tv/lumos/blob/main/PRIVACY.md">Privacy</a>
    <a href="https://github.com/lumos-tv/lumos">GitHub</a>
  </nav>
  <p>Lumos is an independent project. Projectivy Launcher, Plume Launcher, Stremio, Nuvio, Trakt and Simkl belong to their owners and are not affiliated with Lumos. Android TV and Google TV are trademarks of Google LLC.</p>
</footer>
</body>
</html>
"""
    out = DOCS / p["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    return url


def main():
    urls = [render(p) for p in PAGES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
          f"  <url><loc>{SITE}</loc><lastmod>{UPDATED}</lastmod><priority>1.0</priority></url>"]
    for u in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>{UPDATED}</lastmod><priority>0.7</priority></url>")
    sm.append("</urlset>")
    (DOCS / "sitemap.xml").write_text("\n".join(sm) + "\n")
    print("built", len(urls), "pages")


if __name__ == "__main__":
    main()
