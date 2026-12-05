# Nova bateria de geração de sprites (M6) — o que o Gemini não entregou ou não casou com o jogo

Criado em 2026-12-04, depois da verificação independente da integração HD (`integracao-m6-hd.md`).
Marcou o que **não** pôde ser identificado como arte entregue pelo Gemini e ligada ao jogo, para a
rodada de geração seguinte. **Em 2026-12-04 o Gemini entregou a Nova Bateria (57 itens, 19 pacotes) e a
D119 a ligou: só restam as 12 exclusões de propósito da seção 3.** Três grupos, do mais urgente ao menos:

## 1. Reprovados da auditoria (D109) cuja versão corrigida **não** está no jogo (3) — resolvidos na D115

O dono não conhece todos os personagens das campanhas, então a dúvida foi resolvida **comparando a arte
do upstream com o quadro do pacote** e lendo o `.cfg` da campanha (folhas de comparação feitas na
sessão; critério: o pacote tem de mostrar o mesmo objeto/unidade, mesmo que o desenho HD seja outro).

| Unidade (nome no pacote) | Conclusão | Ação |
|---|---|---|
| `outlaw-princess` (TRoW) | A Rise of Wesnoth não tem unidade com esse nome: a "Lady Outlaw" é o **Wesfolk Leader** (`type=$wesfolk_leader_store.type`, cenário 02), que já está com arte HD (`wesfolk-leader`). O pacote é um desenho a mais | nenhuma |
| `humans/elyssa` (UtBS) | A Elyssa da Under the Burning Suns é um **Red Mage** do core (`type=Red Mage`, cenário 02), já com arte HD. Só o retrato é dela | nenhuma |
| `necro-sacrifice` (SotA) | O jogo desenha `units/rastabahn-on-altar.png`: **um altar de pedra com um prisioneiro/esqueleto**; o pacote desenha um necromante de pé. Não é o mesmo objeto | **gerado e ligado (D119)**: a Nova Bateria entregou o altar (`rastabahn-on-altar`, NB-16) |

## 2. Reprovados corrigidos que ficam **sem efeito de propósito** (4)

O jogo desenha esses tipos com a arte do core (`[base_unit]` ou imagem do core), que **já é HD**; trocar o
pacote não muda nada na tela. Não precisam de nova geração.

| Unidade | Desenha |
|---|---|
| `sota-dark-adept` | Dark Adept do core (v3, corrigido) |
| `skele-sacrifice` | esqueleto do core |
| `human-deoran-mirror` | Cavalier do core |
| `undead/ethereal-shadow` | Shadow do core |

`wose-sapling` (P4, corrigido) e `woses/wose-sapling` (P1–P3, passou na QA) são duas gerações da mesma
unidade do core; a da pasta certa (P1–P3) é a que está no jogo. `elder-mage` e `nagas/guardian`
seguem a mesma regra. O `death-squire` corrigido venceu a versão antiga (era o caso errado, corrigido
nesta rodada com `SUPERSEDED` no integrador).

## 3. Unidades do jogo que ainda desenhavam a arte original — **fechado na D119**

Varredura de todos os `[unit_type]` de `data/core`, `data/campaigns` e `data/internal`: 90 tipos sem
redirecionamento. A D115 ligou 18; a **D119 ligou os 59 restantes com a Nova Bateria do Gemini** (57
itens: 53 unidades, 4 de cenário/itens em `override/images/{items,scenery}`). Sobram **12 de propósito**:

- **8 tipos invisíveis** (`misc/blank-hex.png`: Cave Wall, Dummy, Cave Entrance, Cage, Statue, Trapdoor,
  Fog Clearer, Fire Ant Egg): a imagem do jogo é um espaço em branco, a arte vem de outra camada;
- **4 navios** (Fireship e os 3 Galleons): montados em camadas/animação, tipos legados.

Mais 137 tipos têm a imagem montada por macro (não dá para verificar por leitura; conferir no jogo).
Os blocos abaixo ficam como registro da decisão de cada tipo (*ligado (D115)* = comparação visual;
*ligado (D119)* = entregue na Nova Bateria).

- **ligar** — o pacote do Gemini existe, falta só o caminho (tarefa do agente, sem geração);
- **gerar** — não há pacote: entra na nova bateria. Props e cenário (muralha, jaula, alçapão, farol)
  são baixa prioridade.

### Dusk_of_Dawn

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Great Stone Golem | `units/golem.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Stone Golem | `units/golem.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |

### Eastern_Invasion

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Mounted Warrior | `units/owaec/L3/owaec-L3.png` | **ligado (D119)** — Nova Bateria; a imagem-base usa `~CROP` de um quadro 100×100, então aponta para uma cópia com margem (`units/hd-padded`) |
| Horse Lord | `units/owaec/L4/owaec-L4.png` | **ligado (D119)** — Nova Bateria; a imagem-base usa `~CROP` de um quadro 100×100, então aponta para uma cópia com margem (`units/hd-padded`) |
| Mounted Fighter | `units/owaec/L2/owaec-L2.png` | **ligado (D119)** — Nova Bateria; a imagem-base usa `~CROP` de um quadro 100×100, então aponta para uma cópia com margem (`units/hd-padded`) |
| Naga Centurion | `units/naga/centurion.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Great Ogre | `units/ogres/great-ogre.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Dark Shape | `units/undead-ravanal/dark-shape.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |

### Heir_To_The_Throne

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Elvish Civilian | `units/elvish-civilian/elf.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Sleeping_Fighter | `units/konrad/konrad-fighter-sleeping.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Unarmed_Fighter | `units/konrad/konrad-fighter-unarmed.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Bound Princess | `units/lisar/human-princess-unarmed.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Mage | `units/shackled-mage.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Warrior of Light | `units/moremirmu/warrior-of-light.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Caravan | `units/caravan/caravan.png` | **ligado (D115)** — carroça coberta com cavalo, o mesmo conceito (o Wagon com goblins continua original) |
| Granite Golem | `units/mechanical/granite-golem.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Quintain | `items/dummy.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Wagon | `units/caravan/caravan_goblin.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Cave Wall | `misc/blank-hex.png` | gerar |
| Orcish Sorceress | `units/orcs/sorceress.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Vampire Lady | `units/vampire-lady/undead-vampirelady.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |

### Heir_To_The_Throne_Classic

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Sea Orc | `units/sea-orc.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Sleeping Gryphon | `units/gryphon-sleeping.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### Of_Pearls_and_Pirates

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Cage | `items/cage.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Bowman Thea | `units/thea1/bowman.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Longbowman Thea | `units/thea2/longbowman.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Master Bowman Thea | `units/thea3/masterbowman.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### Rogue_Mage

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Arcane Enforcer | `units/rogue-mage/arcane-enforcer.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### Secrets_of_the_Ancients

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Bone Bird | `units/bone-bird.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Bone Captain | `units/sea-captain-undead.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Walking Corpse Shynal | `units/delinquent/zombie-shynal.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Delinquent | `units/delinquent/delinquent.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Dummy | `misc/blank-hex.png` | gerar |
| Dunefolk | `units/dunefolk.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Sacrifice | `units/rastabahn-on-altar.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| SotA Walking Corpse_Dummy | `units/undead/corpses-unit.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| SotA Soulless_Bat | `units/undead/soulless-bat-se-3.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### The_Deceivers_Gambit

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Cave Entrance | `misc/blank-hex.png` | gerar |
| Queen | `units/asheviere/asheviere.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Hunker Eldred | `units/eldred-hunker/eldred.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| King Eldred | `units/eldred-magic/eldred.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Unarmed Eldred | `units/eldred-unarmed/eldred.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Giant Crab | `units/crab/crab.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Orcish Sorceress | `units/orcs/sorceress.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Beacon | `units/beacon/beacon.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Saurian Juvenile | `units/saurian-juvenile/juvenile.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Saurian Spike | `units/saurian-young-spear/young_spear.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### The_Hammer_of_Thursagan

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Dwarvish Masked Berserker | `units/masked_berserker.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Dwarvish Masked Dragonguard | `units/masked_dragonguard.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Fighter | `units/masked_fighter.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Dwarvish Masked Guardsman | `units/masked_guard.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Lord | `units/masked_lord.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Sentinel | `units/masked_sentinel.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Stalwart | `units/masked_stalwart.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Steelclad | `units/masked_steelclad.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Thunderer | `units/masked_thunderer.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Thunderguard | `units/masked_thunderguard.png` | **ligado (D115)** — comparação visual: mesma unidade/função que o pacote |
| Dwarvish Masked Ulfserker | `units/masked_ulfserker.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Grounded Gryphon | `units/gryphon-sleeping.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### The_Rise_Of_Wesnoth

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Autumn Shyde | `units/autumn-shyde.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Familiar | `units/familiar-3.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Jevyan Cloaked | `units/jevyan/jevyan-cloaked.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Elvish Champion Kalian | `units/kalian-elvish-champion.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### The_South_Guard

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Cavalryman Commander | `units/deoran1/deoran.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Dragoon Commander | `units/deoran2/deoran.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Cavalier Commander | `units/deoran3/deoran.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Veteran Infantryman | `units/infantry-lieutenant.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Master Infantryman | `units/infantry-commander.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Cage | `misc/blank-hex.png` | gerar — o pacote `caged-slave` desenha uma jaula **com prisioneiro**; o jogo usa a jaula vazia |
| Quintain | `units/quintain/quintain.png` | **ligado (D115)** — boneco de treino com escudo |
| Statue | `misc/blank-hex.png` | gerar — a imagem do jogo é um espaço em branco (a estátua vem de outra camada); referência não disponível |
| Trapdoor | `misc/blank-hex.png` | gerar |

### Under_the_Burning_Suns

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Crab Man | `units/monsters/crab.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Ixthala Demon | `units/monsters/demon.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Orcish Shaman | `data/campaigns/Son_Of_The_Black_Eye/images/units/orcish-shaman.png` | já estava ligado (`units/orcish-shaman.png` está em `image-redirects.txt`); a varredura procurou pelo caminho da campanha |
| Corrupted Quenoth Elf | `units/quenoth/corrupted-elf.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Quenoth Dustbok | `units/quenoth/dustbok.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Tauroch | `units/quenoth/tauroch/tauroch.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### Winds_of_Fate

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Gate | `data/core/images/scenery/gate-rusty-sw.png` | **ligado (D119/D120)** — Nova Bateria; o `Gate.cfg` passou a pedir `scenery/gate-rusty-sw.png` para a substituição ser achada |
| Storm Wisp | `units/storm-1.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

### core

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Fireship | `halo/transport/fireship-back-glow.png` | não ligar: o navio é montado em camadas (halo + chamas animadas); só vale gerar junto com o tratamento das camadas |
| Boat | `scenery/boat.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Galleon | `scenery/galleon.png` | não ligar: tipo legado (`Legacy_*`) com imagem de cenário e ~25 quadros de balanço/bandeira; baixa prioridade |
| Pirate Galleon | `scenery/pirate-galleon.png` | não ligar: tipo legado (`Legacy_*`) com imagem de cenário e ~25 quadros de balanço/bandeira; baixa prioridade |
| Transport Galleon | `scenery/transport-galleon.png` | não ligar: tipo legado (`Legacy_*`) com imagem de cenário e ~25 quadros de balanço/bandeira; baixa prioridade |
| Fog Clearer | `misc/blank-hex.png` | gerar |
| Goblin Pillager | `units/goblins/pillager-base1.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Fire Ant Egg | `misc/blank-hex.png` | gerar |
| Great Seahorse | `units/monsters/seahorse.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |
| Tentacle of the Deep | `units/monsters/deep-tentacle.png` | **ligado (D119)** — Nova Bateria entregue pelo Gemini |

## Referências do upstream (D115)

Como o dono não conhece todas as unidades das campanhas, cada linha *gerar* tem a **imagem original do
jogo** (3×, fundo neutro) no pacote `westnorth-sprites-referencia-upstream.zip` (Drive, pasta M6; gerado
por `utils/westnorth/sprite_reference_pack.py`, com `indice.md` ligando tipo, caminho e arquivo). O Gemini
deve **redesenhar o personagem da referência** (mesma pose, objeto e papel), no estilo HD das outras
unidades. Linhas com imagem `misc/blank-hex.png` não têm referência (a arte vem de outra camada).

## Como pedir

Mesmo formato dos blocos de 3 (`prompt-gemini-sprites-restantes.md`, D94), mas com a coluna *Imagem do
jogo* como caminho de destino. Nomear o arquivo pelo **nome da imagem do jogo**, sem o prefixo `units/`
(ex.: `units/konrad/konrad-captain` → pasta `konrad/`, arquivo `konrad-captain.png`), para o integrador
casar sem apelido.

> **Continuação (D123):** as variações de gênero, os corpos de Soulless/Walking Corpse e os avulsos que a Nova Bateria não cobria estão em `lote-4.md` (prompt: `../prompt-gemini-sprites-lote4.md`).
