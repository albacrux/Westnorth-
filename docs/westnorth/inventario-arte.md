# Inventário de arte do Westnorth (2026-12-05)

> Levantamento do material gráfico do jogo e do que já foi trocado, gerado por
> `utils/westnorth/art_inventory.py` (núcleo e terreno) e `utils/westnorth/campaign_art_list.py`
> (unidades definidas pelas campanhas). Rode os dois de novo para atualizar as tabelas.
> "Já trocados" conta os arquivos do upstream que a tabela `data/westnorth/image-redirects.txt` ou
> `data/westnorth/override/images` substituem (D68, D87, D108, D111). Este documento só mede; o
> **plano de entrega** está nas decisões D108 (terreno: o Gemini entrega só textura e
> `gen_terrain.py` faz a geometria), D109/D111/D112 (sprites) e D125 (um prompt único).

## 1. Núcleo e terreno

### Núcleo do jogo (`data/core/images`)

| Categoria | Arquivos | MB | Já trocados | Observação |
|---|---|---|---|---|
| `units` | 7175 | 9.1 | 4901 | quadros de animação (~7 200 no upstream) |
| `terrain` | 5641 | 43.0 | 156 | ver tabela do terreno |
| `halo` | 320 | 2.2 | 0 | efeitos animados (feitiços, curas, fogo) |
| `portraits` | 286 | 33.8 | 167 | 400×400 |
| `projectiles` | 179 | 0.9 | 0 | flechas, bolas de fogo, raios |
| `attacks` | 174 | 1.0 | 0 | ícones de arma |
| `scenery` | 141 | 0.9 | 2 | tendas, estandartes, ruínas |
| `items` | 128 | 0.3 | 2 | baús, placas, armadilhas |
| `themes` | 75 | 0.7 | 0 | elementos da interface do jogo |
| `misc` | 74 | 0.4 | 6 | barras, ícones, cursores, relógios |
| `icons` | 54 | 0.3 | 0 | ícones gerais |
| `help` | 52 | 2.2 | 0 | figuras do manual |
| `flags` | 37 | 0.0 | 0 | bandeiras de equipe |
| `story` | 27 | 17.5 | 0 | telas de história (1600×900) |
| `maps` | 26 | 10.1 | 0 | mapas pergaminho das campanhas |
| `unit_env` | 26 | 2.1 | 0 | sombras e brilhos de unidade |
| `lobby` | 24 | 0.0 | 0 | sala multijogador |
| `masks` | 10 | 0.0 | 0 | máscaras do motor (não é arte) |
| `scons_conftest_images` | 3 | 0.0 | 0 |  |
| `wesnoth-icon.png` | 1 | 0.0 | 0 |  |
| **Total** | **14453** | **124.5** | **5234** | |

### Terreno (`data/core/images/terrain`)

| Família | Arquivos | Tiles/peças de base | Transições (por direção) | MB | Já trocados |
|---|---|---|---|---|---|
| `castle` | 1081 | 989 | 92 | 5.7 | 0 |
| `water` | 588 | 132 | 456 | 5.0 | 0 |
| `walls` | 449 | 449 | 0 | 2.1 | 0 |
| `interior` | 335 | 52 | 283 | 1.7 | 0 |
| `forest` | 281 | 265 | 16 | 3.5 | 0 |
| `flat` | 275 | 65 | 210 | 2.4 | 69 |
| `elevation` | 250 | 244 | 6 | 1.7 | 0 |
| `bridge` | 242 | 22 | 220 | 2.1 | 0 |
| `village` | 219 | 219 | 0 | 2.1 | 12 |
| `misc` | 207 | 131 | 76 | 1.1 | 0 |
| `embellishments` | 200 | 126 | 74 | 1.1 | 0 |
| `grass` | 165 | 29 | 136 | 1.2 | 48 |
| `cave` | 158 | 90 | 68 | 0.9 | 0 |
| `unwalkable` | 139 | 133 | 6 | 1.5 | 0 |
| `mountains` | 129 | 90 | 39 | 1.7 | 0 |
| `sand` | 120 | 42 | 78 | 1.0 | 0 |
| `hills` | 106 | 12 | 94 | 0.3 | 0 |
| `chasm` | 103 | 73 | 30 | 0.9 | 0 |
| `symbols` | 96 | 96 | 0 | 0.0 | 0 |
| `frozen` | 82 | 10 | 72 | 0.3 | 27 |
| `desert_mountains` | 68 | 45 | 23 | 0.9 | 0 |
| `swamp` | 58 | 22 | 36 | 0.5 | 0 |
| `off-map` | 52 | 27 | 25 | 0.2 | 0 |
| `portals` | 52 | 20 | 32 | 0.4 | 0 |
| `masks` | 48 | 48 | 0 | 0.0 | 0 |
| `map-specific` | 43 | 43 | 0 | 4.5 | 0 |
| `fog` | 25 | 5 | 20 | 0.1 | 0 |
| `(raiz)` | 22 | 16 | 6 | 0.0 | 0 |
| `void` | 21 | 3 | 18 | 0.0 | 0 |
| `light` | 19 | 19 | 0 | 0.0 | 0 |
| `floodfill` | 8 | 8 | 0 | 0.0 | 0 |

### Campanhas (`data/campaigns/*/images`)

| Campanha | `units` | `portraits` | `halo` | `scenery` | `terrain` | `maps` | `bigmap` | `story` | `items` | `icons` | `misc` | `projectiles` | `attacks` | Outros | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The_Deceivers_Gambit | 284 | 30 | 537 | 37 | 0 | 10 | 0 | 13 | 0 | 34 | 2 | 2 | 0 | 0 | 949 |
| Heir_To_The_Throne | 331 | 50 | 142 | 196 | 14 | 10 | 42 | 9 | 32 | 13 | 0 | 0 | 1 | 5 | 845 |
| Eastern_Invasion | 249 | 11 | 132 | 26 | 0 | 8 | 0 | 0 | 13 | 10 | 9 | 6 | 3 | 3 | 470 |
| Under_the_Burning_Suns | 202 | 36 | 2 | 0 | 6 | 0 | 0 | 0 | 18 | 0 | 4 | 17 | 9 | 1 | 295 |
| The_South_Guard | 102 | 16 | 1 | 17 | 0 | 3 | 0 | 8 | 0 | 3 | 21 | 0 | 0 | 54 | 225 |
| Secrets_of_the_Ancients | 68 | 11 | 0 | 0 | 78 | 0 | 0 | 17 | 21 | 0 | 0 | 0 | 0 | 2 | 197 |
| The_Hammer_of_Thursagan | 132 | 13 | 31 | 0 | 0 | 8 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 1 | 189 |
| The_Rise_Of_Wesnoth | 103 | 27 | 0 | 0 | 0 | 10 | 0 | 32 | 0 | 0 | 1 | 0 | 0 | 1 | 174 |
| Heir_To_The_Throne_Classic | 113 | 27 | 0 | 0 | 0 | 10 | 0 | 9 | 0 | 0 | 1 | 0 | 0 | 1 | 161 |
| Sceptre_of_Fire | 52 | 19 | 0 | 0 | 35 | 9 | 0 | 2 | 3 | 0 | 13 | 0 | 0 | 1 | 134 |
| Of_Pearls_and_Pirates | 64 | 2 | 0 | 7 | 0 | 9 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 84 |
| Descent_Into_Darkness | 31 | 10 | 0 | 6 | 0 | 10 | 0 | 4 | 2 | 0 | 9 | 0 | 0 | 1 | 73 |
| Liberty | 9 | 7 | 11 | 0 | 0 | 9 | 0 | 4 | 14 | 0 | 0 | 6 | 0 | 2 | 62 |
| Dusk_of_Dawn | 35 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 22 | 58 |
| Son_Of_The_Black_Eye | 12 | 13 | 0 | 0 | 0 | 8 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 5 | 39 |
| Winds_of_Fate | 15 | 1 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 15 | 2 | 1 | 37 |
| Legend_of_Wesmere | 0 | 11 | 0 | 0 | 0 | 8 | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 1 | 31 |
| World_Conquest | 0 | 0 | 0 | 15 | 11 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 0 | 0 | 31 |
| Dead_Water | 5 | 5 | 0 | 0 | 0 | 9 | 0 | 0 | 4 | 0 | 0 | 0 | 1 | 5 | 29 |
| Northern_Rebirth | 0 | 14 | 0 | 0 | 0 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 26 |
| Two_Brothers | 0 | 2 | 0 | 0 | 0 | 9 | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 16 |
| **Total** | **1807** | **306** | **856** | **304** | **144** | **141** | **42** | **115** | **110** | **62** | **65** | **46** | **18** | **109** | **4125** |


## 2. Unidades que as campanhas definem

Tipos de `[unit_type]` em `data/campaigns`. "Arte própria" = a imagem só existe na pasta da
campanha; "reusa" = usa imagem do núcleo; os demais herdam a imagem de outra unidade
(`[base_unit]`/`[+unit_type]`) e acompanham a unidade-base. "Já com arte HD" = a imagem parada
está em `image-redirects.txt`.

| Campanha | Tipos | Arte própria da campanha | Reusa arte do núcleo | Já com arte HD | Retrato próprio |
|---|---|---|---|---|---|
| Under_the_Burning_Suns | 57 | 39 | 0 | 39 | 28 |
| Secrets_of_the_Ancients | 50 | 12 | 3 | 13 | 2 |
| Heir_To_The_Throne | 32 | 24 | 3 | 25 | 8 |
| The_Deceivers_Gambit | 27 | 17 | 1 | 18 | 11 |
| Eastern_Invasion | 26 | 20 | 5 | 25 | 12 |
| Descent_Into_Darkness | 16 | 4 | 0 | 4 | 0 |
| The_Hammer_of_Thursagan | 15 | 14 | 0 | 14 | 6 |
| Heir_To_The_Throne_Classic | 14 | 10 | 1 | 11 | 4 |
| The_Rise_Of_Wesnoth | 14 | 13 | 0 | 13 | 2 |
| The_South_Guard | 14 | 11 | 1 | 11 | 3 |
| Sceptre_of_Fire | 11 | 8 | 0 | 8 | 6 |
| Liberty | 10 | 1 | 0 | 1 | 1 |
| Of_Pearls_and_Pirates | 8 | 5 | 1 | 5 | 3 |
| Winds_of_Fate | 8 | 5 | 1 | 5 | 1 |
| Dusk_of_Dawn | 6 | 5 | 1 | 6 | 0 |
| Dead_Water | 5 | 5 | 0 | 5 | 4 |
| Son_Of_The_Black_Eye | 2 | 1 | 1 | 2 | 0 |
| **Total** | **315** | **194** | **18** | **205** | **91** |


## 3. Como ler

- O núcleo tem **14 453 imagens (124 MB)**. As unidades (7 175 quadros) e o terreno (5 641) são o
  grosso; os retratos pesam 34 MB.
- Sobram sem arte nova, em ordem de impacto no mapa: **terreno** (relevo, água, construções),
  **efeitos** (`halo`, `projectiles`, `attacks`), **cenário e itens**, **telas de história e mapas
  de campanha** (27 e 26 imagens grandes, 27 MB).
- Mapas de campanha (`maps`) têm marcadores amarrados ao desenho: repintar o pergaminho sem mudar a
  geografia.
