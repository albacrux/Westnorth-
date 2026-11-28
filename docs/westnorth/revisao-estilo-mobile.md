# Revisão de estilo, acessibilidade e diagramação (2026-11-28)

Pedido do dono: entender por que o mapa não ocupava a tela inteira e fazer uma última
revisão do HUD contra a pesquisa de jogos mobile (`manual-ui-android.md`) e referências
do gênero (Fire Emblem Heroes, Into the Breach). Medidas em px do A06 (1600×720), tema
"Westnorth (celular)" com o tema de UI Celes e fontes de Android.

## 1. Por que o mapa não ocupava a tela

1. **Mapas menores que a tela.** Os cenários de teste das capturas têm 6×4 hexes; o
   motor centraliza o mapa e preenche o resto com o fundo escuro. Em mapas de jogo
   (ex.: The Freelands, 40×22) a 1,5× o mapa cobre a tela toda.
2. **Borda fora do mapa.** O tema herdava `MAIN_MAP_BORDER` (meio hex de esmaecimento
   mais a fileira de borda do mapa): a câmera podia mostrar uma faixa escura de
   ~120 px nas bordas. **Corrigido:** no tema Westnorth `border_size = 0`, a câmera
   para na borda do mapa jogável, como nos jogos táticos mobile.
3. O que sobra de escuro em alguns mapas é o próprio desenho do mapa (cantos vazios,
   formato irregular).

## 2. Referências

| Fonte | O que vale para nós |
|---|---|
| Fire Emblem Heroes (wiki, guia oficial) | Mapa inteiro visível sem rolar (grade 8×6 feita para o celular). Botão **Danger Area** embaixo destaca onde os inimigos alcançam. Só ~6 ícones na tela de batalha; o resto em submenus. Resultado da ação mostrado no topo |
| Into the Breach mobile (Subset) | Toda janela refeita para toque; botões grandes; escala da interface ajustável; mapas pequenos cabem na tela |
| Fortnite — *Designing for mobile* | No máximo 5–6 controles ativos; moeda, progresso e ação principal em destaque |
| Zona do polegar (Hoober/Smashing; Parachute) | Em paisagem, os dois cantos inferiores são a zona confortável; ações destrutivas longe e com confirmação |
| Acessibilidade (Unity, MDN/WCAG 2.2, Felgo, Game Accessibility Guidelines) | Contraste 4,5:1 (3:1 texto grande); cor nunca sozinha (símbolo/texto junto); texto ampliável; alvos ≥ 9 mm |

## 3. Auditoria do HUD (tema Westnorth)

| Elemento | Medida | Regra (manual) | Situação |
|---|---|---|---|
| Terminar Turno | 300×92, texto 26 | ação principal ≥ 76 px | OK |
| Recrutar / Desfazer / Próxima | 84×84 | ≥ 79 px | OK |
| Rótulos dos botões redondos | 15 px | piso 18 px | **Corrigido → 18 px** |
| Nível, alinhamento, XP no cartão | 16 px | piso 18 px | **Corrigido → 18 px** |
| "MP" antes do número | ~15 px cinza escuro | piso 18 px, contraste | **Corrigido → ~18 px, cinza mais claro** |
| ☰ | 60×52 | botão comum ≥ 44 (ideal 79) | Aceitável |
| Zoom ＋/− | 64×64 | botão comum ≥ 44 | Aceitável (a pinça é o caminho principal) |
| Alcance inimigo | só no ☰ | referência FEH: botão visível | **Novo botão "Perigo" (84 px) na borda direita** |
| Controles sempre visíveis | ☰, ＋, −, Perigo, Recrutar, Desfazer, Próxima, Terminar | 5–6 (Fortnite) | Acima; ＋/− são candidatos a sair (ver 4) |
| Barras de HP/XP | borda esquerda do hex | não cobrir a unidade | OK (#57) |
| HP só por cor? | barra verde→vermelha + número 55/55 | cor nunca sozinha | OK no cartão |
| Esferas de estado no mapa (verde/amarelo/vermelho) | só cor | cor nunca sozinha | **Pendente** (upstream; ver 4) |
| Mapa útil a 1,5× | ~20×6,7 hexes; cartão cobre ~28% da altura à esquerda | — | Ver 4 |

## 3b. Pedidos do dono durante a revisão

- **Contorno branco nas unidades** (destaque contra o fundo, silhueta): feito nos sprites
  das classes, 1 px na 1× e 2 px na @2x, sólido (sem semitransparência, regra do
  validador). Unidades do upstream continuam sem contorno.
- **Coroa sobre a cabeça dos líderes**: a esfera e a coroa eram desenhadas em x≈19–36,
  y<17 do hex, onde fica a cabeça dos sprites novos. Agora a esfera fica na coluna
  esquerda, acima das barras, e a coroa ao lado do ombro direito, abaixo do selo
  (`data/westnorth/override/images/misc/`).

Capturas: `capturas/ui12-borda-mapa.jpg`, `ui12-perigo.jpg`, `ui12-contorno-coroa.jpg`.

- **Barra do topo** (pedido do dono): virou um chip grande só com o ouro; o resto
  (turno, renda, aldeias, hora do dia) aparece no título do Recrutar e na Tabela de
  Estatísticas (toque no ouro). `capturas/ui13-ouro-recrutar.jpg`.

## 4. Recomendações (ainda não feitas)

1. **Cartão da unidade mais compacto** quando o jogador está movendo (só tipo, HP e MP),
   com o completo a um toque: a 1,5× o mapa mostra ~6,7 fileiras e o cartão de 200 px
   esconde quase 2 delas no canto esquerdo.
2. **Tirar ＋/− da tela** (ficam no ☰ "Mais...") se o teste no A06 mostrar que a pinça
   basta: volta a 6 controles, como pede a referência.
3. **Esferas com forma além da cor** (ex.: anel cheio = pode agir, meio = só atacar,
   vazio = acabou), para daltônicos. É arte de interface do upstream; pedido ao gerador.
4. **Mapas do Westnorth do tamanho da tela** (≈ 18×7 hexes a 1,5×), como os 8×6 do FEH:
   o jogador vê o tabuleiro todo e quase não rola.
5. **Escala de interface** nas Preferências (Into the Breach oferece): hoje só existe
   a escala de fonte do upstream, que corta texto acima de 100% (D33).

## Fontes
- [Fire Emblem Heroes — Fire Emblem Wiki](https://www.fireemblemwiki.org/wiki/FEH)
- [Fire Emblem Heroes — guia oficial, ajustes (Danger Area)](https://new-guide.fire-emblem-heroes.com/en-GB/feh-3540.html)
- [ResetEra — exemplary UI design in games](https://www.resetera.com/threads/exemplary-ui-design-in-games-warning-gifs.4080/page-2)
- [TouchArcade — entrevista Into the Breach mobile](https://toucharcade.com/2022/08/08/into-the-breach-mobile-interview-subset-games-ftl-nintendo-switch-netflix-games-ipad-iphone/)
- [Droid Gamers — Into the Breach mobile review](https://www.droidgamers.com/reviews/into-the-breach-mobile-review/)
- [Epic — Designing for mobile in Fortnite](https://dev.epicgames.com/documentation/fortnite/designing-for-mobile-in-fortnite)
- [Smashing Magazine — The Thumb Zone](https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users)
- [Parachute Design — Thumb zone UX](https://parachutedesign.ca/blog/thumb-zone-ux/)
- [Unity — Accessibility basics](https://unity.com/blog/video-game-accessibility-basics)
- [MDN — Mobile accessibility checklist](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Mobile_accessibility_checklist)
- [Felgo — Accessible apps and games](https://blog.felgo.com/cross-platform-development/accessible-apps-and-games)
