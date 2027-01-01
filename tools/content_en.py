"""English text of the comparison and guide pages (the source the translations follow).

Placeholders in the HTML: {root} is the home page of this language (links to other
pages), {site} is the top of the site (images, CSS, the APK).
"""
import features
from site_common import ISSUES, UPDATED_ON, collector

LANG = "en"            # folder and hreflang
HTML_LANG = "en"       # <html lang>, JSON-LD inLanguage
NAME = "English"       # as shown in the language switcher
UPDATED_TEXT = "December 2026"
UPDATED_ON_TEXT = {k: "January 2027" for k in UPDATED_ON}

UI = {
    "home_aria": "Lumos home",
    "nav_aria": "Main",
    "features": "Features",
    "compare": "Compare",
    "guides": "Guides",
    "faq": "FAQ",
    "download": "Download",
    "by": "By the developer of Lumos · Updated %s",
    "short_answers": "Short answers",
    "footer_aria": "Footer",
    "home": "Home",
    "releases": "Releases",
    "privacy": "Privacy",
    "lang_aria": "Language",
    "owner": "Lumos is made and owned by Lumos.",
    "legal": "Lumos is an independent project. Projectivy Launcher, Plume Launcher, Stremio, Nuvio, Trakt and Simkl belong to their owners and are not affiliated with Lumos. Android TV and Google TV are trademarks of Google LLC.",
}

GET = """
<section class="get">
  <h2>If you want to try Lumos</h2>
  <p>On your TV, open the <b>Downloader</b> app and enter <b class="code">5170614</b>. That downloads Lumos Setup, which installs Lumos. Lumos is free, and every install starts with seven days of everything. The <a href="{root}#install">install steps</a> are on the home page.</p>
  <p><a class="btn" href="{site}LumosSetup.apk">Download Lumos Setup</a></p>
</section>
"""

CORRECTIONS = (
    '<div class="note"><p>I make Lumos, so read this with that in mind. I checked the facts about the other '
    'launchers in ' + UPDATED_ON_TEXT["compare/"] + '. If something here is wrong or out of date, '
    '<a href="' + ISSUES + '">tell me</a> and I will fix it.</p></div>'
)

PAGES, page = collector()


# --------------------------------------------------------------------------- every feature
page(
    "features/",
    'Everything Lumos does: every feature, free and in Lumos Maxima',
    'Everything Lumos does',
    "All the features of Lumos, the ad-free home screen for Android TV and Google TV: what's free and what comes with Lumos Maxima, explained one by one.",
    features.body('en', """
<p class="lede">All of it in one place. What has no mark is free in Lumos, forever. What says <span class="mx">Maxima</span> comes with the one-time upgrade: $9.99, for life, on up to two TVs. Every install starts with seven days of everything.</p>
<p>Movies, Series, Discover, your picks and kids' profiles need a key from TMDB, the database the artwork and story lines come from. It's free, and the TV shows a code to add it from your phone. Playing in Stremio needs your own Stremio with your addons: Lumos doesn't provide any.</p>
"""),
    [('Features', None)],
)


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
  <li><b>Plume Launcher</b> is the one to get if you want something tiny and open source, with your apps, what you were watching and good wallpapers. It is on the Play Store.</li>
  <li><b>Monet Launcher</b> is for you if you want widgets, your own wallpaper and profiles. It is free, on the Play Store.</li>
  <li><b>Lumos</b> is for people who want the home screen to be about films and series: recommendations, a page for every title, and extras for Stremio. It is closed source. It's free, with a one-time upgrade for the recommendations and other extras.</li>
  <li><b>The Google TV home screen</b> is still the simplest choice if you don't mind the ads, or if you already rely on its kids profile.</li>
</ul>

<h2>Side by side</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy</th><th>Plume</th><th>Google TV home</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free. Optional $9.99 one-time upgrade.</td><td>Free. Optional one-time premium.</td><td>Free.</td><td>Included with the TV.</td></tr>
<tr><th>Ads on the home screen</th><td>None.</td><td>None.</td><td>None.</td><td>Yes: sponsored titles and promotions.</td></tr>
<tr><th>Where you get it</th><td>A file you download to the TV.</td><td>Google Play Store.</td><td>Google Play Store, or a file you download.</td><td>Already there.</td></tr>
<tr><th>Open source</th><td>No.</td><td>No.</td><td>Yes (GPL).</td><td>No.</td></tr>
<tr><th>Main idea</th><td>Films and series first, apps second.</td><td>Apps first, with deep customization.</td><td>Apps and your next episode, as light as possible.</td><td>Google's recommendations across your services.</td></tr>
<tr><th>Recommendations</th><td>Computed on the TV from what you watch.</td><td>Shows the rows that your apps publish.</td><td>None.</td><td>From your Google account.</td></tr>
<tr><th>Continue watching</th><td>From Stremio, Trakt and Simkl, plus apps that share it such as Netflix and Disney+, merged into one row.</td><td>From apps that publish it to Android TV.</td><td>From apps that publish it to Android TV.</td><td>From apps that publish it to Android TV.</td></tr>
<tr><th>Stremio</th><td>Skip intro and recap, next episode. One-press play and subtitles in sync with the upgrade.</td><td>Opens it as an app.</td><td>Opens it as an app, and shows its Continue watching.</td><td>Opens it as an app.</td></tr>
<tr><th>Customization</th><td>Rows and their order, pinned apps.</td><td>The most of any launcher.</td><td>Wallpapers, icons and tile sizes.</td><td>Very little.</td></tr>
<tr><th>Languages</th><td>English, Spanish and Brazilian Portuguese.</td><td>Many.</td><td>Several.</td><td>Many.</td></tr>
</tbody></table></div>

<h2>Read more</h2>
<div class="list">
  <a href="projectivy-launcher/"><b>Lumos vs Projectivy Launcher</b><span>Customization against recommendations</span></a>
  <a href="monet-launcher/"><b>Lumos vs Monet Launcher</b><span>Widgets and wallpapers against films and series</span></a>
  <a href="plume-launcher/"><b>Lumos vs Plume Launcher</b><span>A 0.6 MB launcher against a full one</span></a>
  <a href="google-tv-home/"><b>Lumos vs the Google TV home screen</b><span>What you gain and what you give up</span></a>
</div>
""",
    [("Compare", None)],
)

# --------------------------------------------------------------------------- projectivy
page(
    "compare/projectivy-launcher/",
    "Lumos vs Projectivy Launcher: an alternative for films and series",
    "Lumos vs Projectivy Launcher",
    "Projectivy Launcher is the most customizable Android TV launcher. Lumos is built around recommendations and Stremio. Here is how they differ, and when Projectivy is the better choice.",
    """
<p class="lede">Projectivy is the launcher most people recommend, and for good reason. If you are deciding between the two, the question is simple: do you want a home screen you can shape in every detail, or one that tells you what to watch?</p>
""" + CORRECTIONS + """
<h2>Choose Projectivy if</h2>
<ul>
  <li>You want to install from the Play Store and be done in a minute.</li>
  <li>You want to control how everything looks: wallpapers, icon shapes, categories, spacing.</li>
  <li>You want the TV to turn on straight into an app or an HDMI input.</li>
  <li>You want it in a language other than English, Spanish or Portuguese: those are the three Lumos has for now.</li>
</ul>

<h2>Choose Lumos if</h2>
<ul>
  <li>You want the home screen to suggest things, based on what you finish and what you drop. Lumos computes this on the TV, with no account.</li>
  <li>You use Stremio. Lumos starts a stream that fits your quality and language in one press, and shows Skip intro and Next episode over Stremio's player.</li>
  <li>You want a full page for each film or series, with ratings from four sites, trailers and season recaps.</li>
  <li>You want one Continue watching row from Stremio, Trakt and Simkl together.</li>
</ul>

<figure><img src="{site}assets/v3/home-recs-960.webp" alt="The Lumos home screen showing a Because you watched row" width="960" height="540" loading="lazy" /><figcaption>Lumos Home. The row comes from what was watched on this TV.</figcaption></figure>

<h2>Where they differ</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy Launcher</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free, with profiles and skipping intros. An optional $9.99 one-time purchase adds recommendations, Discover and Instant Play.</td><td>Free. An optional one-time purchase unlocks extra options.</td></tr>
<tr><th>Install</th><td>Download Lumos Setup to the TV. It installs Lumos.</td><td>Google Play Store.</td></tr>
<tr><th>What the home screen shows</th><td>A large view of the title in focus, then rows of films and series, then apps.</td><td>Your apps in categories, plus the rows that apps publish.</td></tr>
<tr><th>Recommendations</th><td>Its own, computed on the TV.</td><td>Whatever your apps publish to Android TV.</td></tr>
<tr><th>Customization</th><td>Which rows, their order, pinned apps.</td><td>Almost everything.</td></tr>
<tr><th>HDMI inputs</th><td>Yes, next to your apps.</td><td>Yes.</td></tr>
<tr><th>Languages</th><td>English, Spanish and Brazilian Portuguese.</td><td>Many.</td></tr>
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
        ("Is Projectivy free?", "Most of Projectivy Launcher is free. An optional one-time purchase unlocks extra options. Lumos works the same way: it's free, with an optional $9.99 one-time upgrade."),
        ("Can I install Lumos and Projectivy at the same time?", "Yes. Both are normal apps. Turn on the accessibility service only for the one that should open with the Home button."),
    ],
)

# --------------------------------------------------------------------------- monet
page(
    "compare/monet-launcher/",
    "Lumos vs Monet Launcher: two Android TV home screens with profiles",
    "Lumos vs Monet Launcher",
    "Monet and Lumos are both free Android TV launchers with profiles and a large, colorful home screen. Monet is about widgets and wallpapers; Lumos is about films, series and Stremio.",
    """
<p class="lede">Monet and Lumos look closer to each other than most launchers do: both are free, both have profiles, and both take their colors from what's on screen. The difference is what fills the screen. In Monet it's your wallpaper, your widgets and your apps. In Lumos it's what to watch.</p>
<div class="note"><p>I make Lumos. What's said here about Monet comes from <a href="https://github.com/Klevico/Monet-Launcher">its project page</a> and from reviews by <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">AVPasión</a> and <a href="https://www.pcworld.com/article/3197435/cant-stand-google-tv-make-it-look-like-roku-instead.html">PCWorld</a>, read in January 2027.</p></div>

<h2>Choose Monet if</h2>
<ul>
  <li>You want widgets on the home screen: clock, weather, what's playing, network.</li>
  <li>You want your own wallpaper, a photo or a video, and the whole screen colored to match it.</li>
  <li>You want to tidy your apps: folders, a dock, icon packs, a picture of your own for each app.</li>
  <li>You want to install it from the Play Store.</li>
</ul>

<h2>Choose Lumos if</h2>
<ul>
  <li>You want the home screen to show films and series, with a full page for each one: trailer, cast, ratings and episodes.</li>
  <li>You use Stremio. Lumos shows Skip intro and Next episode over its player, and keeps your Continue watching on the home screen.</li>
  <li>You want each person to have their own history, not only their own layout.</li>
  <li>There are children at home. Their profile shows only titles for their age, opens only the apps you allow, and has a daily limit and a bedtime.</li>
</ul>

<figure><img src="{site}assets/v3/home-recs-960.webp" alt="The Lumos home screen showing a Because you watched row" width="960" height="540" loading="lazy" /><figcaption>Lumos Home. The row comes from what was watched on this TV.</figcaption></figure>

<h2>Where they differ</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Monet Launcher</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free, with profiles and skipping intros. An optional $9.99 one-time purchase adds recommendations, Discover and Instant Play.</td><td>Free. An optional one-time purchase unlocks more customization.</td></tr>
<tr><th>Install</th><td>Download Lumos Setup to the TV. It installs Lumos.</td><td>Google Play Store, or an APK from GitHub.</td></tr>
<tr><th>What the home screen shows</th><td>A large view of the title in focus, then rows of films and series, then apps.</td><td>Your wallpaper, widgets, a dock, and rows of apps, Continue watching, live TV and inputs.</td></tr>
<tr><th>Widgets</th><td>Clock, weather and what's playing, in the top bar.</td><td>Yes, several.</td></tr>
<tr><th>Profiles</th><td>Up to eight, each with its own history, accounts, language and PIN. Kids' profiles go by age.</td><td>Up to four, each with its own layout and background. Apps can be locked with a PIN.</td></tr>
<tr><th>Wallpapers</th><td>The artwork of the title you're on. You can't use your own.</td><td>Your photos and videos, built-in ones and aerial views.</td></tr>
<tr><th>HDMI inputs</th><td>Yes, next to your apps.</td><td>Yes.</td></tr>
<tr><th>Source code</th><td>Closed.</td><td>Closed.</td></tr>
</tbody></table></div>

<h2>The Home button</h2>
<p>Both use an accessibility service to notice the Home key and open. With Monet from the Play Store, Android lets you turn that on right away. Lumos comes from a downloaded file, so on Android 13 and newer it needs Lumos Setup, which installs it the way a store does. There is a <a href="{root}guides/android-tv-home-button-launcher/">separate guide</a> about this.</p>
""",
    [("Compare", "compare/"), ("Monet Launcher", None)],
    faq=[
        ("Is Monet Launcher free?", "Yes, with an optional one-time purchase for more customization. Lumos is free too, with an optional $9.99 one-time upgrade."),
        ("Which one has better profiles, Monet or Lumos?", "It depends on what you want to keep apart. In Monet each profile has its own layout and background. In Lumos each one also has its own history and accounts, and there are kids' profiles by age."),
        ("Can I install Lumos and Monet at the same time?", "Yes. Both are normal apps. Turn on the accessibility service only for the one that should open with the Home button."),
    ],
)

# --------------------------------------------------------------------------- plume
page(
    "compare/plume-launcher/",
    "Lumos vs Plume Launcher: a small launcher or a full one",
    "Lumos vs Plume Launcher",
    "Plume is a 0.6 MB open-source launcher with your apps and Continue watching. Lumos adds recommendations, title pages and Stremio extras. When each one makes sense.",
    """
<p class="lede">Plume and Lumos start from the same complaint, that the Google TV home screen is full of things you didn't ask for. They answer it in opposite ways. Plume removes almost everything. Lumos replaces it with its own catalog.</p>
""" + CORRECTIONS + """
<h2>Choose Plume if</h2>
<ul>
  <li>You want the lightest launcher you can get. Plume is about 0.6 MB.</li>
  <li>You want to install it from the Play Store.</li>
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

<figure><img src="{site}assets/v3/discover-960.webp" alt="The Lumos Discover screen with moods and a match score" width="960" height="540" loading="lazy" /><figcaption>Discover in Lumos. Plume has nothing like this, by design.</figcaption></figure>

<h2>Where they differ</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Plume Launcher</th></tr></thead>
<tbody>
<tr><th>Price</th><td>Free. Optional $9.99 one-time upgrade.</td><td>Free.</td></tr>
<tr><th>Source code</th><td>Closed.</td><td>Open (GPL).</td></tr>
<tr><th>Size</th><td>About 12 MB.</td><td>About 0.6 MB.</td></tr>
<tr><th>Where you get it</th><td>A file you download to the TV.</td><td>Google Play Store, or a file you download.</td></tr>
<tr><th>Home screen</th><td>Artwork of the title in focus, rows of films and series, apps.</td><td>Your apps and Continue watching, over a wallpaper.</td></tr>
<tr><th>Continue watching</th><td>Read from your Stremio, Trakt and Simkl accounts, and from apps that share it with the TV, such as Netflix and Disney+.</td><td>Read from Android TV's own Watch Next list, and from the rows of apps such as Stremio and Nuvio.</td></tr>
<tr><th>HDMI inputs</th><td>Yes, next to your apps.</td><td>Yes, from the top bar.</td></tr>
<tr><th>Recommendations and search</th><td>Yes, both its own.</td><td>No.</td></tr>
<tr><th>Network use</th><td>Fetches artwork and ratings, and talks to the services you connect.</td><td>Only for what you turn on, such as online wallpapers.</td></tr>
<tr><th>Home button on Android 13+</th><td>Lumos Setup handles it. No computer needed.</td><td>From the Play Store, you turn it on and it works. The downloaded file needs an extra permission.</td></tr>
<tr><th>Languages</th><td>English, Spanish and Brazilian Portuguese.</td><td>Several, including Spanish.</td></tr>
</tbody></table></div>

<h2>About memory and speed</h2>
<p>Plume will always use less memory than Lumos. It draws a few icons, and Lumos draws artwork and plays trailers. On a TV that struggles with its own launcher, Plume is the safer choice.</p>
<p>Lumos is still usable on modest hardware. I test every release on a TCL TV with 2.4 GB of memory.</p>
""",
    [("Compare", "compare/"), ("Plume Launcher", None)],
    faq=[
        ("Is Plume Launcher open source?", "Yes. Plume Launcher is released under the GPL and its code is on GitHub. Lumos is closed source."),
        ("Which is lighter, Plume or Lumos?", "Plume. It is about 0.6 MB and draws very little. Lumos is about 12 MB and shows artwork, trailers and recommendations."),
        ("Does Plume show Stremio's Continue watching?", "Yes, through Android TV's Watch Next list and the rows that Stremio publishes. Lumos reads it from your Stremio account and can also start the stream and show Skip intro."),
    ],
)

# --------------------------------------------------------------------------- stock
page(
    "compare/google-tv-home/",
    "Lumos vs the Google TV home screen: what you gain and what you lose",
    "Lumos vs the Google TV home screen",
    "What changes when you replace the stock Google TV home screen with Lumos: no ads, local recommendations and profiles with their own history, but no Live tab. The stock launcher stays installed.",
    """
<p class="lede">The Google TV home screen works, and for many people it is fine. The usual reasons to replace it are the sponsored banner at the top, rows you can't remove, and the feeling that it gets slower with every update.</p>

<h2>What you gain</h2>
<ul>
  <li><b>No ads.</b> Lumos has no sponsored titles and nobody can buy a place on your screen.</li>
  <li><b>Recommendations that stay on the TV.</b> Google's come from your Google account. Lumos computes its own from what you watch on this TV and does not upload anything.</li>
  <li><b>Rows you control.</b> You choose which rows exist and in what order.</li>
  <li><b>Profiles without Google accounts.</b> Up to eight, each with their own history and settings, and <a href="{root}guides/android-tv-kids-profile/">kids' profiles</a> with a daily limit.</li>
  <li><b>Stremio as a first-class source.</b> Google TV treats Stremio as just another app.</li>
</ul>

<h2>What you give up</h2>
<p>Be sure these don't matter to you before you switch.</p>
<ul>
  <li><b>What goes with your Google account.</b> Google's kids profile uses it as the lock and shows up in Family Link. The one in Lumos stays on this TV.</li>
  <li><b>The Live tab and free channels.</b> Lumos does not show live TV.</li>
  <li><b>Your Google watchlist</b> on the home screen. Lumos uses Stremio, Trakt or Simkl lists.</li>
  <li><b>Recommendations inside paid services.</b> Google knows more about what Netflix or Disney+ are promoting. Lumos shows what is new on your services and opens titles in their apps, but its picks come from your history.</li>
  <li><b>Support.</b> The stock home screen is maintained by Google. Lumos is maintained by one person.</li>
</ul>

<figure><img src="{site}assets/v3/details-960.webp" alt="A title page in Lumos with ratings, seasons and cast" width="960" height="540" loading="lazy" /><figcaption>A title page in Lumos.</figcaption></figure>

<h2>Nothing is removed</h2>
<p>Lumos does not delete or disable the Google TV home screen. It is installed next to it, and the Home button opens Lumos while its accessibility service is on. Turn the service off, or uninstall Lumos, and the TV behaves as before.</p>
<p>Some guides tell you to disable Google's launcher with adb. I would not. Parts of Settings and voice search depend on it on some TVs, and a system update can leave you with no home screen at all.</p>

<h2>If you only want fewer ads</h2>
<p>You may not need a launcher. Google TV has an apps-only mode that removes most recommendations. The guide on <a href="{root}guides/remove-google-tv-ads/">removing ads from the Google TV home screen</a> explains it, with what you lose.</p>
""",
    [("Compare", "compare/"), ("Google TV home screen", None)],
    faq=[
        ("Does Lumos delete the Google TV launcher?", "No. The stock home screen stays installed and untouched. Turn off Lumos's accessibility service or uninstall Lumos to go back."),
        ("Does Lumos have kids profiles?", "Yes, in the free version. A child's profile shows titles for the age you choose, opens only the apps you allow, and can have a daily limit, a bedtime and a PIN."),
    ],
)

# --------------------------------------------------------------------------- guides hub
page(
    "guides/",
    "Guides for Android TV and Google TV home screens",
    "Guides",
    "Practical guides about Android TV and Google TV home screens: removing ads, making the Home button open another launcher, profiles for the family and the kids, HDMI inputs, and Stremio.",
    """
<p class="lede">Notes on problems I ran into while building a launcher. Most of them apply to any launcher, not only Lumos.</p>
<div class="list">
  <a href="remove-google-tv-ads/"><b>How to remove ads from the Google TV home screen</b><span>Apps-only mode, or a different launcher</span></a>
  <a href="android-tv-home-button-launcher/"><b>Why the Home button ignores your new launcher</b><span>Restricted settings on Android 13 and newer, and three ways around them</span></a>
  <a href="stremio-android-tv-home-screen/"><b>Stremio on your TV's home screen</b><span>Continue watching, skip intro, and one-press play with the upgrade</span></a>
  <a href="skip-intro-stremio-android-tv/"><b>How to skip intros in Stremio on your TV</b><span>Stremio's own button, or a free one in four steps</span></a>
  <a href="stremio-subtitles-out-of-sync/"><b>Subtitles out of sync in Stremio</b><span>Why it happens and four ways to fix it</span></a>
  <a href="android-tv-kids-profile/"><b>A kids' profile with a time limit on Android TV</b><span>Google TV's own one, and the one in Lumos</span></a>
  <a href="android-tv-profiles/"><b>A profile for each person on the same TV</b><span>Separate history, even with one Stremio account</span></a>
  <a href="hdmi-inputs-android-tv-home-screen/"><b>HDMI inputs on your TV's home screen</b><span>Open the console like any other app</span></a>
  <a href="best-android-tv-launchers/"><b>The best Android TV launchers compared</b><span>Nine of them, and who each one is for</span></a>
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
    "How to remove ads from the Google TV home screen",
    "How to remove ads from the Google TV home screen",
    "Two ways to get rid of ads and sponsored rows on Google TV: apps-only mode in Settings, or another launcher. What you lose with each one.",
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
  <li><b>Plume Launcher.</b> On the Play Store, open source and about 0.6 MB. It shows your apps and what you were watching.</li>
  <li><b>Lumos.</b> The one I make. It shows recommendations computed on the TV and has extras for Stremio. It's free, with an optional one-time upgrade.</li>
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
    "Home button not opening your Android TV launcher? How to fix it",
    "Why the Home button ignores your new launcher",
    "Android 13 blocks the switch a launcher needs when you install it from a file (restricted settings). Three ways to fix it, with and without a computer.",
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
    "Stremio on your Android TV home screen, with Continue watching",
    "Stremio on your TV's home screen",
    "Put Stremio's Continue watching on your Android TV or Google TV home screen, and skip intros. How it works with Lumos, and where it falls short.",
    """
<p class="lede">There are two ways to see Stremio's Continue watching on your TV's home screen: with a launcher that reads the list Android TV keeps for every app, or with one that reads your Stremio account. Lumos, the one I make, does the second. Here is how both work, and how to reach your episode with fewer presses.</p>

<h2>Continue watching on the home screen</h2>
<p>The difference is where the list comes from.</p>
<ul>
  <li><b>Through Android TV.</b> Apps can publish what you were watching to a system list called Watch Next. A launcher that reads that list, such as Plume or the Google TV home screen, shows whatever the app published.</li>
  <li><b>Through your Stremio account.</b> Lumos signs in to Stremio with a code from your phone and reads your library directly. It then shows the same Continue watching you see inside Stremio, with progress, on any TV where you are signed in.</li>
</ul>
<p>If you also use Trakt or Simkl, Lumos merges the three into one row and removes the duplicates. Connecting more than one account is part of the paid upgrade.</p>

<h2>One-press play</h2>
<p>Stremio asks you to pick a stream each time. Lumos has a feature called Instant Play that does the picking. You set your preferred quality and language once. When you press Play, Lumos asks your Stremio addons for streams, chooses the best match and hands it to Stremio's player.</p>
<p>If the subtitles run early or late for that stream, Lumos also corrects them. The guide on <a href="{root}guides/stremio-subtitles-out-of-sync/">subtitles out of sync</a> explains how, and when it can't.</p>
<p>It only uses the addons you already have in Stremio. Lumos does not provide streams or addons of its own. If you prefer to choose, a setting makes Play always open the stream list instead.</p>

<figure><img src="{site}assets/v3/home-continue-960.webp" alt="Lumos Home with a series in focus and a Continue watching row" width="960" height="540" loading="lazy" /><figcaption>Continue watching on Lumos Home, read from the Stremio library.</figcaption></figure>

<h2>Skip intro, skip recap and next episode</h2>
<p>While Stremio is playing, Lumos shows a small Skip button over the player at the right moment. This is how it works:</p>
<ul>
  <li>The timestamps come from community databases of intro and recap times (TheIntroDB, IntroDB and SkipDB). Lumos sends them only the title and episode identifiers and the length of the video.</li>
  <li>Lumos reads the playback position through Android's media controls. That is why it asks for notification access.</li>
  <li>When you press Skip, it seeks Stremio's player to the end of the intro.</li>
</ul>
<p>The limit is coverage. In January 2027 I looked up 86 episodes of popular series, and 75 had intro times. When no timestamp exists, no button appears.</p>

<p>This part is free. Stremio also has a skip button of its own, for people on its Supporter plan. The guide on <a href="{root}guides/skip-intro-stremio-android-tv/">skipping intros in Stremio</a> has the setup steps.</p>

<h2>Stremio Origin and Nuvio</h2>
<p>Lumos also works with the two alternative clients, with differences.</p>
<ul>
  <li><b>Stremio Origin.</b> Play opens the title straight in Origin. It resumes the stream you had, or starts the best one if you turned on "Play the best stream automatically" in Origin. Use <b>Connect Stremio Origin</b> in Lumos's Settings and the skip button also shows over what you start from Lumos. Turn off Profiles › Ask at start in Origin, or every launch stops at the profile picker.</li>
  <li><b>Nuvio.</b> Play opens the exact film or episode. With stream auto-play on in Nuvio it goes straight to the video, and without it you see Nuvio's stream list. Connect Trakt in both to keep your history in sync.</li>
</ul>

<h2>What Lumos does not do</h2>
<ul>
  <li>It is not a Stremio client. You still need Stremio, Origin or Nuvio installed to play anything.</li>
  <li>It does not come with addons or content.</li>
  <li>Instant Play is part of the paid upgrade, and is included in the seven-day trial. Skipping intros, recaps and credits is free.</li>
</ul>
""",
    [("Guides", "guides/"), ("Stremio on the home screen", None)],
    faq=[
        ("How do I get Stremio's Continue watching on the Google TV home screen?", "Use a launcher that shows it. Launchers such as Plume read Android TV's Watch Next list. Lumos signs in to your Stremio account and shows your library's Continue watching directly, merged with Trakt and Simkl if you use them."),
        ("Can you skip intros in Stremio on Android TV?", "Yes. Stremio has its own Skip intro for people on its Supporter plan. Lumos adds a free one for episodes covered by community intro databases: it shows a Skip button over Stremio's player and seeks past the intro. It works over Stremio Origin and Nuvio too."),
        ("Does Lumos provide streams or addons?", "No. Lumos uses the addons already installed in your Stremio account and plays through Stremio, Stremio Origin or Nuvio."),
    ],
)

# --------------------------------------------------------------------------- skip intro
page(
    "guides/skip-intro-stremio-android-tv/",
    "How to skip intros in Stremio on Android TV and Google TV",
    "How to skip intros in Stremio on your TV",
    "Two ways to get a Skip intro button in Stremio on a TV: Stremio's own, for paying supporters, or Lumos, free. Setup, and how many episodes are covered.",
    """
<p class="lede">There are two ways to skip intros in Stremio on a TV. Stremio has its own button for people who pay for its Supporter plan. Lumos, the home screen I make, adds a free one over Stremio's player, with no trial that runs out.</p>

<h2>Stremio's own button</h2>
<p>Stremio launched its <a href="https://blog.stremio.com/stremio-supporters-a-way-to-sustain-our-development/">Supporter plan</a> in June 2026, and Skip intro is one of its features. Stremio calls them experimental and says this one works in all its apps. If you already support Stremio, try it first. Without the plan you press Right until the song ends.</p>

<h2>The free button in Lumos</h2>
<ol>
  <li>Install Lumos on the TV: open the <b>Downloader</b> app, enter <b class="code">5170614</b>, then press <b>Install Lumos</b> in Lumos Setup.</li>
  <li>Turn on the <b>Home button</b> when Lumos asks. The same Android permission lets it draw the skip button over the player.</li>
  <li>Allow <b>Notification access</b>. Android puts the playback position behind that permission. Lumos uses it to know which second of the episode you are on, not to read your notifications.</li>
  <li>Play an episode in Stremio. When the intro starts, a <b>Skip intro</b> button appears over the video. Press OK to skip right away, or wait five seconds and Lumos skips it for you. Press Back to watch the intro.</li>
</ol>
<figure><img src="{site}assets/v3/skip-intro-960.webp" alt="The Skip intro button over an episode, with a ring that counts five seconds" width="960" height="540" loading="lazy" /><figcaption>How the button looks over the video. The ring counts the five seconds. This is a recreation, not a photo of a TV.</figcaption></figure>

<p>Skipped by mistake? <b>Undo</b> stays on screen for a few seconds. If you only want to skip when you press OK, choose <b>Show a button</b> for the intro in Lumos's Settings.</p>

<h2>Which players it works with</h2>
<ul>
  <li><b>Stremio</b>, with its own player.</li>
  <li><b>Stremio Origin</b>, for what you start from Lumos, after you use <b>Connect Stremio Origin</b> in Lumos's Settings.</li>
  <li><b>Nuvio</b>.</li>
</ul>
<p>Stremio with the Supporter plan, Origin and Nuvio can show a skip button of their own. If you see two, turn one of them off.</p>

<h2>How many episodes are covered</h2>
<p>On 1 January 2027 I looked up 86 episodes from 50 of the most popular series in Stremio's catalog: the second episode of the first season, and of the latest one. <b>75 of the 86 had intro times</b>, which is 87%, and 66 had them in more than one database. Some of the other 11 may not have an intro at all.</p>

<h2>Why the button doesn't appear</h2>
<p>Lumos needs to know where the intro starts and ends. The times come from TheIntroDB, IntroDB and SkipDB, which people fill in by hand. If the button is missing, it is usually one of these:</p>
<ul>
  <li><b>Nobody has added that episode yet.</b> It happens more with lesser-known series.</li>
  <li><b>Stremio is playing in another app.</b> The button does not show over an external player such as VLC, MX Player or Just Player. Choose Stremio's own player in its settings.</li>
  <li><b>A permission is off.</b> Some TVs turn them off after an update. Check that both the Home button and Notification access are on in Lumos.</li>
</ul>

<h2>What it costs</h2>
<p>Skipping intros, recaps and credits is in the free version. So are Continue watching on the home screen, search and profiles.</p>
<p>The paid part has the recommendations, Discover, Up next, more than one connected account, and Instant Play, which picks a stream for you. It is $9.99 once, and every install starts with seven days of it.</p>

<h2>Do I have to change my home screen?</h2>
<p>Yes, while you use it. The skip button and the Home button share one Android permission, so with it on, Home opens Lumos. Google's home screen stays installed, and turning the permission off brings it back. To see what Lumos puts there, read <a href="{root}guides/stremio-android-tv-home-screen/">Stremio on your TV's home screen</a>.</p>
""",
    [("Guides", "guides/"), ("Skip intro in Stremio", None)],
    faq=[
        ("Can you skip intros in Stremio on Android TV?", "Yes, in two ways. Stremio has its own Skip intro for people on its paid Supporter plan. Lumos, a free app for Android TV and Google TV, shows a Skip intro button over Stremio's player for episodes covered by community databases."),
        ("Is Skip intro free in Lumos?", "Yes. Skipping intros, recaps and credits is part of the free version. The $9.99 one-time upgrade is for recommendations, Discover and Instant Play."),
        ("Does it work with VLC or MX Player?", "No. The button shows over the built-in players of Stremio, Stremio Origin and Nuvio, not over an external player."),
    ],
)

# --------------------------------------------------------------------------- kids
page(
    "guides/android-tv-kids-profile/",
    "Kids' profile with a time limit on Android TV and Google TV",
    "A kids' profile with a time limit on Android TV",
    "How to set up a kids' profile on Android TV or Google TV: only titles for their age, only the apps you choose, a daily limit and a bedtime. Google's own profile and the one in Lumos, both free.",
    """
<p class="lede">A TV is harder to hand over than a phone. There is one remote, one history, and every app is a couple of presses away. Google TV has a kids profile of its own, and it may be all you need. Lumos, the home screen I make, has one too. This is what each of them does.</p>

<h2>Google TV's own kids profile</h2>
<p>On the Google TV home screen, open your profile picture, choose to add an account, then <b>Add a child</b>. The child doesn't need a Google account. You choose the apps, a limit for each day of up to eight hours, a bedtime, and a maximum rating for the movies and series Google suggests. Leaving the profile asks for your Google account's PIN or password.</p>
<p>Two things to know, both from <a href="https://support.google.com/googletv/answer/10070481?hl=en">Google's help page</a>: it isn't available in every region or on every device, and the rating limit doesn't cover what the apps themselves suggest or show in search.</p>

<h2>A child's profile in Lumos</h2>
<p>It's in the free version. It replaces the home screen while the child uses the TV, with its own rows, its own Continue watching and its own recommendations.</p>
<ol>
  <li>Open <b>Settings › Profiles › Add a profile</b> and choose <b>For a child</b>.</li>
  <li>Choose a name and a picture, then their age.</li>
  <li>Decide if you want a PIN. Lumos asks for it to leave the profile and to open a blocked app. Without one, anyone can change profile.</li>
  <li>Choose which apps they can open. None is fine: their movies and series play all the same.</li>
</ol>
<p>Lumos takes the ratings from TMDB, a film database, and a child's profile stays empty until you add a free TMDB key. The TV shows a code to do it from your phone.</p>

<figure><img src="{site}assets/v3/kids-960.webp" alt="A child's home screen in Lumos, with rows for their age and the time left today" width="960" height="540" loading="lazy" /><figcaption>Home for a child of 6 to 8. The time left today is at the top.</figcaption></figure>

<h2>What it shows at each age</h2>
<div class="tbl"><table>
<thead><tr><th>Age</th><th>What's in it</th></tr></thead>
<tbody>
<tr><th>Up to 5</th><td>Cartoons and gentle movies, with big pictures and little to read.</td></tr>
<tr><th>6 to 8</th><td>Family movies, cartoons and superheroes for their age.</td></tr>
<tr><th>9 to 12</th><td>Adventure, fantasy and series for the whole family.</td></tr>
<tr><th>13 to 15</th><td>Most movies and series, without horror or anything rated for adults.</td></tr>
</tbody></table></div>
<p>There is no list of approved titles. Lumos works out an age for each one from the ratings different countries gave it, its genres and themes, and IMDb's guide for parents, which can raise the age but never lower it. If there's nothing solid to go by, the title doesn't show.</p>
<p>It will get some wrong for your family. Hold OK on any movie or series, choose <b>For the kids</b>, and it is always shown or never shown, whatever its age.</p>

<h2>Apps, daily limit and bedtime</h2>
<p>Only the apps you choose can be opened. Everything else is blocked, and so is any app you install later, until you allow it.</p>
<p>The daily limit goes from 30 minutes to 3 hours. It counts while they browse or watch, in Lumos and in their apps, and starts again at 6 in the morning. Bedtime can be any half hour from 6 to 11 in the evening, and lasts until 6 in the morning. Lumos warns 5 minutes and 1 minute before the limit runs out, and you can give more time with your PIN.</p>

<figure><img src="{site}assets/v3/kids-limit-960.webp" alt="A child's profile in Lumos Settings, with a daily limit of 1 hour 30 minutes and bedtime at 8 pm" width="960" height="540" loading="lazy" /><figcaption>Settings › Profiles, with the child's name open.</figcaption></figure>

<figure><img src="{site}assets/v3/kids-bedtime-960.webp" alt="The page a child sees at bedtime in Lumos, with the buttons Ask for more time and Change profile" width="960" height="540" loading="lazy" /><figcaption>What they see at bedtime.</figcaption></figure>

<h2>What it can't do</h2>
<ul>
  <li><b>It can't filter inside another app.</b> If you allow Netflix or Disney+, leave a kids' profile open in it.</li>
  <li><b>It needs two permissions.</b> <b>Home button opens Lumos</b> has to be on, or Home leads out of the profile. With Notification access, Lumos can also stop a title that isn't for their age when a player starts it.</li>
  <li><b>It isn't a safe.</b> It keeps a child on what you chose. A teenager with time and access to the TV's own settings could turn Lumos off.</li>
</ul>

<h2>Which one to use</h2>
<p>Use Google's if your child mostly watches inside Netflix, Disney+ or YouTube Kids and your TV offers it. Use the one in Lumos if you already use Lumos, if you watch through Stremio, or if you want what's on screen to follow the child's age. If the grown-ups at home share the TV too, see <a href="{root}guides/android-tv-profiles/">a profile for each person</a>.</p>
""",
    [("Guides", "guides/"), ("Kids' profile", None)],
    faq=[
        ("Can you set a time limit on Android TV?", "Yes. Google TV's kids profile has a daily limit and a bedtime. Lumos, a free home screen for Android TV and Google TV, has both too, and warns 5 minutes and 1 minute before the limit runs out."),
        ("How do I block apps for a child on Android TV?", "In Lumos, a child's profile opens only the apps you chose, and new apps stay blocked until you allow them. Google TV's kids profile also lets you choose the apps."),
        ("Is the kids' profile in Lumos free?", "Yes. Profiles, kids' profiles, the PIN, the daily limit and the bedtime are all in the free version. A child's profile also needs a free TMDB key for the age ratings."),
    ],
)

# --------------------------------------------------------------------------- profiles
page(
    "guides/android-tv-profiles/",
    "Android TV profiles: separate history for each person",
    "A profile for each person on the same TV",
    "How to keep each person's Continue watching and recommendations apart on one Android TV or Google TV, even when you all share a single Stremio account. Free in Lumos.",
    """
<p class="lede">When two people share a TV, Continue watching belongs to whoever watched last and the recommendations end up being for nobody. Netflix solves it with profiles, but only inside Netflix. This is how to do it for the whole home screen.</p>

<h2>With Google accounts</h2>
<p>Google TV can hold several Google accounts, and each one gets its own recommendations and watchlist. It's built in, so try it first. It means adding everybody's Google account to the TV, and it doesn't separate what you watch in Stremio if you share that account.</p>

<h2>With Lumos</h2>
<p>Lumos, the home screen I make, has profiles in its free version. A TV can have up to eight.</p>

<figure><img src="{site}assets/v3/profiles-960.webp" alt="Lumos asking who's watching, with three profiles and their pictures" width="960" height="540" loading="lazy" /><figcaption>It can ask each time the TV turns on, or go on with the last profile.</figcaption></figure>

<p>Each profile has its own:</p>
<ul>
  <li>Continue watching and history, and recommendations with Lumos Maxima</li>
  <li>rows, tabs and settings, which start as a copy of yours and then go their own way</li>
  <li>language, for the menus, the audio and the subtitles</li>
  <li>accounts, if that person has a Stremio, Trakt or Simkl account</li>
  <li>PIN, if they want one</li>
</ul>
<p>The city for the weather, the Home button and updates are the same for everyone.</p>

<h3>Set it up</h3>
<ol>
  <li>Open <b>Settings › Profiles › Add a profile</b>.</li>
  <li>Choose a name and a picture. What you've watched until now stays in the first profile, called Main.</li>
  <li>In <b>When the TV turns on</b>, choose if Lumos should ask who's watching or go on with the last profile.</li>
</ol>
<p>To change profile later, use the picture at the top right of the home screen.</p>

<h2>If you share one Stremio account</h2>
<p>Stremio saves everything that account plays in one library, so on its own it mixes you up. In Lumos, two profiles can use the same account and stay apart. What each one plays, marks or loves in Lumos counts only for them.</p>
<p>What was watched outside Lumos, on a phone for example, can't be told apart. It goes to the first profile that had the account. Another one can take it into account too, with <b>Count what was watched outside Lumos</b>.</p>
<p>If you made profiles inside Stremio, you can link each Lumos profile to one of them. It's optional, and several can share one. If Stremio keeps asking who's watching, open <b>Settings › Profiles › Ask for PIN again after</b> in Stremio and choose <b>Never</b>. If somebody there has a PIN, choose a time instead, so Stremio still asks for it.</p>

<h2>When something ends up in the wrong profile</h2>
<p>It happens: you press Play without looking at whose profile it is. Hold OK on the title and choose <b>Someone else watched it</b>. It leaves your history and your recommendations and goes to theirs, with the point where it was left. It works for a single episode too.</p>

<h2>And the children?</h2>
<p>A child's profile is a different kind, with an age, chosen apps and a time limit. The guide on <a href="{root}guides/android-tv-kids-profile/">kids' profiles</a> explains it. What a child watches never shows in anybody else's Continue watching or recommendations.</p>
""",
    [("Guides", "guides/"), ("Profiles", None)],
    faq=[
        ("Can Android TV have several profiles?", "Google TV can hold several Google accounts, each with its own recommendations. Lumos, a free home screen for Android TV and Google TV, adds up to eight profiles with their own history, settings and language, without a Google account for each person."),
        ("Can two people share a Stremio account without mixing their history?", "In Lumos, yes. Two profiles can use the same Stremio account, and what each one plays from Lumos counts only for them. Stremio itself still keeps everything in one library."),
        ("Can a profile have a PIN?", "Yes. Each person can put a PIN on their own profile. The PIN of the main profile opens all of them."),
    ],
)

# --------------------------------------------------------------------------- subtitles
page(
    "guides/stremio-subtitles-out-of-sync/",
    "Stremio subtitles out of sync on Android TV: how to fix them",
    "Subtitles out of sync in Stremio on your TV",
    "Why subtitles run early or late in Stremio on Android TV and Google TV, and four ways to fix it: another subtitle, the delay setting, Stremio's own auto sync, and Lumos.",
    """
<p class="lede">The subtitles start fine and by the middle of the film they are a minute off. Or they are off from the first line. Which of the two it is tells you what's wrong and which fix will work.</p>

<h2>Why it happens</h2>
<p>A subtitle is a list of lines with a time for each one, made for one particular copy of the film. You are watching another copy. There are three ways they can differ:</p>
<ul>
  <li><b>It starts at another moment.</b> Your copy has a longer logo at the beginning, for example. Every line is off by the same amount.</li>
  <li><b>It runs at another speed.</b> Films play at 24 pictures per second and many European copies at 25. The subtitles start well and drift further away, up to several minutes by the end.</li>
  <li><b>It has other cuts.</b> A recap, a break or an extended scene. The subtitles are right until that point and wrong after it.</li>
</ul>

<h2>Four ways to fix it</h2>

<h3>1. Choose another subtitle</h3>
<p>Look at the languages in the player's subtitle list first. If the video brings its own subtitles in yours, those are almost always in time. If it doesn't, try the others on the list: some were made for a copy like yours.</p>

<h3>2. Change the delay</h3>
<p>Stremio lets you move the subtitles forwards or back in the player. This fixes the first problem, a constant difference. It can't fix a different speed or other cuts, because the difference keeps changing.</p>

<h3>3. Stremio's auto sync</h3>
<p>In December 2026 Stremio added its own auto sync, for people who pay for its Supporter plan. On Android TV it needs version 1.14.0 or newer and works when you choose a subtitle. <a href="https://www.avpasion.com/stremio-problemas-subtitulos-coinciden-audio/">AVPasión</a> puts the yearly plan at US$39.99. If you already support Stremio, try this before anything else.</p>

<h3>4. Subtitles in sync in Lumos</h3>
<p>Lumos is the home screen I make, and this is part of Lumos Maxima, the paid version: $9.99 once, with seven days to try it.</p>
<p>When you press Play, Instant Play picks a stream and Lumos looks for subtitles in your language, in the subtitle addons you have in Stremio and in OpenSubtitles. Then it compares the times of their lines with those of the subtitles inside the video, in whatever language those are, and corrects what doesn't match: a constant difference, another speed or other cuts. The video doesn't wait for it.</p>
<ol>
  <li>Install Lumos and connect Stremio.</li>
  <li>In <b>Settings › Playback</b>, check that <b>Instant Play</b> and <b>Subtitles in sync</b> are on. They are from the start.</li>
  <li>Choose your subtitle language there, and a second one if you want it for when there's nothing in the first.</li>
  <li>Press Play on a film or an episode. If the player doesn't show the subtitles by itself, choose the one called <b>Lumos · Sync</b> in its list.</li>
</ol>

<h2>When Lumos can't fix it</h2>
<ul>
  <li><b>The video has no subtitles inside.</b> Then there is nothing to compare with. I checked 20 files, and 18 of them had subtitles Lumos could read.</li>
  <li><b>It isn't sure.</b> Then it leaves the subtitle as it was. A wrong correction is worse than none.</li>
  <li><b>You play it in another way.</b> It works in the official Stremio app, with what you start from Lumos through Instant Play. It doesn't work in Stremio Origin or Nuvio.</li>
</ul>

<h2>If it's the sound that's late</h2>
<p>When the voices don't match the lips, the subtitles aren't the problem. Restart the TV first. If you have a soundbar or a receiver, look for the audio delay in its settings or in the TV's.</p>
""",
    [("Guides", "guides/"), ("Subtitles in Stremio", None)],
    faq=[
        ("Why are my Stremio subtitles out of sync?", "The subtitle was made for a different copy of the film. It can start at another moment, run at another speed (25 pictures per second instead of 24) or have other cuts."),
        ("Can Stremio sync subtitles automatically?", "Since December 2026, for people on its Supporter plan. On Android TV it needs version 1.14.0 or newer. Lumos Maxima also does it, for what you play from Lumos in the official Stremio app."),
        ("Why do the subtitles get worse as the film goes on?", "They were made for a copy at another speed. Changing the delay only fixes one moment. You need another subtitle, or something that corrects the speed."),
    ],
)

# --------------------------------------------------------------------------- hdmi
page(
    "guides/hdmi-inputs-android-tv-home-screen/",
    "HDMI inputs on the Android TV home screen: open them like apps",
    "HDMI inputs on your TV's home screen",
    "How to change HDMI input on Android TV and Google TV, and how to put your console or decoder on the home screen like one more app, for free, with Lumos or Projectivy.",
    """
<p class="lede">Your console is plugged into the TV, but to reach it you leave the home screen, open a menu of inputs and count. Some launchers put the HDMI inputs next to your apps, so the console is one more thing to open.</p>

<h2>The usual way</h2>
<p>Press the <b>Input</b> or <b>Source</b> button on the remote and pick the HDMI port from the list. If you don't have that button, look for <b>Inputs</b> in the TV's quick settings or in <b>Settings</b>. The names change from brand to brand.</p>
<p>Many devices can also change the input for you. It's called HDMI-CEC, and each brand gives it its own name. With it on, turning on the console brings it to the screen.</p>

<h2>Next to your apps, with Lumos</h2>
<p>Lumos is the home screen I make. It shows each HDMI port of the TV as one more app, in the free version.</p>
<ol>
  <li>Open <b>Apps</b> and go to the <b>Inputs</b> tab. They are also in <b>All apps</b>.</li>
  <li>Press OK on the one you want. The TV changes to it.</li>
  <li>To have it on the home screen, hold OK on it and choose <b>Pin to Home</b>.</li>
  <li>To come back, press <b>Home</b> on the TV's remote. <b>Home button opens Lumos</b> has to be on in Settings › Home screen.</li>
</ol>
<p>Each one has the name you gave it on the TV. If you didn't, it takes the name the device gives itself, such as PlayStation 5. If the device doesn't say, it stays as HDMI 1 or HDMI 2.</p>

<h2>What to expect</h2>
<ul>
  <li><b>It's for TVs.</b> A box or a stick, such as a Chromecast or a Shield, has no HDMI inputs to show. It is on one itself.</li>
  <li><b>It depends on the brand.</b> The TV has to let other apps open its inputs. Lumos only shows the ones it can really open. I tested it on a TCL TV.</li>
  <li><b>Back may not work.</b> On that TV, Back does nothing in an HDMI input. Home does.</li>
</ul>

<h2>With another launcher</h2>
<p><b>Projectivy</b> has shortcuts for the inputs too. It's on the Play Store and mostly free. If inputs and apps are all you want, it's a very good choice. The <a href="{root}compare/projectivy-launcher/">comparison with Lumos</a> has the rest of the differences.</p>
""",
    [("Guides", "guides/"), ("HDMI inputs", None)],
    faq=[
        ("How do I change HDMI input on Google TV?", "Press the Input or Source button on the remote and choose the port. Without that button, look for Inputs in the TV's quick settings or in Settings. A launcher such as Lumos or Projectivy can show them on the home screen."),
        ("Can I put my console on the Android TV home screen?", "Yes, on a TV that lets apps open its inputs. In Lumos, open Apps, go to Inputs, hold OK on the console and choose Pin to Home."),
        ("Why don't I see any HDMI inputs in Lumos?", "Either Lumos is on a box or a stick, which has none, or the TV doesn't let other apps open them."),
    ],
)

# --------------------------------------------------------------------------- best launchers
page(
    "guides/best-android-tv-launchers/",
    "Best Android TV launchers in 2027: nine compared",
    "The best Android TV launchers, and who each one is for",
    "Nine launchers for Android TV and Google TV: what each one is good at, what it costs, where to get it and when it was last updated. Written by the maker of one.",
    """
<p class="lede">There is no best launcher, only one that fits how you use the TV. If you want a quick answer: get Projectivy if you like to customize, Plume if you want something tiny, and Lumos if you mostly watch through Stremio.</p>
<div class="note"><p>I make Lumos, the last one on the list, so weigh what I say about it with that in mind. This is not a hands-on test of all nine. The facts come from the project pages and reviews linked at the end, checked on 1 January 2027.</p></div>

<h2>Side by side</h2>
<div class="tbl stack"><table>
<thead><tr><th></th><th>Good for</th><th>Price</th><th>Where to get it</th><th>Last release</th></tr></thead>
<tbody>
<tr><th><a href="{root}compare/projectivy-launcher/">Projectivy</a></th><td>Customizing everything</td><td data-l="Price: ">free, with an optional paid Premium</td><td data-l="Where: ">Play Store</td><td data-l="Last release: ">November 2026</td></tr>
<tr><th><a href="{root}compare/monet-launcher/">Monet</a></th><td>Widgets, profiles and moving backgrounds</td><td data-l="Price: ">free, with an optional one-time Premium</td><td data-l="Where: ">Play Store</td><td data-l="Last release: ">December 2026</td></tr>
<tr><th><a href="https://at4klauncher.com/">AT4K</a></th><td>A clean grid of apps, like an Apple TV</td><td data-l="Price: ">free, with paid extras</td><td data-l="Where: ">Play Store</td><td data-l="Last release: ">December 2026</td></tr>
<tr><th><a href="https://github.com/meddouribadis/arclauncher">Arc</a></th><td>Wallpapers and slideshows over your apps</td><td data-l="Price: ">free, open source</td><td data-l="Where: ">Play Store, or a file</td><td data-l="Last release: ">November 2026</td></tr>
<tr><th><a href="https://github.com/LeanBitLab/LtvLauncher">LTvLauncher</a></th><td>A grid of apps with the weather, which the Home button can open</td><td data-l="Price: ">free, open source</td><td data-l="Where: ">a file you download</td><td data-l="Last release: ">December 2026</td></tr>
<tr><th><a href="https://kyulauncher.com/">Kyu</a></th><td>A Roku look, easy for someone who isn't into technology</td><td data-l="Price: ">free, with an optional $4 for themes</td><td data-l="Where: ">Play Store</td><td data-l="Last release: ">November 2026</td></tr>
<tr><th><a href="https://gitlab.com/flauncher/flauncher">FLauncher</a></th><td>The simple grid that LTvLauncher and Arc grew from</td><td data-l="Price: ">free, open source</td><td data-l="Where: ">Play Store</td><td data-l="Last release: ">April 2023</td></tr>
<tr><th><a href="{root}compare/plume-launcher/">Plume</a></th><td>Your apps and Continue watching, in 0.6 MB</td><td data-l="Price: ">free, open source</td><td data-l="Where: ">Play Store, or a file</td><td data-l="Last release: ">November 2026</td></tr>
<tr><th><a href="{root}">Lumos</a></th><td>Films, series and Stremio</td><td data-l="Price: ">free, with an optional $9.99 one-time upgrade</td><td data-l="Where: ">a file you download</td><td data-l="Last release: ">January 2027</td></tr>
</tbody></table></div>

<h2>How to choose</h2>
<ul>
  <li><b>You want control over every detail.</b> Projectivy. It takes some time to set up.</li>
  <li><b>You want widgets.</b> Monet.</li>
  <li><b>Several of you share the TV.</b> Monet and Lumos have profiles. In Lumos <a href="{root}guides/android-tv-profiles/">each person has their own history</a>, even with a single Stremio account.</li>
  <li><b>You only want your apps, tidy.</b> AT4K, Arc or LTvLauncher. FLauncher is still recommended in many lists, but its last release is from April 2023.</li>
  <li><b>It's for your parents.</b> Kyu. Nine large apps at a time and a plain menu.</li>
  <li><b>Your TV is slow or short of memory.</b> Plume, or the small version of LTvLauncher. Lumos would be the wrong choice here, because it uses more memory than a simple grid.</li>
  <li><b>You use Stremio almost every day.</b> Lumos. It puts Continue watching on the home screen and adds Skip intro to the player.</li>
  <li><b>You have children.</b> Google's home screen has a kids profile, and so does Lumos. <a href="{root}guides/android-tv-kids-profile/">This guide</a> compares them.</li>
</ul>

<h2>Check the Home button first</h2>
<p>A launcher is only useful if the Home button opens it, and Google TV has no setting for that. Launchers need an accessibility service, or a separate app that remaps the button.</p>
<p>With launchers from the Play Store you can turn the service on right away. With one from a downloaded file, Android 13 and newer may block it. The guide on <a href="{root}guides/android-tv-home-button-launcher/">why the Home button ignores your launcher</a> has three ways around it.</p>

<h2>Before you install one</h2>
<ul>
  <li>Don't disable Google's home screen with adb. On some TVs, Settings or voice search stop working.</li>
  <li>Install only one at a time, so you know which one is catching the Home button.</li>
  <li>If all you want is fewer ads, try <a href="{root}guides/remove-google-tv-ads/">apps-only mode</a> first. It takes a minute.</li>
</ul>

<h2>Sources</h2>
<p>Android Authority on <a href="https://www.androidauthority.com/projectivy-launcher-android-tv-3684205/">Projectivy</a>, AVPasión on <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">Monet</a>, <a href="https://www.avpasion.com/at4k-launcher-cambia-tu-google-tv-menos-anuncios/">AT4K</a> and <a href="https://www.avpasion.com/launcher-android-tv-mejor-google-tv-limpio-rapido/">Arc</a>, PCWorld on <a href="https://www.pcworld.com/article/3197435/cant-stand-google-tv-make-it-look-like-roku-instead.html">Kyu</a>, and the project pages of <a href="https://github.com/spocky/miproja1">Projectivy</a>, <a href="https://github.com/Klevico/Monet-Launcher">Monet</a>, <a href="https://github.com/avadhesh18/at4k">AT4K</a>, <a href="https://github.com/meddouribadis/arclauncher">Arc</a>, <a href="https://github.com/LeanBitLab/LtvLauncher">LTvLauncher</a>, <a href="https://gitlab.com/flauncher/flauncher">FLauncher</a>, <a href="https://github.com/avadhesh18/Kyu-Launcher">Kyu</a> and <a href="https://github.com/aradhyas8/Plume_Launcher">Plume</a>. For Plume and Projectivy next to Lumos, see the <a href="{root}compare/">comparison</a>.</p>
""",
    [("Guides", "guides/"), ("Android TV launchers", None)],
    faq=[
        ("What is the best launcher for Android TV?", "It depends on what you want. Projectivy is the most customizable, Plume is the smallest, and Lumos is made for people who watch through Stremio."),
        ("Is there a launcher for Google TV without ads?", "Yes. The ads belong to Google's home screen, so another launcher such as Projectivy, Plume or Lumos does not show them."),
        ("Will a launcher slow down my TV?", "A simple one such as Plume or LTvLauncher uses very little. Launchers with large artwork, Lumos included, use more memory."),
    ],
)
