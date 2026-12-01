# Prompt para o Gemini — sprites HD que ainda faltam no Westnorth

> Como usar: cole tudo a partir de "## PROMPT" numa conversa nova do Gemini (com acesso à
> pasta do Drive `M6_Divida_Upstream_HD`). Peça um lote de cada vez, na ordem da prioridade
> (P1 → P2 → P3). Este arquivo foi gerado a partir do código do jogo em 2026-12-01; a lista
> de unidades é exata (nomes de arquivo e pastas que o jogo pede).

---

## PROMPT

Você é o artista de pixel art do projeto **Westnorth**, um fork de *Battle for Wesnoth*
(1.21) feito para jogar em celular (tela 1600×720). Já recebi de você, no Drive
(`M6_Divida_Upstream_HD`), os sprites HD de **152 tipos de unidade** e seus retratos, e
eles já estão integrados e funcionando no jogo. Agora preciso que você gere **tudo o que
ainda falta**, mantendo exatamente o mesmo estilo, a mesma especificação técnica e o mesmo
formato de entrega das entregas anteriores. Faltam **162 tipos de unidade do jogo base**
(prioridades P1–P3) e, depois, as unidades exclusivas de campanhas (P4, 196 tipos).

### 1. Regra de ouro: nomes e pastas são exatos

O jogo **não** usa os nomes que você escolhe: ele procura o arquivo pelo nome do sprite
original do Wesnoth. Por isso, para cada unidade, a tabela da seção 5 traz o **caminho
exato da imagem parada do upstream** (ex.: `units/human-loyalists/knight/knight.png`).
Você deve:

- usar **a mesma pasta** e **o mesmo nome-base** (o "stem", sem `.png`) que a tabela mostra;
- **nunca** renomear, traduzir ou "arrumar" esses nomes (ex.: o Orcish Crossbowman é
  `xbowman`, o Rocklobber é `lobber`, o Drake Thrasher é `slasher` — não `crossbowman`,
  `rocklobber`, `thrasher`);
- quando a tabela disser "nome sugerido", use o nome sugerido.

### 2. Especificação técnica (igual às entregas anteriores)

Cada unidade tem **6 quadros**, cada um nos **3 tamanhos**:

| Quadro | Arquivo (stem = nome-base da tabela) |
|---|---|
| parado | `STEM.png` |
| ataque 1, 2, 3 | `STEM-attack-1.png`, `STEM-attack-2.png`, `STEM-attack-3.png` |
| defesa 1, 2 | `STEM-defend-1.png`, `STEM-defend-2.png` |

Tamanhos de cada quadro: `STEM.png` = **72×72**; `STEM@2x.png` = **144×144**;
`STEM@4x.png` = **288×288** (isto vale para todos os 6 quadros → **18 PNGs por unidade**).

Regras de cada imagem (o validador do repositório **reprova** quem quebrar):

1. Fundo **transparente**; alfa **binário** (pixel ou 100% opaco ou 100% transparente —
   **nenhum pixel semitransparente**, nem no contorno).
2. **Nenhum preto puro** `#000000` (use um preto levemente colorido, ex. `#1B1420`).
3. **Pés na mesma linha** em todos os quadros: y = **58** (em 72), **117** (em 144),
   **235** (em 288), tolerância ±1 px. Os pés não podem "pular" entre os quadros da mesma
   unidade (deslocar o corpo para o lado num golpe é permitido).
4. A figura ocupa **70–80% da altura** do quadro (≈ 52–58 px em 72) e fica centralizada na
   horizontal. **Em nenhum quadro** a figura pode ficar abaixo de **50%** da altura (o
   Saurian Flanker ficou com 46% no quadro de ataque 2 — evite poses agachadas demais).
5. Contorno escuro de 1 px (2 px em @2x, 4 px em @4x), luz vinda do alto à esquerda, paleta
   curta (≈ 24 cores por unidade), sem anti-serrilhado no contorno externo.
6. **Cor de time**: use a faixa **magenta oficial do Wesnoth (19 cores)** em capa,
   estandarte, escudo, faixa ou plumas — e em nenhum outro lugar. O quadro parado precisa
   ter pixels dessa paleta. Pixels "quase magenta" fora da paleta contam como erro
   (ficam rosas em qualquer time). Paleta: `#F49AC1 #3F0016 #55002A #690039 #7B0045
   #8C0051 #9E005D #B10069 #C30074 #D6007F #EC008C #EE3D96 #EF5BA1 #F172AC #F287B6
   #F6ADCD #F8C1D9 #FAD5E5 #FDE9F1`.
7. Estilo "tático chibi leve": cabeça e arma um pouco maiores que o realista; a classe
   precisa ser reconhecida pela **silhueta**, mesmo a 48 px de altura no celular.
8. Mantenha a **mesma orientação e o mesmo estilo** das entregas anteriores. Unidades da
   mesma linhagem (ex.: Knight → Lancer → Cavalier) devem parecer a evolução uma da outra.
9. Arte e nomes **originais**: nada de personagens ou marcas de outras franquias.

**Retratos** (só quando a coluna "Retrato" da tabela trouxer um nome): PNG **400×400**,
alfa binário, sem preto puro, mais de ~3000 pixels opacos, mesmo estilo dos retratos já
entregues. Se a coluna disser "sem retrato", **não gere**.

### 3. Formato de entrega (idêntico ao que você já usa)

- **1 zip por bloco de 3 unidades**, com o nome indicado na seção 5
  (`westnorth-m6-hd-<pasta>-bloco<N>-<unidades>.zip`), enviado para a mesma árvore do Drive
  (`M6_Divida_Upstream_HD/<NN_Grupo>/`; para os novos grupos, crie a pasta
  `10_Humanos_Elfos_Anoes_Outros`, `11_Monstros_Restantes`, `12_Barcos`).
- Dentro do zip, os arquivos ficam em:
  - sprites: `data/westnorth/override/images/` + o caminho da tabela **sem `.png`** + sufixo.
    Ex.: `data/westnorth/override/images/units/human-loyalists/knight/knight-attack-2@2x.png`;
  - retratos: `data/westnorth/override/images/portraits/<nome do retrato>.png`.
    Ex.: `data/westnorth/override/images/portraits/humans/knight.png`;
  - `validation_report.json` na raiz do zip (o seu relatório de auditoria, como antes).
- Suba também a folha de prévia `preview_<bloco>.png` **fora** do zip, como antes.
- **Não refaça** nada que já esteja entregue (lista na seção 4).
- Rode o seu auditor antes de zipar e **só entregue bloco com 0 erros**. Os erros mais
  comuns das rodadas anteriores: figura < 50% da altura, pés fora de y=58, pixel quase
  magenta, pixel semitransparente, preto puro.

### 4. O que já está pronto (NÃO refazer)

- **drakes**: Drake Arbiter, Drake Blademaster, Drake Burner, Drake Clasher, Drake Enforcer, Drake Fighter, Drake Flameheart, Drake Flare, Drake Glider, Drake Warden, Drake Warrior, Fire Drake, Inferno Drake, Sky Drake
- **dunefolk**: Dune Apothecary, Dune Blademaster, Dune Burner, Dune Cataphract, Dune Explorer, Dune Firetrooper, Dune Herbalist, Dune Luminary, Dune Raider, Dune Rider, Dune Rover, Dune Scorcher, Dune Skirmisher, Dune Soldier, Dune Spearguard, Dune Spearmaster, Dune Strider, Dune Sunderer, Dune Swordsman, Dune Warmaster
- **dwarves**: Dwarvish Berserker, Dwarvish Dragonguard, Dwarvish Fighter, Dwarvish Guardsman, Dwarvish Lord, Dwarvish Sentinel, Dwarvish Stalwart, Dwarvish Steelclad, Dwarvish Thunderer, Dwarvish Thunderguard, Dwarvish Ulfserker, Gryphon Master, Gryphon Rider
- **elves-wood**: Elvish Archer, Elvish Avenger, Elvish Captain, Elvish Champion, Elvish Druid, Elvish Enchantress, Elvish Fighter, Elvish Hero, Elvish Marksman, Elvish Marshal, Elvish Ranger, Elvish Scout, Elvish Shaman, Elvish Sharpshooter, Elvish Shyde, Elvish Sorceress
- **goblins**: Direwolf Rider, Goblin Spearman, Wolf Rider
- **human-loyalists**: Bowman, Cavalryman, Fencer, General, Grand Knight, Halberdier, Heavy Infantryman, Horseman, Iron Mauler, Lieutenant, Longbowman, Master Bowman, Paladin, Pikeman, Royal Guard, Spearman, Swordsman
- **human-magi**: Arch Mage, Mage, Red Mage
- **human-outlaws**: Assassin, Footpad, Fugitive, Huntsman, Outlaw, Poacher, Ranger, Rogue, Thief, Trapper
- **human-peasants**: Peasant
- **merfolk**: Merman Fighter, Merman Hunter
- **monsters**: Cuttle Fish, Fire Dragon, Giant Mudcrawler, Giant Scorpion, Giant Spider, Great Wolf, Sand Scuttler, Sea Serpent, Skeletal Dragon, Yeti
- **nagas**: Naga Fighter
- **ogres**: Ogre, Young Ogre
- **orcs**: Orcish Archer, Orcish Assassin, Orcish Crossbowman, Orcish Grunt, Orcish Slayer, Orcish Slurbow, Orcish Warlord, Orcish Warrior
- **saurians**: Saurian Ambusher, Saurian Augur, Saurian Flanker, Saurian Oracle, Saurian Skirmisher
- **trolls**: Troll, Troll Rocklobber, Troll Warrior, Troll Whelp
- **undead**: Ghast, Ghoul, Necrophage
- **undead-necromancers**: Ancient Lich, Dark Adept, Dark Sorcerer, Lich, Necromancer
- **undead-skeletal**: Banebow, Bone Shooter, Deathblade, Draug, Revenant, Skeleton, Skeleton Archer
- **undead-spirit**: Ghost, Nightgaunt, Shadow, Spectre, Wraith
- **woses**: Ancient Wose, Elder Wose, Wose

Já entregues **com nome diferente**, que o time integra do lado do repositório (não
refazer): Drake Thrasher (você entregou como `drakes/thrasher`), Vampire Bat (`undead/bat`)
e Walking Corpse (`undead/zombie`).

### 5. O que falta, por prioridade, já dividido em blocos de 3

Ordem sugerida de trabalho: P1 (facções jogáveis do multijogador e suas evoluções) →
P2 (monstros) → P3 (barcos). Dentro de cada prioridade, siga a ordem das pastas.

### Prioridade 1


#### Pasta `drakes` — 2 unidades

**westnorth-m6-hd-drakes-bloco1-hurricane-drake-armageddon-drake.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Hurricane Drake | 3 | `units/drakes/hurricane.png` | `drakes/hurricane` |
| Armageddon Drake | 4 | `units/drakes/armageddon.png` | `drakes/inferno` |


#### Pasta `dunefolk` — 11 unidades

**westnorth-m6-hd-dunefolk-bloco1-dune-alchemist-dune-captain-dune-falconer.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dune Alchemist | 2 | `units/dunefolk/herbalist/alchemist.png` | `dunefolk/herbalist` (já entregue, não refazer) |
| Dune Captain | 2 | `units/dunefolk/soldier/captain.png` | sem retrato |
| Dune Falconer | 2 | `units/dunefolk/skirmisher/falconer.png` | `dunefolk/falconer` |

**westnorth-m6-hd-dunefolk-bloco2-dune-horse-archer-dune-harrier-dune-marauder.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dune Horse Archer | 2 | `units/dunefolk/rider/horse-archer.png` | sem retrato |
| Dune Harrier | 3 | `units/dunefolk/skirmisher/harrier.png` | sem retrato |
| Dune Marauder | 3 | `units/dunefolk/rider/marauder.png` | sem retrato |

**westnorth-m6-hd-dunefolk-bloco3-dune-sky-hunter-dune-wayfarer-dune-windbolt.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dune Sky Hunter | 3 | `units/dunefolk/skirmisher/sky_hunter.png` | `dunefolk/falconer` |
| Dune Wayfarer | 3 | `units/dunefolk/rover/wayfarer.png` | sem retrato |
| Dune Windbolt | 3 | `units/dunefolk/rider/windbolt.png` | sem retrato |

**westnorth-m6-hd-dunefolk-bloco4-dune-paragon-wyvern-rider.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dune Paragon | 4 | `units/dunefolk/soldier/paragon.png` | sem retrato |
| Wyvern Rider | 4 | `units/dunefolk/wyvern-rider.png` | sem retrato |


#### Pasta `dwarves` — 7 unidades

**westnorth-m6-hd-dwarves-bloco1-dwarvish-miner-dwarvish-scout-dwarvish-pathfinder.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dwarvish Miner | 0 | `units/dwarves/miner.png` | sem retrato |
| Dwarvish Scout | 1 | `units/dwarves/scout.png` | `dwarves/scout` |
| Dwarvish Pathfinder | 2 | `units/dwarves/pathfinder.png` | `dwarves/scout` |

**westnorth-m6-hd-dwarves-bloco2-dwarvish-runesmith-dwarvish-explorer-dwarvish-runemaster.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dwarvish Runesmith | 2 | `units/dwarves/runesmith.png` | `dwarves/runemaster` |
| Dwarvish Explorer | 3 | `units/dwarves/explorer.png` | `dwarves/explorer` |
| Dwarvish Runemaster | 3 | `units/dwarves/runemaster.png` | `dwarves/runemaster` |

**westnorth-m6-hd-dwarves-bloco3-dwarvish-arcanister.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dwarvish Arcanister | 4 | `units/dwarves/arcanister.png` | `dwarves/runemaster` |


#### Pasta `elves` — 6 unidades

**westnorth-m6-hd-elves-bloco1-elvish-lord-elvish-rider-elvish-high-lord.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Elvish Lord | 2 | `units/elves-wood/lord.png` | `elves/lord` |
| Elvish Rider | 2 | `units/elves-wood/rider/rider.png` | `elves/scout` (já entregue, não refazer) |
| Elvish High Lord | 3 | `units/elves-wood/high-lord.png` | `elves/high-lord` |

**westnorth-m6-hd-elves-bloco2-elvish-lady-elvish-outrider-elvish-sylph.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Elvish Lady | 3 | `units/elves-wood/lady.png` | `elves/lady` |
| Elvish Outrider | 3 | `units/elves-wood/outrider/outrider.png` | `elves/scout` (já entregue, não refazer) |
| Elvish Sylph | 4 | `units/elves-wood/sylph.png` | `elves/sylph` |


#### Pasta `goblins` — 4 unidades

**westnorth-m6-hd-goblins-bloco1-goblin-impaler-goblin-rouser-goblin-knight.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Goblin Impaler | 1 | `units/goblins/impaler.png` | `goblins/impaler` |
| Goblin Rouser | 1 | `units/goblins/rouser.png` | `goblins/rouser` |
| Goblin Knight | 2 | `units/goblins/knight.png` | `goblins/direwolver` |

**westnorth-m6-hd-goblins-bloco2-goblin-pillager.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Goblin Pillager | 2 | `units/goblins/pillager-base1.png` | `goblins/pillager` |


#### Pasta `gryphons` — 1 unidades

**westnorth-m6-hd-gryphons-bloco1-gryphon.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Gryphon | 2 | `units/monsters/gryphon.png` | `monsters/gryphon` |


#### Pasta `humans` — 21 unidades

**westnorth-m6-hd-humans-bloco1-ruffian-woodsman-sergeant.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Ruffian | 0 | `units/human-peasants/ruffian.png` | `humans/ruffian` |
| Woodsman | 0 | `units/human-peasants/woodsman.png` | `humans/woodsman` |
| Sergeant | 1 | `units/human-loyalists/sergeant.png` | `humans/sergeant` |

**westnorth-m6-hd-humans-bloco2-thug-bandit-dragoon.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Thug | 1 | `units/human-outlaws/thug.png` | `humans/thug` |
| Bandit | 2 | `units/human-outlaws/bandit.png` | `humans/bandit` |
| Dragoon | 2 | `units/human-loyalists/dragoon/dragoon.png` | `humans/cavalier` |

**westnorth-m6-hd-humans-bloco3-duelist-javelineer-knight.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Duelist | 2 | `units/human-loyalists/duelist.png` | `humans/duelist` |
| Javelineer | 2 | `units/human-loyalists/javelineer.png` | `humans/javelineer` |
| Knight | 2 | `units/human-loyalists/knight/knight.png` | `humans/knight` |

**westnorth-m6-hd-humans-bloco4-lancer-shock-trooper-white-mage.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Lancer | 2 | `units/human-loyalists/lancer/lancer.png` | `humans/lancer` |
| Shock Trooper | 2 | `units/human-loyalists/shocktrooper.png` | `humans/iron-mauler` |
| White Mage | 2 | `units/human-magi/white-mage.png` | `humans/mage-white` |

**westnorth-m6-hd-humans-bloco5-cavalier-highwayman-mage-of-light.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Cavalier | 3 | `units/human-loyalists/cavalier/cavalier.png` | `humans/cavalier` |
| Highwayman | 3 | `units/human-outlaws/highwayman.png` | `humans/bandit` |
| Mage of Light | 3 | `units/human-magi/white-cleric.png` | `humans/mage-light` |

**westnorth-m6-hd-humans-bloco6-master-at-arms-royal-warrior-silver-mage.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Master at Arms | 3 | `units/human-loyalists/master-at-arms.png` | `humans/master-at-arms` |
| Royal Warrior | 3 | `units/human-loyalists/royal-warrior.png` | `humans/royal-warrior` |
| Silver Mage | 3 | `units/human-magi/silver-mage.png` | `humans/mage-silver` |

**westnorth-m6-hd-humans-bloco7-grand-marshal-great-mage-elder-mage.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Grand Marshal | 4 | `units/human-loyalists/marshal.png` | `humans/marshal` |
| Great Mage | 4 | `units/human-magi/great-mage.png` | `humans/mage-arch` |
| Elder Mage | 5 | `units/human-magi/elder-mage.png` | `humans/mage-arch` |


#### Pasta `merfolk` — 14 unidades

**westnorth-m6-hd-merfolk-bloco1-merman-citizen-mermaid-initiate-merman-brawler.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Merman Citizen | 0 | `units/merfolk/citizen.png` | `merfolk/brawler` |
| Mermaid Initiate | 1 | `units/merfolk/initiate.png` | `merfolk/initiate` |
| Merman Brawler | 1 | `units/merfolk/brawler.png` | `merfolk/brawler` |

**westnorth-m6-hd-merfolk-bloco2-mermaid-enchantress-mermaid-priestess-merman-netcaster.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Mermaid Enchantress | 2 | `units/merfolk/enchantress.png` | `merfolk/enchantress` |
| Mermaid Priestess | 2 | `units/merfolk/priestess.png` | `merfolk/priestess` |
| Merman Netcaster | 2 | `units/merfolk/netcaster.png` | `merfolk/netcaster` |

**westnorth-m6-hd-merfolk-bloco3-merman-spearman-merman-warrior-mermaid-diviner.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Merman Spearman | 2 | `units/merfolk/spearman.png` | `merfolk/spearman` |
| Merman Warrior | 2 | `units/merfolk/warrior.png` | `merfolk/fighter` (já entregue, não refazer) |
| Mermaid Diviner | 3 | `units/merfolk/diviner.png` | `merfolk/priestess` |

**westnorth-m6-hd-merfolk-bloco4-mermaid-siren-merman-entangler-merman-hoplite.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Mermaid Siren | 3 | `units/merfolk/siren.png` | `merfolk/enchantress` |
| Merman Entangler | 3 | `units/merfolk/entangler.png` | `merfolk/netcaster` |
| Merman Hoplite | 3 | `units/merfolk/hoplite.png` | `merfolk/hoplite` |

**westnorth-m6-hd-merfolk-bloco5-merman-javelineer-merman-triton.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Merman Javelineer | 3 | `units/merfolk/javelineer.png` | `merfolk/spearman` |
| Merman Triton | 3 | `units/merfolk/triton.png` | `merfolk/triton` |


#### Pasta `nagas` — 10 unidades

**westnorth-m6-hd-nagas-bloco1-naga-dirkfang-naga-guard-naga-ophidian.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Naga Dirkfang | 1 | `units/nagas/mixed/dirkfang.png` | `nagas/dirkfang` |
| Naga Guard | 1 | `units/nagas/guardian/guardian.png` | `nagas/naga-mace_warrior1` |
| Naga Ophidian | 2 | `units/nagas/mixed/ophidian.png` | `nagas/naga-ophidian` |

**westnorth-m6-hd-nagas-bloco2-naga-ringcaster-naga-shield-guard-naga-warrior.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Naga Ringcaster | 2 | `units/nagas/mixed/ringcaster.png` | `nagas/naga-ringcaster` |
| Naga Shield Guard | 2 | `units/nagas/guardian/warden.png` | `nagas/naga-mace_warrior2` |
| Naga Warrior | 2 | `units/nagas/fighter/warrior.png` | `nagas/myrmidon` |

**westnorth-m6-hd-nagas-bloco3-naga-high-guard-naga-myrmidon-naga-sicarius.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Naga High Guard | 3 | `units/nagas/guardian/sentinel.png` | `nagas/naga-mace_warrior3` |
| Naga Myrmidon | 3 | `units/nagas/fighter/myrmidon.png` | `nagas/myrmidon` |
| Naga Sicarius | 3 | `units/nagas/mixed/sicarius.png` | `nagas/naga-ophidian` |

**westnorth-m6-hd-nagas-bloco4-naga-zephyr.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Naga Zephyr | 3 | `units/nagas/mixed/zephyr.png` | `nagas/naga-ringcaster` |


#### Pasta `orcs` — 4 unidades

**westnorth-m6-hd-orcs-bloco1-orcish-leader-orcish-ruler-orcish-nightblade.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Orcish Leader | 1 | `units/orcs/leader.png` | `orcs/grunt-6` |
| Orcish Ruler | 2 | `units/orcs/ruler.png` | `orcs/ruler` |
| Orcish Nightblade | 3 | `units/orcs/nightblade.png` | `orcs/slayer` |

**westnorth-m6-hd-orcs-bloco2-orcish-sovereign.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Orcish Sovereign | 3 | `units/orcs/sovereign.png` | `orcs/sovereign` |


#### Pasta `saurians` — 5 unidades

**westnorth-m6-hd-saurians-bloco1-saurian-soothsayer-saurian-spearthrower-saurian-javelineer.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Saurian Soothsayer | 2 | `units/saurians/soothsayer/soothsayer.png` | `saurians/augur` (já entregue, não refazer) |
| Saurian Spearthrower | 2 | `units/saurians/spearthrower/spearthrower.png` | `saurians/skirmisher` (já entregue, não refazer) |
| Saurian Javelineer | 3 | `units/saurians/javelineer/javelineer.png` | `saurians/skirmisher` (já entregue, não refazer) |

**westnorth-m6-hd-saurians-bloco2-saurian-prophet-saurian-seer.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Saurian Prophet | 3 | `units/saurians/prophet/prophet.png` | `saurians/augur` (já entregue, não refazer) |
| Saurian Seer | 3 | `units/saurians/seer/seer.png` | `saurians/augur` (já entregue, não refazer) |


#### Pasta `trolls` — 3 unidades

**westnorth-m6-hd-trolls-bloco1-troll-hero-troll-shaman-great-troll.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Troll Hero | 2 | `units/trolls/troll-hero.png` | `trolls/troll-hero` |
| Troll Shaman | 2 | `units/trolls/shaman.png` | `trolls/troll-shaman` |
| Great Troll | 3 | `units/trolls/great-troll.png` | `trolls/troll-hero` |


#### Pasta `undead` — 5 unidades

**westnorth-m6-hd-undead-bloco1-skeleton-rider-bone-knight-chocobone.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Skeleton Rider | 1 | `units/undead-skeletal/rider.png` | `undead/skeletal_rider` |
| Bone Knight | 2 | `units/undead-skeletal/boneknight.png` | `undead/skeletal_rider` |
| Chocobone | 2 | `units/undead-skeletal/chocobone.png` | sem retrato |

**westnorth-m6-hd-undead-bloco2-death-squire-death-knight.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Death Squire | 2 | `units/undead-skeletal/deathsquire.png` | sem retrato |
| Death Knight | 3 | `units/undead-skeletal/deathknight.png` | `undead/death-knight` |


#### Pasta `wose` — 2 unidades

**westnorth-m6-hd-wose-bloco1-wose-sapling-wose-shaman.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Wose Sapling | 0 | `units/woses/wose-sapling.png` | `woses/wose` (já entregue, não refazer) |
| Wose Shaman | 2 | `units/woses/wose-shaman.png` | sem retrato |


### Prioridade 2


#### Pasta `bats` — 2 unidades

**westnorth-m6-hd-bats-bloco1-blood-bat-dread-bat.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Blood Bat | 1 | `units/bats/bloodbat-se-3.png` | `monsters/bat-red` |
| Dread Bat | 2 | `units/bats/dreadbat-se-3.png` | `monsters/bat-dread` |


#### Pasta `monsters` — 49 unidades

**westnorth-m6-hd-monsters-bloco1-dragonfly-naiad-falcon-fire-wisp.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dragonfly Naiad | 0 | `units/monsters/dragonfly/naiad/naiad.png` | `monsters/naiad` |
| Falcon | 0 | `units/monsters/falcon/falcon.png` | `monsters/falcon` |
| Fire Wisp | 0 | `units/monsters/firewisp.png` | `monsters/fire_guardian` |

**westnorth-m6-hd-monsters-bloco2-frost-stoat-giant-ant-giant-ant-egg.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Frost Stoat | 0 | `units/monsters/stoat/stoat.png` | `monsters/stoat` |
| Giant Ant | 0 | `units/monsters/ant/ant.png` | `monsters/ant-giant` |
| Giant Ant Egg | 0 | `units/monsters/ant/ant_egg.png` | `monsters/ant-egg` |

**westnorth-m6-hd-monsters-bloco3-giant-rat-giant-scorpling-icemonax.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Giant Rat | 0 | `units/monsters/giant-rat.png` | `monsters/giant-rat` |
| Giant Scorpling (a mesma arte cobre também: Sand Scamperer) | 0 | `units/monsters/scorpion/scorpling.png` | `monsters/scorpion` (já entregue, não refazer) |
| Icemonax | 0 | `units/monsters/icemonax/young-icemonax.png` | `monsters/small-icemonax` |

**westnorth-m6-hd-monsters-bloco4-mudcrawler-nibbler-piglet.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Mudcrawler | 0 | `units/monsters/mudcrawler.png` | `monsters/mudcrawler` |
| Nibbler | 0 | `units/monsters/caribe/nibbler.png` | `monsters/nibbler` |
| Piglet | 0 | `units/monsters/boar/piglet.png` | `monsters/piglet` |

**westnorth-m6-hd-monsters-bloco5-raven-bay-horse-caribe.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Raven | 0 | `units/monsters/raven/raven.png` | `monsters/raven` |
| Bay Horse (a mesma arte cobre também: Dark Horse, White Horse) | 1 | `units/monsters/horse/horse.png` | `monsters/horse` |
| Caribe | 1 | `units/monsters/caribe/caribe-small.png` | `monsters/caribe` |

**westnorth-m6-hd-monsters-bloco6-dark-omen-dragonfly-elder-falcon.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Dark Omen | 1 | `units/monsters/raven/herald.png` | `monsters/herald` |
| Dragonfly | 1 | `units/monsters/dragonfly/young/dragonfly.png` | `monsters/dragonfly` |
| Elder Falcon | 1 | `units/monsters/falcon/elder-falcon.png` | `monsters/falcon-elder` |

**westnorth-m6-hd-monsters-bloco7-fire-ant-fire-guardian-great-seahorse.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Fire Ant | 1 | `units/monsters/ant/fire-ant.png` | `monsters/ant-fire` |
| Fire Guardian | 1 | `units/monsters/fireghost/fireghost.png` | `monsters/fire_guardian` |
| Great Seahorse | 1 | `units/monsters/seahorse.png` | `monsters/seahorse` |

**westnorth-m6-hd-monsters-bloco8-horned-scarab-rock-scorpion-soldier-ant.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Horned Scarab | 1 | `units/monsters/scarab/scarab.png` | `monsters/scarab` |
| Rock Scorpion | 1 | `units/monsters/scorpion/rock-scorpion.png` | `monsters/scorpion-rock` |
| Soldier Ant | 1 | `units/monsters/ant/soldier.png` | `monsters/ant-soldier` |

**westnorth-m6-hd-monsters-bloco9-tentacle-of-the-deep-wolf-woodland-boar.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Tentacle of the Deep | 1 | `units/monsters/deep-tentacle.png` | `monsters/deep-tentacle` |
| Wolf | 1 | `units/monsters/wolf.png` | `wolves/wolf-red` |
| Woodland Boar | 1 | `units/monsters/boar/woodland.png` | `monsters/woodland_boar` |

**westnorth-m6-hd-monsters-bloco10-black-horse-cave-bear-fire-wraith.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Black Horse (a mesma arte cobre também: Great Horse) | 2 | `units/monsters/horse/horse-larger.png` | `monsters/black-stallion` |
| Cave Bear | 2 | `units/monsters/bear/bear.png` | `monsters/bear` |
| Fire Wraith | 2 | `units/monsters/firewraith/firewraith.png` | `monsters/fire_wraith_A` |

**westnorth-m6-hd-monsters-bloco11-firebane-ant-firebomb-ant-forest-lion.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Firebane Ant | 2 | `units/monsters/ant/firebane-ant.png` | `monsters/ant-firebane` |
| Firebomb Ant | 2 | `units/monsters/ant/firebomb-ant.png` | `monsters/ant-firebomb` |
| Forest Lion | 2 | `units/monsters/cat/tritail-sitting.png` | `monsters/tritail-cat` |

**westnorth-m6-hd-monsters-bloco12-grand-dragonfly-great-icemonax-hunter-caribe.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Grand Dragonfly | 2 | `units/monsters/dragonfly/grand/dragonfly.png` | `monsters/dragonfly` |
| Great Icemonax | 2 | `units/monsters/icemonax/great-icemonax.png` | `monsters/big-icemonax` |
| Hunter Caribe | 2 | `units/monsters/caribe/caribe.png` | `monsters/caribe-hunter` |

**westnorth-m6-hd-monsters-bloco13-jinn-jumpcat-redtail-cat.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Jinn | 2 | `units/monsters/jinn/jinn.png` | `monsters/jinn` |
| Jumpcat | 2 | `units/monsters/cat/jumpcat.png` | `monsters/jumpcat` |
| Redtail Cat | 2 | `units/monsters/cat/redtail-cat.png` | `monsters/redtail-cat` |

**westnorth-m6-hd-monsters-bloco14-swamp-lizard-war-harbinger-water-serpent.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Swamp Lizard | 2 | `units/monsters/croc/crocodile.png` | `monsters/crocodile` |
| War Harbinger | 2 | `units/monsters/raven/harbinger.png` | `monsters/war-harbinger` |
| Water Serpent | 2 | `units/monsters/water-serpent.png` | `monsters/water-serpent` |

**westnorth-m6-hd-monsters-bloco15-direwolf-fire-ant-queen-giant-ant-queen.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Direwolf | 3 | `units/monsters/direwolf.png` | `wolves/wolf-dark` |
| Fire Ant Queen | 3 | `units/monsters/ant/fire-queen.png` | `monsters/ant-fire-queen` |
| Giant Ant Queen | 3 | `units/monsters/ant/queen.png` | `monsters/ant-queen` |

**westnorth-m6-hd-monsters-bloco16-kraken-roc-shadow-jumping-spider.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Kraken | 3 | `units/monsters/kraken/kraken.png` | `monsters/kraken` |
| Roc | 3 | `units/monsters/roc.png` | `monsters/roc` |
| Shadow Jumping Spider | 3 | `units/monsters/jumping-spider.png` | `monsters/jumping-spider` |

**westnorth-m6-hd-monsters-bloco17-wild-wyvern.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Wild Wyvern | 3 | `units/monsters/wyvern/wild-wyvern.png` | `monsters/wyvern` |


### Prioridade 3


#### Pasta `boats` — 16 unidades

**westnorth-m6-hd-boats-bloco1-canoe-raft-coastal-raider.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Canoe | 1 | `units/transport/raft/canoe.png` | `transport/canoe` |
| Raft | 1 | `units/transport/raft/raft.png` | `transport/raft` |
| Coastal Raider | 2 | `units/transport/raider/coastal-raider.png` | `transport/crew-boat` |

**westnorth-m6-hd-boats-bloco2-derelict-fireship-skiff.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Derelict | 2 | `units/transport/derelict-galleon.png` | `transport/derelict-hulk` |
| Fireship | 2 | `units/transport/fireship.png` | `transport/fireship` |
| Skiff | 2 | `units/transport/skiff/skiff.png` | `transport/crew-boat` |

**westnorth-m6-hd-boats-bloco3-elvish-cutter-ghost-ship-iron-raider.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Elvish Cutter | 3 | `units/transport/elven/cutter.png` | `transport/elf-ship` |
| Ghost Ship | 3 | `units/transport/ghost-ship.png` | `transport/ghost-ship` |
| Iron Raider | 3 | `units/transport/raider/iron-raider.png` | `transport/crew-boat` |

**westnorth-m6-hd-boats-bloco4-merchant-carrack-orcish-barge-orcish-rigship.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Merchant Carrack | 3 | `units/transport/transport-galleon.png` | `transport/crew-transport_galleon` |
| Orcish Barge | 3 | `units/transport/orc/barge.png` | `transport/orcish-barge` |
| Orcish Rigship | 3 | `units/transport/orc/rig.png` | `transport/rigship` |

**westnorth-m6-hd-boats-bloco5-pirate-carrack-elvish-sloop-orcish-battle-barge.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Pirate Carrack | 3 | `units/transport/pirate-galleon.png` | `transport/crew-pirate_galleon` |
| Elvish Sloop | 4 | `units/transport/elven/sloop.png` | `transport/elf-ship` |
| Orcish Battle Barge | 4 | `units/transport/orc/battle-barge.png` | `transport/orcish-barge` |

**westnorth-m6-hd-boats-bloco6-orcish-warship.zip**

| Unidade | Nível | Imagem parada do upstream (caminho de saída) | Retrato (nome do arquivo) |
|---|---|---|---|
| Orcish Warship | 4 | `units/transport/orc/warship.png` | `transport/rigship` |


### 6. Casos especiais

- **Unidades que no Wesnoth têm quadros por direção** (espíritos, morcegos, barcos,
  libélulas, águias): entregue **uma só vista lateral**, igual às demais. O jogo usa essa
  mesma imagem em todas as direções (e a espelha ao virar).
- **Unidades montadas ou de dois corpos** (cavaleiros, lobos com cavaleiro, grifos): o
  conjunto montaria + cavaleiro é **um único sprite**; pés = os pés da montaria.
- **Criaturas grandes** (dragões, krakens, tentáculos, golens): a figura pode encostar nas
  bordas laterais do quadro, mas a **altura** continua 70–80% e os pés em y = 58/72.
  Criaturas aquáticas (kraken, cuttlefish, serpentes, sirenas): "pés" = a linha-d'água.
- **Unidades pequenas** (L0: Piglet, Nibbler, Rat, Falcon, Raven, Naga Dirkfang): ainda
  precisam de 70% da altura — aumente a escala do bicho, não deixe espaço vazio.
- **Linhas de evolução**: o nível maior deve ter mais detalhe (armadura, joias, manto), não
  só "maior". Mantenha o tom das cores do nível 1 da linhagem.
- **Não pedidos de propósito**: os barcos "Legacy" (Boat, Galleon, Pirate Galleon,
  Transport Galleon), as variantes de Zombie/Soulless por raça (`zombie-ant`, `soulless-boar`…),
  o Fog Clearer e os sprites de terreno/estrutura. Se achar que algum deles faz falta,
  pergunte antes.
- **Contorno de sombra/efeito** (fogo, fantasma, névoa): o efeito precisa ser pixel sólido,
  sem alfa parcial.

### 7. Prioridade 4 — unidades exclusivas de campanhas (196 tipos)

**Não comece a P4 sem me pedir a lista de caminhos** (ela fica dentro de cada campanha,
não em `data/core`, e preciso gerar a tabela exata para você). Para você saber o tamanho
do trabalho, estas são as unidades por campanha:

- **Under_the_Burning_Suns** (40): Central Body Base, Corrupted Quenoth Elf, Crab Man, Crawling Horror, Dark Assassin Uncloaked, Dawarf, Divine Avatar, Dust Devil, Flesh Golem, Human Commander, Ixthala Demon, Naga Hunter, Pulsing Spire, Quenoth Archer, Quenoth Champion, Quenoth Druid, Quenoth Dustbok, Quenoth Fighter, Quenoth Flanker, Quenoth Marksman, Quenoth Mystic, Quenoth Outrider, Quenoth Pathfinder, Quenoth Ranger, Quenoth Scout, Quenoth Shaman, Quenoth Shyde, Quenoth Sun Singer, Quenoth Sun Sylph, Quenoth Warrior, Quenoth Youth, Spider Lich, Tauroch, Tauroch Flagbearer, Tauroch Protector, Tauroch Rider, Tauroch Stalwart, Tauroch Vanguard
- **Heir_To_The_Throne** (24): Alchemist, Barrow Wight, Bound Princess, Caravan, Dark Queen, Dwarvish Bloodaxe, Elvish Civilian, Granite Golem, Gryphlet, Lord of Elensefar, Mage, Orcish Adept, Orcish Shaman, Orcish Sorceress, Princess, Sea Orc, Sleeping Gryphon, Sleeping_Fighter, Unarmed_Fighter, Vampire Lady, Wagon, Warrior Princess, Warrior of Light, White Warrior
- **Eastern_Invasion** (22): Ancient Ogre, Ant Queen, Banneret, Barrow Wight, Dacyn L2, Dacyn L3, Dark Shape, Dread Lich, Egg Sac, Fallen Mage, Gate, Great Ogre, Horse Lord, Mounted Fighter  # use the old id so we don't break old saves, Mounted Warrior  # use the old id so we don't break old saves, Naga Centurion, Pyre Wight, Skeletal Corpse, Skeletal Soulless, Terraent, Townsfolk, Twilight Mage
- **The_Deceivers_Gambit** (17): Beacon, Crown Prince, Eyestalk, Giant Crab, Hunker Eldred, King Eldred, King of Wesnoth, Lord of Elensefar, Orcish Adept, Orcish Shaman, Orcish Sorceress, Prince of Wesnoth, Queen, Saurian Devotee, Saurian Juvenile, Saurian Spike, Unarmed Eldred
- **The_Hammer_of_Thursagan** (14): Dwarvish Grenadier, Dwarvish Masked Berserker, Dwarvish Masked Dragonguard, Dwarvish Masked Fighter, Dwarvish Masked Guardsman, Dwarvish Masked Lord, Dwarvish Masked Sentinel, Dwarvish Masked Stalwart, Dwarvish Masked Steelclad, Dwarvish Masked Thunderer, Dwarvish Masked Thunderguard, Dwarvish Masked Ulfserker, Dwarvish Rune Lord, Grounded Gryphon
- **The_Rise_Of_Wesnoth** (13): Autumn Shyde, Elvish Champion Kalian, Familiar, Jevyan, Jevyan Cloaked, Noble Commander, Noble Fighter, Noble Lord, Noble Youth, Vampire Lady, Wesfolk Lady, Wesfolk Leader, Wesfolk Outcast
- **Secrets_of_the_Ancients** (12): Bone Bird, Bone Captain, Delinquent, Dunefolk, Noble, Orcish Shaman, Sacrifice, Sailor, Sea Captain, SotA Ancient Lich, SotA Walking Corpse_Dummy, Walking Corpse Shynal
- **The_South_Guard** (11): Cavalier Commander, Cavalryman Commander, Dragoon Commander, King of Wesnoth, Master Fencer, Master Infantryman, Prince of Wesnoth, Quintain, Townsfolk, Veteran Fencer, Veteran Infantryman
- **Heir_To_The_Throne_Classic** (10): Battle Princess, Dark Queen, Princess, Quintain, Sea Orc, Sleeping Gryphon, Tutorial Warrior, Tutorial Warrioress, Tutorial_Fighter, Tutorial_Fighteress
- **Sceptre_of_Fire** (8): Caravan, Cave Goblin, Cave Wyrm, Cave Wyrmlet, Gray Bogeyman, Haldric II, Snow Golem, Snow Imp
- **Dusk_of_Dawn** (5): Beast Saurian, Great Stone Golem, Stone Golem, Troll Initiate, Wild Saurian
- **Winds_of_Fate** (5): Caravel, Outrigger, Storm Wisp, Stymphalian, Wyrm
- **Of_Pearls_and_Pirates** (5): Bowman Thea, Longbowman Thea, Master Bowman Thea, Pirate Flagship, Pirate Skiff
- **Dead_Water** (5): Dark Shape, Merman Child King, Merman Soldier King, Merman Warrior King, Merman Young King
- **Descent_Into_Darkness** (4): Apprentice Mage, Apprentice Necromancer, Dark Mage, Frontier Baroness
- **Liberty** (2): Highwayman, Lord of Elensefar
- **Son_Of_The_Black_Eye** (1): Orcish Shaman

### 8. Como me responder

A cada resposta, termine com: (1) lista dos zips entregues e onde estão no Drive;
(2) contagem de unidades feitas/faltando por pasta; (3) qualquer unidade que você **não**
conseguiu fazer dentro da especificação, com o motivo. Se uma linha da tabela estiver
ambígua, **pergunte** antes de gerar — um nome de arquivo errado faz a unidade nova não
aparecer no jogo.
