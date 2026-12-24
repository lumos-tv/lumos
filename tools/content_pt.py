"""Brazilian Portuguese ("você") text of the comparison and guide pages.

Same pages, same order and same HTML structure as content_en.py; only the text changes.
Names the app shows (Continuar assistindo, Pular abertura, Escolher juntos…) follow the
app's own translation table. {root} is the Portuguese home page, {site} the top of the site.
"""
from site_common import ISSUES, collector

LANG = "pt"            # folder: docs/pt/
HTML_LANG = "pt-BR"    # <html lang>, hreflang, JSON-LD inLanguage
NAME = "Português"
UPDATED_TEXT = "dezembro de 2026"

UI = {
    "home_aria": "Página inicial do Lumos",
    "nav_aria": "Principal",
    "features": "Recursos",
    "compare": "Comparar",
    "guides": "Guias",
    "download": "Baixar",
    "by": "Pelo desenvolvedor do Lumos · Atualizado em %s",
    "short_answers": "Respostas rápidas",
    "footer_aria": "Rodapé",
    "home": "Início",
    "releases": "Versões",
    "privacy": "Privacidade",
    "lang_aria": "Idioma",
    "author": "O desenvolvedor do Lumos",
    "owner": "O Lumos foi criado por Exequiel Ramos Mejía e é de sua propriedade.",
    "legal": "O Lumos é um projeto independente. Projectivy Launcher, Plume Launcher, Stremio, Nuvio, Trakt e Simkl pertencem aos seus donos e não têm afiliação com o Lumos. Android TV e Google TV são marcas registradas da Google LLC.",
}

GET = """
<section class="get">
  <h2>Se quiser experimentar o Lumos</h2>
  <p>Na sua TV, abra o app <b>Downloader</b> e digite <b class="code">5170614</b>. Isso baixa o Lumos Setup, que instala o Lumos. A tela inicial básica é grátis e toda instalação começa com sete dias de tudo liberado. Os <a href="{root}#install">passos de instalação</a> estão na página inicial.</p>
  <p><a class="btn" href="{site}LumosSetup.apk">Baixar o Lumos Setup</a></p>
</section>
"""

CORRECTIONS = (
    '<div class="note"><p>Eu faço o Lumos, então leia com isso em mente. Conferi as informações sobre os outros '
    'launchers em ' + UPDATED_TEXT + '. Se algo aqui estiver errado ou desatualizado, '
    '<a href="' + ISSUES + '">me avise</a> e eu corrijo.</p></div>'
)

PAGES, page = collector()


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
  <li><b>Plume Launcher</b> é a escolha se você quer algo minúsculo e de código aberto que mostre seus apps e seu próximo episódio, e mais nada.</li>
  <li><b>Lumos</b> é para quem quer que a tela inicial gire em torno de filmes e séries: recomendações, uma página para cada título e extras para o Stremio. Tem código fechado, e a maioria dos recursos exige um upgrade de pagamento único.</li>
  <li><b>A tela inicial do Google TV</b> continua sendo a opção mais simples se os anúncios não incomodam você ou se você usa perfis infantis.</li>
</ul>

<h2>Lado a lado</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Projectivy</th><th>Plume</th><th>Início do Google TV</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Versão básica grátis. US$ 9,99 uma única vez por tudo.</td><td>Grátis. Premium opcional de pagamento único.</td><td>Grátis.</td><td>Incluída na TV.</td></tr>
<tr><th>Anúncios na tela inicial</th><td>Nenhum.</td><td>Nenhum.</td><td>Nenhum.</td><td>Sim: títulos patrocinados e promoções.</td></tr>
<tr><th>Onde conseguir</th><td>Um arquivo que você baixa na TV.</td><td>Google Play Store.</td><td>Um arquivo que você baixa. Há uma versão para a Play Store em testes.</td><td>Já vem instalada.</td></tr>
<tr><th>Código aberto</th><td>Não.</td><td>Não.</td><td>Sim (GPL).</td><td>Não.</td></tr>
<tr><th>Ideia principal</th><td>Filmes e séries primeiro, apps depois.</td><td>Apps primeiro, com muita personalização.</td><td>Seus apps e seu próximo episódio, o mais leve possível.</td><td>As recomendações do Google entre os seus serviços.</td></tr>
<tr><th>Recomendações</th><td>Calculadas na TV a partir do que você assiste.</td><td>Mostra as fileiras que seus apps publicam.</td><td>Nenhuma.</td><td>Da sua conta do Google.</td></tr>
<tr><th>Continuar assistindo</th><td>Do Stremio, do Trakt e do Simkl, além dos apps que compartilham, como Netflix e Disney+, reunidos em uma só fileira.</td><td>Dos apps que publicam no Android TV.</td><td>Dos apps que publicam no Android TV.</td><td>Dos apps que publicam no Android TV.</td></tr>
<tr><th>Stremio</th><td>Reprodução em um toque, pular abertura e resumo, próximo episódio.</td><td>Abre como um app.</td><td>Abre como um app e mostra o Continuar assistindo dele.</td><td>Abre como um app.</td></tr>
<tr><th>Personalização</th><td>As fileiras e a ordem delas, apps fixados.</td><td>A maior entre todos os launchers.</td><td>Muito pouca, de propósito.</td><td>Muito pouca.</td></tr>
<tr><th>Idiomas</th><td>Inglês, espanhol e português do Brasil.</td><td>Muitos.</td><td>Vários.</td><td>Muitos.</td></tr>
</tbody></table></div>

<h2>Saiba mais</h2>
<div class="list">
  <a href="projectivy-launcher/"><b>Lumos vs. Projectivy Launcher</b><span>Personalização contra recomendações</span></a>
  <a href="plume-launcher/"><b>Lumos vs. Plume Launcher</b><span>Um launcher de 0,5 MB contra um completo</span></a>
  <a href="google-tv-home/"><b>Lumos vs. a tela inicial do Google TV</b><span>O que você ganha e do que abre mão</span></a>
</div>
""",
    [("Comparar", None)],
)

# --------------------------------------------------------------------------- projectivy
page(
    "compare/projectivy-launcher/",
    "Lumos vs. Projectivy Launcher: qual launcher de Android TV combina com você",
    "Lumos vs. Projectivy Launcher",
    "O Projectivy Launcher é o launcher mais personalizável para Android TV. O Lumos é feito em torno de recomendações e do Stremio. Veja como eles se diferenciam e quando o Projectivy é a melhor escolha.",
    """
<p class="lede">O Projectivy é o launcher que mais gente recomenda, e com razão. Se você está em dúvida entre os dois, a pergunta é simples: você quer uma tela inicial que dá para moldar em cada detalhe, ou uma que diz o que assistir?</p>
""" + CORRECTIONS + """
<h2>Escolha o Projectivy se</h2>
<ul>
  <li>Você quer instalar pela Play Store e resolver em um minuto.</li>
  <li>Você quer controlar a aparência de tudo: papéis de parede, formato dos ícones, categorias, espaçamento.</li>
  <li>Você quer suas entradas HDMI na tela inicial.</li>
  <li>Você quer usar em um idioma que não seja inglês, espanhol ou português: por enquanto o Lumos tem esses três.</li>
  <li>Você não quer pagar nada. Quase todo o Projectivy é grátis.</li>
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
<tr><th>Preço</th><td>Versão básica grátis. US$ 9,99 uma única vez desbloqueia as recomendações, o Descobrir e o Instant Play. Pular aberturas é grátis.</td><td>Grátis. Uma compra única opcional desbloqueia opções extras.</td></tr>
<tr><th>Instalação</th><td>Você baixa o Lumos Setup na TV. Ele instala o Lumos.</td><td>Google Play Store.</td></tr>
<tr><th>O que a tela inicial mostra</th><td>Uma visão grande do título em foco, depois fileiras de filmes e séries, depois os apps.</td><td>Seus apps em categorias, mais as fileiras que os apps publicam.</td></tr>
<tr><th>Recomendações</th><td>Próprias, calculadas na TV.</td><td>O que seus apps publicarem no Android TV.</td></tr>
<tr><th>Personalização</th><td>Quais fileiras, a ordem delas, apps fixados.</td><td>Quase tudo.</td></tr>
<tr><th>Entradas HDMI</th><td>Não.</td><td>Sim.</td></tr>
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
        ("O Projectivy é grátis?", "Quase todo o Projectivy Launcher é grátis. Uma compra única opcional desbloqueia opções extras. O Lumos tem uma versão básica grátis e um upgrade de pagamento único de US$ 9,99."),
        ("Posso instalar o Lumos e o Projectivy ao mesmo tempo?", "Sim. Os dois são apps comuns. Ative o serviço de acessibilidade só para o que deve abrir com o botão Início."),
    ],
)

# --------------------------------------------------------------------------- plume
page(
    "compare/plume-launcher/",
    "Lumos vs. Plume Launcher: um launcher pequeno ou um completo",
    "Lumos vs. Plume Launcher",
    "O Plume Launcher é um launcher de código aberto de 0,5 MB que mostra seus apps e seu próximo episódio. O Lumos acrescenta recomendações, páginas de títulos e reprodução pelo Stremio. Veja quando cada um faz sentido.",
    """
<p class="lede">O Plume e o Lumos partem da mesma reclamação: a tela inicial do Google TV está cheia de coisas que você não pediu. Eles respondem de jeitos opostos. O Plume tira quase tudo. O Lumos troca por um catálogo próprio.</p>
""" + CORRECTIONS + """
<h2>Escolha o Plume se</h2>
<ul>
  <li>Você quer o launcher mais leve que existe. O Plume tem cerca de meio megabyte.</li>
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

<figure><img src="{site}assets/v3/discover-960.webp" alt="A tela Descobrir do Lumos com climas e uma porcentagem de relevância" width="960" height="540" loading="lazy" /><figcaption>O Descobrir no Lumos. O Plume não tem nada parecido, de propósito.</figcaption></figure>

<h2>Onde eles diferem</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Lumos</th><th>Plume Launcher</th></tr></thead>
<tbody>
<tr><th>Preço</th><td>Versão básica grátis. US$ 9,99 uma única vez por tudo.</td><td>Grátis.</td></tr>
<tr><th>Código-fonte</th><td>Fechado.</td><td>Aberto (GPL).</td></tr>
<tr><th>Tamanho</th><td>Cerca de 7 MB.</td><td>Cerca de 0,5 MB.</td></tr>
<tr><th>Tela inicial</th><td>A arte do título em foco, fileiras de filmes e séries, apps.</td><td>Seus apps favoritos e seu próximo episódio.</td></tr>
<tr><th>Continuar assistindo</th><td>Lido das suas contas do Stremio, do Trakt e do Simkl, e dos apps que compartilham com a TV, como Netflix e Disney+.</td><td>Lido da lista Watch Next do próprio Android TV, que inclui Stremio e Nuvio.</td></tr>
<tr><th>Recomendações e busca</th><td>Sim, as duas próprias.</td><td>Não.</td></tr>
<tr><th>Uso de rede</th><td>Baixa imagens e avaliações, e fala com os serviços que você conecta.</td><td>Muito pouco.</td></tr>
<tr><th>Botão Início no Android 13+</th><td>O Lumos Setup resolve. Não precisa de computador.</td><td>Precisa de uma permissão concedida via adb, ou da opção de permitir nas Configurações onde a TV tiver.</td></tr>
<tr><th>Idiomas</th><td>Inglês, espanhol e português do Brasil.</td><td>Vários, incluindo espanhol.</td></tr>
</tbody></table></div>

<h2>Sobre memória e velocidade</h2>
<p>O Plume sempre vai usar menos memória que o Lumos. Ele desenha alguns ícones, e o Lumos desenha imagens e reproduz trailers. Em uma TV que já sofre com o próprio launcher, o Plume é a escolha mais segura.</p>
<p>Mesmo assim, dá para usar o Lumos em aparelhos modestos. Testo cada versão em uma TV TCL com 2,4 GB de memória.</p>
""",
    [("Comparar", "compare/"), ("Plume Launcher", None)],
    faq=[
        ("O Plume Launcher é de código aberto?", "Sim. O Plume Launcher é distribuído sob a GPL e o código está no GitHub. O Lumos tem código fechado."),
        ("Qual é mais leve, o Plume ou o Lumos?", "O Plume. Ele tem cerca de 0,5 MB e desenha muito pouco. O Lumos tem cerca de 7 MB e mostra imagens, trailers e recomendações."),
        ("O Plume mostra o Continuar assistindo do Stremio?", "Sim, pela lista Watch Next do Android TV. O Lumos lê da sua conta do Stremio e também pode iniciar o stream e mostrar Pular abertura."),
    ],
)

# --------------------------------------------------------------------------- stock
page(
    "compare/google-tv-home/",
    "Lumos vs. a tela inicial do Google TV: o que você ganha e o que perde",
    "Lumos vs. a tela inicial do Google TV",
    "O que muda quando você troca a tela inicial original do Google TV pelo Lumos: sem anúncios e com recomendações locais, mas sem perfis infantis e sem a aba Ao vivo. O launcher original continua instalado.",
    """
<p class="lede">A tela inicial do Google TV funciona, e para muita gente está ótima. Os motivos mais comuns para trocar são o banner patrocinado no topo, as fileiras que não dá para remover e a sensação de que ela fica mais lenta a cada atualização.</p>

<h2>O que você ganha</h2>
<ul>
  <li><b>Sem anúncios.</b> O Lumos não tem títulos patrocinados e ninguém pode comprar um lugar na sua tela.</li>
  <li><b>Recomendações que ficam na TV.</b> As do Google vêm da sua conta do Google. O Lumos calcula as dele com o que você assiste nesta TV e não envia nada.</li>
  <li><b>Fileiras que você controla.</b> Você escolhe quais fileiras existem e em que ordem.</li>
  <li><b>Stremio como fonte de primeira classe.</b> O Google TV trata o Stremio como só mais um app.</li>
</ul>

<h2>Do que você abre mão</h2>
<p>Tenha certeza de que isso não faz falta antes de trocar.</p>
<ul>
  <li><b>Perfis e perfis infantis.</b> O Lumos tem um só histórico por TV e não tem controle parental.</li>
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
        ("O Lumos tem perfis infantis?", "Não. O Lumos mantém um só histórico por TV e não tem controle parental. Se você depende dos perfis infantis do Google TV, fique com a tela inicial original."),
    ],
)

# --------------------------------------------------------------------------- guides hub
page(
    "guides/",
    "Guias sobre as telas iniciais do Android TV e do Google TV",
    "Guias",
    "Guias práticos sobre as telas iniciais do Android TV e do Google TV: remover anúncios, fazer o botão Início abrir outro launcher e colocar o Stremio na tela inicial.",
    """
<p class="lede">Anotações sobre problemas que encontrei enquanto fazia um launcher. A maioria vale para qualquer launcher, não só para o Lumos.</p>
<div class="list">
  <a href="remove-google-tv-ads/"><b>Como remover os anúncios da tela inicial do Google TV</b><span>O modo Somente apps, ou um launcher diferente</span></a>
  <a href="android-tv-home-button-launcher/"><b>Por que o botão Início ignora seu novo launcher</b><span>As configurações restritas no Android 13 e nos mais novos, e três jeitos de contornar</span></a>
  <a href="stremio-android-tv-home-screen/"><b>Stremio na tela inicial da sua TV</b><span>Continuar assistindo, reprodução em um toque e pular abertura</span></a>
  <a href="skip-intro-stremio-android-tv/"><b>Como pular aberturas no Stremio na sua TV</b><span>Grátis, em quatro passos, e por que o botão às vezes não aparece</span></a>
  <a href="best-android-tv-launchers/"><b>Launchers para Android TV em 2026</b><span>Sete, e para quem é cada um</span></a>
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
    "Como remover os anúncios da tela inicial do Google TV (2026)",
    "Como remover os anúncios da tela inicial do Google TV",
    "Dois jeitos de se livrar dos anúncios e das fileiras patrocinadas no Google TV: o modo Somente apps nas Configurações, ou um launcher diferente como Projectivy, Plume ou Lumos. O que você perde com cada um.",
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
  <li><b>Plume Launcher.</b> De código aberto e com cerca de meio megabyte. Mostra seus apps e seu próximo episódio.</li>
  <li><b>Lumos.</b> O que eu faço. Mostra recomendações calculadas na TV e tem extras para o Stremio. A versão básica é grátis.</li>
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
    "Por que o botão Início ignora seu novo launcher de Android TV, e como resolver",
    "Por que o botão Início ignora seu novo launcher",
    "Nas TVs com Android 13 e mais novos, a chave de acessibilidade de que um launcher precisa fica bloqueada para apps instalados por um arquivo (configurações restritas). Três soluções: permitir configurações restritas, um comando adb ou um instalador no estilo de loja.",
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
    "Stremio na tela inicial da sua TV: Continuar assistindo, um toque, pular abertura",
    "Stremio na tela inicial da sua TV",
    "Como ter o Continuar assistindo do Stremio na tela inicial do Android TV ou do Google TV, iniciar o stream certo em um toque e pular aberturas. O que o Lumos faz, como funciona e onde ele deixa a desejar.",
    """
<p class="lede">O Stremio na TV é bom para encontrar coisas e nem tanto para a rotina do dia a dia. Para continuar uma série você abre o app, procura a série, escolhe o episódio, escolhe um stream e espera. Esta página explica como encurtar isso, e como o Lumos faz.</p>

<h2>Continuar assistindo na tela inicial</h2>
<p>Há dois jeitos de levar isso para lá.</p>
<ul>
  <li><b>Pelo Android TV.</b> Os apps podem publicar o que você estava assistindo em uma lista do sistema chamada Watch Next. Um launcher que lê essa lista, como o Plume ou a tela inicial do Google TV, mostra o que o app tiver publicado.</li>
  <li><b>Pela sua conta do Stremio.</b> O Lumos entra no Stremio com um código pelo celular e lê sua biblioteca diretamente. Aí ele mostra o mesmo Continuar assistindo que você vê dentro do Stremio, com o progresso, em qualquer TV em que você tenha entrado.</li>
</ul>
<p>Se você também usa o Trakt ou o Simkl, o Lumos reúne os três em uma só fileira e remove as duplicatas. Conectar mais de uma conta faz parte do upgrade pago.</p>

<h2>Reprodução em um toque</h2>
<p>O Stremio pede que você escolha um stream toda vez. O Lumos tem um recurso chamado Instant Play que escolhe por você. Você define uma vez a qualidade e o idioma que prefere. Quando você aperta Assistir, o Lumos pede streams aos seus addons do Stremio, escolhe o mais compatível e entrega ao player do Stremio.</p>
<p>Ele só usa os addons que você já tem no Stremio. O Lumos não fornece streams nem addons próprios. Se preferir escolher, há uma configuração que faz Assistir sempre abrir a lista de streams.</p>

<figure><img src="{site}assets/v3/home-hawkeye-960.webp" alt="Início do Lumos com uma série em foco e uma fileira Continuar assistindo" width="960" height="540" loading="lazy" /><figcaption>Continuar assistindo no Início do Lumos, lido da biblioteca do Stremio.</figcaption></figure>

<h2>Pular abertura, pular resumo e próximo episódio</h2>
<p>Enquanto o Stremio reproduz, o Lumos mostra um pequeno botão Pular sobre o player no momento certo. Funciona assim:</p>
<ul>
  <li>As marcações de tempo vêm de bancos de dados da comunidade com os tempos de aberturas e resumos (TheIntroDB, IntroDB e SkipDB). O Lumos envia a eles apenas os identificadores do título e do episódio e a duração do vídeo.</li>
  <li>O Lumos lê a posição da reprodução pelos controles de mídia do Android. É por isso que ele pede acesso a notificações.</li>
  <li>Quando você aperta Pular, ele avança o player do Stremio até o fim da abertura.</li>
</ul>
<p>O limite é a cobertura. Séries populares estão bem cobertas e as menos conhecidas muitas vezes não. Quando não há marcação de tempo, nenhum botão aparece.</p>

<p>Esta parte é grátis. O guia para <a href="{root}guides/skip-intro-stremio-android-tv/">pular aberturas no Stremio</a> tem os passos.</p>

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
        ("Dá para pular aberturas no Stremio no Android TV?", "Com o Lumos, sim, nos episódios cobertos pelos bancos de dados de aberturas da comunidade. O Lumos mostra um botão Pular sobre o player do Stremio e avança até depois da abertura. É grátis e funciona também sobre o Stremio Origin e o Nuvio."),
        ("O Lumos fornece streams ou addons?", "Não. O Lumos usa os addons já instalados na sua conta do Stremio e reproduz pelo Stremio, pelo Stremio Origin ou pelo Nuvio."),
    ],
)

# --------------------------------------------------------------------------- skip intro
page(
    "guides/skip-intro-stremio-android-tv/",
    "Como pular aberturas no Stremio no Android TV e Google TV (grátis)",
    "Como pular aberturas no Stremio na sua TV",
    "Adicione Pular abertura, Pular resumo e Próximo episódio ao Stremio no Android TV ou Google TV, de graça. Como configurar, com quais players funciona e por que o botão às vezes não aparece.",
    """
<p class="lede">A Netflix tem um botão para pular a abertura. No app do Stremio na TV, você fica apertando Direita até a música acabar. O Lumos, a tela inicial que eu faço, adiciona esse botão sobre o player do Stremio. Essa parte do Lumos é grátis, sem um teste que acaba.</p>

<h2>Como configurar</h2>
<ol>
  <li>Instale o Lumos na TV: abra o app <b>Downloader</b>, digite <b class="code">5170614</b> e aperte <b>Instalar o Lumos</b> no Lumos Setup.</li>
  <li>Ative o <b>botão Início</b> quando o Lumos pedir. A mesma permissão do Android deixa ele desenhar o botão de pular sobre o player.</li>
  <li>Permita o <b>Acesso a notificações</b>. O Android só informa a posição da reprodução a apps com essa permissão. O Lumos a usa para saber em que segundo do episódio você está, não para ler suas notificações.</li>
  <li>Assista a um episódio no Stremio. Quando a abertura começa, o botão <b>Pular abertura</b> aparece sobre o vídeo. Aperte OK para pular na hora, ou espere cinco segundos e o Lumos pula por você. Aperte Voltar para ver a abertura.</li>
</ol>
<p>Pulou sem querer? Desfazer fica alguns segundos na tela. Se só quer pular quando apertar OK, escolha <b>Mostrar um botão</b> para a abertura nas Configurações do Lumos.</p>

<h2>Com quais players funciona</h2>
<ul>
  <li><b>Stremio</b>, com o player dele.</li>
  <li><b>Stremio Origin</b>, no que você inicia pelo Lumos, depois de usar <b>Conectar o Stremio Origin</b> nas Configurações do Lumos.</li>
  <li><b>Nuvio</b>.</li>
</ul>
<p>O Origin e o Nuvio podem mostrar um botão de pular próprio. Se aparecerem dois, desative um.</p>

<h2>Por que o botão não aparece</h2>
<p>O Lumos precisa saber onde a abertura começa e termina. Os tempos vêm do TheIntroDB, do IntroDB e do SkipDB, que as pessoas preenchem à mão. Se o botão não aparece, quase sempre é por um destes motivos:</p>
<ul>
  <li><b>Ninguém adicionou esse episódio ainda.</b> Séries populares estão bem cobertas e as menos conhecidas muitas vezes não.</li>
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
        ("Dá para pular aberturas no Stremio no Android TV?", "Sim. O Lumos, um app grátis para Android TV e Google TV, mostra um botão Pular abertura sobre o player do Stremio nos episódios cobertos por bancos de dados da comunidade."),
        ("Pular abertura é grátis no Lumos?", "Sim. Pular aberturas, resumos e créditos faz parte da versão grátis. O upgrade de US$ 9,99, pago uma única vez, é para as recomendações, o Descobrir e o Instant Play."),
        ("Funciona com VLC ou MX Player?", "Não. O botão aparece sobre os players próprios do Stremio, do Stremio Origin e do Nuvio, não sobre um player externo."),
    ],
)

# --------------------------------------------------------------------------- best launchers
page(
    "guides/best-android-tv-launchers/",
    "Os melhores launchers para Android TV e Google TV em 2026, e para quem é cada um",
    "Launchers para Android TV em 2026, e para quem é cada um",
    "Projectivy, Monet, AT4K, Arc, FLauncher, Plume e Lumos: em que cada launcher para Android TV e Google TV é bom, quanto custa e o que acontece com o botão Início.",
    """
<p class="lede">Não existe um melhor launcher, e sim um que combina com o seu jeito de usar a TV. Se quer uma resposta rápida: Projectivy se você gosta de personalizar, Plume se quer algo mínimo, e Lumos se assiste a quase tudo pelo Stremio.</p>
<div class="note"><p>Eu faço o Lumos, o último da lista, então leia o que digo sobre ele com isso em mente. Este não é um teste prático dos sete. As informações vêm das páginas e análises indicadas no final, conferidas em dezembro de 2026.</p></div>

<h2>Lado a lado</h2>
<div class="tbl"><table>
<thead><tr><th></th><th>Bom para</th><th>Preço</th><th>Onde conseguir</th></tr></thead>
<tbody>
<tr><th>Projectivy</th><td>Personalizar tudo</td><td>Grátis, com um Premium pago opcional</td><td>Play Store</td></tr>
<tr><th>Monet</th><td>Widgets, perfis e fundos dinâmicos</td><td>Grátis, com um Premium opcional de pagamento único</td><td>Play Store</td></tr>
<tr><th>AT4K</th><td>Uma grade de apps organizada</td><td>Grátis, com extras pagos</td><td>Play Store</td></tr>
<tr><th>Arc</th><td>Um visual como o da Apple TV</td><td>Grátis, de código aberto</td><td>Um arquivo que você baixa</td></tr>
<tr><th>FLauncher</th><td>Uma grade simples e leve</td><td>Grátis, de código aberto</td><td>Play Store</td></tr>
<tr><th>Plume</th><td>Seus apps e seu próximo episódio, em meio megabyte</td><td>Grátis, de código aberto</td><td>Um arquivo que você baixa</td></tr>
<tr><th>Lumos</th><td>Filmes, séries e Stremio</td><td>Grátis, US$ 9,99 uma vez por tudo</td><td>Um arquivo que você baixa</td></tr>
</tbody></table></div>

<h2>Como escolher</h2>
<ul>
  <li><b>Você quer controlar cada detalhe.</b> Projectivy. Leva um tempo para configurar.</li>
  <li><b>Você quer widgets ou vários perfis.</b> Monet.</li>
  <li><b>Você só quer seus apps, organizados.</b> AT4K, Arc ou FLauncher. Antes de escolher o FLauncher, veja quando foi atualizado pela última vez.</li>
  <li><b>Sua TV é lenta ou tem pouca memória.</b> Plume. Aqui o Lumos seria uma escolha ruim, porque usa mais memória que uma grade simples.</li>
  <li><b>Você usa o Stremio quase todo dia.</b> Lumos. Ele coloca Continuar assistindo na tela inicial e adiciona Pular abertura ao player.</li>
  <li><b>Você tem filhos que usam os perfis do Google TV.</b> Fique com a tela inicial do Google. A maioria dos launchers não substitui os perfis infantis.</li>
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
<p>Android Authority sobre o <a href="https://www.androidauthority.com/projectivy-launcher-android-tv-3684205/">Projectivy</a>, AVPasión sobre o <a href="https://www.avpasion.com/monet-launcher-google-tv-widgets-fondos-anuncio/">Monet</a>, o <a href="https://www.avpasion.com/at4k-launcher-cambia-tu-google-tv-menos-anuncios/">AT4K</a> e o <a href="https://www.avpasion.com/launcher-android-tv-mejor-google-tv-limpio-rapido/">Arc</a>, e a página do projeto <a href="https://gitlab.com/flauncher/flauncher">FLauncher</a>. Para ver o Plume e o Projectivy ao lado do Lumos, veja a <a href="{root}compare/">comparação</a>.</p>
""",
    [("Guias", "guides/"), ("Launchers para Android TV", None)],
    faq=[
        ("Qual é o melhor launcher para Android TV?", "Depende do que você quer. O Projectivy é o mais personalizável, o Plume é o menor e o Lumos é feito para quem assiste pelo Stremio."),
        ("Existe um launcher para Google TV sem anúncios?", "Sim. Os anúncios são da tela inicial do Google, então outro launcher, como Projectivy, Plume ou Lumos, não os mostra."),
        ("Um launcher deixa a TV mais lenta?", "Um simples, como o Plume ou o FLauncher, usa muito pouco. Os que têm imagens grandes, o Lumos incluído, usam mais memória."),
    ],
)
