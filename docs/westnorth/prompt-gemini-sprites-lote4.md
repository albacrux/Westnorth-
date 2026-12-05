# Prompt para o Gemini — sprites HD, lote 4 (variações que ficaram com a arte original)

> Como usar: cole tudo a partir de "## PROMPT" numa conversa **nova** do Gemini (com acesso
> à pasta do Drive `M6_Divida_Upstream_HD`) e anexe o pacote de referências
> `westnorth-m6-referencias-lote4.zip` (está na pasta `17_Pacote_Gemini_Lote4`). Peça um
> grupo de cada vez, na ordem **Gênero → Corpos → Avulsos**. Gerado em 2026-12-05 por
> `docs/westnorth/sprites/lote-4.md` (D123); as tabelas são exatas.

---

## PROMPT

Você é o artista de pixel art do projeto **Westnorth**, um fork de *Battle for Wesnoth*
(1.21) feito para jogar em celular (tela 1600×720). Você já entregou sprites HD de mais
de 300 tipos de unidade (incluindo a Nova Bateria) e eles já estão no jogo. Esta rodada
cobre **79 imagens que o jogo ainda mostra com a arte original**, ao lado das irmãs em
HD. Mantenha **exatamente** o mesmo estilo, a mesma especificação e o mesmo formato de
entrega de antes.

### 1. Os três grupos e o pacote de referência

O pacote `westnorth-m6-referencias-lote4.zip` tem uma pasta por grupo (`Genero/`,
`Corpos/`, `Avulsos/`) e um `indice.md`. Para cada linha das tabelas abaixo há uma imagem
de referência (a arte original do jogo, ampliada, com fundo neutro).

- **Gênero (27)** — a unidade masculina **já está em HD no jogo**; a feminina ainda usa a
  arte original. Além da referência original (`<tipo>_feminino_...png`) o pacote traz
  `<tipo>_HD_masculino.png`: o HD masculino que já está no jogo. A feminina deve ser **a
  mesma unidade** — mesmas roupas, armas, cores, paleta e pose — com corpo, rosto e
  cabelo femininos. Não mude o equipamento nem a classe.
- **Corpos (46)** — o Walking Corpse e o Soulless (e a praga dos Dark Adepts) assumem o
  corpo da criatura que morreu. O corpo humano do Walking Corpse já é HD (é a **âncora de
  estilo**: `_ancora_zumbi_hd.png`, no topo do pacote). Cada linha pede o mesmo morto-vivo
  no corpo de outra raça/criatura (anão, draconato, lobo, cavalo, serpente, aranha…): pele
  acinzentada/esverdeada, trapos, olhos mortos, e **a anatomia da criatura da referência**
  (mesma silhueta, mesmo número de patas, mesma escala). Os Soulless têm a paleta mais
  escura e sem roupa, os Walking Corpse mantêm trapos e a faixa de cor de time. Mantenha
  cada par (Soulless × Walking Corpse) do mesmo corpo na mesma silhueta.
- **Avulsos (6)** — unidades soltas, sem irmã HD; use a referência como guia de desenho.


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

O **retrato não é pedido** neste lote.

### 3. Formato de entrega

- **1 zip por bloco de 3 imagens**, com o nome indicado nos títulos abaixo, enviado para o
  Drive em `M6_Divida_Upstream_HD/18_Lote4_Sprites/` (crie a pasta).
- Dentro do zip, cada arquivo vai em `data/westnorth/override/images/` + o **caminho da
  tabela sem `.png`** + sufixo. Exemplo (linha `units/undead-necromancers/adept+female.png`):
  `data/westnorth/override/images/units/undead-necromancers/adept+female-attack-2@2x.png`.
  O `+` do nome faz parte dele: **não** troque por `_` nem por `-`.
- `validation_report.json` na raiz do zip, como antes. Suba também a folha de prévia
  `preview_<bloco>.png` **fora** do zip.
- Rode o seu auditor e **só entregue bloco com 0 erros**. Erros mais comuns das rodadas
  anteriores: figura < 50% da altura, pés fora de y=58, pixel quase magenta, pixel
  semitransparente, preto puro.
- Os nomes das tabelas são exatos: **nunca** renomeie, traduza ou "arrume" um caminho.

### 4. Casos especiais deste lote

- **Corpos de animal/montaria** (lobo, cavalo, javali, felino, falcão…): são criaturas de
  quatro patas (ou voadoras) com a mesma regra de tamanho — **altura 70–80%**, pés (ou
  patas) em y = 58/72 — e o quadro `-attack-*`/`-defend-*` pode deslocar o corpo para o
  lado. Criaturas aquáticas (peixe, nadador, serpente): "pés" = a linha-d'água.
- **Corpo cavaleiro montado / montaria bestial**: conjunto montaria + morto num **único**
  sprite; pés = os da montaria.
- **Corpo falcão e grifo / morcego** (voadores): uma só vista lateral, como os demais
  voadores; a linha de pés é a sombra no chão, como nos HD de grifos já entregues.
- **Wose, troll, escorpião**: criaturas grandes — podem encostar nas bordas laterais, mas
  a altura continua 70–80%.
- **Zombie bat (`zombie-bat-se-3`)**: é **um único quadro** de voo; entregue o conjunto de
  6 poses mesmo assim (parado, ataque 1–3, defesa 1–2), todas com o mesmo morcego.
- **Silverback**: gorila grande e musculoso de pelo prateado nas costas; use a referência.
- **Great Wolf vermelho**: o mesmo Great Wolf HD já entregue, com pelagem avermelhada.
- **Corrupted Quenoth Elf derrotado**: elfo corrompido caído de joelhos (derrotado, no
  fim de um capítulo), cabeça baixa; ainda assim ocupe 70% da altura (ajoelhado).
- **Nada de personagens ou marcas de outras franquias.**

### 5. O que fazer, em blocos de 3

Ordem: **Gênero → Corpos → Avulsos**, nos blocos como estão.


#### Gênero — 27 variações femininas (prioridade 1) — 27 imagens


**westnorth-m6-hd-lote4-genero-bloco1-adept-female-dark-sorcerer-female-necromancer-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Dark Adept (feminino) | `units/undead-necromancers/adept+female.png` |
| Dark Sorcerer (feminino) | `units/undead-necromancers/dark-sorcerer+female.png` |
| Necromancer (feminino) | `units/undead-necromancers/necromancer+female.png` |

**westnorth-m6-hd-lote4-genero-bloco2-white-mage-female-arch-mage-female-silver-mage-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| White Mage (feminino) | `units/human-magi/white-mage+female.png` |
| Arch Mage (feminino) | `units/human-magi/arch-mage+female.png` |
| Silver Mage (feminino) | `units/human-magi/silver-mage+female.png` |

**westnorth-m6-hd-lote4-genero-bloco3-red-mage-female-white-cleric-female-mage-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Red Mage (feminino) | `units/human-magi/red-mage+female.png` |
| White Cleric / Mage of Light (feminino) | `units/human-magi/white-cleric+female.png` |
| Mage (feminino) | `units/human-magi/mage+female.png` |

**westnorth-m6-hd-lote4-genero-bloco4-great-mage-female-outlaw-female-fugitive-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Great Mage (feminino) | `units/human-magi/great-mage+female.png` |
| Outlaw (feminino) | `units/human-outlaws/outlaw+female.png` |
| Fugitive (feminino) | `units/human-outlaws/fugitive+female.png` |

**westnorth-m6-hd-lote4-genero-bloco5-thief-female-rogue-female-footpad-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Thief (feminino) | `units/human-outlaws/thief+female.png` |
| Rogue (feminino) | `units/human-outlaws/rogue+female.png` |
| Footpad (feminino) | `units/human-outlaws/footpad+female.png` |

**westnorth-m6-hd-lote4-genero-bloco6-assassin-female-avenger-female-sharpshooter-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Assassin (feminino) | `units/human-outlaws/assassin+female.png` |
| Elvish Avenger (feminino) | `units/elves-wood/avenger+female.png` |
| Elvish Sharpshooter (feminino) | `units/elves-wood/sharpshooter+female.png` |

**westnorth-m6-hd-lote4-genero-bloco7-ranger-female-archer-female-marksman-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Elvish Ranger (feminino) | `units/elves-wood/ranger+female.png` |
| Elvish Archer (feminino) | `units/elves-wood/archer+female.png` |
| Elvish Marksman (feminino) | `units/elves-wood/marksman+female.png` |

**westnorth-m6-hd-lote4-genero-bloco8-shackled-mage-female-elf-fem-arcane-enforcer-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Shackled Mage (HttT, feminino) | `units/shackled-mage+female.png` |
| Elvish Civilian (HttT, feminino) | `units/elvish-civilian/elf+fem.png` |
| Arcane Enforcer (feminino) | `units/rogue-mage/arcane-enforcer+female.png` |

**westnorth-m6-hd-lote4-genero-bloco9-shadow-mage-female-rogue-mage-female-shadow-lord-female.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Shadow Mage (feminino) | `units/rogue-mage/shadow-mage+female.png` |
| Rogue Mage (feminino) | `units/rogue-mage/rogue-mage+female.png` |
| Shadow Lord (feminino) | `units/rogue-mage/shadow-lord+female.png` |

#### Corpos — Soulless e Walking Corpse (prioridade 2) — 46 imagens


**westnorth-m6-hd-lote4-corpos-bloco1-soulless-soulless-dwarf-soulless-drake.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo base | `units/undead/soulless.png` |
| Soulless — corpo anão | `units/undead/soulless-dwarf.png` |
| Soulless — corpo draconato | `units/undead/soulless-drake.png` |

**westnorth-m6-hd-lote4-corpos-bloco2-soulless-goblin-soulless-troll-soulless-wolf.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo goblin | `units/undead/soulless-goblin.png` |
| Soulless — corpo troll | `units/undead/soulless-troll.png` |
| Soulless — corpo lobo | `units/undead/soulless-wolf.png` |

**westnorth-m6-hd-lote4-corpos-bloco3-soulless-horse-soulless-mounted-soulless-saurian.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo cavalo | `units/undead/soulless-horse.png` |
| Soulless — corpo cavaleiro montado | `units/undead/soulless-mounted.png` |
| Soulless — corpo lagarto | `units/undead/soulless-saurian.png` |

**westnorth-m6-hd-lote4-corpos-bloco4-soulless-gryphon-soulless-fish-soulless-swimmer.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo grifo | `units/undead/soulless-gryphon.png` |
| Soulless — corpo peixe | `units/undead/soulless-fish.png` |
| Soulless — corpo tritão/nadador | `units/undead/soulless-swimmer.png` |

**westnorth-m6-hd-lote4-corpos-bloco5-soulless-serpent-soulless-rat-soulless-spider.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo serpente marinha | `units/undead/soulless-serpent.png` |
| Soulless — corpo rato | `units/undead/soulless-rat.png` |
| Soulless — corpo aranha | `units/undead/soulless-spider.png` |

**westnorth-m6-hd-lote4-corpos-bloco6-soulless-bug-soulless-ant-soulless-cat.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo inseto | `units/undead/soulless-bug.png` |
| Soulless — corpo formiga | `units/undead/soulless-ant.png` |
| Soulless — corpo felino | `units/undead/soulless-cat.png` |

**westnorth-m6-hd-lote4-corpos-bloco7-soulless-boar-soulless-wose-soulless-scorpion.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo javali | `units/undead/soulless-boar.png` |
| Soulless — corpo wose | `units/undead/soulless-wose.png` |
| Soulless — corpo escorpião | `units/undead/soulless-scorpion.png` |

**westnorth-m6-hd-lote4-corpos-bloco8-soulless-beastrider-soulless-falcon-zombie-dwarf.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Soulless — corpo montaria bestial | `units/undead/soulless-beastrider.png` |
| Soulless — corpo falcão | `units/undead/soulless-falcon.png` |
| Walking Corpse — corpo anão | `units/undead/zombie-dwarf.png` |

**westnorth-m6-hd-lote4-corpos-bloco9-zombie-drake-zombie-goblin-zombie-troll.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo draconato | `units/undead/zombie-drake.png` |
| Walking Corpse — corpo goblin | `units/undead/zombie-goblin.png` |
| Walking Corpse — corpo troll | `units/undead/zombie-troll.png` |

**westnorth-m6-hd-lote4-corpos-bloco10-zombie-wolf-zombie-horse-zombie-mounted.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo lobo | `units/undead/zombie-wolf.png` |
| Walking Corpse — corpo cavalo | `units/undead/zombie-horse.png` |
| Walking Corpse — corpo cavaleiro montado | `units/undead/zombie-mounted.png` |

**westnorth-m6-hd-lote4-corpos-bloco11-zombie-saurian-zombie-gryphon-zombie-fish.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo lagarto | `units/undead/zombie-saurian.png` |
| Walking Corpse — corpo grifo | `units/undead/zombie-gryphon.png` |
| Walking Corpse — corpo peixe | `units/undead/zombie-fish.png` |

**westnorth-m6-hd-lote4-corpos-bloco12-zombie-swimmer-zombie-serpent-zombie-rat.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo tritão/nadador | `units/undead/zombie-swimmer.png` |
| Walking Corpse — corpo serpente marinha | `units/undead/zombie-serpent.png` |
| Walking Corpse — corpo rato | `units/undead/zombie-rat.png` |

**westnorth-m6-hd-lote4-corpos-bloco13-zombie-spider-zombie-bug-zombie-ant.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo aranha | `units/undead/zombie-spider.png` |
| Walking Corpse — corpo inseto | `units/undead/zombie-bug.png` |
| Walking Corpse — corpo formiga | `units/undead/zombie-ant.png` |

**westnorth-m6-hd-lote4-corpos-bloco14-zombie-cat-zombie-boar-zombie-wose.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo felino | `units/undead/zombie-cat.png` |
| Walking Corpse — corpo javali | `units/undead/zombie-boar.png` |
| Walking Corpse — corpo wose | `units/undead/zombie-wose.png` |

**westnorth-m6-hd-lote4-corpos-bloco15-zombie-scorpion-zombie-beastrider-zombie-falcon.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo escorpião | `units/undead/zombie-scorpion.png` |
| Walking Corpse — corpo montaria bestial | `units/undead/zombie-beastrider.png` |
| Walking Corpse — corpo falcão | `units/undead/zombie-falcon.png` |

**westnorth-m6-hd-lote4-corpos-bloco16-zombie-bat-se-3.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Walking Corpse — corpo morcego | `units/undead/zombie-bat-se-3.png` |

#### Avulsos (prioridade 3) — 6 imagens


**westnorth-m6-hd-lote4-avulsos-bloco1-silverback-sand-scuttler-wolf-great-red.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Silverback (TDG) | `units/silverback/silverback.png` |
| Sand Scuttler | `units/monsters/scorpion/sand-scuttler.png` |
| Great Wolf (variação vermelha) | `units/monsters/wolf-great+red.png` |

**westnorth-m6-hd-lote4-avulsos-bloco2-corrupted-elf-defeated-novice-orcish-shaman-elder-orcish-shaman.zip**

| Tipo | Imagem do jogo (caminho de saída) |
|---|---|
| Corrupted Quenoth Elf (derrotado, o Garak ao fim da UtBS 03) | `units/quenoth/corrupted-elf-defeated.png` |
| Novice Orcish Shaman (SotBE) | `units/novice-orcish-shaman.png` |
| Elder Orcish Shaman (SotBE) | `units/elder-orcish-shaman.png` |


### 6. Como me responder

A cada resposta, termine com: (1) lista dos zips entregues e onde estão no Drive;
(2) contagem de imagens feitas/faltando por grupo; (3) qualquer imagem que você **não**
conseguiu fazer dentro da especificação, com o motivo. Se uma linha da tabela estiver
ambígua, **pergunte** antes de gerar — um nome de arquivo errado faz a imagem nova não
aparecer no jogo.

Total: **79 imagens em 27 blocos** (Gênero 9, Corpos 16, Avulsos 2).
