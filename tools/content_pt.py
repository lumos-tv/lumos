"""Brazilian Portuguese ("você") text of the comparison and guide pages.

Same pages, same order and same HTML structure as content_en.py; only the text changes.
Names the app shows (Continuar assistindo, Pular abertura, Escolher juntos…) follow the
app's own translation table. {root} is the Portuguese home page, {site} the top of the site.
"""
import features
from site_common import ISSUES, UPDATED_ON, collector

LANG = "pt"            # folder: docs/pt/
HTML_LANG = "pt-BR"    # <html lang>, hreflang, JSON-LD inLanguage
NAME = "Português"
UPDATED_TEXT = "dezembro de 2026"
UPDATED_ON_TEXT = {k: "janeiro de 2027" for k in UPDATED_ON}

UI = {
    "home_aria": "Página inicial do Lumos",
    "nav_aria": "Principal",
    "features": "Recursos",
    "compare": "Comparar",
    "guides": "Guias",
    "faq": "Perguntas",
    "download": "Baixar",
    "by": "Pelo desenvolvedor do Lumos · Atualizado em %s",
    "short_answers": "Respostas rápidas",
    "footer_aria": "Rodapé",
    "home": "Início",
    "releases": "Versões",
    "privacy": "Privacidade",
    "lang_aria": "Idioma",
    "owner": "O Lumos foi criado por Lumos e é de sua propriedade.",
    "legal": "O Lumos é um projeto independente. Projectivy Launcher, Plume Launcher, Stremio, Nuvio, Trakt e Simkl pertencem aos seus donos e não têm afiliação com o Lumos. Android TV e Google TV são marcas registradas da Google LLC.",
}

GET = """
<section class="get">
  <h2>Se quiser experimentar o Lumos</h2>
  <p>Na sua TV, abra o app <b>Downloader</b> e digite <b class="code">5170614</b>. Isso baixa o Lumos Setup, que instala o Lumos. O Lumos é grátis, e toda instalação começa com sete dias de tudo liberado. Os <a href="{root}#install">passos de instalação</a> estão na página inicial.</p>
  <p><a class="btn" href="{site}LumosSetup.apk">Baixar o Lumos Setup</a></p>
</section>
"""

CORRECTIONS = (
    '<div class="note"><p>Eu faço o Lumos, então leia com isso em mente. Conferi as informações sobre os outros '
    'launchers em ' + UPDATED_ON_TEXT["compare/"] + '. Se algo aqui estiver errado ou desatualizado, '
    '<a href="' + ISSUES + '">me avise</a> e eu corrijo.</p></div>'
)

PAGES, page = collector()


# --------------------------------------------------------------------------- every feature
page(
    "features/",
    'Tudo o que o Lumos faz: cada recurso, grátis e no Lumos Maxima',
    'Tudo o que o Lumos faz',
    'Todos os recursos do Lumos, a tela inicial sem anúncios para Android TV e Google TV: o que é grátis e o que vem com o Lumos Maxima, explicado ponto por ponto.',
    features.body('pt', """
<p class="lede">Tudo em um só lugar. O que não tem marca é grátis no Lumos, para sempre. O que diz <span class="mx">Maxima</span> vem com o upgrade de pagamento único: US$9,99, para sempre, em até duas TVs. Toda instalação começa com sete dias de tudo.</p>
<p>Filmes, Séries, Descobrir, as suas recomendações e os perfis infantis precisam de uma chave do TMDB, o banco de dados de onde vêm as imagens e as sinopses. É grátis, e a TV mostra um código para adicioná-la pelo celular. Para assistir no Stremio você precisa do seu próprio Stremio com os seus addons: o Lumos não traz nenhum.</p>
"""),
    [('Recursos', None)],
)


# --------------------------------------------------------------------------- compare hub
page(
    "compare/",
    "Lumos comparado com Projectivy, Plume e a tela inicial do Google TV",
    "Lumos comparado com outros launchers para Android TV",
    "Uma comparação honesta do Lumos com o Projectivy Launcher, o Plume Launcher e a tela inicial original do Google TV: preço, anúncios, recomendações, suporte ao Stremio e instalação.",
    """
<p class="lede">Existem vários bons launchers para Android TV e Google TV. Eles são feitos para pessoas diferentes, e o Lumos não é o ideal para todo mundo. Esta página mostra as diferenças para você escolher.</p>
""" + CORRECTIONS + """
<h2>Em resumo</h2>
<ul>
  <li><b>Projectivy Launcher</b> é a escolha se você quer personalizar tudo: papéis de parede, ícones, categorias, entradas HDMI. Está na Play Store e quase tudo é grátis.</li>
  <li><b>Plume Launcher</b> é a escolha se você quer algo minúsculo e de código aberto, com seus apps, o que você estava assistindo e bons papéis de parede. Está na Play Store.</li>
  <li><b>Monet Launcher</b> é para você se quer widgets, seu próprio papel de parede e perfis. É grátis e está na Play Store.</li>
  <li><b>Lumos</b> é para quem quer que a tela inicial gire em torno de filmes e séries: recomendações, uma página para cada título e extras para o Stremio. Tem código fechado. É grátis, com um upgrade de pagamento único para as recomendações e outros extras.</li>
  <li><b>A tela inicial do Google TV</b> continua sendo a opção mais simples se os anúncios não incomodam você ou se você já usa o perfil infantil dele.</li>
</ul>

<h2>Lado a lado</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy</th><th>Plume</th><th>Início do Google TV</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Grátis. Upgrade opcional de US$ 9,99, pagamento único.</td><td>Grátis. Premium opcional de pagamento único.</td><td>Grátis.</td><td>Incluída na TV.</td></tr>
<tr><th>Anúncios na tela inicial</th><td>Nenhum.</td><td>Nenhum.</td><td>Nenhum.</td><td>Sim: títulos patrocinados e promoções.</td></tr>
<tr><th>Onde conseguir</th><td>Um arquivo que você baixa na TV.</td><td>Google Play Store.</td><td>Google Play Store, ou um arquivo que você baixa.</td><td>Já vem instalada.</td></tr>
<tr><th>Código aberto</th><td>Não.</td><td>Não.</td><td>Sim (GPL).</td><td>Não.</td></tr>
<tr><th>Ideia principal</th><td>Filmes e séries primeiro, apps depois.</td><td>Apps primeiro, com muita personalização.</td><td>Seus apps e seu próximo episódio, o mais leve possível.</td><td>As recomendações do Google entre os seus serviços.</td></tr>
<tr><th>Recomendações</th><td>Calculadas na TV a partir do que você assiste.</td><td>Mostra as fileiras que seus apps publicam.</td><td>Nenhuma.</td><td>Da sua conta do Google.</td></tr>
<tr><th>Continuar assistindo</th><td>Do Stremio, do Trakt e do Simkl, além dos apps que compartilham, como Netflix e Disney+, reunidos em uma só fileira.</td><td>Dos apps que publicam no Android TV.</td><td>Dos apps que publicam no Android TV.</td><td>Dos apps que publicam no Android TV.</td></tr>
<tr><th>Stremio</th><td>Pular abertura e resumo, próximo episódio. Reprodução em um toque e legendas sincronizadas com o upgrade.</td><td>Abre como um app.</td><td>Abre como um app e mostra o Continuar assistindo dele.</td><td>Abre como um app.</td></tr>
<tr><th>Personalização</th><td>As fileiras e a ordem delas, apps fixados.</td><td>A maior entre todos os launchers.</td><td>Papéis de parede, ícones e tamanho dos blocos.</td><td>Muito pouca.</td></tr>
<tr><th>Idiomas</th><td>Inglês, espanhol e português do Brasil.</td><td>Muitos.</td><td>Vários.</td><td>Muitos.</td></tr>
</tbody></table></div>

<h2>Saiba mais</h2>
<div class="list">
  <a href="projectivy-launcher/"><b>Lumos vs. Projectivy Launcher</b><span>Personalização contra recomendações</span></a>
  <a href="monet-launcher/"><b>Lumos vs. Monet Launcher</b><span>Widgets e papéis de parede frente a filmes e séries</span></a>
  <a href="plume-launcher/"><b>Lumos vs. Plume Launcher</b><span>Um launcher de 0,6 MB contra um completo</span></a>
  <a href="google-tv-home/"><b>Lumos vs. a tela inicial do Google TV</b><span>O que você ganha e do que abre mão</span></a>
</div>
""",
    [("Comparar", None)],
)

# --------------------------------------------------------------------------- projectivy
page(
    "compare/projectivy-launcher/",
    "Lumos vs. Projectivy Launcher: uma alternativa para filmes e séries",
    "Lumos vs. Projectivy Launcher",
    "O Projectivy Launcher é o launcher mais personalizável para Android TV. O Lumos é feito em torno de recomendações e do Stremio. Veja como eles se diferenciam e quando o Projectivy é a melhor escolha.",
    """
<p class="lede">O Projectivy é o launcher que mais gente recomenda, e com razão. Se você está em dúvida entre os dois, a pergunta é simples: você quer uma tela inicial que dá para moldar em cada detalhe, ou uma que diz o que assistir?</p>
""" + CORRECTIONS + """
<h2>Escolha o Projectivy se</h2>
<ul>
  <li>Você quer instalar pela Play Store e resolver em um minuto.</li>
  <li>Você quer controlar a aparência de tudo: papéis de parede, formato dos ícones, categorias, espaçamento.</li>
  <li>Você quer que a TV ligue direto em um app ou em uma entrada HDMI.</li>
  <li>Você quer usar em um idioma que não seja inglês, espanhol ou português: por enquanto o Lumos tem esses três.</li>
</ul>

<h2>Escolha o Lumos se</h2>
<ul>
  <li>Você quer que a tela inicial sugira coisas com base no que você termina e no que abandona. O Lumos calcula isso na TV, sem nenhuma conta.</li>
  <li>Você usa o Stremio. O Lumos inicia em um toque um stream que combina com sua qualidade e seu idioma, e mostra Pular abertura e Próximo episódio sobre o player do Stremio.</li>
  <li>Você quer uma página completa para cada filme ou série, com avaliações de quatro sites, trailers e resumos de temporada.</li>
  <li>Você quer uma só fileira Continuar assistindo com Stremio, Trakt e Simkl juntos.</li>
</ul>

<figure><img src="{site}assets/v3/home-recs-960.webp" alt="A tela inicial do Lumos com uma fileira Porque você assistiu" width="960" height="540" loading="lazy" /><figcaption>Início do Lumos. A fileira vem do que foi assistido nesta TV.</figcaption></figure>

<h2>Onde eles diferem</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy Launcher</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Grátis, com perfis e pular aberturas. Uma compra única opcional de US$ 9,99 traz as recomendações, o Descobrir e o Instant Play.</td><td>Grátis. Uma compra única opcional desbloqueia opções extras.</td></tr>
<tr><th>Instalação</th><td>Você baixa o Lumos Setup na TV. Ele instala o Lumos.</td><td>Google Play Store.</td></tr>
<tr><th>O que a tela inicial mostra</th><td>Uma visão grande do título em foco, depois fileiras de filmes e séries, depois os apps.</td><td>Seus apps em categorias, mais as fileiras que os apps publicam.</td></tr>
<tr><th>Recomendações</th><td>Próprias, calculadas na TV.</td><td>O que seus apps publicarem no Android TV.</td></tr>
<tr><th>Personalização</th><td>Quais fileiras, a ordem delas, apps fixados.</td><td>Quase tudo.</td></tr>
<tr><th>Entradas HDMI</th><td>Sim, junto dos seus apps.</td><td>Sim.</td></tr>
<tr><th>Idiomas</th><td>Inglês, espanhol e português do Brasil.</td><td>Muitos.</td></tr>
<tr><th>Histórico</th><td>Novo. Ainda na versão 0.9.</td><td>Vários anos, com uma grande base de usuários.</td></tr>
</tbody></table></div>

<h2>O botão Início</h2>
<p>Nenhum dos dois launchers consegue substituir de verdade o do sistema, porque o Google TV não deixa você escolher um app de início padrão. Os dois usam um serviço de acessibilidade que percebe a tecla Início e abre o launcher.</p>
<p>A diferença está em como você chega lá. O Projectivy vem da Play Store, então o Android deixa você ativar o serviço dele. O Lumos vem de um arquivo baixado, e o Android 13 e os mais novos bloqueiam a chave de acessibilidade para apps instalados assim. O Lumos Setup existe para contornar isso: ele instala o Lumos do jeito que uma loja faz. Há um <a href="{root}guides/android-tv-home-button-launcher/">guia separado</a> sobre esse problema.</p>

<h2>Posso ficar com os dois?</h2>
<p>Sim. São apps comuns e os dois podem ficar instalados. Só um deve cuidar do botão Início por vez, então ative o serviço de acessibilidade do que você preferir.</p>
""",
    [("Comparar", "compare/"), ("Projectivy Launcher", None)],
    faq=[
        ("O Lumos é uma alternativa ao Projectivy?", "Sim, mas com outro foco. O Projectivy é feito em torno de apps e personalização. O Lumos é feito em torno de filmes e séries: recomendações calculadas na TV, páginas de títulos e extras para o Stremio."),
        ("O Projectivy é grátis?", "Quase todo o Projectivy Launcher é grátis. Uma compra única opcional desbloqueia opções extras. O Lumos funciona do mesmo jeito: é grátis, com um upgrade opcional de pagamento único de US$ 9,99."),
        ("Posso instalar o Lumos e o Projectivy ao mesmo tempo?", "Sim. Os dois são apps comuns. Ative o serviço de acessibilidade só para o que deve abrir com o botão Início."),
    ],
)

# --------------------------------------------------------------------------- monet
page(
    "compare/monet-launcher/",
    "Lumos vs. Monet Launcher: dois launchers com perfis para Android TV",
    "Lumos vs. Monet Launcher",
    "Monet e Lumos são launchers grátis para Android TV, com perfis e uma tela inicial cheia de cor. O Monet gira em torno de widgets e papéis de parede; o Lumos, de filmes, séries e Stremio.",
    """
<p class="lede">O Monet e o Lumos se parecem mais entre si do que a maioria dos launchers: os dois são grátis, têm perfis e tiram as cores do que está na tela. A diferença é o que a preenche. No Monet, seu papel de parede, seus widgets e seus apps. No Lumos, o que assistir.</p>
<div class="note"><p>Quem faz o Lumos sou eu. O que se diz aqui do Monet vem da <a href="https://github.com/Klevico/Monet-Launcher">página do projeto</a> e das análises do <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">AVPasión</a> e da <a href="https://www.pcworld.com/article/3197435/cant-stand-google-tv-make-it-look-like-roku-instead.html">PCWorld</a>, lidas em janeiro de 2027.</p></div>

<h2>Escolha o Monet se</h2>
<ul>
  <li>Você quer widgets na tela inicial: relógio, clima, o que está tocando, a rede.</li>
  <li>Você quer seu próprio papel de parede, uma foto ou um vídeo, e a tela toda nas cores dele.</li>
  <li>Você quer organizar seus apps: pastas, uma barra de favoritos, pacotes de ícones, uma imagem sua para cada um.</li>
  <li>Você quer instalar pela Play Store.</li>
</ul>

<h2>Escolha o Lumos se</h2>
<ul>
  <li>Você quer que a tela inicial mostre filmes e séries, com uma página completa para cada um: trailer, elenco, avaliações e episódios.</li>
  <li>Você usa o Stremio. O Lumos mostra Pular abertura e Próximo episódio sobre o player dele, e mantém seu Continuar assistindo na tela inicial.</li>
  <li>Você quer que cada pessoa tenha o próprio histórico, não só o próprio layout.</li>
  <li>Há crianças em casa. O perfil delas mostra só títulos para a idade, abre só os apps que você permite, e tem limite diário e hora de dormir.</li>
</ul>

<figure><img src="{site}assets/v3/home-recs-960.webp" alt="A tela inicial do Lumos com uma fileira Porque você assistiu" width="960" height="540" loading="lazy" /><figcaption>Início do Lumos. A fileira vem do que foi assistido nesta TV.</figcaption></figure>

<h2>Onde eles diferem</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Monet Launcher</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Grátis, com perfis e pular aberturas. Uma compra única opcional de US$ 9,99 traz as recomendações, o Descobrir e o Instant Play.</td><td>Grátis. Uma compra única opcional desbloqueia mais personalização.</td></tr>
<tr><th>Instalação</th><td>Você baixa o Lumos Setup na TV. Ele instala o Lumos.</td><td>Google Play Store, ou um APK pelo GitHub.</td></tr>
<tr><th>O que a tela inicial mostra</th><td>Uma visão grande do título em foco, depois fileiras de filmes e séries, depois os apps.</td><td>Seu papel de parede, widgets, uma barra de favoritos, e fileiras de apps, Continuar assistindo, TV ao vivo e entradas.</td></tr>
<tr><th>Widgets</th><td>Relógio, clima e o que está tocando, na barra de cima.</td><td>Sim, vários.</td></tr>
<tr><th>Perfis</th><td>Até oito, cada um com seu histórico, suas contas, seu idioma e seu PIN. Os infantis vão por idade.</td><td>Até quatro, cada um com seu layout e seu fundo. Dá para bloquear apps com um PIN.</td></tr>
<tr><th>Papéis de parede</th><td>A imagem do título em que você está. Não dá para usar um seu.</td><td>Suas fotos e vídeos, os que já vêm nele e vistas aéreas.</td></tr>
<tr><th>Entradas HDMI</th><td>Sim, junto dos seus apps.</td><td>Sim.</td></tr>
<tr><th>Código</th><td>Fechado.</td><td>Fechado.</td></tr>
</tbody></table></div>

<h2>O botão Início</h2>
<p>Os dois usam um serviço de acessibilidade para perceber a tecla Início e abrir. Com o Monet pela Play Store, o Android deixa você ativar isso na hora. O Lumos vem de um arquivo baixado, então no Android 13 e nos mais novos precisa do Lumos Setup, que o instala do jeito que uma loja faz. Há um <a href="{root}guides/android-tv-home-button-launcher/">guia separado</a> sobre isso.</p>
""",
    [("Comparar", "compare/"), ("Monet Launcher", None)],
    faq=[
        ("O Monet Launcher é grátis?", "Sim, com uma compra única opcional para ter mais personalização. O Lumos também é grátis, com um upgrade opcional de pagamento único de US$ 9,99."),
        ("Qual tem perfis melhores, o Monet ou o Lumos?", "Depende do que você quer separar. No Monet cada perfil tem seu layout e seu fundo. No Lumos cada um tem também seu histórico e suas contas, e há perfis infantis por idade."),
        ("Posso instalar o Lumos e o Monet ao mesmo tempo?", "Sim. Os dois são apps comuns. Ative o serviço de acessibilidade só para o que deve abrir com o botão Início."),
    ],
)

# --------------------------------------------------------------------------- plume
page(
    "compare/plume-launcher/",
    "Lumos vs. Plume Launcher: um launcher pequeno ou um completo",
    "Lumos vs. Plume Launcher",
    "O Plume é um launcher de código aberto de 0,6 MB com seus apps e o Continuar assistindo. O Lumos acrescenta recomendações, páginas de títulos e extras para o Stremio.",
    """
<p class="lede">O Plume e o Lumos partem da mesma reclamação: a tela inicial do Google TV está cheia de coisas que você não pediu. Eles respondem de jeitos opostos. O Plume tira quase tudo. O Lumos troca por um catálogo próprio.</p>
""" + CORRECTIONS + """
<h2>Escolha o Plume se</h2>
<ul>
  <li>Você quer o launcher mais leve que existe. O Plume tem cerca de 0,6 MB.</li>
  <li>Você quer instalar pela Play Store.</li>
  <li>Você faz questão de código aberto. O Plume é GPL e está no GitHub. O Lumos tem código fechado.</li>
  <li>Você só quer seus apps e uma fileira Continuar assistindo, e já sabe o que vai assistir.</li>
  <li>Você quer tudo grátis, sem nada para desbloquear.</li>
  <li>Você quer protetores de tela com vídeos aéreos.</li>
</ul>

<h2>Escolha o Lumos se</h2>
<ul>
  <li>Muitas vezes você não sabe o que assistir. O Lumos recomenda títulos e tem uma tela Descobrir com climas e filtros.</li>
  <li>Você quer apertar Assistir na tela inicial e ver o Stremio iniciar o stream certo, e depois pular a abertura.</li>
  <li>Você quer ler sobre um título antes de começar: avaliações, elenco, trailer, onde está disponível.</li>
</ul>

<figure><img src="{site}assets/v3/discover-960.webp" alt="A tela Descobrir do Lumos com o clima Aconchegante escolhido e uma porcentagem de relevância" width="960" height="540" loading="lazy" /><figcaption>O Descobrir no Lumos. O Plume não tem nada parecido, de propósito.</figcaption></figure>

<h2>Onde eles diferem</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Plume Launcher</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Grátis. Upgrade opcional de US$ 9,99, pagamento único.</td><td>Grátis.</td></tr>
<tr><th>Código-fonte</th><td>Fechado.</td><td>Aberto (GPL).</td></tr>
<tr><th>Tamanho</th><td>Cerca de 12 MB.</td><td>Cerca de 0,6 MB.</td></tr>
<tr><th>Onde conseguir</th><td>Um arquivo que você baixa na TV.</td><td>Google Play Store, ou um arquivo que você baixa.</td></tr>
<tr><th>Tela inicial</th><td>A arte do título em foco, fileiras de filmes e séries, apps.</td><td>Seus apps e o Continuar assistindo, sobre um papel de parede.</td></tr>
<tr><th>Continuar assistindo</th><td>Lido das suas contas do Stremio, do Trakt e do Simkl, e dos apps que compartilham com a TV, como Netflix e Disney+.</td><td>Lido da lista Watch Next do próprio Android TV e das fileiras de apps como Stremio e Nuvio.</td></tr>
<tr><th>Entradas HDMI</th><td>Sim, ao lado dos seus apps.</td><td>Sim, pela barra de cima.</td></tr>
<tr><th>Recomendações e busca</th><td>Sim, as duas próprias.</td><td>Não.</td></tr>
<tr><th>Uso de rede</th><td>Baixa imagens e avaliações, e fala com os serviços que você conecta.</td><td>Só para o que você ativa, como os papéis de parede online.</td></tr>
<tr><th>Botão Início no Android 13+</th><td>O Lumos Setup resolve. Não precisa de computador.</td><td>Pela Play Store, você ativa e funciona. O arquivo baixado precisa de mais uma permissão.</td></tr>
<tr><th>Idiomas</th><td>Inglês, espanhol e português do Brasil.</td><td>Vários, incluindo espanhol.</td></tr>
</tbody></table></div>

<h2>Sobre memória e velocidade</h2>
<p>O Plume sempre vai usar menos memória que o Lumos. Ele desenha alguns ícones, e o Lumos desenha imagens e reproduz trailers. Em uma TV que já sofre com o próprio launcher, o Plume é a escolha mais segura.</p>
<p>Mesmo assim, dá para usar o Lumos em aparelhos modestos. Testo cada versão em uma TV TCL com 2,4 GB de memória.</p>
""",
    [("Comparar", "compare/"), ("Plume Launcher", None)],
    faq=[
        ("O Plume Launcher é de código aberto?", "Sim. O Plume Launcher é distribuído sob a GPL e o código está no GitHub. O Lumos tem código fechado."),
        ("Qual é mais leve, o Plume ou o Lumos?", "O Plume. Ele tem cerca de 0,6 MB e desenha muito pouco. O Lumos tem cerca de 12 MB e mostra imagens, trailers e recomendações."),
        ("O Plume mostra o Continuar assistindo do Stremio?", "Sim, pela lista Watch Next do Android TV e pelas fileiras que o Stremio publica. O Lumos lê da sua conta do Stremio e também pode iniciar o stream e mostrar Pular abertura."),
    ],
)

# --------------------------------------------------------------------------- stock
page(
    "compare/google-tv-home/",
    "Lumos vs. a tela inicial do Google TV: o que você ganha e o que perde",
    "Lumos vs. a tela inicial do Google TV",
    "O que muda quando você troca a tela inicial original do Google TV pelo Lumos: sem anúncios, com recomendações locais e perfis com histórico próprio, mas sem a aba Ao vivo. O launcher original continua instalado.",
    """
<p class="lede">A tela inicial do Google TV funciona, e para muita gente está ótima. Os motivos mais comuns para trocar são o banner patrocinado no topo, as fileiras que não dá para remover e a sensação de que ela fica mais lenta a cada atualização.</p>

<h2>O que você ganha</h2>
<ul>
  <li><b>Sem anúncios.</b> O Lumos não tem títulos patrocinados e ninguém pode comprar um lugar na sua tela.</li>
  <li><b>Recomendações que ficam na TV.</b> As do Google vêm da sua conta do Google. O Lumos calcula as dele com o que você assiste nesta TV e não envia nada.</li>
  <li><b>Fileiras que você controla.</b> Você escolhe quais fileiras existem e em que ordem.</li>
  <li><b>Perfis sem contas do Google.</b> Até oito, cada um com seu histórico e suas configurações, e <a href="{root}guides/android-tv-kids-profile/">perfis infantis</a> com um limite por dia.</li>
  <li><b>Stremio como fonte de primeira classe.</b> O Google TV trata o Stremio como só mais um app.</li>
</ul>

<h2>Do que você abre mão</h2>
<p>Tenha certeza de que isso não faz falta antes de trocar.</p>
<ul>
  <li><b>O que vai com a sua conta do Google.</b> O perfil infantil do Google usa a conta como cadeado e aparece no Family Link. O do Lumos fica nesta TV.</li>
  <li><b>A aba Ao vivo e os canais grátis.</b> O Lumos não mostra TV ao vivo.</li>
  <li><b>Sua lista de interesses do Google</b> na tela inicial. O Lumos usa as listas do Stremio, do Trakt ou do Simkl.</li>
  <li><b>Recomendações dentro dos serviços pagos.</b> O Google sabe mais sobre o que a Netflix ou o Disney+ estão promovendo. O Lumos mostra as novidades nos seus serviços e abre os títulos nos apps deles, mas as recomendações dele vêm do seu histórico.</li>
  <li><b>Suporte.</b> A tela inicial original é mantida pelo Google. O Lumos é mantido por uma pessoa só.</li>
</ul>

<figure><img src="{site}assets/v3/details-960.webp" alt="A página de um título no Lumos com avaliações, temporadas e elenco" width="960" height="540" loading="lazy" /><figcaption>A página de um título no Lumos.</figcaption></figure>

<h2>Nada é removido</h2>
<p>O Lumos não apaga nem desativa a tela inicial do Google TV. Ele é instalado ao lado dela, e o botão Início abre o Lumos enquanto o serviço de acessibilidade dele está ativado. Desative o serviço, ou desinstale o Lumos, e a TV volta a se comportar como antes.</p>
<p>Alguns guias mandam desativar o launcher do Google com adb. Eu não faria isso. Em algumas TVs, partes das Configurações e a busca por voz dependem dele, e uma atualização do sistema pode deixar você sem nenhuma tela inicial.</p>

<h2>Se você só quer menos anúncios</h2>
<p>Talvez você nem precise de um launcher. O Google TV tem um modo Somente apps que remove a maioria das recomendações. O guia sobre <a href="{root}guides/remove-google-tv-ads/">como remover os anúncios da tela inicial do Google TV</a> explica, com o que você perde.</p>
""",
    [("Comparar", "compare/"), ("Tela inicial do Google TV", None)],
    faq=[
        ("O Lumos apaga o launcher do Google TV?", "Não. A tela inicial original continua instalada e intacta. Para voltar, desative o serviço de acessibilidade do Lumos ou desinstale o Lumos."),
        ("O Lumos tem perfis infantis?", "Sim, na versão grátis. O perfil de uma criança mostra títulos para a idade que você escolher, abre só os apps que você permitir e pode ter um limite por dia, uma hora de dormir e um PIN."),
    ],
)

# --------------------------------------------------------------------------- guides hub
page(
    "guides/",
    "Guias sobre as telas iniciais do Android TV e do Google TV",
    "Guias",
    "Guias práticos sobre as telas iniciais do Android TV e do Google TV: remover anúncios, fazer o botão Início abrir outro launcher, perfis para a família e as crianças, entradas HDMI e o Stremio.",
    """
<p class="lede">Anotações sobre problemas que encontrei enquanto fazia um launcher. A maioria vale para qualquer launcher, não só para o Lumos.</p>
<div class="list">
  <a href="remove-google-tv-ads/"><b>Como remover os anúncios da tela inicial do Google TV</b><span>O modo Somente apps, ou um launcher diferente</span></a>
  <a href="android-tv-home-button-launcher/"><b>Por que o botão Início ignora seu novo launcher</b><span>As configurações restritas no Android 13 e nos mais novos, e três jeitos de contornar</span></a>
  <a href="stremio-android-tv-home-screen/"><b>Stremio na tela inicial da sua TV</b><span>Continuar assistindo, pular abertura e, com a versão paga, reprodução em um toque</span></a>
  <a href="skip-intro-stremio-android-tv/"><b>Como pular aberturas no Stremio na sua TV</b><span>O botão do Stremio, ou um grátis em quatro passos</span></a>
  <a href="stremio-subtitles-out-of-sync/"><b>Legendas fora de sincronia no Stremio</b><span>Por que acontece e quatro jeitos de resolver</span></a>
  <a href="android-tv-kids-profile/"><b>Um perfil infantil com limite de tempo no Android TV</b><span>O que vem no Google TV e o do Lumos</span></a>
  <a href="android-tv-profiles/"><b>Um perfil para cada pessoa na mesma TV</b><span>Histórico separado, mesmo com uma só conta do Stremio</span></a>
  <a href="hdmi-inputs-android-tv-home-screen/"><b>As entradas HDMI na tela inicial da TV</b><span>Abra o console como mais um app</span></a>
  <a href="best-android-tv-launchers/"><b>Os melhores launchers para Android TV</b><span>Nove comparados, e para quem é cada um</span></a>
</div>
<h2>Comparações</h2>
<div class="list">
  <a href="{root}compare/"><b>Lumos comparado com outros launchers</b><span>Projectivy, Plume e a tela inicial do Google TV, lado a lado</span></a>
</div>
""",
    [("Guias", None)],
    kind="CollectionPage",
)

# --------------------------------------------------------------------------- remove ads
page(
    "guides/remove-google-tv-ads/",
    "Como remover os anúncios da tela inicial do Google TV",
    "Como remover os anúncios da tela inicial do Google TV",
    "Dois jeitos de tirar os anúncios e as fileiras patrocinadas do Google TV: o modo Somente apps, ou outro launcher. O que você perde com cada um.",
    """
<p class="lede">Não dá para desligar os anúncios da tela inicial do Google TV com uma única configuração. Existem duas opções de verdade. Uma já vem na TV e leva um minuto. A outra é usar uma tela inicial diferente.</p>

<h2>Opção 1: modo Somente apps</h2>
<p>É uma configuração do próprio Google. Ela oculta as fileiras de recomendações e deixa seus apps.</p>
<ol>
  <li>Abra as <b>Configurações</b> na TV.</li>
  <li>Vá em <b>Contas e login</b> e selecione sua conta.</li>
  <li>Ative o <b>Modo Somente apps</b> e confirme.</li>
</ol>
<p>O que você perde:</p>
<ul>
  <li>As recomendações do Google e a fileira Continuar assistindo.</li>
  <li>Sua lista de interesses, e os filmes que você comprou no Google, na tela inicial.</li>
  <li>Os resultados de busca por voz do Google Assistente.</li>
</ul>
<p>A tela inicial fica com um banner em destaque e uma fileira de apps. Em algumas TVs o banner continua mostrando títulos promovidos, então isso reduz os anúncios e nem sempre acaba com eles.</p>

<h3>No Android TV mais antigo (não Google TV)</h3>
<p>Vá em <b>Configurações › Preferências do dispositivo › Tela inicial</b>. Ali você pode desativar as prévias de vídeo e áudio e remover os canais dos apps que não usa. A fileira patrocinada do topo normalmente continua.</p>

<h2>Opção 2: um launcher diferente</h2>
<p>Um launcher é um app que desenha a própria tela inicial. Os anúncios pertencem à tela inicial do Google, então eles não aparecem em outra. Seus apps, suas contas e suas configurações continuam iguais.</p>
<p>Três que valem uma olhada:</p>
<ul>
  <li><b>Projectivy Launcher.</b> Está na Play Store, é quase todo grátis e muito personalizável. Uma boa escolha para começar.</li>
  <li><b>Plume Launcher.</b> Na Play Store, de código aberto e com cerca de 0,6 MB. Mostra seus apps e o que você estava assistindo.</li>
  <li><b>Lumos.</b> O que eu faço. Mostra recomendações calculadas na TV e tem extras para o Stremio. É grátis, com um upgrade opcional de pagamento único.</li>
</ul>
<p>A <a href="{root}compare/">página de comparação</a> coloca os três lado a lado.</p>

<h3>O porém: o botão Início</h3>
<p>O Google TV não tem uma configuração de app de início padrão. Um launcher só abre com o botão Início por meio de um serviço de acessibilidade, e no Android 13 e nos mais novos essa chave pode ficar bloqueada para apps que você instalou por um arquivo. Se o seu launcher continua perdendo para o do Google quando você aperta Início, leia <a href="{root}guides/android-tv-home-button-launcher/">por que o botão Início ignora seu novo launcher</a>.</p>

<h2>O que eu não faria</h2>
<p>Alguns guias sugerem desativar o pacote do launcher do Google com adb. Funciona até parar de funcionar. Em algumas TVs, partes das Configurações e a busca por voz param de funcionar, e depois de uma atualização do sistema você pode acabar com uma tela preta onde ficava a tela inicial. Um launcher que fica por cima é mais seguro, porque você sempre pode voltar.</p>
<p>Bloquear servidores de anúncios no roteador ajuda com os anúncios dentro de alguns apps. Faz pouca diferença na tela inicial, porque os títulos promovidos vêm dos mesmos servidores que o resto do conteúdo.</p>
""",
    [("Guias", "guides/"), ("Remover os anúncios do Google TV", None)],
    faq=[
        ("Dá para desativar os anúncios no Google TV?", "Não totalmente com uma configuração. O modo Somente apps (Configurações, Contas e login, sua conta) remove as fileiras de recomendações, mas um banner em destaque pode continuar. Um launcher diferente como Projectivy, Plume ou Lumos não tem nenhum anúncio do Google."),
        ("O que você perde no modo Somente apps do Google TV?", "As recomendações do Google, a fileira Continuar assistindo, sua lista de interesses e os filmes comprados na tela inicial, e os resultados de busca por voz do Assistente."),
        ("É seguro desativar o launcher do Google TV com adb?", "É arriscado. Em algumas TVs, partes das Configurações e a busca por voz dependem dele, e uma atualização do sistema pode deixar a TV sem tela inicial. Usar outro launcher por cima é mais seguro."),
    ],
)

# --------------------------------------------------------------------------- home button
page(
    "guides/android-tv-home-button-launcher/",
    "O botão Início não abre seu launcher no Android TV: como resolver",
    "Por que o botão Início ignora seu novo launcher",
    "O Android 13 bloqueia a chave de que um launcher instalado por um arquivo precisa (configurações restritas). Três soluções, com e sem computador.",
    """
<p class="lede">Você instalou um launcher no seu Google TV, abriu, gostou e apertou Início. A tela inicial do Google voltou. Esse é o problema mais comum com launchers nas TVs mais novas, e ele tem uma causa específica.</p>

<h2>Por que acontece</h2>
<p>Os celulares deixam você escolher um app de início padrão. A maioria dos aparelhos com Android TV e Google TV não deixa. Por isso os launchers usam um atalho: um <b>serviço de acessibilidade</b> que percebe quando você aperta Início e abre o launcher no lugar.</p>
<p>Desde o Android 13, o sistema bloqueia essa chave para apps instalados por um arquivo baixado. Quando você tenta ativar o serviço, ele aparece esmaecido, ou você vê <b>Configuração restrita: para sua segurança, essa configuração está indisponível no momento</b>. O Google criou isso para barrar malware em celulares. Em uma TV, o que ele mais barra são launchers.</p>
<p>Os apps instalados pela Play Store não têm essa restrição. É por isso que um launcher da Play Store funciona de primeira e um instalado por arquivo não.</p>

<h2>Solução 1: permitir configurações restritas</h2>
<ol>
  <li>Tente ativar uma vez o serviço de acessibilidade do launcher, para o aviso aparecer. O Android só oferece o passo seguinte depois disso.</li>
  <li>Abra <b>Configurações › Apps</b>, escolha o launcher e procure <b>Permitir configurações restritas</b>. Nos celulares fica no menu de três pontos, no canto superior direito.</li>
  <li>Volte para <b>Acessibilidade</b> e ative o serviço.</li>
</ol>
<p>Muitas TVs nem mostram essa opção, porque a versão das Configurações para TV não tem menu de três pontos. Se você não encontrar, use uma das duas soluções seguintes.</p>

<h2>Solução 2: um comando adb</h2>
<p>Se você tem um computador com adb, e as opções do desenvolvedor e a depuração de rede estão ativadas, execute isto com o nome do pacote do launcher:</p>
<p><code>adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow</code></p>
<p>Para o Lumos, o nome do pacote é <code>dev.lumos.launcher</code>. Depois disso, a chave de acessibilidade funciona normalmente. Isso vale para o Android 13 e o 14. É preciso executar de novo se você desinstalar e reinstalar o app.</p>

<h2>Solução 3: instalar do jeito que uma loja faz</h2>
<p>A restrição depende de <i>como</i> o app foi instalado. Um app que chega por uma sessão de instalação de verdade, que é o que as lojas de apps usam, não fica restrito.</p>
<p>É isso que o <b>Lumos Setup</b> faz. É um app pequeno cuja única tarefa é baixar o Lumos e instalar desse jeito, para o botão Início funcionar sem computador e sem menu escondido. Ele não faz nada em segundo plano e você pode desinstalar depois.</p>

<h2>Funcionou e depois parou</h2>
<p>Se o botão Início abriu seu launcher por um tempo e depois voltou para o do Google, o serviço de acessibilidade provavelmente foi interrompido. Confira o seguinte:</p>
<ul>
  <li><b>Depois de reiniciar ou de atualizar o app.</b> Algumas marcas, a TCL entre elas, impedem os apps de iniciarem sozinhos, então o serviço nunca volta. Procure nas configurações de apps da TV uma permissão de <b>início automático</b> e libere para o launcher.</li>
  <li><b>Depois de uma atualização do sistema.</b> Uma atualização do Google TV pode redefinir os serviços de acessibilidade. Ative de novo.</li>
</ul>

<h2>O serviço de acessibilidade é seguro?</h2>
<p>É justo perguntar, porque serviços de acessibilidade podem ser poderosos. Um launcher precisa de muito pouco: saber que Início foi apertado e qual app está na frente. Confira o que o launcher que você usa declara. O serviço do Lumos não consegue ler o que está na tela e nunca vê o texto que você digita. Os detalhes estão na <a href="https://github.com/lumos-tv/lumos/blob/main/PRIVACY.md">política de privacidade</a>.</p>
""",
    [("Guias", "guides/"), ("O botão Início e os launchers", None)],
    faq=[
        ("Por que o botão Início continua abrindo o Google TV depois que instalo um launcher?", "O Google TV não tem uma configuração de app de início padrão. Os launchers usam um serviço de acessibilidade para capturar a tecla Início, e no Android 13 e nos mais novos essa chave fica bloqueada para apps instalados por um arquivo até você permitir configurações restritas."),
        ("Como permito configurações restritas no Android TV?", "Tente ativar uma vez o serviço de acessibilidade, depois abra Configurações, Apps, o launcher, e escolha Permitir configurações restritas. Se a sua TV não mostrar a opção, execute: adb shell appops set PACKAGE_NAME ACCESS_RESTRICTED_SETTINGS allow."),
        ("Por que um launcher da Play Store funciona e um instalado por arquivo não?", "A regra das configurações restritas só vale para apps instalados por um arquivo baixado. Apps instalados por uma loja, ou por um instalador que usa o mesmo método, como o Lumos Setup, não ficam restritos."),
    ],
)

# --------------------------------------------------------------------------- stremio
page(
    "guides/stremio-android-tv-home-screen/",
    "Stremio na tela inicial da sua TV, com Continuar assistindo",
    "Stremio na tela inicial da sua TV",
    "Coloque o Continuar assistindo do Stremio na tela inicial do Android TV ou Google TV e pule aberturas. Como funciona com o Lumos e onde ele deixa a desejar.",
    """
<p class="lede">Há dois jeitos de ver o Continuar assistindo do Stremio na tela inicial da TV: com um launcher que lê a lista que o Android TV guarda para todos os apps, ou com um que lê sua conta do Stremio. O Lumos, que eu faço, usa o segundo. Aqui você vê como os dois funcionam, e como chegar ao seu episódio em menos passos.</p>

<h2>Continuar assistindo na tela inicial</h2>
<p>A diferença é de onde vem a lista.</p>
<ul>
  <li><b>Pelo Android TV.</b> Os apps podem publicar o que você estava assistindo em uma lista do sistema chamada Watch Next. Um launcher que lê essa lista, como o Plume ou a tela inicial do Google TV, mostra o que o app tiver publicado.</li>
  <li><b>Pela sua conta do Stremio.</b> O Lumos entra no Stremio com um código pelo celular e lê sua biblioteca diretamente. Aí ele mostra o mesmo Continuar assistindo que você vê dentro do Stremio, com o progresso, em qualquer TV em que você tenha entrado.</li>
</ul>
<p>Se você também usa o Trakt ou o Simkl, o Lumos reúne os três em uma só fileira e remove as duplicatas. Conectar mais de uma conta faz parte do upgrade pago.</p>

<h2>Reprodução em um toque</h2>
<p>O Stremio pede que você escolha um stream toda vez. O Lumos tem um recurso chamado Instant Play que escolhe por você. Você define uma vez a qualidade e o idioma que prefere. Quando você aperta Assistir, o Lumos pede streams aos seus addons do Stremio, escolhe o mais compatível e entrega ao player do Stremio.</p>
<p>Se as legendas estiverem adiantadas ou atrasadas com esse stream, o Lumos também corrige. O guia sobre <a href="{root}guides/stremio-subtitles-out-of-sync/">legendas fora de sincronia</a> explica como, e quando ele não consegue.</p>
<p>Ele só usa os addons que você já tem no Stremio. O Lumos não fornece streams nem addons próprios. Se preferir escolher, há uma configuração que faz Assistir sempre abrir a lista de streams.</p>

<figure><img src="{site}assets/v3/home-continue-960.webp" alt="Início do Lumos com uma série em foco e uma fileira Continuar assistindo" width="960" height="540" loading="lazy" /><figcaption>Continuar assistindo no Início do Lumos, lido da biblioteca do Stremio.</figcaption></figure>

<h2>Pular abertura, pular resumo e próximo episódio</h2>
<p>Enquanto o Stremio reproduz, o Lumos mostra um pequeno botão Pular sobre o player no momento certo. Funciona assim:</p>
<ul>
  <li>As marcações de tempo vêm de bancos de dados da comunidade com os tempos de aberturas e resumos (TheIntroDB, IntroDB e SkipDB). O Lumos envia a eles apenas os identificadores do título e do episódio e a duração do vídeo.</li>
  <li>O Lumos lê a posição da reprodução pelos controles de mídia do Android. É por isso que ele pede acesso a notificações.</li>
  <li>Quando você aperta Pular, ele avança o player do Stremio até o fim da abertura.</li>
</ul>
<p>O limite é a cobertura. Em janeiro de 2027 procurei 86 episódios de séries populares, e 75 tinham os tempos da abertura. Quando não há marcação de tempo, nenhum botão aparece.</p>

<p>Esta parte é grátis. O Stremio também tem um botão próprio de pular, para quem paga o plano Supporter. O guia para <a href="{root}guides/skip-intro-stremio-android-tv/">pular aberturas no Stremio</a> tem os passos.</p>

<h2>Stremio Origin e Nuvio</h2>
<p>O Lumos também funciona com os dois clientes alternativos, com diferenças.</p>
<ul>
  <li><b>Stremio Origin.</b> Assistir abre o título direto no Origin. Ele retoma o stream que você tinha, ou inicia o melhor se você ativou "Play the best stream automatically" no Origin. Use <b>Conectar o Stremio Origin</b> nas Configurações do Lumos e o botão de pular aparece também sobre o que você inicia pelo Lumos. Desative Profiles › Ask at start no Origin, ou toda abertura vai parar no seletor de perfis.</li>
  <li><b>Nuvio.</b> Assistir abre o filme ou o episódio exato. Com a reprodução automática de streams ativada no Nuvio, vai direto ao vídeo, e sem ela você vê a lista de streams do Nuvio. Conecte o Trakt nos dois para manter seu histórico sincronizado.</li>
</ul>

<h2>O que o Lumos não faz</h2>
<ul>
  <li>Ele não é um cliente do Stremio. Você ainda precisa ter o Stremio, o Origin ou o Nuvio instalado para assistir a qualquer coisa.</li>
  <li>Ele não vem com addons nem conteúdo.</li>
  <li>O Instant Play faz parte do upgrade pago e está incluído no teste de sete dias. Pular aberturas, resumos e créditos é grátis.</li>
</ul>
""",
    [("Guias", "guides/"), ("Stremio na tela inicial", None)],
    faq=[
        ("Como coloco o Continuar assistindo do Stremio na tela inicial do Google TV?", "Use um launcher que mostre. Launchers como o Plume leem a lista Watch Next do Android TV. O Lumos entra na sua conta do Stremio e mostra diretamente o Continuar assistindo da sua biblioteca, reunido com o Trakt e o Simkl se você usa esses serviços."),
        ("Dá para pular aberturas no Stremio no Android TV?", "Sim. O Stremio tem o seu próprio Pular abertura para quem paga o plano Supporter. O Lumos adiciona um grátis nos episódios cobertos por bancos de dados da comunidade: mostra um botão Pular sobre o player do Stremio e avança até depois da abertura. Funciona também sobre o Stremio Origin e o Nuvio."),
        ("O Lumos fornece streams ou addons?", "Não. O Lumos usa os addons já instalados na sua conta do Stremio e reproduz pelo Stremio, pelo Stremio Origin ou pelo Nuvio."),
    ],
)

# --------------------------------------------------------------------------- skip intro
page(
    "guides/skip-intro-stremio-android-tv/",
    "Como pular aberturas no Stremio no Android TV e Google TV",
    "Como pular aberturas no Stremio na sua TV",
    "Dois jeitos de ter o botão Pular abertura no Stremio na TV: o do Stremio, para quem paga o plano, ou o Lumos, grátis. Como configurar e quantos episódios ele cobre.",
    """
<p class="lede">Há dois jeitos de pular as aberturas no Stremio na TV. O Stremio tem um botão próprio para quem paga o plano Supporter. O Lumos, a tela inicial que eu faço, adiciona um grátis sobre o player do Stremio, sem um teste que acaba.</p>

<h2>O botão do Stremio</h2>
<p>O Stremio lançou o <a href="https://blog.stremio.com/stremio-supporters-a-way-to-sustain-our-development/">plano Supporter</a> em junho de 2026, e Pular abertura é um dos recursos dele. O Stremio os chama de experimentais e diz que este funciona em todos os seus apps. Se você já apoia o Stremio, teste esse primeiro. Sem o plano, você fica apertando Direita até a música acabar.</p>

<h2>O botão grátis do Lumos</h2>
<ol>
  <li>Instale o Lumos na TV: abra o app <b>Downloader</b>, digite <b class="code">5170614</b> e aperte <b>Instalar o Lumos</b> no Lumos Setup.</li>
  <li>Ative o <b>botão Início</b> quando o Lumos pedir. A mesma permissão do Android deixa ele desenhar o botão de pular sobre o player.</li>
  <li>Permita o <b>Acesso a notificações</b>. O Android só informa a posição da reprodução a apps com essa permissão. O Lumos a usa para saber em que segundo do episódio você está, não para ler suas notificações.</li>
  <li>Assista a um episódio no Stremio. Quando a abertura começa, o botão <b>Pular abertura</b> aparece sobre o vídeo. Aperte OK para pular na hora, ou espere cinco segundos e o Lumos pula por você. Aperte Voltar para ver a abertura.</li>
</ol>
<figure><img src="{site}assets/v3/skip-intro-960.webp" alt="O botão Pular abertura sobre um episódio, com um anel que conta cinco segundos" width="960" height="540" loading="lazy" /><figcaption>O botão sobre o vídeo fica assim. O anel conta os cinco segundos. É uma recriação, não uma foto de uma TV.</figcaption></figure>

<p>Pulou sem querer? <b>Desfazer</b> fica alguns segundos na tela. Se só quer pular quando apertar OK, escolha <b>Mostrar um botão</b> para a abertura nas Configurações do Lumos.</p>

<h2>Com quais players funciona</h2>
<ul>
  <li><b>Stremio</b>, com o player dele.</li>
  <li><b>Stremio Origin</b>, no que você inicia pelo Lumos, depois de usar <b>Conectar o Stremio Origin</b> nas Configurações do Lumos.</li>
  <li><b>Nuvio</b>.</li>
</ul>
<p>O Stremio com o plano Supporter, o Origin e o Nuvio podem mostrar um botão de pular próprio. Se aparecerem dois, desative um.</p>

<h2>Quantos episódios estão cobertos</h2>
<p>Em 1º de janeiro de 2027 procurei 86 episódios de 50 das séries mais populares do catálogo do Stremio: o segundo da primeira temporada e o segundo da última. <b>75 dos 86 tinham os tempos da abertura</b>, ou 87%, e 66 tinham em mais de um banco de dados. Alguns dos outros 11 talvez nem tenham abertura.</p>

<h2>Por que o botão não aparece</h2>
<p>O Lumos precisa saber onde a abertura começa e termina. Os tempos vêm do TheIntroDB, do IntroDB e do SkipDB, que as pessoas preenchem à mão. Se o botão não aparece, quase sempre é por um destes motivos:</p>
<ul>
  <li><b>Ninguém adicionou esse episódio ainda.</b> Acontece mais com as séries menos conhecidas.</li>
  <li><b>O Stremio está reproduzindo em outro app.</b> O botão não aparece sobre um player externo como VLC, MX Player ou Just Player. Escolha o player do próprio Stremio nas configurações dele.</li>
  <li><b>Alguma permissão está desativada.</b> Algumas TVs as desativam depois de uma atualização. Confira no Lumos se o botão Início e o acesso a notificações estão ativados.</li>
</ul>

<h2>Quanto custa</h2>
<p>Pular aberturas, resumos e créditos está na versão grátis. Continuar assistindo na tela inicial e a busca também.</p>
<p>A parte paga tem as recomendações, o Descobrir, o A seguir, mais de uma conta conectada e o Instant Play, que escolhe o stream por você. São US$ 9,99 uma única vez, e toda instalação começa com sete dias de tudo isso.</p>

<h2>Preciso trocar minha tela inicial?</h2>
<p>Sim, enquanto usar. O botão de pular e o botão Início dividem uma permissão do Android, então, com ela ativada, Início abre o Lumos. A tela inicial do Google continua instalada e volta se você desativar a permissão. Para ver o que o Lumos coloca ali, leia <a href="{root}guides/stremio-android-tv-home-screen/">Stremio na tela inicial da sua TV</a>.</p>
""",
    [("Guias", "guides/"), ("Pular aberturas no Stremio", None)],
    faq=[
        ("Dá para pular aberturas no Stremio no Android TV?", "Sim, de dois jeitos. O Stremio tem o seu próprio Pular abertura para quem paga o plano Supporter. O Lumos, um app grátis para Android TV e Google TV, mostra um botão Pular abertura sobre o player do Stremio nos episódios cobertos por bancos de dados da comunidade."),
        ("Pular abertura é grátis no Lumos?", "Sim. Pular aberturas, resumos e créditos faz parte da versão grátis. O upgrade de US$ 9,99, pago uma única vez, é para as recomendações, o Descobrir e o Instant Play."),
        ("Funciona com VLC ou MX Player?", "Não. O botão aparece sobre os players próprios do Stremio, do Stremio Origin e do Nuvio, não sobre um player externo."),
    ],
)

# --------------------------------------------------------------------------- kids
page(
    "guides/android-tv-kids-profile/",
    "Perfil infantil com limite de tempo no Android TV e no Google TV",
    "Um perfil infantil com limite de tempo no Android TV",
    "Como criar um perfil infantil no Android TV ou no Google TV: só títulos para a idade, só os apps que você escolhe, um limite por dia e uma hora de dormir. O do Google e o do Lumos, os dois grátis.",
    """
<p class="lede">Uma TV é mais difícil de emprestar do que um celular. Há um só controle, um só histórico, e qualquer app está a dois botões de distância. O Google TV tem um perfil infantil próprio, e talvez ele baste para você. O Lumos, a tela inicial que eu faço, também tem um. Veja o que cada um faz.</p>

<h2>O perfil infantil do Google TV</h2>
<p>Na tela inicial do Google TV, abra a sua foto de perfil, escolha adicionar uma conta e depois <b>adicionar uma criança</b>. A criança não precisa de uma conta do Google. Você escolhe os apps, um limite por dia de até oito horas, uma hora de dormir e uma classificação máxima para os filmes e séries que o Google sugere. Para sair do perfil, ele pede o PIN ou a senha da sua conta do Google.</p>
<p>Duas coisas para saber, as duas da <a href="https://support.google.com/googletv/answer/10070481?hl=pt-BR">página de ajuda do Google</a>: ele não está disponível em todas as regiões nem em todos os aparelhos, e o limite de classificação não vale para o que os próprios apps sugerem ou mostram na busca.</p>

<h2>O perfil de uma criança no Lumos</h2>
<p>Está na versão grátis. Ele substitui a tela inicial enquanto a criança usa a TV, com suas próprias fileiras, seu próprio Continuar assistindo e suas próprias recomendações.</p>
<ol>
  <li>Abra <b>Configurações › Perfis › Adicionar um perfil</b> e escolha <b>Para uma criança</b>.</li>
  <li>Escolha um nome e uma imagem, e depois a idade.</li>
  <li>Decida se quer um PIN. O Lumos pede esse PIN para sair do perfil e para abrir um app bloqueado. Sem ele, qualquer pessoa pode trocar de perfil.</li>
  <li>Escolha quais apps ela pode abrir. Nenhum está bem: os filmes e séries dela tocam do mesmo jeito.</li>
</ol>
<p>O Lumos pega as classificações do TMDB, um banco de dados de cinema, e o perfil de uma criança fica vazio até você adicionar uma chave grátis do TMDB. A TV mostra um código para fazer isso pelo celular.</p>

<figure><img src="{site}assets/v3/kids-960.webp" alt="A tela inicial de uma criança no Lumos, com fileiras para a idade dela e o tempo que resta hoje" width="960" height="540" loading="lazy" /><figcaption>O início de uma criança de 6 a 8 anos. O tempo que resta hoje fica no topo.</figcaption></figure>

<h2>O que aparece em cada idade</h2>
<div class="tbl"><table>
<thead><tr><th>Idade</th><th>O que tem</th></tr></thead>
<tbody>
<tr><th>Até 5 anos</th><td>Desenhos e filmes tranquilos, com imagens grandes e pouco para ler.</td></tr>
<tr><th>6 a 8 anos</th><td>Filmes em família, desenhos e super-heróis para a idade.</td></tr>
<tr><th>9 a 12 anos</th><td>Aventura, fantasia e séries para toda a família.</td></tr>
<tr><th>13 a 15 anos</th><td>A maioria dos filmes e séries, sem terror nem nada classificado para adultos.</td></tr>
</tbody></table></div>
<p>Não existe uma lista de títulos aprovados. O Lumos calcula uma idade para cada um a partir das classificações dadas por diferentes países, dos gêneros e temas, e do guia para pais do IMDb, que pode aumentar a idade, mas nunca diminuir. Se não houver nada sólido em que se basear, o título não aparece.</p>
<p>Às vezes ele não vai bater com o critério da sua família. Segure OK em qualquer filme ou série, escolha <b>Para as crianças</b>, e ele aparece sempre ou nunca, seja qual for a idade.</p>

<h2>Apps, limite por dia e hora de dormir</h2>
<p>Só abrem os apps que você escolher. Todo o resto fica bloqueado, inclusive os apps que você instalar depois, até você liberar.</p>
<p>O limite por dia vai de 30 minutos a 3 horas. Ele conta enquanto a criança navega ou assiste, no Lumos e nos apps dela, e recomeça às 6 da manhã. A hora de dormir pode ser qualquer meia hora entre 18:00 e 23:00, e dura até as 6 da manhã. O Lumos avisa 5 minutos e 1 minuto antes de o limite acabar, e você pode dar mais tempo com o seu PIN.</p>

<figure><img src="{site}assets/v3/kids-limit-960.webp" alt="O perfil de uma criança nas Configurações do Lumos, com limite de 1 hora e 30 minutos por dia e hora de dormir às 20:00" width="960" height="540" loading="lazy" /><figcaption>Configurações › Perfis, com o nome da criança aberto.</figcaption></figure>

<figure><img src="{site}assets/v3/kids-bedtime-960.webp" alt="A página que uma criança vê na hora de dormir no Lumos, com os botões para pedir mais tempo e trocar de perfil" width="960" height="540" loading="lazy" /><figcaption>O que elas veem na hora de dormir.</figcaption></figure>

<h2>O que ele não consegue fazer</h2>
<ul>
  <li><b>Ele não filtra dentro de outro app.</b> Se você liberar a Netflix ou o Disney+, deixe aberto neles um perfil infantil.</li>
  <li><b>Ele precisa de duas permissões.</b> <b>O botão Início abre o Lumos</b> precisa estar ativado, ou o botão Início sai do perfil. Com o acesso a notificações, o Lumos também pode parar um título que não é para a idade quando ele começa em um player.</li>
  <li><b>Ele não é um cofre.</b> Ele mantém uma criança no que você escolheu. Um adolescente com tempo e acesso às configurações da TV poderia desativar o Lumos.</li>
</ul>

<h2>Qual usar</h2>
<p>Use o do Google se a criança assiste principalmente dentro da Netflix, do Disney+ ou do YouTube Kids e a sua TV oferece esse perfil. Use o do Lumos se você já usa o Lumos, se assiste pelo Stremio ou se quer que o que aparece na tela acompanhe a idade da criança. Se os adultos da casa também dividem a TV, veja <a href="{root}guides/android-tv-profiles/">um perfil para cada pessoa</a>.</p>
""",
    [("Guias", "guides/"), ("Perfil infantil", None)],
    faq=[
        ("Dá para colocar um limite de tempo no Android TV?", "Sim. O perfil infantil do Google TV tem um limite por dia e uma hora de dormir. O Lumos, uma tela inicial grátis para Android TV e Google TV, também tem os dois, e avisa 5 minutos e 1 minuto antes de o limite acabar."),
        ("Como bloqueio apps para uma criança no Android TV?", "No Lumos, o perfil de uma criança abre só os apps que você escolheu, e os novos ficam bloqueados até você liberar. O perfil infantil do Google TV também deixa você escolher os apps."),
        ("O perfil infantil do Lumos é grátis?", "Sim. Os perfis, os perfis infantis, o PIN, o limite por dia e a hora de dormir estão na versão grátis. O perfil de uma criança também precisa de uma chave grátis do TMDB para as classificações por idade."),
    ],
)

# --------------------------------------------------------------------------- profiles
page(
    "guides/android-tv-profiles/",
    "Perfis no Android TV: histórico separado para cada pessoa",
    "Um perfil para cada pessoa na mesma TV",
    "Como separar o Continuar assistindo e as recomendações de cada pessoa em um só Android TV ou Google TV, mesmo quando todos dividem uma conta do Stremio. Grátis no Lumos.",
    """
<p class="lede">Quando duas pessoas dividem uma TV, o Continuar assistindo é de quem usou por último e as recomendações acabam não servindo para ninguém. A Netflix resolve isso com perfis, mas só dentro da Netflix. Veja como fazer isso na tela inicial inteira.</p>

<h2>Com contas do Google</h2>
<p>O Google TV pode ter várias contas do Google, e cada uma recebe suas recomendações e sua lista. Já vem pronto, então experimente primeiro. É preciso adicionar à TV a conta do Google de todo mundo, e isso não separa o que vocês assistem no Stremio se dividem essa conta.</p>

<h2>Com o Lumos</h2>
<p>O Lumos, a tela inicial que eu faço, tem perfis na versão grátis. Uma TV pode ter até oito.</p>

<figure><img src="{site}assets/v3/profiles-960.webp" alt="O Lumos perguntando quem está assistindo, com três perfis e suas imagens" width="960" height="540" loading="lazy" /><figcaption>Ele pode perguntar toda vez que a TV liga, ou seguir com o último perfil.</figcaption></figure>

<p>Cada perfil tem o que é seu:</p>
<ul>
  <li>Continuar assistindo e histórico, e recomendações com o Lumos Maxima</li>
  <li>fileiras, abas e configurações, que começam como uma cópia das suas e depois seguem por conta própria</li>
  <li>idioma, para os menus, o áudio e as legendas</li>
  <li>contas, se a pessoa tiver uma do Stremio, do Trakt ou do Simkl</li>
  <li>PIN, se quiser</li>
</ul>
<p>A cidade da previsão do tempo, o botão Início e as atualizações são iguais para todos.</p>

<h3>Como criar</h3>
<ol>
  <li>Abra <b>Configurações › Perfis › Adicionar um perfil</b>.</li>
  <li>Escolha um nome e uma imagem. O que você assistiu até agora fica no primeiro perfil, chamado Principal.</li>
  <li>Em <b>Ao ligar a TV</b>, escolha se o Lumos pergunta quem está assistindo ou segue com o último perfil.</li>
</ol>
<p>Para trocar de perfil depois, use a imagem no canto superior direito da tela inicial.</p>

<h2>Se vocês dividem uma conta do Stremio</h2>
<p>O Stremio guarda em uma só biblioteca tudo o que essa conta assiste, então sozinho ele mistura vocês. No Lumos, dois perfis podem usar a mesma conta e continuar separados. O que cada um assiste, marca ou põe em Amei no Lumos conta só para ele.</p>
<p>O que foi visto fora do Lumos, em um celular por exemplo, não dá para distinguir. Vai para o primeiro perfil que teve a conta. Outro também pode levar isso em conta, com <b>Contar o que foi visto fora do Lumos</b>.</p>
<p>Se vocês criaram perfis dentro do Stremio, dá para vincular cada perfil do Lumos a um deles. É opcional, e vários podem dividir o mesmo. Se o Stremio sempre pergunta quem está assistindo, abra <b>Settings › Profiles › Ask for PIN again after</b> no Stremio e escolha <b>Never</b>. Se alguém ali tem um PIN, escolha um tempo, para o Stremio continuar pedindo.</p>

<h2>Quando algo vai parar no perfil errado</h2>
<p>Acontece: você aperta Assistir sem olhar de quem é o perfil. Segure OK no título e escolha <b>Outra pessoa assistiu</b>. Ele sai do seu histórico e das suas recomendações e vai para os da pessoa, no ponto em que parou. Também funciona com um só episódio.</p>

<h2>E as crianças?</h2>
<p>O perfil de uma criança é de outro tipo, com uma idade, apps escolhidos e um limite de tempo. O guia sobre <a href="{root}guides/android-tv-kids-profile/">perfis infantis</a> explica. O que uma criança assiste nunca aparece no Continuar assistindo nem nas recomendações dos outros.</p>
""",
    [("Guias", "guides/"), ("Perfis", None)],
    faq=[
        ("O Android TV pode ter vários perfis?", "O Google TV pode ter várias contas do Google, cada uma com suas recomendações. O Lumos, uma tela inicial grátis para Android TV e Google TV, traz até oito perfis com histórico, configurações e idioma próprios, sem uma conta do Google para cada pessoa."),
        ("Duas pessoas podem dividir uma conta do Stremio sem misturar o histórico?", "No Lumos, sim. Dois perfis podem usar a mesma conta do Stremio, e o que cada um reproduz pelo Lumos conta só para ele. O Stremio, por sua vez, continua guardando tudo em uma só biblioteca."),
        ("Um perfil pode ter PIN?", "Sim. Cada pessoa pode colocar um PIN no próprio perfil. O PIN do perfil principal abre todos."),
    ],
)

# --------------------------------------------------------------------------- subtitles
page(
    "guides/stremio-subtitles-out-of-sync/",
    "Legendas fora de sincronia no Stremio no Android TV: como resolver",
    "Legendas fora de sincronia no Stremio na sua TV",
    "Por que as legendas ficam adiantadas ou atrasadas no Stremio no Android TV e no Google TV, e quatro jeitos de resolver: outra legenda, o atraso, a sincronização do Stremio e o Lumos.",
    """
<p class="lede">As legendas começam bem e no meio do filme estão um minuto fora. Ou já estão erradas na primeira linha. Qual das duas coisas acontece com você mostra o que está errado e qual solução vai funcionar.</p>

<h2>Por que acontece</h2>
<p>Uma legenda é uma lista de linhas com um tempo para cada uma, feita para uma cópia específica do filme. Você está vendo outra cópia. Elas podem diferir de três jeitos:</p>
<ul>
  <li><b>Começa em outro momento.</b> A sua cópia tem um logo mais longo no início, por exemplo. Todas as linhas estão fora na mesma medida.</li>
  <li><b>Vai em outra velocidade.</b> O cinema passa a 24 imagens por segundo e muitas cópias europeias a 25. As legendas começam bem e vão se afastando, até vários minutos no final.</li>
  <li><b>Tem outros cortes.</b> Um resumo, um intervalo ou uma cena estendida. As legendas estão certas até ali e erradas depois.</li>
</ul>

<h2>Quatro jeitos de resolver</h2>

<h3>1. Escolha outra legenda</h3>
<p>Primeiro olhe os idiomas na lista de legendas do player. Se o vídeo traz legendas próprias no seu, essas quase sempre estão no tempo certo. Se não, experimente as outras da lista: alguma pode ter sido feita para uma cópia como a sua.</p>

<h3>2. Mude o atraso</h3>
<p>O Stremio deixa você adiantar ou atrasar as legendas no player. Isso resolve o primeiro problema, uma diferença constante. Não resolve outra velocidade nem outros cortes, porque a diferença vai mudando.</p>

<h3>3. A sincronização automática do Stremio</h3>
<p>Em dezembro de 2026 o Stremio ganhou uma sincronização automática própria, para quem paga o plano Supporter. No Android TV ela precisa da versão 1.14.0 ou mais nova e funciona ao escolher uma legenda. O <a href="https://www.avpasion.com/stremio-problemas-subtitulos-coinciden-audio/">AVPasión</a> diz que o plano anual custa US$ 39,99. Se você já apoia o Stremio, experimente isso antes de tudo.</p>

<h3>4. Legendas sincronizadas no Lumos</h3>
<p>O Lumos é a tela inicial que eu faço, e isso faz parte do Lumos Maxima, a versão paga: US$ 9,99 uma única vez, com sete dias para testar.</p>
<p>Quando você aperta Assistir, o Instant Play escolhe um stream e o Lumos procura legendas no seu idioma, nos addons de legendas que você tem no Stremio e no OpenSubtitles. Depois compara os tempos das linhas com os das legendas que o vídeo traz, seja qual for o idioma, e corrige o que não bate: uma diferença constante, outra velocidade ou outros cortes. O vídeo não espera isso terminar.</p>
<ol>
  <li>Instale o Lumos e conecte o Stremio.</li>
  <li>Em <b>Configurações › Reprodução</b>, confira se <b>Instant Play</b> e <b>Legendas sincronizadas</b> estão ativados. Eles já vêm assim.</li>
  <li>Escolha ali o idioma das legendas, e um segundo se quiser, para quando não houver nada no primeiro.</li>
  <li>Aperte Assistir em um filme ou episódio. Se o player não mostrar as legendas sozinho, escolha na lista dele as que se chamam <b>Lumos · Sync</b>.</li>
</ol>

<h2>Quando o Lumos não consegue resolver</h2>
<ul>
  <li><b>O vídeo não traz legendas.</b> Então não há com o que comparar. Conferi 20 arquivos, e 18 tinham legendas que o Lumos conseguia ler.</li>
  <li><b>Ele não tem certeza.</b> Então deixa a legenda como estava. Uma correção errada é pior do que nenhuma.</li>
  <li><b>Você reproduz de outro jeito.</b> Funciona no app oficial do Stremio, com o que você inicia pelo Lumos com o Instant Play. Não funciona no Stremio Origin nem no Nuvio.</li>
</ul>

<h2>Se o que está atrasado é o som</h2>
<p>Quando as vozes não batem com os lábios, o problema não são as legendas. Primeiro reinicie a TV. Se você tem uma soundbar ou um receiver, procure o atraso de áudio nas configurações dele ou nas da TV.</p>
""",
    [("Guias", "guides/"), ("Legendas no Stremio", None)],
    faq=[
        ("Por que minhas legendas do Stremio estão fora de sincronia?", "A legenda foi feita para outra cópia do filme. Ela pode começar em outro momento, ir em outra velocidade (25 imagens por segundo em vez de 24) ou ter outros cortes."),
        ("O Stremio consegue sincronizar as legendas automaticamente?", "Desde dezembro de 2026, para quem tem o plano Supporter. No Android TV precisa da versão 1.14.0 ou mais nova. O Lumos Maxima também faz isso, com o que você reproduz pelo Lumos no app oficial do Stremio."),
        ("Por que as legendas pioram conforme o filme avança?", "Elas foram feitas para uma cópia em outra velocidade. Mudar o atraso só resolve um momento. Você precisa de outra legenda, ou de algo que corrija a velocidade."),
    ],
)

# --------------------------------------------------------------------------- hdmi
page(
    "guides/hdmi-inputs-android-tv-home-screen/",
    "Entradas HDMI na tela inicial do Android TV: abra como apps",
    "As entradas HDMI na tela inicial da sua TV",
    "Como trocar de entrada HDMI no Android TV e no Google TV, e como colocar seu console ou decodificador na tela inicial como mais um app, de graça, com o Lumos ou o Projectivy.",
    """
<p class="lede">Seu console está ligado à TV, mas para chegar nele você sai da tela inicial, abre um menu e procura a entrada certa. Alguns launchers colocam as entradas HDMI junto dos seus apps, e o console vira mais uma coisa para abrir.</p>

<h2>O jeito de sempre</h2>
<p>Aperte o botão <b>Input</b> ou <b>Source</b> do controle e escolha a porta HDMI na lista. Se você não tem esse botão, procure <b>Entradas</b> nas configurações rápidas da TV ou em <b>Configurações</b>. Os nomes mudam de marca para marca.</p>
<p>Muitos aparelhos também podem trocar a entrada por você. Isso se chama HDMI-CEC, e cada marca dá um nome próprio. Com ele ativado, ligar o console já o traz para a tela.</p>

<h2>Junto dos seus apps, com o Lumos</h2>
<p>O Lumos é a tela inicial que eu faço. Ele mostra cada porta HDMI da TV como mais um app, na versão grátis.</p>
<ol>
  <li>Abra <b>Apps</b> e vá até a aba <b>Entradas</b>. Elas também estão em <b>Todos os apps</b>.</li>
  <li>Aperte OK na que quiser. A TV muda para ela.</li>
  <li>Para ter a entrada na tela inicial, segure OK nela e escolha <b>Fixar no Início</b>.</li>
  <li>Para voltar, aperte <b>Início</b> no controle da TV. <b>O botão Início abre o Lumos</b> precisa estar ativado em Configurações › Tela inicial.</li>
</ol>
<p>Cada uma tem o nome que você deu na TV. Se não deu nenhum, ela usa o nome que o aparelho informa, como PlayStation 5. Se o aparelho não informa nada, fica como HDMI 1 ou HDMI 2.</p>

<h2>O que esperar</h2>
<ul>
  <li><b>É para TVs.</b> Uma caixa ou um stick, como um Chromecast ou uma Shield, não tem entradas HDMI para mostrar. É ele que fica ligado em uma entrada da TV.</li>
  <li><b>Depende da marca.</b> A TV precisa deixar outros apps abrirem suas entradas. O Lumos só mostra as que consegue mesmo abrir. Testei em uma TV TCL.</li>
  <li><b>Voltar pode não funcionar.</b> Nessa TV, Voltar não faz nada em uma entrada HDMI. Início funciona.</li>
</ul>

<h2>Com outro launcher</h2>
<p><b>Projectivy</b> também tem atalhos para as entradas. Está na Play Store e quase tudo é grátis. Se você só quer entradas e apps, é uma escolha muito boa. A <a href="{root}compare/projectivy-launcher/">comparação com o Lumos</a> traz as outras diferenças.</p>
""",
    [("Guias", "guides/"), ("Entradas HDMI", None)],
    faq=[
        ("Como troco de entrada HDMI no Google TV?", "Aperte o botão Input ou Source do controle e escolha a porta. Sem esse botão, procure Entradas nas configurações rápidas da TV ou em Configurações. Um launcher como o Lumos ou o Projectivy pode mostrá-las na tela inicial."),
        ("Posso colocar meu console na tela inicial do Android TV?", "Sim, em uma TV que deixa os apps abrirem suas entradas. No Lumos, abra Apps, vá até Entradas, segure OK no console e escolha Fixar no Início."),
        ("Por que não vejo nenhuma entrada HDMI no Lumos?", "Ou o Lumos está em uma caixa ou stick, que não tem nenhuma, ou a TV não deixa outros apps abrirem as entradas."),
    ],
)

# --------------------------------------------------------------------------- best launchers
page(
    "guides/best-android-tv-launchers/",
    "Os melhores launchers para Android TV em 2027: nove comparados",
    "Os melhores launchers para Android TV, e para quem é cada um",
    "Nove launchers para Android TV e Google TV: em que cada um é bom, quanto custa, onde conseguir e quando foi atualizado. Escrito por quem faz um deles.",
    """
<p class="lede">Não existe um melhor launcher, e sim um que combina com o seu jeito de usar a TV. Se quer uma resposta rápida: Projectivy se você gosta de personalizar, Plume se quer algo mínimo, e Lumos se assiste a quase tudo pelo Stremio.</p>
<div class="note"><p>Eu faço o Lumos, o último da lista, então leia o que digo sobre ele com isso em mente. Não testei todos. As informações vêm das páginas e análises indicadas no final, conferidas em 1º de janeiro de 2027.</p></div>

<h2>Lado a lado</h2>
<div class="tbl stack"><table>
<thead><tr><th></th><th>Bom para</th><th>Preço</th><th>Onde conseguir</th><th>Última versão</th></tr></thead>
<tbody>
<tr><th><a href="{root}compare/projectivy-launcher/">Projectivy</a></th><td>Personalizar tudo</td><td data-l="Preço: ">grátis, com um Premium pago opcional</td><td data-l="Onde: ">Play Store</td><td data-l="Última versão: ">novembro de 2026</td></tr>
<tr><th><a href="{root}compare/monet-launcher/">Monet</a></th><td>Widgets, perfis e fundos dinâmicos</td><td data-l="Preço: ">grátis, com um Premium opcional de pagamento único</td><td data-l="Onde: ">Play Store</td><td data-l="Última versão: ">dezembro de 2026</td></tr>
<tr><th><a href="https://at4klauncher.com/">AT4K</a></th><td>Uma grade de apps organizada, como a de uma Apple TV</td><td data-l="Preço: ">grátis, com extras pagos</td><td data-l="Onde: ">Play Store</td><td data-l="Última versão: ">dezembro de 2026</td></tr>
<tr><th><a href="https://github.com/meddouribadis/arclauncher">Arc</a></th><td>Papéis de parede e fotos que passam atrás dos apps</td><td data-l="Preço: ">grátis, de código aberto</td><td data-l="Onde: ">Play Store, ou um arquivo</td><td data-l="Última versão: ">novembro de 2026</td></tr>
<tr><th><a href="https://github.com/LeanBitLab/LtvLauncher">LTvLauncher</a></th><td>Uma grade de apps com a previsão do tempo, que abre com o botão Início</td><td data-l="Preço: ">grátis, de código aberto</td><td data-l="Onde: ">um arquivo que você baixa</td><td data-l="Última versão: ">dezembro de 2026</td></tr>
<tr><th><a href="https://kyulauncher.com/">Kyu</a></th><td>Um visual como o do Roku, fácil para quem não é de tecnologia</td><td data-l="Preço: ">grátis, com US$ 4 opcionais para temas</td><td data-l="Onde: ">Play Store</td><td data-l="Última versão: ">novembro de 2026</td></tr>
<tr><th><a href="https://gitlab.com/flauncher/flauncher">FLauncher</a></th><td>A grade simples que deu origem ao LTvLauncher e ao Arc</td><td data-l="Preço: ">grátis, de código aberto</td><td data-l="Onde: ">Play Store</td><td data-l="Última versão: ">abril de 2023</td></tr>
<tr><th><a href="{root}compare/plume-launcher/">Plume</a></th><td>Seus apps e o Continuar assistindo, em 0,6 MB</td><td data-l="Preço: ">grátis, de código aberto</td><td data-l="Onde: ">Play Store, ou um arquivo</td><td data-l="Última versão: ">novembro de 2026</td></tr>
<tr><th><a href="{root}">Lumos</a></th><td>Filmes, séries e Stremio</td><td data-l="Preço: ">grátis, com um upgrade opcional de US$ 9,99, pagamento único</td><td data-l="Onde: ">um arquivo que você baixa</td><td data-l="Última versão: ">janeiro de 2027</td></tr>
</tbody></table></div>

<h2>Como escolher</h2>
<ul>
  <li><b>Você quer controlar cada detalhe.</b> Projectivy. Leva um tempo para configurar.</li>
  <li><b>Você quer widgets.</b> Monet.</li>
  <li><b>Várias pessoas dividem a TV.</b> O Monet e o Lumos têm perfis. No Lumos <a href="{root}guides/android-tv-profiles/">cada pessoa tem o seu histórico</a>, mesmo com uma só conta do Stremio.</li>
  <li><b>Você só quer seus apps, organizados.</b> AT4K, Arc ou LTvLauncher. O FLauncher continua em muitas listas, mas a última versão é de abril de 2023.</li>
  <li><b>É para os seus pais.</b> Kyu. Nove apps grandes de cada vez e um menu simples.</li>
  <li><b>Sua TV é lenta ou tem pouca memória.</b> Plume, ou a versão pequena do LTvLauncher. Aqui o Lumos seria uma escolha ruim, porque usa mais memória que uma grade simples.</li>
  <li><b>Você usa o Stremio quase todo dia.</b> Lumos. Ele coloca Continuar assistindo na tela inicial e adiciona Pular abertura ao player.</li>
  <li><b>Você tem filhos.</b> A tela inicial do Google tem um perfil infantil, e o Lumos também. <a href="{root}guides/android-tv-kids-profile/">Este guia</a> compara os dois.</li>
</ul>

<h2>Confira primeiro o botão Início</h2>
<p>Um launcher só é útil se abrir com o botão Início, e o Google TV não tem uma configuração para isso. Os launchers precisam de um serviço de acessibilidade, ou de outro app que mude a função do botão.</p>
<p>Com os launchers da Play Store você pode ativar o serviço na hora. Com um instalado por arquivo, o Android 13 e os mais novos podem bloqueá-lo. O guia sobre <a href="{root}guides/android-tv-home-button-launcher/">por que o botão Início ignora seu launcher</a> traz três jeitos de resolver.</p>

<h2>Antes de instalar um</h2>
<ul>
  <li>Não desative a tela inicial do Google com adb. Em algumas TVs as Configurações ou a busca por voz param de funcionar.</li>
  <li>Instale um de cada vez, para saber qual está usando o botão Início.</li>
  <li>Se só quer menos anúncios, teste antes o <a href="{root}guides/remove-google-tv-ads/">modo Somente apps</a>. Leva um minuto.</li>
</ul>

<h2>Fontes</h2>
<p>Android Authority sobre o <a href="https://www.androidauthority.com/projectivy-launcher-android-tv-3684205/">Projectivy</a>, AVPasión sobre o <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">Monet</a>, o <a href="https://www.avpasion.com/at4k-launcher-cambia-tu-google-tv-menos-anuncios/">AT4K</a> e o <a href="https://www.avpasion.com/launcher-android-tv-mejor-google-tv-limpio-rapido/">Arc</a>, PCWorld sobre o <a href="https://www.pcworld.com/article/3197435/cant-stand-google-tv-make-it-look-like-roku-instead.html">Kyu</a>, e as páginas dos projetos <a href="https://github.com/spocky/miproja1">Projectivy</a>, <a href="https://github.com/Klevico/Monet-Launcher">Monet</a>, <a href="https://github.com/avadhesh18/at4k">AT4K</a>, <a href="https://github.com/meddouribadis/arclauncher">Arc</a>, <a href="https://github.com/LeanBitLab/LtvLauncher">LTvLauncher</a>, <a href="https://gitlab.com/flauncher/flauncher">FLauncher</a>, <a href="https://github.com/avadhesh18/Kyu-Launcher">Kyu</a> e <a href="https://github.com/aradhyas8/Plume_Launcher">Plume</a>. Para ver o Plume e o Projectivy ao lado do Lumos, veja a <a href="{root}compare/">comparação</a>.</p>
""",
    [("Guias", "guides/"), ("Launchers para Android TV", None)],
    faq=[
        ("Qual é o melhor launcher para Android TV?", "Depende do que você quer. O Projectivy é o mais personalizável, o Plume é o menor e o Lumos é feito para quem assiste pelo Stremio."),
        ("Existe um launcher para Google TV sem anúncios?", "Sim. Os anúncios são da tela inicial do Google, então outro launcher, como Projectivy, Plume ou Lumos, não os mostra."),
        ("Um launcher deixa a TV mais lenta?", "Um simples, como o Plume ou o LTvLauncher, usa muito pouco. Os que têm imagens grandes, o Lumos incluído, usam mais memória."),
    ],
)
