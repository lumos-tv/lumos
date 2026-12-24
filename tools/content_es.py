"""Spanish (neutral Latin American, "tú") text of the comparison and guide pages.

Same pages, same order and same HTML structure as content_en.py; only the text changes.
Names the app shows (Seguir viendo, Saltar intro, Elegir juntos…) follow the app's own
translation table. {root} is the Spanish home page, {site} the top of the site.
"""
from site_common import ISSUES, collector

LANG = "es"
HTML_LANG = "es"
NAME = "Español"
UPDATED_TEXT = "diciembre de 2026"

UI = {
    "home_aria": "Inicio de Lumos",
    "nav_aria": "Principal",
    "features": "Funciones",
    "compare": "Comparar",
    "guides": "Guías",
    "download": "Descargar",
    "by": "Por el desarrollador de Lumos · Actualizado en %s",
    "short_answers": "Respuestas breves",
    "footer_aria": "Pie de página",
    "home": "Inicio",
    "releases": "Versiones",
    "privacy": "Privacidad",
    "lang_aria": "Idioma",
    "author": "El desarrollador de Lumos",
    "owner": "Lumos es una creación y propiedad de Exequiel Ramos Mejía.",
    "legal": "Lumos es un proyecto independiente. Projectivy Launcher, Plume Launcher, Stremio, Nuvio, Trakt y Simkl pertenecen a sus dueños y no están afiliados a Lumos. Android TV y Google TV son marcas comerciales de Google LLC.",
}

GET = """
<section class="get">
  <h2>Si quieres probar Lumos</h2>
  <p>En tu TV, abre la app <b>Downloader</b> e ingresa <b class="code">5170614</b>. Eso descarga Lumos Setup, que instala Lumos. La pantalla de inicio básica es gratis y cada instalación empieza con siete días de todo incluido. Los <a href="{root}#install">pasos de instalación</a> están en la página principal.</p>
  <p><a class="btn" href="{site}LumosSetup.apk">Descargar Lumos Setup</a></p>
</section>
"""

CORRECTIONS = (
    '<div class="note"><p>Yo hago Lumos, así que tenlo en cuenta al leer. Revisé los datos sobre los otros '
    'launchers en ' + UPDATED_TEXT + '. Si algo aquí está mal o desactualizado, '
    '<a href="' + ISSUES + '">avísame</a> y lo corrijo.</p></div>'
)

PAGES, page = collector()


# --------------------------------------------------------------------------- compare hub
page(
    "compare/",
    "Lumos comparado con Projectivy, Plume y la pantalla de inicio de Google TV",
    "Lumos comparado con otros launchers para Android TV",
    "Una comparación honesta de Lumos con Projectivy Launcher, Plume Launcher y la pantalla de inicio original de Google TV: precio, anuncios, recomendaciones, compatibilidad con Stremio e instalación.",
    """
<p class="lede">Hay varios buenos launchers para Android TV y Google TV. Están pensados para personas distintas, y Lumos no es el indicado para todos. Esta página muestra las diferencias para que puedas elegir.</p>
""" + CORRECTIONS + """
<h2>En resumen</h2>
<ul>
  <li><b>Projectivy Launcher</b> es el que te conviene si quieres personalizarlo todo: fondos de pantalla, íconos, categorías, entradas HDMI. Está en Play Store y casi todo es gratis.</li>
  <li><b>Plume Launcher</b> es el que te conviene si quieres algo diminuto y de código abierto que muestre tus apps y tu siguiente episodio, y nada más.</li>
  <li><b>Lumos</b> es para quienes quieren que la pantalla de inicio gire en torno a películas y series: recomendaciones, una página para cada título y extras para Stremio. Es de código cerrado, y la mayoría de las funciones requieren una mejora de pago único.</li>
  <li><b>La pantalla de inicio de Google TV</b> sigue siendo la opción más simple si no te molestan los anuncios o si usas perfiles para niños.</li>
</ul>

<h2>Lado a lado</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy</th><th>Plume</th><th>Inicio de Google TV</th></tr></thead>
<tbody>
<tr><th>Precio</th><td>Versión básica gratis. US$9.99 una sola vez por todo.</td><td>Gratis. Premium opcional de pago único.</td><td>Gratis.</td><td>Incluida con la TV.</td></tr>
<tr><th>Anuncios en la pantalla de inicio</th><td>Ninguno.</td><td>Ninguno.</td><td>Ninguno.</td><td>Sí: títulos patrocinados y promociones.</td></tr>
<tr><th>Dónde se consigue</th><td>Un archivo que descargas en la TV.</td><td>Google Play Store.</td><td>Un archivo que descargas. Hay una versión para Play Store en pruebas.</td><td>Ya viene instalada.</td></tr>
<tr><th>Código abierto</th><td>No.</td><td>No.</td><td>Sí (GPL).</td><td>No.</td></tr>
<tr><th>Idea principal</th><td>Primero películas y series, después las apps.</td><td>Primero las apps, con mucha personalización.</td><td>Tus apps y tu siguiente episodio, lo más liviano posible.</td><td>Las recomendaciones de Google entre tus servicios.</td></tr>
<tr><th>Recomendaciones</th><td>Calculadas en la TV a partir de lo que ves.</td><td>Muestra las filas que publican tus apps.</td><td>Ninguna.</td><td>Desde tu cuenta de Google.</td></tr>
<tr><th>Seguir viendo</th><td>De Stremio, Trakt y Simkl, más las apps que lo comparten, como Netflix y Disney+, combinados en una sola fila.</td><td>De las apps que lo publican en Android TV.</td><td>De las apps que lo publican en Android TV.</td><td>De las apps que lo publican en Android TV.</td></tr>
<tr><th>Stremio</th><td>Reproducción con un solo botón, saltar intro y resumen, siguiente episodio.</td><td>Lo abre como una app.</td><td>Lo abre como una app y muestra su Seguir viendo.</td><td>Lo abre como una app.</td></tr>
<tr><th>Personalización</th><td>Las filas y su orden, apps fijadas.</td><td>La mayor de todos los launchers.</td><td>Muy poca, a propósito.</td><td>Muy poca.</td></tr>
<tr><th>Idiomas</th><td>Inglés, español y portugués de Brasil.</td><td>Muchos.</td><td>Varios.</td><td>Muchos.</td></tr>
</tbody></table></div>

<h2>Más información</h2>
<div class="list">
  <a href="projectivy-launcher/"><b>Lumos vs. Projectivy Launcher</b><span>Personalización frente a recomendaciones</span></a>
  <a href="plume-launcher/"><b>Lumos vs. Plume Launcher</b><span>Un launcher de 0.5 MB frente a uno completo</span></a>
  <a href="google-tv-home/"><b>Lumos vs. la pantalla de inicio de Google TV</b><span>Qué ganas y a qué renuncias</span></a>
</div>
""",
    [("Comparar", None)],
)

# --------------------------------------------------------------------------- projectivy
page(
    "compare/projectivy-launcher/",
    "Lumos vs. Projectivy Launcher: qué launcher de Android TV va contigo",
    "Lumos vs. Projectivy Launcher",
    "Projectivy Launcher es el launcher más personalizable para Android TV. Lumos está hecho en torno a las recomendaciones y a Stremio. Aquí ves en qué se diferencian y cuándo Projectivy es la mejor opción.",
    """
<p class="lede">Projectivy es el launcher que más se recomienda, y con razón. Si estás decidiendo entre los dos, la pregunta es simple: ¿quieres una pantalla de inicio que puedas moldear hasta el último detalle, o una que te diga qué ver?</p>
""" + CORRECTIONS + """
<h2>Elige Projectivy si</h2>
<ul>
  <li>Quieres instalarlo desde Play Store y terminar en un minuto.</li>
  <li>Quieres controlar cómo se ve todo: fondos de pantalla, formas de los íconos, categorías, espaciado.</li>
  <li>Quieres tus entradas HDMI en la pantalla de inicio.</li>
  <li>Lo quieres en un idioma que no sea inglés, español o portugués: por ahora Lumos tiene esos tres.</li>
  <li>No quieres pagar nada. Casi todo Projectivy es gratis.</li>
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
<tr><th>Precio</th><td>Versión básica gratis. US$9.99 una sola vez desbloquea las recomendaciones, Descubrir e Instant Play. Saltar intros es gratis.</td><td>Gratis. Una compra única opcional desbloquea opciones extra.</td></tr>
<tr><th>Instalación</th><td>Descargas Lumos Setup en la TV. Él instala Lumos.</td><td>Google Play Store.</td></tr>
<tr><th>Qué muestra la pantalla de inicio</th><td>Una vista grande del título seleccionado, luego filas de películas y series, luego las apps.</td><td>Tus apps por categorías, más las filas que publican las apps.</td></tr>
<tr><th>Recomendaciones</th><td>Propias, calculadas en la TV.</td><td>Lo que tus apps publiquen en Android TV.</td></tr>
<tr><th>Personalización</th><td>Qué filas, su orden, apps fijadas.</td><td>Casi todo.</td></tr>
<tr><th>Entradas HDMI</th><td>No.</td><td>Sí.</td></tr>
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
        ("¿Projectivy es gratis?", "Casi todo Projectivy Launcher es gratis. Una compra única opcional desbloquea opciones extra. Lumos tiene una versión básica gratis y una mejora de pago único de US$9.99."),
        ("¿Puedo instalar Lumos y Projectivy al mismo tiempo?", "Sí. Los dos son apps normales. Activa el servicio de accesibilidad solo para el que deba abrirse con el botón de inicio."),
    ],
)

# --------------------------------------------------------------------------- plume
page(
    "compare/plume-launcher/",
    "Lumos vs. Plume Launcher: un launcher pequeño o uno completo",
    "Lumos vs. Plume Launcher",
    "Plume Launcher es un launcher de código abierto de 0.5 MB que muestra tus apps y tu siguiente episodio. Lumos suma recomendaciones, páginas de títulos y reproducción con Stremio. Aquí ves cuándo conviene cada uno.",
    """
<p class="lede">Plume y Lumos parten de la misma queja: la pantalla de inicio de Google TV está llena de cosas que no pediste. La responden de formas opuestas. Plume quita casi todo. Lumos lo reemplaza con su propio catálogo.</p>
""" + CORRECTIONS + """
<h2>Elige Plume si</h2>
<ul>
  <li>Quieres el launcher más liviano que existe. Plume pesa cerca de medio megabyte.</li>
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
<tr><th>Precio</th><td>Versión básica gratis. US$9.99 una sola vez por todo.</td><td>Gratis.</td></tr>
<tr><th>Código fuente</th><td>Cerrado.</td><td>Abierto (GPL).</td></tr>
<tr><th>Tamaño</th><td>Unos 7 MB.</td><td>Unos 0.5 MB.</td></tr>
<tr><th>Pantalla de inicio</th><td>La imagen del título seleccionado, filas de películas y series, apps.</td><td>Tus apps favoritas y tu siguiente episodio.</td></tr>
<tr><th>Seguir viendo</th><td>Se lee de tus cuentas de Stremio, Trakt y Simkl, y de las apps que lo comparten con la TV, como Netflix y Disney+.</td><td>Se lee de la lista Watch Next de Android TV, que incluye Stremio y Nuvio.</td></tr>
<tr><th>Recomendaciones y búsqueda</th><td>Sí, ambas propias.</td><td>No.</td></tr>
<tr><th>Uso de red</th><td>Descarga imágenes y calificaciones, y se comunica con los servicios que conectas.</td><td>Muy poco.</td></tr>
<tr><th>Botón de inicio en Android 13+</th><td>Lumos Setup se encarga. No hace falta una computadora.</td><td>Necesita un permiso otorgado con adb, o la opción de permitir en Ajustes donde la TV la tenga.</td></tr>
<tr><th>Idiomas</th><td>Inglés, español y portugués de Brasil.</td><td>Varios, incluido el español.</td></tr>
</tbody></table></div>

<h2>Sobre memoria y velocidad</h2>
<p>Plume siempre va a usar menos memoria que Lumos. Dibuja unos pocos íconos, y Lumos dibuja imágenes y reproduce tráileres. En una TV a la que le cuesta su propio launcher, Plume es la opción más segura.</p>
<p>Aun así, Lumos se puede usar en equipos modestos. Pruebo cada versión en una TV TCL con 2.4 GB de memoria.</p>
""",
    [("Comparar", "compare/"), ("Plume Launcher", None)],
    faq=[
        ("¿Plume Launcher es de código abierto?", "Sí. Plume Launcher se publica bajo la GPL y su código está en GitHub. Lumos es de código cerrado."),
        ("¿Cuál es más liviano, Plume o Lumos?", "Plume. Pesa unos 0.5 MB y dibuja muy poco. Lumos pesa unos 7 MB y muestra imágenes, tráileres y recomendaciones."),
        ("¿Plume muestra el Seguir viendo de Stremio?", "Sí, a través de la lista Watch Next de Android TV. Lumos lo lee de tu cuenta de Stremio y además puede iniciar el stream y mostrar Saltar intro."),
    ],
)

# --------------------------------------------------------------------------- stock
page(
    "compare/google-tv-home/",
    "Lumos vs. la pantalla de inicio de Google TV: qué ganas y qué pierdes",
    "Lumos vs. la pantalla de inicio de Google TV",
    "Qué cambia cuando reemplazas la pantalla de inicio original de Google TV por Lumos: sin anuncios y con recomendaciones locales, pero sin perfiles para niños ni pestaña En vivo. El launcher original sigue instalado.",
    """
<p class="lede">La pantalla de inicio de Google TV funciona, y para mucha gente está bien. Las razones habituales para cambiarla son el banner patrocinado de arriba, las filas que no puedes quitar y la sensación de que se pone más lenta con cada actualización.</p>

<h2>Qué ganas</h2>
<ul>
  <li><b>Sin anuncios.</b> Lumos no tiene títulos patrocinados y nadie puede comprar un lugar en tu pantalla.</li>
  <li><b>Recomendaciones que se quedan en la TV.</b> Las de Google salen de tu cuenta de Google. Lumos calcula las suyas con lo que ves en esta TV y no sube nada.</li>
  <li><b>Filas que tú controlas.</b> Eliges qué filas existen y en qué orden.</li>
  <li><b>Stremio como fuente de primera clase.</b> Google TV trata a Stremio como una app más.</li>
</ul>

<h2>A qué renuncias</h2>
<p>Asegúrate de que esto no te importe antes de cambiar.</p>
<ul>
  <li><b>Perfiles y perfiles para niños.</b> Lumos tiene un solo historial por TV y no tiene controles parentales.</li>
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
        ("¿Lumos tiene perfiles para niños?", "No. Lumos guarda un solo historial por TV y no tiene controles parentales. Si dependes de los perfiles para niños de Google TV, quédate con la pantalla de inicio original."),
    ],
)

# --------------------------------------------------------------------------- guides hub
page(
    "guides/",
    "Guías sobre las pantallas de inicio de Android TV y Google TV",
    "Guías",
    "Guías prácticas sobre las pantallas de inicio de Android TV y Google TV: quitar los anuncios, hacer que el botón de inicio abra otro launcher y poner Stremio en la pantalla de inicio.",
    """
<p class="lede">Notas sobre problemas con los que me topé mientras hacía un launcher. La mayoría sirve para cualquier launcher, no solo para Lumos.</p>
<div class="list">
  <a href="remove-google-tv-ads/"><b>Cómo quitar los anuncios de la pantalla de inicio de Google TV</b><span>El modo Solo apps, o un launcher distinto</span></a>
  <a href="android-tv-home-button-launcher/"><b>Por qué el botón de inicio ignora tu nuevo launcher</b><span>La configuración restringida en Android 13 y posteriores, y tres formas de resolverla</span></a>
  <a href="stremio-android-tv-home-screen/"><b>Stremio en la pantalla de inicio de tu TV</b><span>Seguir viendo, reproducción con un solo botón y saltar intro</span></a>
  <a href="skip-intro-stremio-android-tv/"><b>Cómo saltar intros en Stremio en tu TV</b><span>Gratis, en cuatro pasos, y por qué a veces falta el botón</span></a>
  <a href="best-android-tv-launchers/"><b>Launchers para Android TV en 2026</b><span>Siete, y para quién es cada uno</span></a>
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
    "Cómo quitar los anuncios de la pantalla de inicio de Google TV (2026)",
    "Cómo quitar los anuncios de la pantalla de inicio de Google TV",
    "Dos formas de deshacerte de los anuncios y las filas patrocinadas en Google TV: el modo Solo apps en Ajustes, o un launcher distinto como Projectivy, Plume o Lumos. Lo que pierdes con cada una.",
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
  <li><b>Plume Launcher.</b> De código abierto y de cerca de medio megabyte. Muestra tus apps y tu siguiente episodio.</li>
  <li><b>Lumos.</b> El que hago yo. Muestra recomendaciones calculadas en la TV y tiene extras para Stremio. La versión básica es gratis.</li>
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
    "Por qué el botón de inicio ignora tu nuevo launcher de Android TV, y cómo arreglarlo",
    "Por qué el botón de inicio ignora tu nuevo launcher",
    "En las TV con Android 13 y posteriores, el interruptor de accesibilidad que necesita un launcher está bloqueado para las apps instaladas desde un archivo (configuración restringida). Tres soluciones: permitir la configuración restringida, un comando de adb o un instalador como el de una tienda.",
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
    "Stremio en la pantalla de inicio de tu TV: Seguir viendo, un solo botón, saltar intro",
    "Stremio en la pantalla de inicio de tu TV",
    "Cómo tener el Seguir viendo de Stremio en la pantalla de inicio de Android TV o Google TV, iniciar el stream correcto con un solo botón y saltar las intros. Qué hace Lumos, cómo funciona y dónde se queda corto.",
    """
<p class="lede">Stremio en una TV es bueno para encontrar cosas y no tanto para la rutina diaria. Para seguir una serie abres la app, buscas la serie, eliges el episodio, eliges un stream y esperas. Esta página explica cómo acortar eso, y cómo lo hace Lumos.</p>

<h2>Seguir viendo en la pantalla de inicio</h2>
<p>Hay dos formas de llevarlo ahí.</p>
<ul>
  <li><b>A través de Android TV.</b> Las apps pueden publicar lo que estabas viendo en una lista del sistema llamada Watch Next. Un launcher que lee esa lista, como Plume o la pantalla de inicio de Google TV, muestra lo que la app haya publicado.</li>
  <li><b>A través de tu cuenta de Stremio.</b> Lumos inicia sesión en Stremio con un código desde tu teléfono y lee tu biblioteca directamente. Así muestra el mismo Seguir viendo que ves dentro de Stremio, con el progreso, en cualquier TV donde hayas iniciado sesión.</li>
</ul>
<p>Si también usas Trakt o Simkl, Lumos combina los tres en una sola fila y quita los duplicados. Conectar más de una cuenta es parte de la mejora de pago.</p>

<h2>Reproducción con un solo botón</h2>
<p>Stremio te pide que elijas un stream cada vez. Lumos tiene una función llamada Instant Play que elige por ti. Defines una vez tu calidad e idioma preferidos. Cuando presionas Reproducir, Lumos les pide streams a tus addons de Stremio, elige el que mejor coincide y se lo pasa al reproductor de Stremio.</p>
<p>Solo usa los addons que ya tienes en Stremio. Lumos no ofrece streams ni addons propios. Si prefieres elegir tú, hay un ajuste para que Reproducir abra siempre la lista de streams.</p>

<figure><img src="{site}assets/v3/home-hawkeye-960.webp" alt="Inicio de Lumos con una serie seleccionada y una fila Seguir viendo" width="960" height="540" loading="lazy" /><figcaption>Seguir viendo en el Inicio de Lumos, leído de la biblioteca de Stremio.</figcaption></figure>

<h2>Saltar intro, saltar resumen y siguiente episodio</h2>
<p>Mientras Stremio reproduce, Lumos muestra un pequeño botón Saltar sobre el reproductor en el momento justo. Así funciona:</p>
<ul>
  <li>Los tiempos vienen de bases de datos comunitarias con los tiempos de intros y resúmenes (TheIntroDB, IntroDB y SkipDB). Lumos solo les envía los identificadores del título y del episodio y la duración del video.</li>
  <li>Lumos lee la posición de reproducción a través de los controles multimedia de Android. Por eso pide acceso a notificaciones.</li>
  <li>Cuando presionas Saltar, adelanta el reproductor de Stremio hasta el final de la intro.</li>
</ul>
<p>El límite es la cobertura. Las series populares están bien cubiertas y las menos conocidas muchas veces no. Cuando no hay tiempos, no aparece ningún botón.</p>

<p>Esta parte es gratis. La guía para <a href="{root}guides/skip-intro-stremio-android-tv/">saltar intros en Stremio</a> tiene los pasos.</p>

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
        ("¿Se pueden saltar las intros en Stremio en Android TV?", "Con Lumos, sí, en los episodios cubiertos por las bases de datos comunitarias de intros. Lumos muestra un botón Saltar sobre el reproductor de Stremio y adelanta hasta después de la intro. Es gratis, y funciona también sobre Stremio Origin y Nuvio."),
        ("¿Lumos ofrece streams o addons?", "No. Lumos usa los addons ya instalados en tu cuenta de Stremio y reproduce a través de Stremio, Stremio Origin o Nuvio."),
    ],
)

# --------------------------------------------------------------------------- skip intro
page(
    "guides/skip-intro-stremio-android-tv/",
    "Cómo saltar intros en Stremio en Android TV y Google TV (gratis)",
    "Cómo saltar intros en Stremio en tu TV",
    "Agrega Saltar intro, Saltar resumen y Siguiente episodio a Stremio en Android TV o Google TV, gratis. Cómo configurarlo, con qué reproductores funciona y por qué a veces no aparece el botón.",
    """
<p class="lede">Netflix tiene un botón para saltar la intro. Con la app de Stremio en la TV te toca presionar Derecha hasta que termina la canción. Lumos, la pantalla de inicio que hago, agrega ese botón sobre el reproductor de Stremio. Esta parte de Lumos es gratis, sin una prueba que se acabe.</p>

<h2>Cómo configurarlo</h2>
<ol>
  <li>Instala Lumos en la TV: abre la app <b>Downloader</b>, ingresa <b class="code">5170614</b> y presiona <b>Instalar Lumos</b> en Lumos Setup.</li>
  <li>Activa el <b>botón de inicio</b> cuando Lumos lo pida. El mismo permiso de Android le deja dibujar el botón para saltar sobre el reproductor.</li>
  <li>Permite el <b>Acceso a notificaciones</b>. Android solo da la posición de reproducción a las apps que tienen ese permiso. Lumos lo usa para saber en qué segundo del episodio estás, no para leer tus notificaciones.</li>
  <li>Reproduce un episodio en Stremio. Cuando empieza la intro, aparece el botón <b>Saltar intro</b> sobre el video. Presiona OK para saltarla ya, o espera cinco segundos y Lumos la salta por ti. Presiona Atrás para ver la intro.</li>
</ol>
<p>¿Se saltó sin querer? Deshacer queda unos segundos en pantalla. Si solo quieres saltarla cuando presionas OK, elige <b>Mostrar un botón</b> para la intro en los Ajustes de Lumos.</p>

<h2>Con qué reproductores funciona</h2>
<ul>
  <li><b>Stremio</b>, con su propio reproductor.</li>
  <li><b>Stremio Origin</b>, con lo que inicias desde Lumos, después de usar <b>Conectar Stremio Origin</b> en los Ajustes de Lumos.</li>
  <li><b>Nuvio</b>.</li>
</ul>
<p>Origin y Nuvio pueden mostrar su propio botón para saltar. Si ves dos, desactiva uno.</p>

<h2>Por qué no aparece el botón</h2>
<p>Lumos necesita saber dónde empieza y termina la intro. Los tiempos vienen de TheIntroDB, IntroDB y SkipDB, que la gente completa a mano. Si falta el botón, casi siempre es por una de estas razones:</p>
<ul>
  <li><b>Nadie ha agregado ese episodio todavía.</b> Las series populares están bien cubiertas y las menos conocidas muchas veces no.</li>
  <li><b>Stremio está reproduciendo en otra app.</b> El botón no se muestra sobre un reproductor externo como VLC, MX Player o Just Player. Elige el reproductor propio de Stremio en sus ajustes.</li>
  <li><b>Hay un permiso desactivado.</b> Algunas TV los desactivan después de una actualización. Revisa en Lumos que estén activados el botón de inicio y el acceso a notificaciones.</li>
</ul>

<h2>Cuánto cuesta</h2>
<p>Saltar intros, resúmenes y créditos está en la versión gratis. También Seguir viendo en la pantalla de inicio y la búsqueda.</p>
<p>La parte de pago tiene las recomendaciones, Descubrir, A continuación, más de una cuenta conectada e Instant Play, que elige el stream por ti. Son US$9.99 una sola vez, y cada instalación empieza con siete días de todo eso.</p>

<h2>¿Tengo que cambiar mi pantalla de inicio?</h2>
<p>Sí, mientras lo uses. El botón para saltar y el botón de inicio comparten un permiso de Android, así que, con ese permiso activado, Inicio abre Lumos. La pantalla de inicio de Google sigue instalada, y vuelve si desactivas el permiso. Para ver qué pone Lumos ahí, lee <a href="{root}guides/stremio-android-tv-home-screen/">Stremio en la pantalla de inicio de tu TV</a>.</p>
""",
    [("Guías", "guides/"), ("Saltar intros en Stremio", None)],
    faq=[
        ("¿Se pueden saltar las intros en Stremio en Android TV?", "Sí. Lumos, una app gratis para Android TV y Google TV, muestra un botón Saltar intro sobre el reproductor de Stremio en los episodios cubiertos por bases de datos comunitarias."),
        ("¿Saltar intro es gratis en Lumos?", "Sí. Saltar intros, resúmenes y créditos es parte de la versión gratis. La mejora de US$9.99 por única vez es para las recomendaciones, Descubrir e Instant Play."),
        ("¿Funciona con VLC o MX Player?", "No. El botón se muestra sobre los reproductores propios de Stremio, Stremio Origin y Nuvio, no sobre un reproductor externo."),
    ],
)

# --------------------------------------------------------------------------- best launchers
page(
    "guides/best-android-tv-launchers/",
    "Los mejores launchers para Android TV y Google TV en 2026, y para quién es cada uno",
    "Launchers para Android TV en 2026, y para quién es cada uno",
    "Projectivy, Monet, AT4K, Arc, FLauncher, Plume y Lumos: en qué es bueno cada launcher para Android TV y Google TV, cuánto cuesta y qué pasa con el botón de inicio.",
    """
<p class="lede">No hay un mejor launcher, sino uno que va con tu forma de usar la TV. Si quieres una respuesta rápida: Projectivy si te gusta personalizar, Plume si quieres algo mínimo, y Lumos si ves casi todo con Stremio.</p>
<div class="note"><p>Yo hago Lumos, el último de la lista, así que tenlo en cuenta al leer lo que digo de él. Esta no es una prueba en mano de los siete. Los datos vienen de las páginas y reseñas enlazadas al final, revisadas en diciembre de 2026.</p></div>

<h2>Lado a lado</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Bueno para</th><th>Precio</th><th>Dónde conseguirlo</th></tr></thead>
<tbody>
<tr><th>Projectivy</th><td>Personalizar todo</td><td>Gratis, con un Premium de pago opcional</td><td>Play Store</td></tr>
<tr><th>Monet</th><td>Widgets, perfiles y fondos dinámicos</td><td>Gratis, con un Premium opcional de pago único</td><td>Play Store</td></tr>
<tr><th>AT4K</th><td>Una cuadrícula de apps ordenada</td><td>Gratis, con extras de pago</td><td>Play Store</td></tr>
<tr><th>Arc</th><td>Un estilo como el de Apple TV</td><td>Gratis, de código abierto</td><td>Un archivo que descargas</td></tr>
<tr><th>FLauncher</th><td>Una cuadrícula simple y liviana</td><td>Gratis, de código abierto</td><td>Play Store</td></tr>
<tr><th>Plume</th><td>Tus apps y tu próximo episodio, en medio megabyte</td><td>Gratis, de código abierto</td><td>Un archivo que descargas</td></tr>
<tr><th>Lumos</th><td>Películas, series y Stremio</td><td>Gratis, US$9.99 una vez por todo</td><td>Un archivo que descargas</td></tr>
</tbody></table></div>

<h2>Cómo elegir</h2>
<ul>
  <li><b>Quieres controlar cada detalle.</b> Projectivy. Lleva un tiempo configurarlo.</li>
  <li><b>Quieres widgets o varios perfiles.</b> Monet.</li>
  <li><b>Solo quieres tus apps, ordenadas.</b> AT4K, Arc o FLauncher. Antes de elegir FLauncher, revisa cuándo se actualizó por última vez.</li>
  <li><b>Tu TV es lenta o tiene poca memoria.</b> Plume. Aquí Lumos sería una mala elección, porque usa más memoria que una cuadrícula simple.</li>
  <li><b>Usas Stremio casi todos los días.</b> Lumos. Pone Seguir viendo en la pantalla de inicio y agrega Saltar intro al reproductor.</li>
  <li><b>Tienes hijos que usan los perfiles de Google TV.</b> Quédate con la pantalla de inicio de Google. La mayoría de los launchers no reemplaza los perfiles infantiles.</li>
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
<p>Android Authority sobre <a href="https://www.androidauthority.com/projectivy-launcher-android-tv-3684205/">Projectivy</a>, AVPasión sobre <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">Monet</a>, <a href="https://www.avpasion.com/at4k-launcher-cambia-tu-google-tv-menos-anuncios/">AT4K</a> y <a href="https://www.avpasion.com/launcher-android-tv-mejor-google-tv-limpio-rapido/">Arc</a>, y la página del proyecto <a href="https://gitlab.com/flauncher/flauncher">FLauncher</a>. Para ver Plume y Projectivy al lado de Lumos, mira la <a href="{root}compare/">comparación</a>.</p>
""",
    [("Guías", "guides/"), ("Launchers para Android TV", None)],
    faq=[
        ("¿Cuál es el mejor launcher para Android TV?", "Depende de lo que quieras. Projectivy es el más personalizable, Plume es el más pequeño y Lumos está hecho para quienes ven con Stremio."),
        ("¿Hay un launcher para Google TV sin anuncios?", "Sí. Los anuncios son de la pantalla de inicio de Google, así que otro launcher, como Projectivy, Plume o Lumos, no los muestra."),
        ("¿Un launcher hace más lenta la TV?", "Uno simple, como Plume o FLauncher, usa muy poco. Los que tienen imágenes grandes, Lumos incluido, usan más memoria."),
    ],
)
