"""Every feature of Lumos, for the features/ page of each language.

One list for the three languages, so none of them says something the others don't. Each feature:
(is it part of Lumos Maxima?, (English name, text), (Spanish name, text), (Portuguese name, text)).
"""

COLUMNS = ("en", "es", "pt")
M, F = True, False

GROUPS = [
    (("On your Home", "En tu Inicio", "No seu Início"), [
        (F, ("The title you're on, on the whole screen", "Its artwork, its logo, the ratings and a line about the story change as you move. There are no ads and no sponsored rows."),
            ("El título elegido, a pantalla completa", "Su imagen, su logo, las calificaciones y una línea sobre la historia cambian mientras te mueves. No hay anuncios ni filas patrocinadas."),
            ("O título em foco, na tela inteira", "A arte, o logo, as avaliações e uma linha sobre a história mudam conforme você navega. Não há anúncios nem fileiras patrocinadas.")),
        (F, ("Continue watching", "What you left halfway in Stremio, Trakt or Simkl, and in Netflix and Disney+, with the new seasons of the shows you follow."),
            ("Seguir viendo", "Lo que dejaste a medias en Stremio, Trakt o Simkl, y en Netflix y Disney+, con las temporadas nuevas de las series que sigues."),
            ("Continuar assistindo", "O que você parou no meio no Stremio, Trakt ou Simkl, e na Netflix e no Disney+, com as temporadas novas das séries que acompanha.")),
        (F, ("Your apps and HDMI inputs", "Pin the apps you use, in your order. On TVs that allow it, the console and the cable box are there too, by name."),
            ("Tus apps y entradas HDMI", "Fija las apps que usas, en tu orden. En las TV que lo permiten también están la consola y el decodificador, por su nombre."),
            ("Seus apps e entradas HDMI", "Fixe os apps que você usa, na sua ordem. Nas TVs que permitem, o console e o decodificador também estão lá, pelo nome.")),
        (F, ("Card styles", "Wide cards, posters, or posters that open when you stop on them. One for every row, or a different one for each."),
            ("Estilo de las tarjetas", "Tarjetas horizontales, pósteres, o pósteres que se abren al detenerte en ellos. Uno para todas las filas o uno distinto para cada una."),
            ("Estilo dos cartões", "Cartões horizontais, pôsteres, ou pôsteres que se abrem quando você para neles. Um para todas as fileiras ou um diferente para cada uma.")),
        (F, ("YouTube", "A tab with the videos you left halfway, and a channel or interest you choose. Each video goes on where you left it, and if you connect your account you can like it from its card."),
            ("YouTube", "Una pestaña con los videos que dejaste a la mitad, y un canal o un interés que elijas. Cada video sigue donde lo dejaste, y si conectas tu cuenta puedes darle Me gusta desde su tarjeta."),
            ("YouTube", "Uma aba com os vídeos que ficaram pela metade, e um canal ou um interesse que você escolher. Cada vídeo continua de onde parou, e, se você conectar sua conta, pode dar Gostei pelo cartão.")),
        (F, ("Small touches", "The weather and the time, colors taken from the artwork, a dressed-up Home on holidays, and sounds for the remote. Each one can be turned off."),
            ("Los detalles", "El clima y la hora, colores que salen de la imagen, un Inicio decorado en las fiestas y sonidos para el control. Cada uno se puede apagar."),
            ("Os detalhes", "O clima e a hora, cores que vêm da arte, um Início decorado nas festas e sons para o controle. Cada um pode ser desligado.")),
        (M, ("Rows made for you", "Picked for you, Because you watched, Hidden gems, Continue the saga, directors you love, something short, what suits the weather and the hour. They're worked out on the TV from what you finish, love and drop."),
            ("Filas hechas para ti", "Elegidos para ti, Porque viste, Joyas ocultas, Continúa la saga, directores que te encantan, algo corto, lo que va con el clima y la hora. Se calculan en la TV con lo que terminas, lo que te encanta y lo que dejas."),
            ("Fileiras feitas para você", "Escolhidos para você, Porque você assistiu, Joias escondidas, Continue a saga, diretores que você ama, algo curto, o que combina com o clima e a hora. São calculadas na TV com o que você termina, ama e larga.")),
        (M, ("Your rows, in your order", "Turn each row on or off for Home, Movies and Series, and move them. The catalogs of your Stremio addons can be rows too."),
            ("Tus filas, en tu orden", "Enciende o apaga cada fila en Inicio, Películas y Series, y muévelas. Los catálogos de tus addons de Stremio también pueden ser filas."),
            ("Suas fileiras, na sua ordem", "Ligue ou desligue cada fileira em Início, Filmes e Séries, e mude a ordem. Os catálogos dos seus addons do Stremio também podem ser fileiras.")),
        (M, ("Trailers and YouTube behind Home", "The trailer of the title you're on, or the YouTube video, plays behind the rows. You choose how long it waits, the quality, up to 4K, and whether it has sound."),
            ("Tráileres y YouTube detrás de Inicio", "El tráiler del título elegido, o el video de YouTube, se reproduce detrás de las filas. Tú decides cuánto espera, la calidad, hasta 4K, y si tiene sonido."),
            ("Trailers e YouTube atrás do Início", "O trailer do título em foco, ou o vídeo do YouTube, passa atrás das fileiras. Você escolhe quanto ele espera, a qualidade, até 4K, e se tem som.")),
        (M, ("All of YouTube", "Your recommendations, subscriptions and Shorts if you connect your account, and every interest and channel you choose. In the YouTube tab, and on Home next to your movies and series."),
            ("Todo YouTube", "Tus recomendaciones, suscripciones y Shorts si conectas tu cuenta, y todos los intereses y canales que elijas. En la pestaña de YouTube, y en Inicio junto a tus películas y series."),
            ("Todo o YouTube", "Suas recomendações, inscrições e Shorts se você conectar sua conta, e todos os interesses e canais que escolher. Na aba do YouTube, e no Início ao lado dos seus filmes e séries.")),
    ]),
    (("Finding something", "Para encontrar qué ver", "Para encontrar o que ver"), [
        (F, ("Search", "Movies, series, people and apps, by the name they have in your language."),
            ("Buscar", "Películas, series, personas y apps, por el nombre que tienen en tu idioma."),
            ("Buscar", "Filmes, séries, pessoas e apps, pelo nome que têm no seu idioma.")),
        (F, ("A page for each title", "Ratings, the trailer, every episode with what you've seen, the cast, the saga, where to watch it and when the next season arrives."),
            ("Una página para cada título", "Calificaciones, el tráiler, todos los episodios con lo que ya viste, el elenco, la saga, dónde verlo y cuándo llega la próxima temporada."),
            ("Uma página para cada título", "Avaliações, o trailer, todos os episódios com o que você já viu, o elenco, a saga, onde assistir e quando chega a próxima temporada.")),
        (M, ("Discover", "Browse by mood, genre, decade, length or person. Each title shows how well it matches your taste."),
            ("Descubrir", "Explora por estado de ánimo, género, década, duración o persona. Cada título muestra cuánto coincide con tus gustos."),
            ("Descobrir", "Explore por clima, gênero, década, duração ou pessoa. Cada título mostra o quanto combina com o seu gosto.")),
        (M, ("Universes", "Whole sagas and franchises in release or story order, with what you've seen marked and the next one ready."),
            ("Universos", "Sagas y franquicias enteras en orden de estreno o de la historia, con lo que ya viste marcado y la siguiente lista."),
            ("Universos", "Sagas e franquias inteiras em ordem de lançamento ou da história, com o que você já viu marcado e o próximo pronto.")),
        (M, ("Watchlist tab", "Everything you saved, in rows, with the best for tonight first."),
            ("Pestaña Mi lista", "Todo lo que guardaste, en filas, con lo mejor para esta noche primero."),
            ("Aba Minha lista", "Tudo o que você salvou, em fileiras, com o melhor para hoje à noite primeiro.")),
        (M, ("Pick together", "Everyone chooses a few titles on their phone and the TV shows the one you have in common."),
            ("Elegir juntos", "Cada persona elige unos títulos en su teléfono y la TV muestra el que tienen en común."),
            ("Escolher juntos", "Cada pessoa escolhe alguns títulos no celular e a TV mostra o que vocês têm em comum.")),
        (M, ("Taste tuning", "Swipe through what you've watched on your phone, or bring your Letterboxd ratings."),
            ("Ajustar tus gustos", "Desliza en tu teléfono por lo que ya viste, o trae tus calificaciones de Letterboxd."),
            ("Ajustar o seu gosto", "Deslize no celular pelo que você já viu, ou traga suas avaliações do Letterboxd.")),
    ]),
    (("While you watch", "Mientras miras", "Enquanto você assiste"), [
        (F, ("Skip intros, recaps and credits", "With a button or by itself, in Stremio, Stremio Origin and Nuvio."),
            ("Saltar intros, resúmenes y créditos", "Con un botón o solo, en Stremio, Stremio Origin y Nuvio."),
            ("Pular aberturas, resumos e créditos", "Com um botão ou sozinho, no Stremio, no Stremio Origin e no Nuvio.")),
        (F, ("The story so far", "Before a new season or a sequel, Lumos offers a short recap video."),
            ("La historia hasta ahora", "Antes de una temporada nueva o una secuela, Lumos te ofrece un video corto de resumen."),
            ("A história até aqui", "Antes de uma temporada nova ou de uma sequência, o Lumos oferece um vídeo curto de resumo.")),
        (F, ("Your other streaming apps", "An episode opens on that episode in Netflix, Disney+, Prime Video, Apple TV and Hulu."),
            ("Tus otras apps de streaming", "Un episodio se abre en ese mismo episodio en Netflix, Disney+, Prime Video, Apple TV y Hulu."),
            ("Seus outros apps de streaming", "Um episódio abre nesse mesmo episódio na Netflix, no Disney+, no Prime Video, na Apple TV e no Hulu.")),
        (F, ("Start over", "From the beginning, or as if you had never started it, for a movie or a single episode."),
            ("Empezar de nuevo", "Desde el principio, o como si nunca lo hubieras empezado, en una película o en un solo episodio."),
            ("Começar de novo", "Desde o início, ou como se você nunca tivesse começado, em um filme ou em um só episódio.")),
        (M, ("Instant Play", "Play picks the stream in your quality and language and starts it, and it says what it will be before you press. Not a good one? Lumos finds another version. A second audio language is there for when there's nothing in your first."),
            ("Instant Play", "Reproducir elige el stream en tu calidad y tu idioma y lo empieza, y te dice cuál será antes de presionar. ¿No es bueno? Lumos busca otra versión. Hay un segundo idioma de audio para cuando no hay nada en el primero."),
            ("Instant Play", "Assistir escolhe o stream na sua qualidade e no seu idioma e começa, e diz qual vai ser antes de você apertar. Não ficou bom? O Lumos procura outra versão. Há um segundo idioma de áudio para quando não há nada no primeiro.")),
        (M, ("Subtitles in sync", 'Lumos corrects their times against those of the video, in the languages you choose. <a href="{root}guides/stremio-subtitles-out-of-sync/">How it works, and when it can\'t</a>.'),
            ("Subtítulos sincronizados", 'Lumos corrige sus tiempos con los del video, en los idiomas que elijas. <a href="{root}guides/stremio-subtitles-out-of-sync/">Cómo funciona y cuándo no puede</a>.'),
            ("Legendas sincronizadas", 'O Lumos corrige os tempos delas com os do vídeo, nos idiomas que você escolher. <a href="{root}guides/stremio-subtitles-out-of-sync/">Como funciona e quando não consegue</a>.')),
        (M, ("Up next", "Three titles like it when a movie or a series ends."),
            ("A continuación", "Tres títulos parecidos cuando termina una película o una serie."),
            ("A seguir", "Três títulos parecidos quando um filme ou uma série termina.")),
    ]),
    (("For everyone at home", "Para todos en casa", "Para todos em casa"), [
        (F, ("Profiles", 'Up to eight, each with its own Continue watching, settings, language, animated picture and PIN. Several can share one Stremio account without mixing. <a href="{root}guides/android-tv-profiles/">More about profiles</a>.'),
            ("Perfiles", 'Hasta ocho, cada uno con su Seguir viendo, sus ajustes, su idioma, su imagen animada y su PIN. Varios pueden compartir una cuenta de Stremio sin mezclarse. <a href="{root}guides/android-tv-profiles/">Más sobre los perfiles</a>.'),
            ("Perfis", 'Até oito, cada um com seu Continuar assistindo, suas configurações, seu idioma, sua imagem animada e seu PIN. Vários podem dividir uma conta do Stremio sem misturar. <a href="{root}guides/android-tv-profiles/">Mais sobre os perfis</a>.')),
        (F, ("Kids' profiles", 'Titles for the age you choose, only the apps you allow, a daily limit and a bedtime. <a href="{root}guides/android-tv-kids-profile/">How they work</a>.'),
            ("Perfiles de niños", 'Títulos para la edad que elijas, solo las apps que permitas, un límite por día y una hora de dormir. <a href="{root}guides/android-tv-kids-profile/">Cómo funcionan</a>.'),
            ("Perfis infantis", 'Títulos para a idade que você escolher, só os apps que você permitir, um limite por dia e uma hora de dormir. <a href="{root}guides/android-tv-kids-profile/">Como funcionam</a>.')),
        (M, ("Two or three accounts in one", "Connect Stremio, Trakt and Simkl together: one Continue watching, without duplicates. In the free version you connect one per profile."),
            ("Dos o tres cuentas en una", "Conecta Stremio, Trakt y Simkl a la vez: un solo Seguir viendo, sin duplicados. En la versión gratis conectas una por perfil."),
            ("Duas ou três contas em uma", "Conecte Stremio, Trakt e Simkl ao mesmo tempo: um só Continuar assistindo, sem duplicatas. Na versão grátis você conecta uma por perfil.")),
    ]),
    (("When nobody is watching", "Cuando nadie mira", "Quando ninguém está assistindo"), [
        (M, ("Lumos Ambient", "A screensaver with the artwork of what you watch, the weather and the time."),
            ("Lumos Ambient", "Un protector de pantalla con las imágenes de lo que ves, el clima y la hora."),
            ("Lumos Ambient", "Um protetor de tela com as imagens do que você assiste, o clima e a hora.")),
        (M, ("Song lyrics", "With music playing and the TV idle, the lyrics fill the screen in time with the song."),
            ("Letras de canciones", "Con música sonando y la TV en reposo, la letra llena la pantalla al ritmo de la canción."),
            ("Letras de músicas", "Com música tocando e a TV parada, a letra enche a tela no tempo da música.")),
        (M, ("Wrapped", "Your year in movies and series, with images to share. It appears in December and January."),
            ("Wrapped", "Tu año en películas y series, con imágenes para compartir. Aparece en diciembre y enero."),
            ("Wrapped", "Seu ano em filmes e séries, com imagens para compartilhar. Aparece em dezembro e janeiro.")),
    ]),
    (("Setting it up", "Para configurarlo", "Para configurar"), [
        (F, ("From your phone", "Scan a code to connect your accounts and add keys, without typing with the remote."),
            ("Desde el teléfono", "Escanea un código para conectar tus cuentas y agregar claves, sin escribir con el control."),
            ("Pelo celular", "Escaneie um código para conectar suas contas e adicionar chaves, sem digitar com o controle.")),
        (F, ("The remote's Home button", 'It opens Lumos, and the TV\'s own launcher stays installed. <a href="{root}guides/android-tv-home-button-launcher/">Why other launchers miss it</a>.'),
            ("El botón de inicio del control", 'Abre Lumos, y el launcher de la TV sigue instalado. <a href="{root}guides/android-tv-home-button-launcher/">Por qué otros launchers no lo logran</a>.'),
            ("O botão Início do controle", 'Abre o Lumos, e o launcher da TV continua instalado. <a href="{root}guides/android-tv-home-button-launcher/">Por que outros launchers não conseguem</a>.')),
        (F, ("Backup and updates", "Save everything to your phone and bring it back. New versions can install with the TV off."),
            ("Copias y actualizaciones", "Guarda todo en tu teléfono y recupéralo. Las versiones nuevas pueden instalarse con la TV apagada."),
            ("Backup e atualizações", "Salve tudo no celular e recupere depois. As versões novas podem se instalar com a TV desligada.")),
    ]),
]


def body(lang, intro, tag="Maxima"):
    """The page's text: the introduction, then each group as a list of names and what they do."""
    c = COLUMNS.index(lang)
    out = [intro]
    for names, items in GROUPS:
        out.append("<h2>%s</h2>\n<dl class=\"feats\">" % names[c])
        for maxima, *texts in items:
            name, text = texts[c]
            out.append("  <div><dt>%s%s</dt><dd>%s</dd></div>" % (name, ' <span class="mx">%s</span>' % tag if maxima else "", text))
        out.append("</dl>")
    return "\n".join(out)
