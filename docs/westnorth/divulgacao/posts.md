# Textos de divulgação (prontos para copiar)

Quem publica é o dono (contas e regras de cada comunidade). Antes de postar: conferir o link do repositório, anexar
as capturas de `docs/westnorth/vitrine/` e ler a regra de autopromoção do lugar. Sempre dizer que é um fork do Wesnoth, linkar o
projeto original e o pedido de doação.

Link: https://github.com/albacrux/westnorth · APK: https://github.com/albacrux/westnorth/releases/tag/nightly

---

## 1. Fórum do Wesnoth e Discord (inglês)

**Título:** Westnorth: a touch-first Android fork (new phone UI, HD art, pt-BR)

I've been working on a GPL fork of the current master (1.21-dev) that tries to make Wesnoth actually comfortable on a phone.
It targets a 1600×720 landscape screen (Galaxy A06), and every screen outside combat and in combat was checked against a
touch-size manual (44 px targets, 18 px minimum text):

- tap-to-select / tap-again-to-move / tap-enemy-to-attack, drag to scroll, pinch to zoom around the fingers;
- a "Westnorth" HUD theme: full-screen map, floating gold chip and buttons in the thumb zone, collapsible minimap;
- attack dialog as a duel, recruit as a card grid, advancement as side-by-side cards, long-press menu;
- ~460 unit types with HD art and new terrain textures (AI-assisted; outlines and a red hit flash so you see what happened);
- complete Brazilian Portuguese for the UI, help and unit descriptions; campaigns in progress;
- a prototype class system (6 classes, class change in villages) and a CI smoke test at 1600×720.

The C++ changes are marked `// Westnorth:` so they can be cherry-picked, and several fixes are independent of the fork
(for example the SDL3 touch-coordinate normalisation). I'm happy to prepare patches for upstream if any of it is wanted.

It installs next to the official app. APK and sources: <link>. Feedback on other devices and screen sizes is very welcome.
Thanks to everyone who built Wesnoth. Please keep supporting the original project: https://www.spi-inc.org/projects/wesnoth/

---

## 2. Reddit (r/wesnoth, r/opensourcegames, r/AndroidGaming), ajustar por comunidade

**Title:** I made Battle for Wesnoth usable with one thumb: a free, open-source Android fork

Wesnoth is one of my favourite strategy games, but the Android build is an alpha and the only Play Store listing is paid. So I
forked it and reworked the interface for phones: a full-screen map, big buttons where your thumb is, attacks as a duel screen,
recruiting with cards, pinch to zoom, HD unit art and Brazilian Portuguese. It's GPL, free, and installs next to the official
app. Alpha, so please tell me what looks wrong on your phone. <link> (screenshots inside). If you like the game, support the
original too: https://www.spi-inc.org/projects/wesnoth/

---

## 3. Show HN

**Title:** Show HN: Westnorth, making a 2003 strategy game playable with one thumb

I forked The Battle for Wesnoth (GPL, a large C++/WML/Lua codebase) to see how far a desktop strategy UI can be pushed toward a
phone without rewriting the engine. Most of the work is in the data layer: GUI2 size definitions, a HUD theme, and a small
touch-input patch, plus a 1600×720 CI smoke test that fails when a dialog does not fit. Write-up of what we learned about GUI2,
SDL3 touch and the HUD: docs/westnorth/achados-ui.md. <link>

---

## 4. Mastodon / Bluesky

> Westnorth: a free, open-source fork of The Battle for Wesnoth rebuilt for phones. Thumb-friendly UI, HD unit art, full pt-BR,
> class system in progress. APK on GitHub 👇 #wesnoth #opensource #androidgames #foss <link>

(4 imagens: título, HUD, ataque, recrutar)

---

## 5. Português (r/brdev, r/jogos, grupos de Wesnoth, Telegram)

**Título:** Fiz a Batalha por Wesnoth ficar jogável com o polegar: fork gratuito para Android, em português

O Wesnoth é um dos melhores jogos de estratégia de código aberto, mas no celular ele é uma alfa e a única versão na Google Play é
paga. Fiz um fork gratuito e refeito para tela de toque: mapa em tela cheia, botões onde o polegar alcança, ataque em formato de
duelo, recrutamento em cartões, zoom com pinça, arte HD das unidades e interface toda em português do Brasil. É GPL e convive com o
app oficial. Ainda é alfa: me conta o que ficou estranho no seu aparelho. <link> Se gostar do jogo, apoie também o projeto
original: https://www.spi-inc.org/projects/wesnoth/
