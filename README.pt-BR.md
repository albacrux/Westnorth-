<p align="center">
  <img src="docs/westnorth/vitrine/01-titulo.jpg" alt="Tela inicial do Westnorth no celular" width="100%">
</p>

<h1 align="center">Westnorth</h1>

<p align="center">
  <b>A Batalha por Wesnoth, refeita para o seu celular.</b><br>
  Um fork gratuito e de código aberto do clássico jogo de estratégia por turnos, redesenhado para telas de toque:<br>
  interface pensada para o polegar, arte HD, tradução completa para português do Brasil e um sistema de classes a caminho.
</p>

<p align="center">
  <a href="https://github.com/albacrux/westnorth/releases/tag/nightly"><img alt="Baixar o APK" src="https://img.shields.io/badge/Baixar-APK%20Android-3ddc84?logo=android&logoColor=white"></a>
  <a href="https://github.com/albacrux/westnorth/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/albacrux/westnorth/actions/workflows/ci.yml/badge.svg"></a>
  <a href="COPYING"><img alt="Licença: GPL v2+" src="https://img.shields.io/badge/licen%C3%A7a-GPL%20v2%2B-blue"></a>
  <img alt="Plataforma: Android arm64" src="https://img.shields.io/badge/plataforma-Android%20arm64-brightgreen">
  <img alt="PRs são bem-vindos" src="https://img.shields.io/badge/PRs-bem--vindos-orange">
  <a href="README.md"><img alt="Read in English" src="https://img.shields.io/badge/read%20in-English-yellow"></a>
</p>

---

## Por que o Westnorth?

*A Batalha por Wesnoth* é um dos melhores jogos de estratégia de código aberto que existem, mas foi feito para mouse e monitor
grande. A versão oficial para Android é uma alfa inicial pensada para tablets, e a única opção na Google Play é paga.

O Westnorth parte do mesmo código GPL e faz o trabalho que faltava: **cada tela foi revisada e refeita para um celular de 6,7"
em 1600×720**, a arte foi redesenhada e a interface inteira foi traduzida. É grátis, é aberto e você pode fazer o seu fork.

> **Testado em:** Samsung Galaxy A06 (aparelho de entrada: Helio G85, 4 GB de RAM) na horizontal. Se roda bem lá, roda bem no seu.

## O que muda

<table>
<tr>
<td width="50%"><img src="docs/westnorth/vitrine/02-mapa.jpg" alt="HUD da batalha"></td>
<td width="50%"><img src="docs/westnorth/vitrine/03-ataque.jpg" alt="Tela de ataque"></td>
</tr>
<tr>
<td><b>HUD com o mapa em primeiro lugar.</b> O mapa ocupa a tela toda. Ouro, menu, minimapa e Terminar&nbsp;Turno flutuam sobre ele,
na zona do polegar; o minimapa se recolhe com um toque.</td>
<td><b>Ataque em formato de duelo.</b> Retratos grandes, vida esperada, chances de acerto e todas as armas numa tela só, com
botões grandes de Atacar / Cancelar.</td>
</tr>
<tr>
<td><img src="docs/westnorth/vitrine/04-recrutar.jpg" alt="Grade de recrutamento"></td>
<td><img src="docs/westnorth/vitrine/05-campanhas.jpg" alt="Lista de campanhas"></td>
</tr>
<tr>
<td><b>Recrutar em cartões.</b> Grade de cartões com arte, papel e preço, no lugar da lista de desktop.</td>
<td><b>Menus que cabem na tela.</b> Escolha de campanha, preferências, narração e diálogos foram redimensionados para que nada exija mouse, teclado ou caça à barra de rolagem.</td>
</tr>
</table>

### Controles de toque
- **Toque** para selecionar, **toque de novo** para mover, **toque no inimigo** para atacar, **arraste** para rolar o mapa.
- **Pinça** para dar zoom em volta dos dedos; no celular o mapa já começa em 1,5×.
- **Toque longo** num hex abre um menu de contexto com ícones grandes.
- Botão **Perigo** (área de alcance inimiga) e aviso de **Terminar Turno** que você pode desligar.

### Arte HD em todo lugar
- **Mais de 400 tipos de unidade redesenhados em HD**, com retratos novos, para ler bem numa tela pequena.
- **Texturas de terreno novas** (grama, estradas, areia, neve, pântano, cavernas) no mesmo estilo de hex do original.
- Contorno fino em todas as unidades e um piscar vermelho quando a unidade é atingida, para você sempre ver o que aconteceu.

### Qualidade de vida
- Recrutar direto no castelo que você selecionou.
- "Terminar turno e não perguntar mais" para quem acha o aviso chato.
- 30 quadros por segundo no Android, para poupar bateria em chips fracos.
- Caixas de seleção, controles deslizantes e menus suspensos do tamanho do dedo; opções só de desktop (janela, tela cheia, VSync) ficam escondidas.
- Um **teste de fumaça em 1600×720** roda no CI, para que uma tela nunca mais quebre em silêncio.

### No seu idioma
- **Português do Brasil completo**: interface, ajuda, descrições de unidades, multiplayer e editor. Os diálogos das campanhas estão
  sendo traduzidos agora. Outros idiomas: o fluxo gettext normal do Wesnoth funciona sem mudanças.

### Próximo passo: classes
Um **sistema de classes** estilo jogo de tática já é jogável como protótipo: seis classes, troca de classe em vilas e castelos
mantendo nível e XP, uma era com duas facções e dez conquistas. Veja [`docs/westnorth/classes.md`](docs/westnorth/classes.md).

## Instalar (Android, arm64)

1. Baixe o **`westnorth-arm64-v8a.apk`** da [versão mais recente](https://github.com/albacrux/westnorth/releases/tag/nightly).
2. Permita a instalação pelo navegador ou gerenciador de arquivos quando o Android pedir.
3. Abra o **Westnorth**. Na primeira vez ele baixa os dados do jogo (cerca de **0,5 GB**, use Wi-Fi).
4. O Westnorth convive com o Wesnoth oficial, então dá para comparar lado a lado. Os saves sobrevivem às atualizações.

Quer atualização automática? Adicione `https://github.com/albacrux/westnorth` ao [Obtainium](https://obtainium.imranr.dev/).

> O Westnorth ainda é uma alfa. [Abra uma issue](https://github.com/albacrux/westnorth/issues/new/choose) se algo ficar pequeno,
> grande ou simplesmente errado no seu aparelho. Capturas de tela ajudam muito.

## Como contribuir

Você não precisa saber C++. Os jeitos mais fáceis de ajudar:

| Eu posso... | Comece por aqui |
|---|---|
| **Jogar e relatar** um bug ou uma tela difícil de usar no meu celular | [Nova issue → Relato de aparelho](https://github.com/albacrux/westnorth/issues/new/choose) |
| **Traduzir** campanhas ou a interface para português do Brasil ou outro idioma | [`docs/westnorth/traducoes`](docs/westnorth/traducoes) e as tabelas em [`utils/westnorth/translations`](utils/westnorth/translations) |
| **Escrever WML/Lua** (temas, layouts, classes, eras) | [`docs/westnorth/manual-ui-android.md`](docs/westnorth/manual-ui-android.md) |
| **Fazer arte** (sprites, terreno, retratos) | [`docs/westnorth/plano-sprites.md`](docs/westnorth/plano-sprites.md) |
| **Compilar ou portar** para outro aparelho | [`INSTALL.md`](INSTALL.md) e [`packaging/android`](packaging/android) |

Tudo o que o projeto aprendeu sobre celulares e Wesnoth está escrito em [`docs/westnorth`](docs/westnorth). Comece por
[`achados-ui.md`](docs/westnorth/achados-ui.md): economiza dias.

## Faça o seu fork

O Westnorth é GPL e forks são bem-vindos. O trabalho foi separado de propósito para você levar só o que precisa: o
patch de entrada por toque, o tema de HUD do celular (`data/themes/westnorth.cfg`), os tamanhos da GUI2 em `data/gui/themes`,
o pipeline de sprites e terreno em `utils/westnorth` ou o empacotamento de dados do Android em `packaging/android/westnorth`.
As mudanças no motor têm um comentário `// Westnorth:` para facilitar o cherry-pick. Conte o que você fez e vamos linkar aqui.

## Créditos e licença

O Westnorth é construído sobre **[A Batalha por Wesnoth](https://www.wesnoth.org/)**, criada por David White e desenvolvida por centenas
de colaboradores ao longo de vinte anos. Todo o mérito do jogo é deles. O Westnorth é um fork pessoal e sem fins comerciais, e não é
endossado pelo projeto Wesnoth. Se você gostar, apoie também o original:
[doações para o Wesnoth](https://www.spi-inc.org/projects/wesnoth/).

- Código: GNU GPL v2 ou posterior (veja [COPYING](COPYING)).
- Arte e música: como no upstream, GPL v2+ ou CC BY-SA 4.0 (veja [`copyright`](copyright)).
- A arte própria do fork (sprites HD, retratos e texturas de terreno) foi produzida com ferramentas de imagem por IA e conferida pelos
  validadores de `utils/westnorth`; é liberada nos mesmos termos GPL v2+ do restante do projeto.

<details>
<summary><b>Sobre A Batalha por Wesnoth (upstream)</b></summary>

**The Battle for Wesnoth** é um jogo de estratégia tática por turnos, de código aberto, com tema de alta fantasia, com combate
solo e multiplayer online ou na mesma tela. Lute para recuperar o trono de Wesnoth, busque a chave da imortalidade ou viva
qualquer uma das muitas outras aventuras.

- Fóruns: <https://forums.wesnoth.org/> · Discord: <https://discord.gg/battleforwesnoth> · Wiki: <https://wiki.wesnoth.org/>
- Compilar do código-fonte: [INSTALL](INSTALL.md). Guia de contribuição do upstream: [CONTRIBUTING](CONTRIBUTING.md).

</details>
