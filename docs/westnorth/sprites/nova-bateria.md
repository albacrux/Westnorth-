# Nova bateria de geração de sprites (M6) — o que o Gemini não entregou ou não casou com o jogo

Criado em 2026-12-04, depois da verificação independente da integração HD (`integracao-m6-hd.md`).
Marca o que **não** pôde ser identificado como arte entregue pelo Gemini e ligada ao jogo, para a
próxima rodada de geração. Três grupos, do mais urgente ao menos:

## 1. Reprovados da auditoria (D109) cuja versão corrigida **não** está no jogo (3)

A versão `-v2` existe no Drive, mas o nome do pacote não corresponde a nenhuma imagem que o jogo leia,
e a unidade não herda arte do core. **Refazer informando o caminho real do upstream.**

| Unidade (nome no pacote) | Pacote | Por que não entrou | Pedir ao Gemini |
|---|---|---|---|
| `necro-sacrifice` | `p4_sota_bloco1-v2` | o jogo usa `units/rastabahn-on-altar.png` (um prisioneiro no altar); o pacote desenha um necromante com adaga | decidir: refazer como o prisioneiro no altar, ou deixar o original |
| `outlaw-princess` | `p4_trow_bloco2-v2` | a Rise of Wesnoth não tem imagem com esse nome (`neutral-outlaw-princess` é da Descent into Darkness, outra personagem, e já entrou) | o dono diz qual unidade da TRoW é; se for a Wesfolk, usar o caminho `units/wesfolk-*` |
| `humans/elyssa` | `p4_utbs_bloco1-heroes-v2` | a Under the Burning Suns só tem o retrato; a unidade usa o sprite de outra personagem | o dono diz qual sprite da UtBS a Elyssa usa |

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

## 3. Unidades do jogo que ainda desenham a arte original

Varredura de todos os `[unit_type]` de `data/core`, `data/campaigns` e `data/internal`: 655 tipos, 428
com a imagem-base redirecionada para arte HD, **90 sem redirecionamento** (abaixo) e 137 cuja imagem
é montada por macro (não dá para verificar por leitura; conferir no jogo). A coluna *Ação* separa:

- **ligar** — o pacote do Gemini existe, falta só o caminho (tarefa do agente, sem geração);
- **gerar** — não há pacote: entra na nova bateria. Props e cenário (muralha, jaula, alçapão, farol)
  são baixa prioridade.

### Dusk_of_Dawn

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Great Stone Golem | `units/golem.png` | ligar — pacote `monsters/great-stone-golem` (o jogo usa o mesmo `golem.png` para as duas) |
| Stone Golem | `units/golem.png` | ligar — pacote `monsters/stone-golem` (idem) |

### Eastern_Invasion

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Mounted Warrior | `units/owaec/L3/owaec-L3.png` | gerar |
| Horse Lord | `units/owaec/L4/owaec-L4.png` | gerar |
| Mounted Fighter | `units/owaec/L2/owaec-L2.png` | gerar |
| Naga Centurion | `units/naga/centurion.png` | gerar |
| Great Ogre | `units/ogres/great-ogre.png` | gerar |
| Dark Shape | `units/undead-ravanal/dark-shape.png` | ligar — pacote `undead/dark_shape` |

### Heir_To_The_Throne

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Elvish Civilian | `units/elvish-civilian/elf.png` | gerar |
| Sleeping_Fighter | `units/konrad/konrad-fighter-sleeping.png` | gerar |
| Unarmed_Fighter | `units/konrad/konrad-fighter-unarmed.png` | gerar |
| Bound Princess | `units/lisar/human-princess-unarmed.png` | gerar |
| Mage | `units/shackled-mage.png` | gerar |
| Warrior of Light | `units/moremirmu/warrior-of-light.png` | gerar |
| Caravan | `units/caravan/caravan.png` | ligar — pacote `caravan` (ligado só ao da Sceptre of Fire) |
| Granite Golem | `units/mechanical/granite-golem.png` | gerar |
| Quintain | `items/dummy.png` | ligar — pacote `quintain` |
| Wagon | `units/caravan/caravan_goblin.png` | gerar |
| Cave Wall | `misc/blank-hex.png` | gerar |
| Orcish Sorceress | `units/orcs/sorceress.png` | gerar |
| Vampire Lady | `units/vampire-lady/undead-vampirelady.png` | ligar — pacote `vampire-lady` (ligado só ao da Rise of Wesnoth) |

### Heir_To_The_Throne_Classic

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Sea Orc | `units/sea-orc.png` | ligar — pacote `orcs/sea-orc` (ligado só ao da HttT) |
| Sleeping Gryphon | `units/gryphon-sleeping.png` | gerar |

### Of_Pearls_and_Pirates

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Cage | `items/cage.png` | ligar — pacote `caged-slave` |
| Bowman Thea | `units/thea1/bowman.png` | gerar |
| Longbowman Thea | `units/thea2/longbowman.png` | gerar |
| Master Bowman Thea | `units/thea3/masterbowman.png` | gerar |

### Rogue_Mage

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Arcane Enforcer | `units/rogue-mage/arcane-enforcer.png` | gerar |

### Secrets_of_the_Ancients

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Bone Bird | `units/bone-bird.png` | gerar |
| Bone Captain | `units/sea-captain-undead.png` | gerar |
| Walking Corpse Shynal | `units/delinquent/zombie-shynal.png` | gerar |
| Delinquent | `units/delinquent/delinquent.png` | gerar |
| Dummy | `misc/blank-hex.png` | gerar |
| Dunefolk | `units/dunefolk.png` | gerar |
| Sacrifice | `units/rastabahn-on-altar.png` | gerar |
| SotA Walking Corpse_Dummy | `units/undead/corpses-unit.png` | gerar |
| SotA Soulless_Bat | `units/undead/soulless-bat-se-3.png` | gerar |

### The_Deceivers_Gambit

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Cave Entrance | `misc/blank-hex.png` | gerar |
| Queen | `units/asheviere/asheviere.png` | gerar |
| Hunker Eldred | `units/eldred-hunker/eldred.png` | ligar — pacote `eldred/eldred` |
| King Eldred | `units/eldred-magic/eldred.png` | ligar — pacote `eldred/eldred` |
| Unarmed Eldred | `units/eldred-unarmed/eldred.png` | ligar — pacote `eldred/eldred` |
| Giant Crab | `units/crab/crab.png` | gerar |
| Orcish Sorceress | `units/orcs/sorceress.png` | gerar |
| Beacon | `units/beacon/beacon.png` | gerar |
| Saurian Juvenile | `units/saurian-juvenile/juvenile.png` | gerar |
| Saurian Spike | `units/saurian-young-spear/young_spear.png` | gerar |

### The_Hammer_of_Thursagan

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Dwarvish Masked Berserker | `units/masked_berserker.png` | gerar |
| Dwarvish Masked Dragonguard | `units/masked_dragonguard.png` | ligar — pacote `dwarves/masked-dragonguard` |
| Dwarvish Masked Fighter | `units/masked_fighter.png` | gerar |
| Dwarvish Masked Guardsman | `units/masked_guard.png` | ligar — pacote `dwarves/masked-guardsman` |
| Dwarvish Masked Lord | `units/masked_lord.png` | ligar — pacote `dwarves/masked-lord` |
| Dwarvish Masked Sentinel | `units/masked_sentinel.png` | ligar — pacote `dwarves/masked-sentinel` |
| Dwarvish Masked Stalwart | `units/masked_stalwart.png` | ligar — pacote `dwarves/masked-stalwart` |
| Dwarvish Masked Steelclad | `units/masked_steelclad.png` | ligar — pacote `dwarves/masked-steelclad` |
| Dwarvish Masked Thunderer | `units/masked_thunderer.png` | ligar — pacote `dwarves/masked-thunderer` |
| Dwarvish Masked Thunderguard | `units/masked_thunderguard.png` | ligar — pacote `dwarves/masked-thunderguard` |
| Dwarvish Masked Ulfserker | `units/masked_ulfserker.png` | gerar |
| Grounded Gryphon | `units/gryphon-sleeping.png` | gerar |

### The_Rise_Of_Wesnoth

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Autumn Shyde | `units/autumn-shyde.png` | gerar |
| Familiar | `units/familiar-3.png` | gerar |
| Jevyan Cloaked | `units/jevyan/jevyan-cloaked.png` | gerar |
| Elvish Champion Kalian | `units/kalian-elvish-champion.png` | gerar |

### The_South_Guard

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Cavalryman Commander | `units/deoran1/deoran.png` | gerar |
| Dragoon Commander | `units/deoran2/deoran.png` | gerar |
| Cavalier Commander | `units/deoran3/deoran.png` | gerar |
| Veteran Infantryman | `units/infantry-lieutenant.png` | gerar |
| Master Infantryman | `units/infantry-commander.png` | gerar |
| Cage | `misc/blank-hex.png` | ligar — pacote `caged-slave` |
| Quintain | `units/quintain/quintain.png` | ligar — pacote `quintain` |
| Statue | `misc/blank-hex.png` | ligar — pacote `mech-statue` |
| Trapdoor | `misc/blank-hex.png` | gerar |

### Under_the_Burning_Suns

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Crab Man | `units/monsters/crab.png` | gerar |
| Ixthala Demon | `units/monsters/demon.png` | gerar |
| Orcish Shaman | `data/campaigns/Son_Of_The_Black_Eye/images/units/orcish-shaman.png` | ligar — pacote `orcish-shaman` |
| Corrupted Quenoth Elf | `units/quenoth/corrupted-elf.png` | gerar |
| Quenoth Dustbok | `units/quenoth/dustbok.png` | gerar |
| Tauroch | `units/quenoth/tauroch/tauroch.png` | gerar |

### Winds_of_Fate

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Gate | `data/core/images/scenery/gate-rusty-sw.png` | ligar — pacote `gate` |
| Storm Wisp | `units/storm-1.png` | gerar |

### core

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Fireship | `halo/transport/fireship-back-glow.png` | ligar — pacote `transport/fireship` |
| Boat | `scenery/boat.png` | gerar |
| Galleon | `scenery/galleon.png` | ligar — pacote `transport/*-galleon` |
| Pirate Galleon | `scenery/pirate-galleon.png` | ligar — pacote `transport/pirate-galleon` |
| Transport Galleon | `scenery/transport-galleon.png` | ligar — pacote `transport/transport-galleon` |
| Fog Clearer | `misc/blank-hex.png` | gerar |
| Goblin Pillager | `units/goblins/pillager-base1.png` | gerar |
| Fire Ant Egg | `misc/blank-hex.png` | gerar |
| Great Seahorse | `units/monsters/seahorse.png` | gerar |
| Tentacle of the Deep | `units/monsters/deep-tentacle.png` | gerar |

## Como pedir

Mesmo formato dos blocos de 3 (`prompt-gemini-sprites-restantes.md`, D94), mas com a coluna *Imagem do
jogo* como caminho de destino. Nomear o arquivo pelo **nome da imagem do jogo**, sem o prefixo `units/`
(ex.: `units/konrad/konrad-captain` → pasta `konrad/`, arquivo `konrad-captain.png`), para o integrador
casar sem apelido.
