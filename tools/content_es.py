"""Spanish (neutral Latin American, "tú") text of the comparison and guide pages.

Same pages, same order and same HTML structure as content_en.py; only the text changes.
Names the app shows (Seguir viendo, Saltar intro, Elegir juntos…) follow the app's own
translation table. {root} is the Spanish home page, {site} the top of the site.
"""
import features
from site_common import ISSUES, UPDATED_ON, collector

LANG = "es"
HTML_LANG = "es"
NAME = "Español"
UPDATED_TEXT = "diciembre de 2026"
UPDATED_ON_TEXT = {k: "enero de 2027" for k in UPDATED_ON}

UI = {
    "home_aria": "Inicio de Lumos",
    "nav_aria": "Principal",
    "features": "Funciones",
    "compare": "Comparar",
    "guides": "Guías",
    "faq": "Preguntas",
    "download": "Descargar",
    "by": "Por el desarrollador de Lumos · Actualizado en %s",
    "short_answers": "Respuestas breves",
    "footer_aria": "Pie de página",
    "home": "Inicio",
    "releases": "Versiones",
    "privacy": "Privacidad",
    "lang_aria": "Idioma",
    "owner": "Lumos es una creación y propiedad de Lumos.",
    "legal": "Lumos es un proyecto independiente. Projectivy Launcher, Plume Launcher, Stremio, Nuvio, Trakt y Simkl pertenecen a sus dueños y no están afiliados a Lumos. Android TV y Google TV son marcas comerciales de Google LLC.",
}

GET = """
<section class="get">
  <h2>Si quieres probar Lumos</h2>
  <p>En tu TV, abre la app <b>Downloader</b> e ingresa <b class="code">5170614</b>. Eso descarga Lumos Setup, que instala Lumos. Lumos es gratis, y cada instalación empieza con siete días de todo incluido. Los <a href="{root}#install">pasos de instalación</a> están en la página principal.</p>
  <p><a class="btn" href="{site}LumosSetup.apk">Descargar Lumos Setup</a></p>
</section>
"""

CORRECTIONS = (
    '<div class="note"><p>Yo hago Lumos, así que tenlo en cuenta al leer. Revisé los datos sobre los otros '
    'launchers en ' + UPDATED_ON_TEXT["compare/"] + '. Si algo aquí está mal o desactualizado, '
    '<a href="' + ISSUES + '">avísame</a> y lo corrijo.</p></div>'
)

PAGES, page = collector()


# --------------------------------------------------------------------------- every feature
page(
    "features/",
    'Todo lo que hace Lumos: cada función, gratis y en Lumos Maxima',
    'Todo lo que hace Lumos',
    'Todas las funciones de Lumos, la pantalla de inicio sin anuncios para Android TV y Google TV: qué es gratis y qué viene con Lumos Maxima, explicado punto por punto.',
    features.body('es', """
<p class="lede">Todo en un solo lugar. Lo que no tiene marca es gratis en Lumos, para siempre. Lo que dice <span class="mx">Maxima</span> viene con la mejora de pago único: US$9.99, de por vida, en hasta dos TV. Cada instalación empieza con siete días de todo.</p>
<p>Películas, Series, Descubrir, tus recomendaciones y los perfiles de niños necesitan una clave de TMDB, la base de datos de donde vienen las imágenes y las sinopsis. Es gratis, y la TV muestra un código para agregarla desde tu teléfono. Para reproducir en Stremio necesitas tu propio Stremio con tus addons: Lumos no trae ninguno.</p>
"""),
    [('Funciones', None)],
)


# --------------------------------------------------------------------------- compare hub
page(
    "compare/",
    "Lumos comparado con Projectivy, Plume y el inicio de Google TV",
    "Lumos comparado con otros launchers para Android TV",
    "Una comparación honesta de Lumos con Projectivy Launcher, Plume Launcher y la pantalla de inicio original de Google TV: precio, anuncios, recomendaciones, compatibilidad con Stremio e instalación.",
    """
<p class="lede">Hay varios buenos launchers para Android TV y Google TV. Están pensados para personas distintas, y Lumos no es el indicado para todos. Esta página muestra las diferencias para que puedas elegir.</p>
""" + CORRECTIONS + """
<h2>En resumen</h2>
<ul>
  <li><b>Projectivy Launcher</b> es el que te conviene si quieres personalizarlo todo: fondos de pantalla, íconos, categorías, entradas HDMI. Está en Play Store y casi todo es gratis.</li>
  <li><b>Plume Launcher</b> es el que te conviene si quieres algo diminuto y de código abierto, con tus apps, lo que estabas viendo y buenos fondos. Está en Play Store.</li>
  <li><b>Monet Launcher</b> es el que te conviene si quieres widgets, tu propio fondo y perfiles. Es gratis y está en Play Store.</li>
  <li><b>Lumos</b> es para quienes quieren que la pantalla de inicio gire en torno a películas y series: recomendaciones, una página para cada título y extras para Stremio. Es de código cerrado. Es gratis, con una mejora de pago único para las recomendaciones y otros extras.</li>
  <li><b>La pantalla de inicio de Google TV</b> sigue siendo la opción más simple si no te molestan los anuncios o si ya usas su perfil para niños.</li>
</ul>

<h2>Lado a lado</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy</th><th>Plume</th><th>Inicio de Google TV</th></tr></thead>
<tbody>
<tr><th>Precio</th><td>Gratis. Mejora opcional de US$9.99, pago único.</td><td>Gratis. Premium opcional de pago único.</td><td>Gratis.</td><td>Incluida con la TV.</td></tr>
<tr><th>Anuncios en la pantalla de inicio</th><td>Ninguno.</td><td>Ninguno.</td><td>Ninguno.</td><td>Sí: títulos patrocinados y promociones.</td></tr>
<tr><th>Dónde se consigue</th><td>Un archivo que descargas en la TV.</td><td>Google Play Store.</td><td>Google Play Store, o un archivo que descargas.</td><td>Ya viene instalada.</td></tr>
<tr><th>Código abierto</th><td>No.</td><td>No.</td><td>Sí (GPL).</td><td>No.</td></tr>
<tr><th>Idea principal</th><td>Primero películas y series, después las apps.</td><td>Primero las apps, con mucha personalización.</td><td>Tus apps y tu siguiente episodio, lo más liviano posible.</td><td>Las recomendaciones de Google entre tus servicios.</td></tr>
<tr><th>Recomendaciones</th><td>Calculadas en la TV a partir de lo que ves.</td><td>Muestra las filas que publican tus apps.</td><td>Ninguna.</td><td>Desde tu cuenta de Google.</td></tr>
<tr><th>Seguir viendo</th><td>De Stremio, Trakt y Simkl, más las apps que lo comparten, como Netflix y Disney+, combinados en una sola fila.</td><td>De las apps que lo publican en Android TV.</td><td>De las apps que lo publican en Android TV.</td><td>De las apps que lo publican en Android TV.</td></tr>
<tr><th>Stremio</th><td>Saltar intro y resumen, siguiente episodio. Reproducción con un solo botón y subtítulos sincronizados con la mejora.</td><td>Lo abre como una app.</td><td>Lo abre como una app y muestra su Seguir viendo.</td><td>Lo abre como una app.</td></tr>
<tr><th>Personalización</th><td>Las filas y su orden, apps fijadas.</td><td>La mayor de todos los launchers.</td><td>Fondos, íconos y tamaño de los mosaicos.</td><td>Muy poca.</td></tr>
<tr><th>Idiomas</th><td>Inglés, español y portugués de Brasil.</td><td>Muchos.</td><td>Varios.</td><td>Muchos.</td></tr>
</tbody></table></div>

<h2>Más información</h2>
<div class="list">
  <a href="projectivy-launcher/"><b>Lumos vs. Projectivy Launcher</b><span>Personalización frente a recomendaciones</span></a>
  <a href="monet-launcher/"><b>Lumos vs. Monet Launcher</b><span>Widgets y fondos frente a películas y series</span></a>
  <a href="plume-launcher/"><b>Lumos vs. Plume Launcher</b><span>Un launcher de 0.6 MB frente a uno completo</span></a>
  <a href="google-tv-home/"><b>Lumos vs. la pantalla de inicio de Google TV</b><span>Qué ganas y a qué renuncias</span></a>
</div>
""",
    [("Comparar", None)],
)

# --------------------------------------------------------------------------- projectivy
page(
    "compare/projectivy-launcher/",
    "Lumos vs. Projectivy Launcher: una alternativa para películas y series",
    "Lumos vs. Projectivy Launcher",
    "Projectivy Launcher es el launcher más personalizable para Android TV. Lumos está hecho en torno a las recomendaciones y a Stremio. Aquí ves en qué se diferencian y cuándo Projectivy es la mejor opción.",
    """
<p class="lede">Projectivy es el launcher que más se recomienda, y con razón. Si estás decidiendo entre los dos, la pregunta es simple: ¿quieres una pantalla de inicio que puedas moldear hasta el último detalle, o una que te diga qué ver?</p>
""" + CORRECTIONS + """
<h2>Elige Projectivy si</h2>
<ul>
  <li>Quieres instalarlo desde Play Store y terminar en un minuto.</li>
  <li>Quieres controlar cómo se ve todo: fondos de pantalla, formas de los íconos, categorías, espaciado.</li>
  <li>Quieres que la TV se encienda directo en una app o en una entrada HDMI.</li>
  <li>Lo quieres en un idioma que no sea inglés, español o portugués: por ahora Lumos tiene esos tres.</li>
</ul>

<h2>Elige Lumos si</h2>
<ul>
  <li>Quieres que la pantalla de inicio te sugiera cosas según lo que terminas y lo que abandonas. Lumos lo calcula en la TV, sin ninguna cuenta.</li>
  <li>Usas Stremio. Lumos inicia con un solo botón un stream que se ajusta a tu calidad e idioma, y muestra Saltar intro y Siguiente episodio sobre el reproductor de Stremio.</li>
  <li>Quieres una página completa para cada película o serie, con calificaciones de cuatro sitios, tráileres y resúmenes de temporada.</li>
  <li>Quieres una sola fila Seguir viendo con Stremio, Trakt y Simkl juntos.</li>
</ul>

<figure><img src="{site}assets/v3/home-recs-960.webp" alt="La pantalla de inicio de Lumos con una fila Porque viste" width="960" height="540" loading="lazy" /><figcaption>Inicio de Lumos. La fila sale de lo que se vio en esta TV.</figcaption></figure>

<h2>En qué se diferencian</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy Launcher</th></tr></thead>
<tbody>
<tr><th>Precio</th><td>Gratis, con perfiles y saltar intros. Una compra única opcional de US$9.99 suma las recomendaciones, Descubrir e Instant Play.</td><td>Gratis. Una compra única opcional desbloquea opciones extra.</td></tr>
<tr><th>Instalación</th><td>Descargas Lumos Setup en la TV. Él instala Lumos.</td><td>Google Play Store.</td></tr>
<tr><th>Qué muestra la pantalla de inicio</th><td>Una vista grande del título seleccionado, luego filas de películas y series, luego las apps.</td><td>Tus apps por categorías, más las filas que publican las apps.</td></tr>
<tr><th>Recomendaciones</th><td>Propias, calculadas en la TV.</td><td>Lo que tus apps publiquen en Android TV.</td></tr>
<tr><th>Personalización</th><td>Qué filas, su orden, apps fijadas.</td><td>Casi todo.</td></tr>
<tr><th>Entradas HDMI</th><td>Sí, junto a tus apps.</td><td>Sí.</td></tr>
<tr><th>Idiomas</th><td>Inglés, español y portugués de Brasil.</td><td>Muchos.</td></tr>
<tr><th>Trayectoria</th><td>Nuevo. Todavía en la versión 0.9.</td><td>Varios años, con una gran base de usuarios.</td></tr>
</tbody></table></div>

<h2>El botón de inicio</h2>
<p>Ninguno de los dos launchers puede reemplazar de verdad al del sistema, porque Google TV no te deja elegir una app de inicio predeterminada. Ambos usan un servicio de accesibilidad que detecta la tecla Inicio y abre el launcher.</p>
<p>La diferencia está en cómo llegas ahí. Projectivy viene de Play Store, así que Android te deja activar su servicio. Lumos viene de un archivo descargado, y Android 13 y posteriores bloquean el interruptor de accesibilidad para las apps instaladas de esa forma. Lumos Setup existe para resolver esto: instala Lumos como lo hace una tienda. Hay una <a href="{root}guides/android-tv-home-button-launcher/">guía aparte</a> sobre este problema.</p>

<h2>¿Puedo tener los dos?</h2>
<p>Sí. Son apps normales y las dos pueden estar instaladas. Solo una debería encargarse del botón de inicio a la vez, así que activa el servicio de accesibilidad de la que prefieras.</p>
""",
    [("Comparar", "compare/"), ("Projectivy Launcher", None)],
    faq=[
        ("¿Lumos es una alternativa a Projectivy?", "Sí, pero con otro enfoque. Projectivy está hecho en torno a las apps y la personalización. Lumos está hecho en torno a películas y series: recomendaciones calculadas en la TV, páginas de títulos y extras para Stremio."),
        ("¿Projectivy es gratis?", "Casi todo Projectivy Launcher es gratis. Una compra única opcional desbloquea opciones extra. Lumos funciona igual: es gratis, con una mejora opcional de pago único de US$9.99."),
        ("¿Puedo instalar Lumos y Projectivy al mismo tiempo?", "Sí. Los dos son apps normales. Activa el servicio de accesibilidad solo para el que deba abrirse con el botón de inicio."),
    ],
)

# --------------------------------------------------------------------------- monet
page(
    "compare/monet-launcher/",
    "Lumos vs. Monet Launcher: dos launchers con perfiles para Android TV",
    "Lumos vs. Monet Launcher",
    "Monet y Lumos son launchers gratis para Android TV, con perfiles y una pantalla de inicio a todo color. Monet gira en torno a los widgets y los fondos; Lumos, a las películas, las series y Stremio.",
    """
<p class="lede">Monet y Lumos se parecen más entre sí que la mayoría de los launchers: los dos son gratis, tienen perfiles y toman sus colores de lo que hay en pantalla. La diferencia es qué la llena. En Monet, tu fondo, tus widgets y tus apps. En Lumos, qué ver.</p>
<div class="note"><p>Lumos lo hago yo. Lo que se dice aquí de Monet sale de <a href="https://github.com/Klevico/Monet-Launcher">la página del proyecto</a> y de las reseñas de <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">AVPasión</a> y <a href="https://www.pcworld.com/article/3197435/cant-stand-google-tv-make-it-look-like-roku-instead.html">PCWorld</a>, leídas en enero de 2027.</p></div>

<h2>Elige Monet si</h2>
<ul>
  <li>Quieres widgets en la pantalla de inicio: reloj, clima, lo que está sonando, la red.</li>
  <li>Quieres tu propio fondo, una foto o un video, y que toda la pantalla tome sus colores.</li>
  <li>Quieres ordenar tus apps: carpetas, una barra de favoritas, paquetes de íconos, una imagen tuya para cada una.</li>
  <li>Quieres instalarlo desde Play Store.</li>
</ul>

<h2>Elige Lumos si</h2>
<ul>
  <li>Quieres que la pantalla de inicio muestre películas y series, con una página completa para cada una: tráiler, reparto, calificaciones y episodios.</li>
  <li>Usas Stremio. Lumos muestra Saltar intro y Siguiente episodio sobre su reproductor, y tiene tu Seguir viendo en la pantalla de inicio.</li>
  <li>Quieres que cada persona tenga su propio historial, no solo su propio diseño.</li>
  <li>Hay niños en casa. Su perfil muestra solo títulos para su edad, abre solo las apps que permites, y tiene límite diario y hora de dormir.</li>
</ul>

<figure><img src="{site}assets/v3/home-recs-960.webp" alt="La pantalla de inicio de Lumos con una fila Porque viste" width="960" height="540" loading="lazy" /><figcaption>Inicio de Lumos. La fila sale de lo que se vio en esta TV.</figcaption></figure>

<h2>En qué se diferencian</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Monet Launcher</th></tr></thead>
<tbody>
<tr><th>Precio</th><td>Gratis, con perfiles y saltar intros. Una compra única opcional de US$9.99 suma las recomendaciones, Descubrir e Instant Play.</td><td>Gratis. Una compra única opcional desbloquea más personalización.</td></tr>
<tr><th>Instalación</th><td>Descargas Lumos Setup en la TV. Él instala Lumos.</td><td>Google Play Store, o un APK desde GitHub.</td></tr>
<tr><th>Qué muestra la pantalla de inicio</th><td>Una vista grande del título seleccionado, luego filas de películas y series, luego las apps.</td><td>Tu fondo, widgets, una barra de favoritas, y filas de apps, Seguir viendo, TV en vivo y entradas.</td></tr>
<tr><th>Widgets</th><td>Reloj, clima y lo que está sonando, en la barra de arriba.</td><td>Sí, varios.</td></tr>
<tr><th>Perfiles</th><td>Hasta ocho, cada uno con su historial, sus cuentas, su idioma y su PIN. Los de niños van por edad.</td><td>Hasta cuatro, cada uno con su diseño y su fondo. Las apps se pueden bloquear con un PIN.</td></tr>
<tr><th>Fondos</th><td>La imagen del título en el que estás. No puedes usar uno tuyo.</td><td>Tus fotos y videos, los que trae y vistas aéreas.</td></tr>
<tr><th>Entradas HDMI</th><td>Sí, junto a tus apps.</td><td>Sí.</td></tr>
<tr><th>Código</th><td>Cerrado.</td><td>Cerrado.</td></tr>
</tbody></table></div>

<h2>El botón de inicio</h2>
<p>Los dos usan un servicio de accesibilidad para detectar la tecla Inicio y abrirse. Con Monet desde Play Store, Android te deja activarlo enseguida. Lumos viene de un archivo descargado, así que en Android 13 y posteriores necesita Lumos Setup, que lo instala como lo hace una tienda. Hay una <a href="{root}guides/android-tv-home-button-launcher/">guía aparte</a> sobre esto.</p>
""",
    [("Comparar", "compare/"), ("Monet Launcher", None)],
    faq=[
        ("¿Monet Launcher es gratis?", "Sí, con una compra única opcional para tener más personalización. Lumos también es gratis, con una mejora opcional de pago único de US$9.99."),
        ("¿Cuál tiene mejores perfiles, Monet o Lumos?", "Depende de lo que quieras separar. En Monet cada perfil tiene su diseño y su fondo. En Lumos cada uno tiene además su historial y sus cuentas, y hay perfiles de niños por edad."),
        ("¿Puedo instalar Lumos y Monet al mismo tiempo?", "Sí. Los dos son apps normales. Activa el servicio de accesibilidad solo para el que deba abrirse con el botón de inicio."),
    ],
)

# --------------------------------------------------------------------------- plume
page(
    "compare/plume-launcher/",
    "Lumos vs. Plume Launcher: un launcher pequeño o uno completo",
    "Lumos vs. Plume Launcher",
    "Plume es un launcher de código abierto de 0.6 MB con tus apps y Seguir viendo. Lumos suma recomendaciones, páginas de títulos y extras para Stremio. Cuándo conviene cada uno.",
    """
<p class="lede">Plume y Lumos parten de la misma queja: la pantalla de inicio de Google TV está llena de cosas que no pediste. La responden de formas opuestas. Plume quita casi todo. Lumos lo reemplaza con su propio catálogo.</p>
""" + CORRECTIONS + """
<h2>Elige Plume si</h2>
<ul>
  <li>Quieres el launcher más liviano que existe. Plume pesa unos 0.6 MB.</li>
  <li>Quieres instalarlo desde Play Store.</li>
  <li>Te importa que el código sea abierto. Plume es GPL y está en GitHub. Lumos es de código cerrado.</li>
  <li>Solo quieres tus apps y una fila Seguir viendo, y ya sabes qué vas a ver.</li>
  <li>Lo quieres gratis, sin nada que desbloquear.</li>
  <li>Quieres protectores de pantalla con videos aéreos.</li>
</ul>

<h2>Elige Lumos si</h2>
<ul>
  <li>Muchas veces no sabes qué ver. Lumos recomienda títulos y tiene una pantalla Descubrir con estados de ánimo y filtros.</li>
  <li>Quieres presionar Reproducir en la pantalla de inicio y que Stremio inicie el stream correcto, y después saltar la intro.</li>
  <li>Quieres leer sobre un título antes de empezarlo: calificaciones, elenco, tráiler, dónde está disponible.</li>
</ul>

<figure><img src="{site}assets/v3/discover-960.webp" alt="La pantalla Descubrir de Lumos con estados de ánimo y un porcentaje de coincidencia" width="960" height="540" loading="lazy" /><figcaption>Descubrir en Lumos. Plume no tiene nada parecido, a propósito.</figcaption></figure>

<h2>En qué se diferencian</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Plume Launcher</th></tr></thead>
<tbody>
<tr><th>Precio</th><td>Gratis. Mejora opcional de US$9.99, pago único.</td><td>Gratis.</td></tr>
<tr><th>Código fuente</th><td>Cerrado.</td><td>Abierto (GPL).</td></tr>
<tr><th>Tamaño</th><td>Unos 12 MB.</td><td>Unos 0.6 MB.</td></tr>
<tr><th>Dónde se consigue</th><td>Un archivo que descargas en la TV.</td><td>Google Play Store, o un archivo que descargas.</td></tr>
<tr><th>Pantalla de inicio</th><td>La imagen del título seleccionado, filas de películas y series, apps.</td><td>Tus apps y Seguir viendo, sobre un fondo.</td></tr>
<tr><th>Seguir viendo</th><td>Se lee de tus cuentas de Stremio, Trakt y Simkl, y de las apps que lo comparten con la TV, como Netflix y Disney+.</td><td>Se lee de la lista Watch Next de Android TV y de las filas de apps como Stremio y Nuvio.</td></tr>
<tr><th>Entradas HDMI</th><td>Sí, junto a tus apps.</td><td>Sí, desde la barra de arriba.</td></tr>
<tr><th>Recomendaciones y búsqueda</th><td>Sí, ambas propias.</td><td>No.</td></tr>
<tr><th>Uso de red</th><td>Descarga imágenes y calificaciones, y se comunica con los servicios que conectas.</td><td>Solo para lo que activas, como los fondos en línea.</td></tr>
<tr><th>Botón de inicio en Android 13+</th><td>Lumos Setup se encarga. No hace falta una computadora.</td><td>Desde Play Store, lo activas y funciona. El archivo descargado necesita un permiso más.</td></tr>
<tr><th>Idiomas</th><td>Inglés, español y portugués de Brasil.</td><td>Varios, incluido el español.</td></tr>
</tbody></table></div>

<h2>Sobre memoria y velocidad</h2>
<p>Plume siempre va a usar menos memoria que Lumos. Dibuja unos pocos íconos, y Lumos dibuja imágenes y reproduce tráileres. En una TV a la que le cuesta su propio launcher, Plume es la opción más segura.</p>
<p>Aun así, Lumos se puede usar en equipos modestos. Pruebo cada versión en una TV TCL con 2.4 GB de memoria.</p>
""",
    [("Comparar", "compare/"), ("Plume Launcher", None)],
    faq=[
        ("¿Plume Launcher es de código abierto?", "Sí. Plume Launcher se publica bajo la GPL y su código está en GitHub. Lumos es de código cerrado."),
        ("¿Cuál es más liviano, Plume o Lumos?", "Plume. Pesa unos 0.6 MB y dibuja muy poco. Lumos pesa unos 12 MB y muestra imágenes, tráileres y recomendaciones."),
        ("¿Plume muestra el Seguir viendo de Stremio?", "Sí, a través de la lista Watch Next de Android TV y de las filas que publica Stremio. Lumos lo lee de tu cuenta de Stremio y además puede iniciar el stream y mostrar Saltar intro."),
    ],
)

# --------------------------------------------------------------------------- stock
page(
    "compare/google-tv-home/",
    "Lumos vs. la pantalla de inicio de Google TV: qué ganas y qué pierdes",
    "Lumos vs. la pantalla de inicio de Google TV",
    "Qué cambia cuando reemplazas la pantalla de inicio original de Google TV por Lumos: sin anuncios, con recomendaciones locales y perfiles con su propio historial, pero sin pestaña En vivo. El launcher original sigue instalado.",
    """
<p class="lede">La pantalla de inicio de Google TV funciona, y para mucha gente está bien. Las razones habituales para cambiarla son el banner patrocinado de arriba, las filas que no puedes quitar y la sensación de que se pone más lenta con cada actualización.</p>

<h2>Qué ganas</h2>
<ul>
  <li><b>Sin anuncios.</b> Lumos no tiene títulos patrocinados y nadie puede comprar un lugar en tu pantalla.</li>
  <li><b>Recomendaciones que se quedan en la TV.</b> Las de Google salen de tu cuenta de Google. Lumos calcula las suyas con lo que ves en esta TV y no sube nada.</li>
  <li><b>Filas que tú controlas.</b> Eliges qué filas existen y en qué orden.</li>
  <li><b>Perfiles sin cuentas de Google.</b> Hasta ocho, cada uno con su historial y sus ajustes, y <a href="{root}guides/android-tv-kids-profile/">perfiles de niños</a> con un límite por día.</li>
  <li><b>Stremio como fuente de primera clase.</b> Google TV trata a Stremio como una app más.</li>
</ul>

<h2>A qué renuncias</h2>
<p>Asegúrate de que esto no te importe antes de cambiar.</p>
<ul>
  <li><b>Lo que va con tu cuenta de Google.</b> El perfil para niños de Google la usa como candado y aparece en Family Link. El de Lumos se queda en esta TV.</li>
  <li><b>La pestaña En vivo y los canales gratis.</b> Lumos no muestra TV en vivo.</li>
  <li><b>Tu lista para ver de Google</b> en la pantalla de inicio. Lumos usa las listas de Stremio, Trakt o Simkl.</li>
  <li><b>Recomendaciones dentro de los servicios pagos.</b> Google sabe más sobre lo que Netflix o Disney+ están promocionando. Lumos muestra las novedades en tus servicios y abre los títulos en sus apps, pero sus recomendaciones salen de tu historial.</li>
  <li><b>Soporte.</b> La pantalla de inicio original la mantiene Google. Lumos lo mantiene una sola persona.</li>
</ul>

<figure><img src="{site}assets/v3/details-960.webp" alt="La página de un título en Lumos con calificaciones, temporadas y elenco" width="960" height="540" loading="lazy" /><figcaption>La página de un título en Lumos.</figcaption></figure>

<h2>No se quita nada</h2>
<p>Lumos no borra ni desactiva la pantalla de inicio de Google TV. Se instala a su lado, y el botón de inicio abre Lumos mientras su servicio de accesibilidad está activado. Desactiva el servicio, o desinstala Lumos, y la TV se comporta como antes.</p>
<p>Algunas guías te dicen que desactives el launcher de Google con adb. Yo no lo haría. En algunas TV, partes de Ajustes y la búsqueda por voz dependen de él, y una actualización del sistema puede dejarte sin ninguna pantalla de inicio.</p>

<h2>Si solo quieres menos anuncios</h2>
<p>Quizás no necesites un launcher. Google TV tiene un modo Solo apps que quita la mayoría de las recomendaciones. La guía sobre <a href="{root}guides/remove-google-tv-ads/">cómo quitar los anuncios de la pantalla de inicio de Google TV</a> lo explica, con lo que pierdes.</p>
""",
    [("Comparar", "compare/"), ("Pantalla de inicio de Google TV", None)],
    faq=[
        ("¿Lumos borra el launcher de Google TV?", "No. La pantalla de inicio original sigue instalada e intacta. Para volver, desactiva el servicio de accesibilidad de Lumos o desinstala Lumos."),
        ("¿Lumos tiene perfiles para niños?", "Sí, en la versión gratis. El perfil de un niño muestra títulos para la edad que elijas, abre solo las apps que permitas y puede tener un límite por día, una hora de dormir y un PIN."),
    ],
)

# --------------------------------------------------------------------------- guides hub
page(
    "guides/",
    "Guías sobre las pantallas de inicio de Android TV y Google TV",
    "Guías",
    "Guías prácticas sobre las pantallas de inicio de Android TV y Google TV: quitar los anuncios, hacer que el botón de inicio abra otro launcher, perfiles para la familia y los niños, entradas HDMI y Stremio.",
    """
<p class="lede">Notas sobre problemas con los que me topé mientras hacía un launcher. La mayoría sirve para cualquier launcher, no solo para Lumos.</p>
<div class="list">
  <a href="remove-google-tv-ads/"><b>Cómo quitar los anuncios de la pantalla de inicio de Google TV</b><span>El modo Solo apps, o un launcher distinto</span></a>
  <a href="android-tv-home-button-launcher/"><b>Por qué el botón de inicio ignora tu nuevo launcher</b><span>La configuración restringida en Android 13 y posteriores, y tres formas de resolverla</span></a>
  <a href="stremio-android-tv-home-screen/"><b>Stremio en la pantalla de inicio de tu TV</b><span>Seguir viendo, saltar intro y, con la versión de pago, reproducir con un solo botón</span></a>
  <a href="skip-intro-stremio-android-tv/"><b>Cómo saltar intros en Stremio en tu TV</b><span>El botón de Stremio, o uno gratis en cuatro pasos</span></a>
  <a href="stremio-subtitles-out-of-sync/"><b>Subtítulos desincronizados en Stremio</b><span>Por qué pasa y cuatro formas de arreglarlo</span></a>
  <a href="android-tv-kids-profile/"><b>Un perfil de niños con límite de tiempo en Android TV</b><span>El que trae Google TV y el de Lumos</span></a>
  <a href="android-tv-profiles/"><b>Un perfil para cada persona en la misma TV</b><span>Historial separado, incluso con una sola cuenta de Stremio</span></a>
  <a href="hdmi-inputs-android-tv-home-screen/"><b>Las entradas HDMI en la pantalla de inicio</b><span>Abre la consola como una app más</span></a>
  <a href="best-android-tv-launchers/"><b>Los mejores launchers para Android TV</b><span>Nueve comparados, y para quién es cada uno</span></a>
</div>
<h2>Comparaciones</h2>
<div class="list">
  <a href="{root}compare/"><b>Lumos comparado con otros launchers</b><span>Projectivy, Plume y la pantalla de inicio de Google TV, lado a lado</span></a>
</div>
""",
    [("Guías", None)],
    kind="CollectionPage",
)

# --------------------------------------------------------------------------- remove ads
page(
    "guides/remove-google-tv-ads/",
    "Cómo quitar la publicidad de Google TV de la pantalla de inicio",
    "Cómo quitar los anuncios de la pantalla de inicio de Google TV",
    "Dos formas de quitar la publicidad y los anuncios de Google TV: el modo Solo apps, o un launcher distinto. Lo que pierdes con cada una.",
    """
<p class="lede">No puedes apagar los anuncios de la pantalla de inicio de Google TV con un solo ajuste. Hay dos opciones reales. Una viene incluida y toma un minuto. La otra es usar una pantalla de inicio distinta.</p>

<h2>Opción 1: modo Solo apps</h2>
<p>Es un ajuste del propio Google. Oculta las filas de recomendaciones y deja tus apps.</p>
<ol>
  <li>Abre <b>Ajustes</b> en la TV.</li>
  <li>Ve a <b>Cuentas y acceso</b> y selecciona tu cuenta.</li>
  <li>Activa <b>Modo Solo apps</b> y confirma.</li>
</ol>
<p>Lo que pierdes:</p>
<ul>
  <li>Las recomendaciones de Google y la fila Seguir viendo.</li>
  <li>Tu lista para ver, y las películas que compraste en Google, en la pantalla de inicio.</li>
  <li>Los resultados de búsqueda por voz del Asistente de Google.</li>
</ul>
<p>La pantalla de inicio queda con un banner destacado y una fila de apps. En algunas TV el banner sigue mostrando títulos promocionados, así que esto reduce los anuncios y no siempre los elimina.</p>

<h3>En Android TV más antiguo (no Google TV)</h3>
<p>Ve a <b>Ajustes › Preferencias del dispositivo › Pantalla principal</b>. Ahí puedes desactivar las vistas previas de video y audio y quitar los canales de las apps que no usas. La fila patrocinada de arriba normalmente se queda.</p>

<h2>Opción 2: un launcher distinto</h2>
<p>Un launcher es una app que dibuja su propia pantalla de inicio. Los anuncios pertenecen a la pantalla de inicio de Google, así que en otra no aparecen. Tus apps, tus cuentas y tus ajustes siguen igual.</p>
<p>Tres que vale la pena mirar:</p>
<ul>
  <li><b>Projectivy Launcher.</b> Está en Play Store, es casi todo gratis y muy personalizable. Una buena opción para empezar.</li>
  <li><b>Plume Launcher.</b> En Play Store, de código abierto y de unos 0.6 MB. Muestra tus apps y lo que estabas viendo.</li>
  <li><b>Lumos.</b> El que hago yo. Muestra recomendaciones calculadas en la TV y tiene extras para Stremio. Es gratis, con una mejora opcional de pago único.</li>
</ul>
<p>La <a href="{root}compare/">página de comparación</a> los pone lado a lado.</p>

<h3>El detalle: el botón de inicio</h3>
<p>Google TV no tiene un ajuste para elegir la app de inicio predeterminada. Un launcher se abre con el botón de inicio solo mediante un servicio de accesibilidad, y en Android 13 y posteriores ese interruptor puede estar bloqueado para las apps que instalaste desde un archivo. Si tu launcher sigue perdiendo contra el de Google cuando presionas Inicio, lee <a href="{root}guides/android-tv-home-button-launcher/">por qué el botón de inicio ignora tu nuevo launcher</a>.</p>

<h2>Lo que yo no haría</h2>
<p>Algunas guías sugieren desactivar con adb el paquete del launcher de Google. Funciona hasta que deja de funcionar. En algunas TV dejan de funcionar partes de Ajustes y la búsqueda por voz, y después de una actualización del sistema puedes terminar con una pantalla negra donde estaba la pantalla de inicio. Un launcher que se pone encima es más seguro, porque siempre puedes volver atrás.</p>
<p>Bloquear los servidores de anuncios en tu router ayuda con los anuncios dentro de algunas apps. Sirve de poco en la pantalla de inicio, porque los títulos promocionados vienen de los mismos servidores que el resto del contenido.</p>
""",
    [("Guías", "guides/"), ("Quitar los anuncios de Google TV", None)],
    faq=[
        ("¿Se pueden desactivar los anuncios en Google TV?", "No del todo con un ajuste. El modo Solo apps (Ajustes, Cuentas y acceso, tu cuenta) quita las filas de recomendaciones, aunque puede quedar un banner destacado. Un launcher distinto como Projectivy, Plume o Lumos no tiene ningún anuncio de Google."),
        ("¿Qué pierdes con el modo Solo apps de Google TV?", "Las recomendaciones de Google, la fila Seguir viendo, tu lista para ver y las películas compradas en la pantalla de inicio, y los resultados de búsqueda por voz del Asistente."),
        ("¿Es seguro desactivar el launcher de Google TV con adb?", "Es arriesgado. En algunas TV, partes de Ajustes y la búsqueda por voz dependen de él, y una actualización del sistema puede dejar la TV sin pantalla de inicio. Usar otro launcher encima es más seguro."),
    ],
)

# --------------------------------------------------------------------------- home button
page(
    "guides/android-tv-home-button-launcher/",
    "El botón de inicio no abre tu launcher en Android TV: cómo arreglarlo",
    "Por qué el botón de inicio ignora tu nuevo launcher",
    "Android 13 bloquea el interruptor que necesita un launcher instalado desde un archivo (configuración restringida). Tres soluciones, con y sin computadora.",
    """
<p class="lede">Instalaste un launcher en tu Google TV, lo abriste, te gustó y presionaste Inicio. Volvió la pantalla de inicio de Google. Es el problema más común con los launchers en las TV más nuevas, y tiene una causa concreta.</p>

<h2>Por qué pasa</h2>
<p>Los teléfonos te dejan elegir una app de inicio predeterminada. La mayoría de los dispositivos con Android TV y Google TV no. Por eso los launchers usan un atajo: un <b>servicio de accesibilidad</b> que detecta cuando presionas Inicio y abre el launcher en su lugar.</p>
<p>Desde Android 13, el sistema bloquea ese interruptor para las apps instaladas desde un archivo descargado. Cuando intentas activar el servicio, aparece en gris o ves <b>Configuración restringida: por tu seguridad, esta configuración no está disponible en este momento</b>. Google lo agregó para frenar el malware en teléfonos. En una TV, lo que frena son sobre todo launchers.</p>
<p>Las apps instaladas desde Play Store no tienen esa restricción. Por eso un launcher de Play Store funciona al primer intento y uno instalado desde un archivo no.</p>

<h2>Solución 1: permitir la configuración restringida</h2>
<ol>
  <li>Intenta activar una vez el servicio de accesibilidad del launcher, para que aparezca la advertencia. Android solo ofrece el paso siguiente después de eso.</li>
  <li>Abre <b>Ajustes › Apps</b>, elige el launcher y busca <b>Permitir configuración restringida</b>. En teléfonos está en el menú de tres puntos, arriba a la derecha.</li>
  <li>Vuelve a <b>Accesibilidad</b> y activa el servicio.</li>
</ol>
<p>Muchas TV no muestran esta opción, porque la versión de Ajustes para TV no tiene menú de tres puntos. Si no la encuentras, usa una de las dos soluciones siguientes.</p>

<h2>Solución 2: un comando de adb</h2>
<p>Si tienes una computadora con adb, y las opciones para desarrolladores y la depuración por red están activadas, ejecuta esto con el nombre de paquete del launcher:</p>
<p><code>adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow</code></p>
<p>Para Lumos, el nombre de paquete es <code>dev.lumos.launcher</code>. Después de eso, el interruptor de accesibilidad funciona con normalidad. Esto sirve para Android 13 y 14. Tienes que ejecutarlo de nuevo si desinstalas y reinstalas la app.</p>

<h2>Solución 3: instalarlo como lo hace una tienda</h2>
<p>La restricción depende de <i>cómo</i> se instaló la app. Una app que llega mediante una sesión de instalación completa, que es lo que usan las tiendas de apps, no queda restringida.</p>
<p>Eso es lo que hace <b>Lumos Setup</b>. Es una app pequeña cuya única tarea es descargar Lumos e instalarlo de esa forma, para que el botón de inicio funcione sin computadora y sin menús ocultos. No hace nada en segundo plano y puedes desinstalarla después.</p>

<h2>Funcionó y después dejó de funcionar</h2>
<p>Si el botón de inicio abrió tu launcher por un tiempo y luego volvió al de Google, lo más probable es que el servicio de accesibilidad se haya detenido. Revisa esto:</p>
<ul>
  <li><b>Después de reiniciar o de actualizar la app.</b> Algunas marcas, entre ellas TCL, impiden que las apps se inicien solas, así que el servicio nunca vuelve. Busca en los ajustes de apps de la TV un permiso de <b>inicio automático</b> y permítelo para el launcher.</li>
  <li><b>Después de una actualización del sistema.</b> Una actualización de Google TV puede restablecer los servicios de accesibilidad. Vuelve a activarlo.</li>
</ul>

<h2>¿Es seguro el servicio de accesibilidad?</h2>
<p>Es válido preguntarlo, porque los servicios de accesibilidad pueden ser muy poderosos. Un launcher necesita muy poco: saber que se presionó Inicio y qué app está al frente. Revisa qué declara el launcher que usas. El servicio de Lumos no puede leer lo que hay en pantalla y nunca ve el texto que escribes. Los detalles están en su <a href="https://github.com/lumos-tv/lumos/blob/main/PRIVACY.md">política de privacidad</a>.</p>
""",
    [("Guías", "guides/"), ("El botón de inicio y los launchers", None)],
    faq=[
        ("¿Por qué el botón de inicio sigue abriendo Google TV después de instalar un launcher?", "Google TV no tiene un ajuste de app de inicio predeterminada. Los launchers usan un servicio de accesibilidad para captar la tecla Inicio, y en Android 13 y posteriores ese interruptor está bloqueado para las apps instaladas desde un archivo hasta que permites la configuración restringida."),
        ("¿Cómo permito la configuración restringida en Android TV?", "Intenta activar una vez el servicio de accesibilidad, luego abre Ajustes, Apps, el launcher, y elige Permitir configuración restringida. Si tu TV no lo muestra, ejecuta: adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow."),
        ("¿Por qué un launcher de Play Store funciona y uno instalado desde un archivo no?", "La regla de configuración restringida solo se aplica a las apps instaladas desde un archivo descargado. Las apps instaladas por una tienda, o por un instalador que usa el mismo método, como Lumos Setup, no quedan restringidas."),
    ],
)

# --------------------------------------------------------------------------- stremio
page(
    "guides/stremio-android-tv-home-screen/",
    "Stremio en la pantalla de inicio de tu TV, con Seguir viendo",
    "Stremio en la pantalla de inicio de tu TV",
    "Pon el Seguir viendo de Stremio en la pantalla de inicio de Android TV o Google TV y salta las intros. Cómo funciona con Lumos y dónde se queda corto.",
    """
<p class="lede">Hay dos formas de ver el Seguir viendo de Stremio en la pantalla de inicio de tu TV: con un launcher que lee la lista que Android TV guarda para todas las apps, o con uno que lee tu cuenta de Stremio. Lumos, el que yo hago, usa la segunda. Aquí ves cómo funcionan las dos, y cómo llegar a tu episodio en menos pasos.</p>

<h2>Seguir viendo en la pantalla de inicio</h2>
<p>La diferencia es de dónde sale la lista.</p>
<ul>
  <li><b>A través de Android TV.</b> Las apps pueden publicar lo que estabas viendo en una lista del sistema llamada Watch Next. Un launcher que lee esa lista, como Plume o la pantalla de inicio de Google TV, muestra lo que la app haya publicado.</li>
  <li><b>A través de tu cuenta de Stremio.</b> Lumos inicia sesión en Stremio con un código desde tu teléfono y lee tu biblioteca directamente. Así muestra el mismo Seguir viendo que ves dentro de Stremio, con el progreso, en cualquier TV donde hayas iniciado sesión.</li>
</ul>
<p>Si también usas Trakt o Simkl, Lumos combina los tres en una sola fila y quita los duplicados. Conectar más de una cuenta es parte de la mejora de pago.</p>

<h2>Reproducción con un solo botón</h2>
<p>Stremio te pide que elijas un stream cada vez. Lumos tiene una función llamada Instant Play que elige por ti. Defines una vez tu calidad e idioma preferidos. Cuando presionas Reproducir, Lumos les pide streams a tus addons de Stremio, elige el que mejor coincide y se lo pasa al reproductor de Stremio.</p>
<p>Si los subtítulos van adelantados o atrasados con ese stream, Lumos también los corrige. La guía sobre <a href="{root}guides/stremio-subtitles-out-of-sync/">subtítulos desincronizados</a> explica cómo, y cuándo no puede.</p>
<p>Solo usa los addons que ya tienes en Stremio. Lumos no ofrece streams ni addons propios. Si prefieres elegir tú, hay un ajuste para que Reproducir abra siempre la lista de streams.</p>

<figure><img src="{site}assets/v3/home-continue-960.webp" alt="Inicio de Lumos con una serie seleccionada y una fila Seguir viendo" width="960" height="540" loading="lazy" /><figcaption>Seguir viendo en el Inicio de Lumos, leído de la biblioteca de Stremio.</figcaption></figure>

<h2>Saltar intro, saltar resumen y siguiente episodio</h2>
<p>Mientras Stremio reproduce, Lumos muestra un pequeño botón Saltar sobre el reproductor en el momento justo. Así funciona:</p>
<ul>
  <li>Los tiempos vienen de bases de datos comunitarias con los tiempos de intros y resúmenes (TheIntroDB, IntroDB y SkipDB). Lumos solo les envía los identificadores del título y del episodio y la duración del video.</li>
  <li>Lumos lee la posición de reproducción a través de los controles multimedia de Android. Por eso pide acceso a notificaciones.</li>
  <li>Cuando presionas Saltar, adelanta el reproductor de Stremio hasta el final de la intro.</li>
</ul>
<p>El límite es la cobertura. En enero de 2027 busqué 86 episodios de series populares, y 75 tenían los tiempos de la intro. Cuando no hay tiempos, no aparece ningún botón.</p>

<p>Esta parte es gratis. Stremio también tiene un botón propio para saltar, para quienes pagan su plan Supporter. La guía para <a href="{root}guides/skip-intro-stremio-android-tv/">saltar intros en Stremio</a> tiene los pasos.</p>

<h2>Stremio Origin y Nuvio</h2>
<p>Lumos también funciona con los dos clientes alternativos, con diferencias.</p>
<ul>
  <li><b>Stremio Origin.</b> Reproducir abre el título directo en Origin. Reanuda el stream que tenías, o inicia el mejor si activaste "Play the best stream automatically" en Origin. Usa <b>Conectar Stremio Origin</b> en los Ajustes de Lumos y el botón para saltar aparece también sobre lo que inicias desde Lumos. Desactiva Profiles › Ask at start en Origin, o cada inicio se detendrá en el selector de perfiles.</li>
  <li><b>Nuvio.</b> Reproducir abre la película o el episodio exacto. Con la reproducción automática de streams activada en Nuvio va directo al video, y sin ella ves la lista de streams de Nuvio. Conecta Trakt en los dos para mantener tu historial sincronizado.</li>
</ul>

<h2>Lo que Lumos no hace</h2>
<ul>
  <li>No es un cliente de Stremio. Sigues necesitando tener instalado Stremio, Origin o Nuvio para reproducir algo.</li>
  <li>No incluye addons ni contenido.</li>
  <li>Instant Play es parte de la mejora de pago, y está incluido en la prueba de siete días. Saltar intros, resúmenes y créditos es gratis.</li>
</ul>
""",
    [("Guías", "guides/"), ("Stremio en la pantalla de inicio", None)],
    faq=[
        ("¿Cómo pongo el Seguir viendo de Stremio en la pantalla de inicio de Google TV?", "Usa un launcher que lo muestre. Launchers como Plume leen la lista Watch Next de Android TV. Lumos inicia sesión en tu cuenta de Stremio y muestra directamente el Seguir viendo de tu biblioteca, combinado con Trakt y Simkl si los usas."),
        ("¿Se pueden saltar las intros en Stremio en Android TV?", "Sí. Stremio tiene su propio Saltar intro para quienes pagan su plan Supporter. Lumos agrega uno gratis en los episodios cubiertos por bases de datos comunitarias: muestra un botón Saltar sobre el reproductor de Stremio y adelanta hasta después de la intro. Funciona también sobre Stremio Origin y Nuvio."),
        ("¿Lumos ofrece streams o addons?", "No. Lumos usa los addons ya instalados en tu cuenta de Stremio y reproduce a través de Stremio, Stremio Origin o Nuvio."),
    ],
)

# --------------------------------------------------------------------------- skip intro
page(
    "guides/skip-intro-stremio-android-tv/",
    "Cómo saltar intros en Stremio en Android TV y Google TV",
    "Cómo saltar intros en Stremio en tu TV",
    "Dos formas de tener el botón Saltar intro en Stremio en la TV: el de Stremio, para quienes pagan su plan, o Lumos, gratis. Cómo configurarlo y cuántos episodios cubre.",
    """
<p class="lede">Hay dos formas de saltar las intros en Stremio en la TV. Stremio tiene su propio botón para quienes pagan su plan Supporter. Lumos, la pantalla de inicio que hago, agrega uno gratis sobre el reproductor de Stremio, sin período de prueba.</p>

<h2>El botón de Stremio</h2>
<p>Stremio lanzó su <a href="https://blog.stremio.com/stremio-supporters-a-way-to-sustain-our-development/">plan Supporter</a> en junio de 2026, y Saltar intro es una de sus funciones. Stremio las llama experimentales y dice que esta funciona en todas sus apps. Si ya apoyas a Stremio, prueba esa primero. Sin el plan te toca presionar Derecha hasta que termine la canción.</p>

<h2>El botón gratis de Lumos</h2>
<ol>
  <li>Instala Lumos en la TV: abre la app <b>Downloader</b>, ingresa <b class="code">5170614</b> y presiona <b>Instalar Lumos</b> en Lumos Setup.</li>
  <li>Activa el <b>botón de inicio</b> cuando Lumos lo pida. El mismo permiso de Android le deja dibujar el botón para saltar sobre el reproductor.</li>
  <li>Permite el <b>Acceso a notificaciones</b>. Android solo da la posición de reproducción a las apps que tienen ese permiso. Lumos lo usa para saber en qué segundo del episodio estás, no para leer tus notificaciones.</li>
  <li>Reproduce un episodio en Stremio. Cuando empieza la intro, aparece el botón <b>Saltar intro</b> sobre el video. Presiona OK para saltarla ya, o espera cinco segundos y Lumos la salta por ti. Presiona Atrás para ver la intro.</li>
</ol>
<figure><img src="{site}assets/v3/skip-intro-960.webp" alt="El botón Saltar intro sobre un episodio, con un anillo que cuenta cinco segundos" width="960" height="540" loading="lazy" /><figcaption>Así se ve el botón sobre el video. El anillo cuenta los cinco segundos. Es una recreación, no una foto de una TV.</figcaption></figure>

<p>¿Se saltó sin querer? <b>Deshacer</b> queda unos segundos en pantalla. Si solo quieres saltarla cuando presionas OK, elige <b>Mostrar un botón</b> para la intro en los Ajustes de Lumos.</p>

<h2>Con qué reproductores funciona</h2>
<ul>
  <li><b>Stremio</b>, con su propio reproductor.</li>
  <li><b>Stremio Origin</b>, con lo que inicias desde Lumos, después de usar <b>Conectar Stremio Origin</b> en los Ajustes de Lumos.</li>
  <li><b>Nuvio</b>.</li>
</ul>
<p>Stremio con el plan Supporter, Origin y Nuvio pueden mostrar su propio botón para saltar. Si ves dos, desactiva uno.</p>

<h2>Cuántos episodios están cubiertos</h2>
<p>El 1 de enero de 2027 busqué 86 episodios de 50 de las series más populares del catálogo de Stremio: el segundo de la primera temporada y el segundo de la última. <b>75 de los 86 tenían los tiempos de la intro</b>, un 87%, y 66 los tenían en más de una base de datos. Algunos de los otros 11 quizá no tengan intro.</p>

<h2>Por qué no aparece el botón</h2>
<p>Lumos necesita saber dónde empieza y termina la intro. Los tiempos vienen de TheIntroDB, IntroDB y SkipDB, que la gente completa a mano. Si falta el botón, casi siempre es por una de estas razones:</p>
<ul>
  <li><b>Nadie ha agregado ese episodio todavía.</b> Pasa más con las series menos conocidas.</li>
  <li><b>Stremio está reproduciendo en otra app.</b> El botón no se muestra sobre un reproductor externo como VLC, MX Player o Just Player. Elige el reproductor propio de Stremio en sus ajustes.</li>
  <li><b>Hay un permiso desactivado.</b> Algunas TV los desactivan después de una actualización. Revisa en Lumos que estén activados el botón de inicio y el acceso a notificaciones.</li>
</ul>

<h2>Cuánto cuesta</h2>
<p>Saltar intros, resúmenes y créditos está en la versión gratis. También Seguir viendo en la pantalla de inicio, la búsqueda y los perfiles.</p>
<p>La parte de pago tiene las recomendaciones, Descubrir, A continuación, más de una cuenta conectada e Instant Play, que elige el stream por ti. Son US$9.99 una sola vez, y cada instalación empieza con siete días de todo eso.</p>

<h2>¿Tengo que cambiar mi pantalla de inicio?</h2>
<p>Sí, mientras lo uses. El botón para saltar y el botón de inicio comparten un permiso de Android, así que, con ese permiso activado, Inicio abre Lumos. La pantalla de inicio de Google sigue instalada, y vuelve si desactivas el permiso. Para ver qué pone Lumos ahí, lee <a href="{root}guides/stremio-android-tv-home-screen/">Stremio en la pantalla de inicio de tu TV</a>.</p>
""",
    [("Guías", "guides/"), ("Saltar intros en Stremio", None)],
    faq=[
        ("¿Se pueden saltar las intros en Stremio en Android TV?", "Sí, de dos formas. Stremio tiene su propio Saltar intro para quienes pagan su plan Supporter. Lumos, una app gratis para Android TV y Google TV, muestra un botón Saltar intro sobre el reproductor de Stremio en los episodios cubiertos por bases de datos comunitarias."),
        ("¿Saltar intro es gratis en Lumos?", "Sí. Saltar intros, resúmenes y créditos es parte de la versión gratis. La mejora de US$9.99 por única vez es para las recomendaciones, Descubrir e Instant Play."),
        ("¿Funciona con VLC o MX Player?", "No. El botón se muestra sobre los reproductores propios de Stremio, Stremio Origin y Nuvio, no sobre un reproductor externo."),
    ],
)

# --------------------------------------------------------------------------- kids
page(
    "guides/android-tv-kids-profile/",
    "Perfil de niños con límite de tiempo en Android TV y Google TV",
    "Un perfil de niños con límite de tiempo en Android TV",
    "Cómo crear un perfil de niños en Android TV o Google TV: solo títulos para su edad, solo las apps que eliges, un límite por día y una hora de dormir. El de Google y el de Lumos, los dos gratis.",
    """
<p class="lede">Una TV es más difícil de prestar que un teléfono. Hay un solo control, un solo historial, y cualquier app está a un par de botones. Google TV trae su propio perfil para niños, y puede que te alcance. Lumos, la pantalla de inicio que hago yo, también tiene uno. Esto es lo que hace cada uno.</p>

<h2>El perfil para niños de Google TV</h2>
<p>En la pantalla de inicio de Google TV, abre tu foto de perfil, elige agregar una cuenta y luego <b>agregar un niño</b>. El niño no necesita una cuenta de Google. Tú eliges las apps, un límite por día de hasta ocho horas, una hora de dormir y una clasificación máxima para las películas y series que sugiere Google. Para salir del perfil pide el PIN o la contraseña de tu cuenta de Google.</p>
<p>Dos cosas para saber, las dos de la <a href="https://support.google.com/googletv/answer/10070481?hl=es">página de ayuda de Google</a>: no está disponible en todas las regiones ni en todos los dispositivos, y el límite de clasificación no alcanza a lo que las propias apps sugieren o muestran al buscar.</p>

<h2>El perfil de un niño en Lumos</h2>
<p>Está en la versión gratis. Reemplaza la pantalla de inicio mientras el niño usa la TV, con sus propias filas, su propio Seguir viendo y sus propias recomendaciones.</p>
<ol>
  <li>Abre <b>Ajustes › Perfiles › Agregar un perfil</b> y elige <b>Para un niño</b>.</li>
  <li>Elige un nombre y una imagen, y después su edad.</li>
  <li>Decide si quieres un PIN. Lumos lo pide para salir del perfil y para abrir una app bloqueada. Sin PIN, cualquiera puede cambiar de perfil.</li>
  <li>Elige qué apps puede abrir. Ninguna está bien: sus películas y series se reproducen igual.</li>
</ol>
<p>Lumos toma las clasificaciones de TMDB, una base de datos de cine, y el perfil de un niño queda vacío hasta que agregas una clave gratis de TMDB. La TV muestra un código para hacerlo desde tu teléfono.</p>

<figure><img src="{site}assets/v3/kids-960.webp" alt="La pantalla de inicio de un niño en Lumos, con filas para su edad y el tiempo que le queda hoy" width="960" height="540" loading="lazy" /><figcaption>El inicio de un niño de 6 a 8 años. Arriba está el tiempo que le queda hoy.</figcaption></figure>

<h2>Qué muestra en cada edad</h2>
<div class="tbl"><table>
<thead><tr><th>Edad</th><th>Qué hay</th></tr></thead>
<tbody>
<tr><th>Hasta 5 años</th><td>Dibujos y películas tranquilas, con imágenes grandes y poco para leer.</td></tr>
<tr><th>6 a 8 años</th><td>Películas familiares, dibujos y superhéroes para su edad.</td></tr>
<tr><th>9 a 12 años</th><td>Aventura, fantasía y series para toda la familia.</td></tr>
<tr><th>13 a 15 años</th><td>La mayoría de las películas y series, sin terror ni nada clasificado para adultos.</td></tr>
</tbody></table></div>
<p>No hay una lista de títulos aprobados. Lumos calcula una edad para cada uno a partir de las clasificaciones que le dieron distintos países, sus géneros y temas, y la guía para padres de IMDb, que puede subir la edad pero nunca bajarla. Si no hay nada sólido en qué basarse, el título no aparece.</p>
<p>A veces no coincidirá con el criterio de tu familia. Mantén presionado OK en cualquier película o serie, elige <b>Para los niños</b>, y se muestra siempre o nunca, sea cual sea su edad.</p>

<h2>Apps, límite por día y hora de dormir</h2>
<p>Solo se abren las apps que eliges. Todo lo demás está bloqueado, también las apps que instales después, hasta que las permitas.</p>
<p>El límite por día va de 30 minutos a 3 horas. Cuenta mientras navegan o ven algo, en Lumos y en sus apps, y vuelve a empezar a las 6 de la mañana. La hora de dormir puede ser cualquier media hora entre las 18:00 y las 23:00, y dura hasta las 6 de la mañana. Lumos avisa 5 minutos y 1 minuto antes de que se acabe el límite, y puedes dar más tiempo con tu PIN.</p>

<figure><img src="{site}assets/v3/kids-limit-960.webp" alt="El perfil de un niño en los Ajustes de Lumos, con un límite de 1 hora 30 minutos por día y hora de dormir a las 20:00" width="960" height="540" loading="lazy" /><figcaption>Ajustes › Perfiles, con el nombre del niño abierto.</figcaption></figure>

<figure><img src="{site}assets/v3/kids-bedtime-960.webp" alt="La página que ve un niño a la hora de dormir en Lumos, con los botones para pedir más tiempo y cambiar de perfil" width="960" height="540" loading="lazy" /><figcaption>Lo que ven a la hora de dormir.</figcaption></figure>

<h2>Qué no puede hacer</h2>
<ul>
  <li><b>No puede filtrar dentro de otra app.</b> Si permites Netflix o Disney+, deja abierto en ella un perfil de niños.</li>
  <li><b>Necesita dos permisos.</b> <b>El botón Inicio abre Lumos</b> tiene que estar activado, o el botón de inicio saca del perfil. Con el acceso a notificaciones, Lumos también puede detener un título que no es para su edad cuando empieza en un reproductor.</li>
  <li><b>No es una caja fuerte.</b> Mantiene a un niño en lo que elegiste. Un adolescente con tiempo y acceso a la configuración de la TV podría desactivar Lumos.</li>
</ul>

<h2>Cuál usar</h2>
<p>Usa el de Google si tu hijo mira sobre todo dentro de Netflix, Disney+ o YouTube Kids y tu TV lo ofrece. Usa el de Lumos si ya usas Lumos, si ves con Stremio o si quieres que lo que aparece en pantalla siga la edad del niño. Si los adultos de la casa también comparten la TV, mira <a href="{root}guides/android-tv-profiles/">un perfil para cada persona</a>.</p>
""",
    [("Guías", "guides/"), ("Perfil de niños", None)],
    faq=[
        ("¿Se puede poner un límite de tiempo en Android TV?", "Sí. El perfil para niños de Google TV tiene un límite por día y una hora de dormir. Lumos, una pantalla de inicio gratis para Android TV y Google TV, también tiene las dos cosas, y avisa 5 minutos y 1 minuto antes de que se acabe el límite."),
        ("¿Cómo bloqueo apps para un niño en Android TV?", "En Lumos, el perfil de un niño abre solo las apps que elegiste, y las nuevas quedan bloqueadas hasta que las permitas. El perfil para niños de Google TV también te deja elegir las apps."),
        ("¿El perfil de niños de Lumos es gratis?", "Sí. Los perfiles, los perfiles de niños, el PIN, el límite por día y la hora de dormir están en la versión gratis. El perfil de un niño necesita además una clave gratis de TMDB para las clasificaciones por edad."),
    ],
)

# --------------------------------------------------------------------------- profiles
page(
    "guides/android-tv-profiles/",
    "Perfiles en Android TV: historial separado para cada persona",
    "Un perfil para cada persona en la misma TV",
    "Cómo separar el Seguir viendo y las recomendaciones de cada persona en una sola Android TV o Google TV, incluso si todos comparten una cuenta de Stremio. Gratis en Lumos.",
    """
<p class="lede">Cuando dos personas comparten una TV, Seguir viendo es de quien la usó último y las recomendaciones terminan sin ser para nadie. Netflix lo resuelve con perfiles, pero solo dentro de Netflix. Así se hace para toda la pantalla de inicio.</p>

<h2>Con cuentas de Google</h2>
<p>Google TV puede tener varias cuentas de Google, y cada una recibe sus recomendaciones y su lista. Ya viene incluido, así que pruébalo primero. Hay que agregar la cuenta de Google de todos a la TV, y no separa lo que ven en Stremio si comparten esa cuenta.</p>

<h2>Con Lumos</h2>
<p>Lumos, la pantalla de inicio que hago yo, tiene perfiles en su versión gratis. Una TV puede tener hasta ocho.</p>

<figure><img src="{site}assets/v3/profiles-960.webp" alt="Lumos preguntando quién mira, con tres perfiles y sus imágenes" width="960" height="540" loading="lazy" /><figcaption>Puede preguntar cada vez que se enciende la TV, o seguir con el último perfil.</figcaption></figure>

<p>Cada perfil tiene lo suyo:</p>
<ul>
  <li>Seguir viendo e historial, y recomendaciones con Lumos Maxima</li>
  <li>filas, pestañas y ajustes, que empiezan como una copia de los tuyos y después van por su cuenta</li>
  <li>idioma, para los menús, el audio y los subtítulos</li>
  <li>cuentas, si esa persona tiene una de Stremio, Trakt o Simkl</li>
  <li>PIN, si lo quiere</li>
</ul>
<p>La ciudad para el clima, el botón de inicio y las actualizaciones son iguales para todos.</p>

<h3>Cómo se crea</h3>
<ol>
  <li>Abre <b>Ajustes › Perfiles › Agregar un perfil</b>.</li>
  <li>Elige un nombre y una imagen. Lo que viste hasta ahora queda en el primer perfil, que se llama Principal.</li>
  <li>En <b>Al encender la TV</b>, elige si Lumos pregunta quién mira o sigue con el último perfil.</li>
</ol>
<p>Para cambiar de perfil después, usa la imagen que está arriba a la derecha en la pantalla de inicio.</p>

<h2>Si comparten una cuenta de Stremio</h2>
<p>Stremio guarda en una sola biblioteca todo lo que se ve con esa cuenta, así que por sí solo los mezcla. En Lumos, dos perfiles pueden usar la misma cuenta y seguir separados. Lo que cada uno ve, marca o pone en Me encanta en Lumos cuenta solo para él.</p>
<p>Lo que se vio fuera de Lumos, por ejemplo en un teléfono, no se puede distinguir. Va al primer perfil que tuvo la cuenta. Otro también puede tenerlo en cuenta, con <b>Contar lo que se vio fuera de Lumos</b>.</p>
<p>Si crearon perfiles dentro de Stremio, puedes vincular cada perfil de Lumos con uno de ellos. Es opcional, y varios pueden compartir uno. Si Stremio pregunta siempre quién mira, abre <b>Settings › Profiles › Ask for PIN again after</b> en Stremio y elige <b>Never</b>. Si alguien ahí tiene un PIN, elige un tiempo, para que Stremio lo siga pidiendo.</p>

<h2>Cuando algo queda en el perfil equivocado</h2>
<p>Pasa: presionas Reproducir sin mirar de quién es el perfil. Mantén presionado OK en el título y elige <b>Lo vio otra persona</b>. Sale de tu historial y de tus recomendaciones y pasa a las suyas, con el punto en que quedó. También funciona con un solo episodio.</p>

<h2>¿Y los niños?</h2>
<p>El perfil de un niño es de otro tipo, con una edad, apps elegidas y un límite de tiempo. Lo explica la guía sobre <a href="{root}guides/android-tv-kids-profile/">perfiles de niños</a>. Lo que ve un niño nunca aparece en el Seguir viendo ni en las recomendaciones de los demás.</p>
""",
    [("Guías", "guides/"), ("Perfiles", None)],
    faq=[
        ("¿Android TV puede tener varios perfiles?", "Google TV puede tener varias cuentas de Google, cada una con sus recomendaciones. Lumos, una pantalla de inicio gratis para Android TV y Google TV, suma hasta ocho perfiles con su propio historial, ajustes e idioma, sin una cuenta de Google para cada persona."),
        ("¿Dos personas pueden compartir una cuenta de Stremio sin mezclar el historial?", "En Lumos, sí. Dos perfiles pueden usar la misma cuenta de Stremio, y lo que cada uno reproduce desde Lumos cuenta solo para él. Stremio por su lado sigue guardando todo en una sola biblioteca."),
        ("¿Un perfil puede tener PIN?", "Sí. Cada persona puede ponerle un PIN a su perfil. El PIN del perfil principal los abre todos."),
    ],
)

# --------------------------------------------------------------------------- subtitles
page(
    "guides/stremio-subtitles-out-of-sync/",
    "Subtítulos desincronizados en Stremio en Android TV: cómo arreglarlos",
    "Subtítulos desincronizados en Stremio en tu TV",
    "Por qué los subtítulos van adelantados o atrasados en Stremio en Android TV y Google TV, y cuatro formas de arreglarlo: otro subtítulo, el retraso, la sincronización de Stremio y Lumos.",
    """
<p class="lede">Los subtítulos empiezan bien y a mitad de la película están corridos un minuto. O están mal desde la primera línea. Cuál de las dos cosas te pasa dice qué está mal y qué arreglo va a funcionar.</p>

<h2>Por qué pasa</h2>
<p>Un subtítulo es una lista de líneas con un tiempo para cada una, hecha para una copia en particular de la película. Tú estás viendo otra copia. Pueden diferir de tres formas:</p>
<ul>
  <li><b>Empieza en otro momento.</b> Tu copia tiene un logo más largo al principio, por ejemplo. Todas las líneas están corridas lo mismo.</li>
  <li><b>Va a otra velocidad.</b> El cine va a 24 imágenes por segundo y muchas copias europeas a 25. Los subtítulos empiezan bien y se van alejando, hasta varios minutos al final.</li>
  <li><b>Tiene otros cortes.</b> Un resumen, una pausa o una escena extendida. Los subtítulos están bien hasta ahí y mal después.</li>
</ul>

<h2>Cuatro formas de arreglarlo</h2>

<h3>1. Elige otro subtítulo</h3>
<p>Mira primero los idiomas en la lista de subtítulos del reproductor. Si el video trae sus propios subtítulos en el tuyo, esos casi siempre van a tiempo. Si no, prueba los otros de la lista: alguno puede estar hecho para una copia como la tuya.</p>

<h3>2. Cambia el retraso</h3>
<p>Stremio te deja adelantar o atrasar los subtítulos en el reproductor. Eso arregla el primer problema, una diferencia constante. No puede arreglar otra velocidad ni otros cortes, porque la diferencia va cambiando.</p>

<h3>3. La sincronización automática de Stremio</h3>
<p>En diciembre de 2026 Stremio sumó su propia sincronización automática, para quienes pagan su plan Supporter. En Android TV necesita la versión 1.14.0 o posterior y funciona al elegir un subtítulo. <a href="https://www.avpasion.com/stremio-problemas-subtitulos-coinciden-audio/">AVPasión</a> dice que el plan anual cuesta US$39.99. Si ya apoyas a Stremio, prueba esto antes que nada.</p>

<h3>4. Subtítulos sincronizados en Lumos</h3>
<p>Lumos es la pantalla de inicio que hago yo, y esto es parte de Lumos Maxima, la versión paga: US$9.99 una sola vez, con siete días para probarla.</p>
<p>Cuando presionas Reproducir, Instant Play elige un stream y Lumos busca subtítulos en tu idioma, en los addons de subtítulos que tienes en Stremio y en OpenSubtitles. Después compara los tiempos de sus líneas con los de los subtítulos que trae el video, en el idioma que sea, y corrige lo que no coincide: una diferencia constante, otra velocidad u otros cortes. El video no espera a que termine.</p>
<ol>
  <li>Instala Lumos y conecta Stremio.</li>
  <li>En <b>Ajustes › Reproducción</b>, comprueba que <b>Instant Play</b> y <b>Subtítulos sincronizados</b> estén activados. Lo están desde el principio.</li>
  <li>Elige ahí el idioma de tus subtítulos, y un segundo si lo quieres para cuando no haya nada en el primero.</li>
  <li>Presiona Reproducir en una película o un episodio. Si el reproductor no muestra los subtítulos por sí solo, elige en su lista los que se llaman <b>Lumos · Sync</b>.</li>
</ol>

<h2>Cuándo Lumos no puede arreglarlo</h2>
<ul>
  <li><b>El video no trae subtítulos.</b> Entonces no hay con qué comparar. Revisé 20 archivos, y 18 tenían subtítulos que Lumos podía leer.</li>
  <li><b>No está seguro.</b> Entonces deja el subtítulo como estaba. Una corrección equivocada es peor que ninguna.</li>
  <li><b>Lo reproduces de otra forma.</b> Funciona en la app oficial de Stremio, con lo que inicias desde Lumos con Instant Play. No funciona en Stremio Origin ni en Nuvio.</li>
</ul>

<h2>Si lo que está atrasado es el sonido</h2>
<p>Cuando las voces no coinciden con los labios, el problema no son los subtítulos. Primero reinicia la TV. Si tienes una barra de sonido o un receptor, busca el retraso de audio en sus ajustes o en los de la TV.</p>
""",
    [("Guías", "guides/"), ("Subtítulos en Stremio", None)],
    faq=[
        ("¿Por qué mis subtítulos de Stremio están desincronizados?", "El subtítulo se hizo para otra copia de la película. Puede empezar en otro momento, ir a otra velocidad (25 imágenes por segundo en lugar de 24) o tener otros cortes."),
        ("¿Stremio puede sincronizar los subtítulos automáticamente?", "Desde diciembre de 2026, para quienes tienen su plan Supporter. En Android TV necesita la versión 1.14.0 o posterior. Lumos Maxima también lo hace, con lo que reproduces desde Lumos en la app oficial de Stremio."),
        ("¿Por qué los subtítulos empeoran a medida que avanza la película?", "Se hicieron para una copia a otra velocidad. Cambiar el retraso solo arregla un momento. Necesitas otro subtítulo, o algo que corrija la velocidad."),
    ],
)

# --------------------------------------------------------------------------- hdmi
page(
    "guides/hdmi-inputs-android-tv-home-screen/",
    "Entradas HDMI en el inicio de Android TV: ábrelas como apps",
    "Las entradas HDMI en la pantalla de inicio de tu TV",
    "Cómo cambiar de entrada HDMI en Android TV y Google TV, y cómo poner tu consola o decodificador en la pantalla de inicio como una app más, gratis, con Lumos o Projectivy.",
    """
<p class="lede">Tu consola está conectada a la TV, pero para llegar a ella sales de la pantalla de inicio, abres un menú y buscas la entrada correcta. Algunos launchers ponen las entradas HDMI junto a tus apps, así la consola es una cosa más que se abre.</p>

<h2>La forma de siempre</h2>
<p>Presiona el botón <b>Input</b> o <b>Source</b> del control y elige el puerto HDMI de la lista. Si no tienes ese botón, busca <b>Entradas</b> en la configuración rápida de la TV o en <b>Configuración</b>. Los nombres cambian según la marca.</p>
<p>Muchos equipos también pueden cambiar la entrada por ti. Se llama HDMI-CEC, y cada marca le pone su propio nombre. Con eso activado, encender la consola la trae a la pantalla.</p>

<h2>Junto a tus apps, con Lumos</h2>
<p>Lumos es la pantalla de inicio que hago yo. Muestra cada puerto HDMI de la TV como una app más, en la versión gratis.</p>
<ol>
  <li>Abre <b>Apps</b> y ve a la pestaña <b>Entradas</b>. También están en <b>Todas las apps</b>.</li>
  <li>Presiona OK en la que quieras. La TV cambia a ella.</li>
  <li>Para tenerla en la pantalla de inicio, mantén presionado OK y elige <b>Fijar en Inicio</b>.</li>
  <li>Para volver, presiona <b>Inicio</b> en el control de la TV. <b>El botón Inicio abre Lumos</b> tiene que estar activado en Ajustes › Pantalla de inicio.</li>
</ol>
<p>Cada una tiene el nombre que le pusiste en la TV. Si no le pusiste ninguno, toma el que el equipo dice tener, como PlayStation 5. Si el equipo no dice nada, queda como HDMI 1 o HDMI 2.</p>

<h2>Qué puedes esperar</h2>
<ul>
  <li><b>Es para las TV.</b> Una caja o un stick, como un Chromecast o una Shield, no tiene entradas HDMI para mostrar. Es el aparato el que se conecta a una entrada de la TV.</li>
  <li><b>Depende de la marca.</b> La TV tiene que dejar que otras apps abran sus entradas. Lumos muestra solo las que de verdad puede abrir. Lo probé en una TV TCL.</li>
  <li><b>Atrás puede no funcionar.</b> En esa TV, Atrás no hace nada en una entrada HDMI. Inicio sí.</li>
</ul>

<h2>Con otro launcher</h2>
<p><b>Projectivy</b> también tiene accesos a las entradas. Está en Play Store y casi todo es gratis. Si solo quieres entradas y apps, es una muy buena opción. La <a href="{root}compare/projectivy-launcher/">comparación con Lumos</a> tiene el resto de las diferencias.</p>
""",
    [("Guías", "guides/"), ("Entradas HDMI", None)],
    faq=[
        ("¿Cómo cambio de entrada HDMI en Google TV?", "Presiona el botón Input o Source del control y elige el puerto. Sin ese botón, busca Entradas en la configuración rápida de la TV o en Configuración. Un launcher como Lumos o Projectivy puede mostrarlas en la pantalla de inicio."),
        ("¿Puedo poner mi consola en la pantalla de inicio de Android TV?", "Sí, en una TV que deje que las apps abran sus entradas. En Lumos, abre Apps, ve a Entradas, mantén presionado OK en la consola y elige Fijar en Inicio."),
        ("¿Por qué no veo ninguna entrada HDMI en Lumos?", "O Lumos está en una caja o un stick, que no tiene ninguna, o la TV no deja que otras apps las abran."),
    ],
)

# --------------------------------------------------------------------------- best launchers
page(
    "guides/best-android-tv-launchers/",
    "Los mejores launchers para Android TV en 2027: nueve comparados",
    "Los mejores launchers para Android TV, y para quién es cada uno",
    "Nueve launchers para Android TV y Google TV: en qué es bueno cada uno, cuánto cuesta, dónde conseguirlo y cuándo se actualizó. Escrito por quien hace uno de ellos.",
    """
<p class="lede">No hay un launcher ideal para todos: depende de cómo usas la TV. Si quieres una respuesta rápida: Projectivy si te gusta personalizar, Plume si quieres algo mínimo, y Lumos si ves casi todo con Stremio.</p>
<div class="note"><p>Yo hago Lumos, el último de la lista, así que tenlo en cuenta al leer lo que digo de él. No los probé todos. Los datos vienen de las páginas y reseñas enlazadas al final, revisadas el 1 de enero de 2027.</p></div>

<h2>Lado a lado</h2>
<div class="tbl stack"><table>
<thead><tr><th></th><th>Bueno para</th><th>Precio</th><th>Dónde conseguirlo</th><th>Última versión</th></tr></thead>
<tbody>
<tr><th><a href="{root}compare/projectivy-launcher/">Projectivy</a></th><td>Personalizar todo</td><td data-l="Precio: ">gratis, con un Premium de pago opcional</td><td data-l="Dónde: ">Play Store</td><td data-l="Última versión: ">noviembre de 2026</td></tr>
<tr><th><a href="{root}compare/monet-launcher/">Monet</a></th><td>Widgets, perfiles y fondos dinámicos</td><td data-l="Precio: ">gratis, con un Premium opcional de pago único</td><td data-l="Dónde: ">Play Store</td><td data-l="Última versión: ">diciembre de 2026</td></tr>
<tr><th><a href="https://at4klauncher.com/">AT4K</a></th><td>Una cuadrícula de apps ordenada, como la de un Apple TV</td><td data-l="Precio: ">gratis, con extras de pago</td><td data-l="Dónde: ">Play Store</td><td data-l="Última versión: ">diciembre de 2026</td></tr>
<tr><th><a href="https://github.com/meddouribadis/arclauncher">Arc</a></th><td>Fondos y presentaciones de fotos detrás de tus apps</td><td data-l="Precio: ">gratis, de código abierto</td><td data-l="Dónde: ">Play Store, o un archivo</td><td data-l="Última versión: ">noviembre de 2026</td></tr>
<tr><th><a href="https://github.com/LeanBitLab/LtvLauncher">LTvLauncher</a></th><td>Una cuadrícula de apps con el clima, que se abre con el botón de inicio</td><td data-l="Precio: ">gratis, de código abierto</td><td data-l="Dónde: ">un archivo que descargas</td><td data-l="Última versión: ">diciembre de 2026</td></tr>
<tr><th><a href="https://kyulauncher.com/">Kyu</a></th><td>Un estilo como el de Roku, fácil para quien no se lleva bien con la tecnología</td><td data-l="Precio: ">gratis, con US$4 opcionales para temas</td><td data-l="Dónde: ">Play Store</td><td data-l="Última versión: ">noviembre de 2026</td></tr>
<tr><th><a href="https://gitlab.com/flauncher/flauncher">FLauncher</a></th><td>La cuadrícula simple de la que nacieron LTvLauncher y Arc</td><td data-l="Precio: ">gratis, de código abierto</td><td data-l="Dónde: ">Play Store</td><td data-l="Última versión: ">abril de 2023</td></tr>
<tr><th><a href="{root}compare/plume-launcher/">Plume</a></th><td>Tus apps y Seguir viendo, en 0.6 MB</td><td data-l="Precio: ">gratis, de código abierto</td><td data-l="Dónde: ">Play Store, o un archivo</td><td data-l="Última versión: ">noviembre de 2026</td></tr>
<tr><th><a href="{root}">Lumos</a></th><td>Películas, series y Stremio</td><td data-l="Precio: ">gratis, con una mejora opcional de US$9.99, pago único</td><td data-l="Dónde: ">un archivo que descargas</td><td data-l="Última versión: ">enero de 2027</td></tr>
</tbody></table></div>

<h2>Cómo elegir</h2>
<ul>
  <li><b>Quieres controlar cada detalle.</b> Projectivy. Lleva un tiempo configurarlo.</li>
  <li><b>Quieres widgets.</b> Monet.</li>
  <li><b>Varias personas comparten la TV.</b> Monet y Lumos tienen perfiles. En Lumos <a href="{root}guides/android-tv-profiles/">cada persona tiene su historial</a>, incluso con una sola cuenta de Stremio.</li>
  <li><b>Solo quieres tus apps, ordenadas.</b> AT4K, Arc o LTvLauncher. FLauncher sigue en muchas listas, pero su última versión es de abril de 2023.</li>
  <li><b>Es para tus padres.</b> Kyu. Nueve apps grandes a la vez y un menú simple.</li>
  <li><b>Tu TV es lenta o tiene poca memoria.</b> Plume, o la versión pequeña de LTvLauncher. Aquí Lumos sería una mala elección, porque usa más memoria que una cuadrícula simple.</li>
  <li><b>Usas Stremio casi todos los días.</b> Lumos. Pone Seguir viendo en la pantalla de inicio y agrega Saltar intro al reproductor.</li>
  <li><b>Tienes hijos.</b> La pantalla de inicio de Google tiene un perfil para niños, y Lumos también. <a href="{root}guides/android-tv-kids-profile/">Esta guía</a> los compara.</li>
</ul>

<h2>Primero revisa el botón de inicio</h2>
<p>Un launcher solo sirve si el botón de inicio lo abre, y Google TV no tiene un ajuste para eso. Los launchers necesitan un servicio de accesibilidad, o una app aparte que reasigne el botón.</p>
<p>Con los launchers de Play Store puedes activar el servicio enseguida. Con uno instalado desde un archivo, Android 13 y posteriores pueden bloquearlo. La guía sobre <a href="{root}guides/android-tv-home-button-launcher/">por qué el botón de inicio ignora tu launcher</a> tiene tres formas de resolverlo.</p>

<h2>Antes de instalar uno</h2>
<ul>
  <li>No desactives la pantalla de inicio de Google con adb. En algunas TV dejan de funcionar los Ajustes o la búsqueda por voz.</li>
  <li>Instala uno a la vez, así sabes cuál está usando el botón de inicio.</li>
  <li>Si solo quieres menos anuncios, prueba antes el <a href="{root}guides/remove-google-tv-ads/">modo Solo apps</a>. Toma un minuto.</li>
</ul>

<h2>Fuentes</h2>
<p>Android Authority sobre <a href="https://www.androidauthority.com/projectivy-launcher-android-tv-3684205/">Projectivy</a>, AVPasión sobre <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">Monet</a>, <a href="https://www.avpasion.com/at4k-launcher-cambia-tu-google-tv-menos-anuncios/">AT4K</a> y <a href="https://www.avpasion.com/launcher-android-tv-mejor-google-tv-limpio-rapido/">Arc</a>, PCWorld sobre <a href="https://www.pcworld.com/article/3197435/cant-stand-google-tv-make-it-look-like-roku-instead.html">Kyu</a>, y las páginas de los proyectos <a href="https://github.com/spocky/miproja1">Projectivy</a>, <a href="https://github.com/Klevico/Monet-Launcher">Monet</a>, <a href="https://github.com/avadhesh18/at4k">AT4K</a>, <a href="https://github.com/meddouribadis/arclauncher">Arc</a>, <a href="https://github.com/LeanBitLab/LtvLauncher">LTvLauncher</a>, <a href="https://gitlab.com/flauncher/flauncher">FLauncher</a>, <a href="https://github.com/avadhesh18/Kyu-Launcher">Kyu</a> y <a href="https://github.com/aradhyas8/Plume_Launcher">Plume</a>. Para ver Plume y Projectivy al lado de Lumos, mira la <a href="{root}compare/">comparación</a>.</p>
""",
    [("Guías", "guides/"), ("Launchers para Android TV", None)],
    faq=[
        ("¿Cuál es el mejor launcher para Android TV?", "Depende de lo que quieras. Projectivy es el más personalizable, Plume es el más pequeño y Lumos está hecho para quienes ven con Stremio."),
        ("¿Hay un launcher para Google TV sin anuncios?", "Sí. Los anuncios son de la pantalla de inicio de Google, así que otro launcher, como Projectivy, Plume o Lumos, no los muestra."),
        ("¿Un launcher hace más lenta la TV?", "Uno simple, como Plume o LTvLauncher, usa muy poco. Los que tienen imágenes grandes, Lumos incluido, usan más memoria."),
    ],
)
