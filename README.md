<p align="center">
  <img src="docs/westnorth/vitrine/01-titulo.jpg" alt="Westnorth title screen on a phone" width="100%">
</p>

<h1 align="center">Westnorth</h1>

<p align="center">
  <b>The Battle for Wesnoth, rebuilt for your phone.</b><br>
  A free and open-source fork of the classic turn-based fantasy strategy game, redesigned for touchscreens:<br>
  a thumb-friendly interface, HD unit art, full Brazilian Portuguese and a class system in the works.
</p>

<p align="center">
  <a href="https://github.com/albacrux/westnorth/releases/tag/nightly"><img alt="Download the APK" src="https://img.shields.io/badge/Download-Android%20APK-3ddc84?logo=android&logoColor=white"></a>
  <a href="https://github.com/albacrux/westnorth/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/albacrux/westnorth/actions/workflows/ci.yml/badge.svg"></a>
  <a href="COPYING"><img alt="License: GPL v2+" src="https://img.shields.io/badge/license-GPL%20v2%2B-blue"></a>
  <img alt="Platform: Android arm64" src="https://img.shields.io/badge/platform-Android%20arm64-brightgreen">
  <img alt="PRs welcome" src="https://img.shields.io/badge/PRs-welcome-orange">
  <a href="README.pt-BR.md"><img alt="Leia em português" src="https://img.shields.io/badge/leia%20em-portugu%C3%AAs-yellow"></a>
</p>

---

## Why Westnorth?

*The Battle for Wesnoth* is one of the best open-source strategy games ever made, but it was built for a mouse and a
big monitor. The official Android build is an early alpha aimed at tablets, and the only Google Play listing is a paid one.

Westnorth takes the same GPL source code and does the missing work: **every screen was checked and reworked for a
6.7" phone at 1600×720**, the art was redrawn, and the whole interface was translated. It is free, it is open, and you
can fork it.

> **Tested on:** Samsung Galaxy A06 (a budget phone: Helio G85, 4 GB RAM) in landscape. If it is smooth there,
> it is smooth on yours.

## What is different

<table>
<tr>
<td width="50%"><img src="docs/westnorth/vitrine/02-mapa.jpg" alt="Battle HUD"></td>
<td width="50%"><img src="docs/westnorth/vitrine/03-ataque.jpg" alt="Attack screen"></td>
</tr>
<tr>
<td><b>A map-first HUD.</b> The map fills the screen. Gold, menu, minimap and End&nbsp;Turn float over it in the thumb zone;
the minimap folds away with one tap.</td>
<td><b>Attacks as a duel.</b> Big portraits, expected HP, hit chances and every weapon on one screen, with large
Attack / Cancel buttons.</td>
</tr>
<tr>
<td><img src="docs/westnorth/vitrine/04-recrutar.jpg" alt="Recruit grid"></td>
<td><img src="docs/westnorth/vitrine/05-campanhas.jpg" alt="Campaign list"></td>
</tr>
<tr>
<td><b>Recruiting in cards.</b> A grid of unit cards with art, role and price, instead of a desktop list.</td>
<td><b>Menus that fit.</b> Campaign selection, preferences, story screens and dialogs were resized so nothing needs a mouse, a keyboard or a scrollbar hunt.</td>
</tr>
</table>

### Touch controls
- **Tap** to select, **tap again** to move, **tap an enemy** to attack, **drag** to scroll the map.
- **Pinch to zoom** around your fingers; the map starts at a comfortable 1.5× on phones.
- **Long-press** a hex for a context menu with big icons.
- An enemy **Danger** overlay and a confirmation-free (or confirmed, your choice) **End Turn**.

### HD art, everywhere
- **400+ unit types redrawn in HD**, with new portraits, so units read clearly on a small screen.
- **New terrain textures** (grass, roads, sand, snow, swamp, caves) generated to match the original hex style.
- A thin outline on every unit and a red flash when a unit is hit, so you always see what happened.

### Quality of life
- Recruit straight onto the castle hex you selected.
- "End turn and don't ask again" for people who find the prompt noisy.
- Frame rate capped at 30 fps on Android to save battery on weak chips.
- Phone-sized checkboxes, sliders and drop-downs; desktop-only settings (window size, fullscreen, VSync) are hidden.
- A **1600×720 smoke test** runs in CI so a layout regression can never silently break a screen again.

### In your language
- **Complete Brazilian Portuguese**: interface, help, unit descriptions, multiplayer, editor. Campaign dialogue is
  being translated now. Other languages: the standard Wesnoth gettext workflow works unchanged.

### Coming next: classes
A tactics-style **class system** is playable as a prototype: six classes, class change in villages and castles that keeps
level and XP, an era with two factions, and ten achievements. See [`docs/westnorth/classes.md`](docs/westnorth/classes.md).

## Install (Android, arm64)

1. Download **`westnorth-arm64-v8a.apk`** from the [latest build](https://github.com/albacrux/westnorth/releases/tag/nightly).
2. Allow installs from your browser or file manager when Android asks.
3. Open **Westnorth**. On the first launch it downloads the game data (about **0.5 GB**, so use Wi-Fi).
4. Westnorth installs next to the official Wesnoth, so you can compare them side by side. Saves survive updates.

Prefer automatic updates? Add `https://github.com/albacrux/westnorth` to [Obtainium](https://obtainium.imranr.dev/).

> Westnorth is still an alpha. Please [open an issue](https://github.com/albacrux/westnorth/issues/new/choose) if anything
> looks too small, too big, or just wrong on your device. Screenshots help a lot.

## Contribute

You do not need to be a C++ developer. The easiest ways to help:

| I can... | Start here |
|---|---|
| **Play and report** a bug or a screen that is hard to use on my phone | [New issue → Device report](https://github.com/albacrux/westnorth/issues/new/choose) |
| **Translate** campaigns or the UI into Brazilian Portuguese or another language | [`docs/westnorth/traducoes`](docs/westnorth/traducoes) and the translation tables in [`utils/westnorth/translations`](utils/westnorth/translations) |
| **Write WML/Lua** (themes, UI layouts, classes, eras) | [`docs/westnorth/manual-ui-android.md`](docs/westnorth/manual-ui-android.md) |
| **Make art** (sprites, terrain, portraits) | [`docs/westnorth/plano-sprites.md`](docs/westnorth/plano-sprites.md) |
| **Build or port** to another device | [`INSTALL.md`](INSTALL.md) and [`packaging/android`](packaging/android) |

Everything the project learned about phones and Wesnoth is written down in [`docs/westnorth`](docs/westnorth) (in Portuguese; ask
in an issue if you want something translated). Start with [`achados-ui.md`](docs/westnorth/achados-ui.md): it saves days.

## Make your own fork

Westnorth is GPL, and forks are welcome. The work is deliberately split so that you can take only what you need: the touch
input patch, the phone HUD theme (`data/themes/westnorth.cfg`), the GUI2 sizes in `data/gui/themes`, the sprite and terrain
pipeline in `utils/westnorth`, or the data packaging for Android in `packaging/android/westnorth`. Changes to the engine are
marked with `// Westnorth:` comments so they are easy to cherry-pick. Tell us what you build and we will link it here.

## Credits and license

Westnorth is built on **[The Battle for Wesnoth](https://www.wesnoth.org/)**, created by David White and developed by hundreds of
contributors over twenty years. All the credit for the game itself belongs to them. Westnorth is a personal, non-commercial
fork and is not endorsed by the Wesnoth project. If you enjoy it, please also support the original:
[Wesnoth donations](https://www.spi-inc.org/projects/wesnoth/).

- Source code: GNU GPL v2 or later (see [COPYING](COPYING)).
- Art and music: as in upstream, GPL v2+ or CC BY-SA 4.0 (see [`copyright`](copyright)).
- Fork-specific art (HD sprites, portraits, terrain textures) was produced with AI image tools and checked by the validators in
  `utils/westnorth`; it is released under the same GPL v2+ terms as the rest of the project.

<details>
<summary><b>About The Battle for Wesnoth (upstream)</b></summary>

**The Battle for Wesnoth** is an open-source, turn-based tactical strategy game with a high fantasy theme, featuring both
single-player and online/hot-seat multiplayer combat. Fight a desperate battle to reclaim the throne of Wesnoth, search for the
key to immortality, or take part in any number of other adventures.

- Forums: <https://forums.wesnoth.org/> · Discord: <https://discord.gg/battleforwesnoth> · Wiki: <https://wiki.wesnoth.org/>
- Building from source: see [INSTALL](INSTALL.md). Upstream contributing guide: [CONTRIBUTING](CONTRIBUTING.md).
- Manual: <https://wiki.wesnoth.org/WesnothManual>. Creating content: <https://wiki.wesnoth.org/Create>.

</details>
