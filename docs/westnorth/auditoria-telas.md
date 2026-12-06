# Auditoria das telas e menus fora do combate (UI-11)

Pedido do dono (2026-12-06): checar todas as telas e menus **antes do cenário de combate** e,
se houver texto pequeno, ilustração pequena, barra de rolagem ou qualquer fluxo de desktop,
instaurar uma revisão geral de layout. Método: `utils/westnorth/screenshot.sh` com
`WESTNORTH_ANDROID=1` (fontes e tema Celes do A06), 1600×720, idioma pt-BR (os `.mo` do
pt-BR precisam estar compilados em `translations/pt_BR/LC_MESSAGES/`, senão a captura sai em
inglês e esconde os textos mais longos).

Critério (de `manual-ui-android.md`): alvo de toque ≥ 44 px (piso absoluto 39 px), texto ≥ 18 px,
rótulos de checkbox e valores a 22 px.

## 1. Telas verificadas

| Tela | Achado | Ação |
|---|---|---|
| Tela inicial | Botões de 60 px e ícones de 56 px: ok. | — |
| Idioma | Lista de 47 px por linha: ok. Caixa "mostrar traduções em andamento" pequena. | caixa maior (UI-11) |
| Preferências › Geral | Caixas de seleção de 20 px em linhas de 32 px; deslizantes com trilho de 1 px e alça de 16×22 px: **difícil de tocar**. | UI-11 |
| Preferências › Atalhos | Lista de teclas de atalho: **conceito de desktop**, sem teclado no celular. | pendente (esconder a aba) |
| Preferências › Resolução e animações | Tamanho da janela, tela cheia, VSync e escala de pixel: **de desktop** (o Android ignora). | escondidos no celular (UI-11) |
| Preferências › Som | Deslizantes finos. | UI-11 |
| Preferências › Multiplayer | Caixas pequenas, botões ok. | UI-11 |
| Preferências › Avançado | 60+ opções em linhas de 42 px: ok; várias são de desktop (cursor do mouse, relógio de 12 h). | pendente |
| Ajuda | Lista de tópicos ok (46 px). Setas ← → de 60×30 px e busca de 30 px: pequenas. | pendente |
| Sobre | Botões "Copiar/Relatar/Manual/Migrar" de 36 px com texto de 18 px. | pendente |
| Campanhas | Combos "Modificações / Combate / Dificuldade" com 32 px; filtro do cabeçalho apertado. | combos 44 px (UI-11) |
| Narração das missões | Já refeita (D103). | — |
| Multiplayer (escolha) | Quatro blocos grandes: ok. | — |
| Conquistas | Lista rolável ok; combo de 28 px. | combo 44 px (UI-11) |
| Add-ons (conectar) | Caixa de texto e botões ok; precisa de rede para o gerenciador. | text_box 44 px (UI-11) |
| Editor de mapas | **Tema inteiro de desktop**: menu de 25 px com fonte de 12 px, ícones de 30 px, paleta de hexes de 38 px. | fase 2 (tema próprio) |

## 2. Mudanças da UI-11 (tema Celes e padrão, só com `ANDROID`)

- Caixa de seleção: 30 px dentro de linha de 44 px, rótulo a 22 px.
- Deslizante (`default` e `minimal`): trilho de 4 px, alça de 28×40 px, linha de 44 px.
- Menu suspenso (`menu_button`) e `multimenu_button`: 44 px de altura (o do tema padrão já era).
- Caixa de texto: 44 px de altura (era 30).
- Preferências: lista de abas alinhada ao topo (as páginas ficaram mais altas que a janela e a
  lista aparecia no meio) e, no celular, as opções de janela, tela cheia, VSync e escala de pixel
  somem (`preferences_dialog.cpp`, `westnorth_phone()`).
- Tradução: "Tamanho da ajnela" → "Tamanho da janela".

## 3. Fica para as próximas rodadas

1. Esconder a aba **Atalhos** no celular (exige tratar o índice das abas em C++).
2. Setas da Ajuda, busca e botões do Sobre a 44 px.
3. Opções avançadas que só fazem sentido no desktop.
4. **Editor de mapas** com tema próprio para o celular (menu e barra de ferramentas maiores).
5. Barras de rolagem: no toque a rolagem é por arrasto; as barras servem só de indicador.

## 3. Capturas (1600×720, Celes, fontes do Android, pt-BR)

| Tela | Antes | Depois |
|---|---|---|
| Preferências › Som | `capturas/ui11-prefs-som-antes.jpg` | `capturas/ui11-prefs-som-depois.jpg` |
| Preferências › Resolução e animações | `capturas/ui11-prefs-tela-antes.jpg` | `capturas/ui11-prefs-tela-depois.jpg` |
