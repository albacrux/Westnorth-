# Lote 4 de sprites (D123) — variações que a integração HD deixou com a arte original

Criado em 2026-12-05, depois de a Nova Bateria (D119) ser ligada. A varredura que comparou **toda
imagem que os `.cfg` pedem** com a tabela de redirecionamentos (D121/D122) achou três grupos de unidades
que **aparecem no jogo com a arte original**, ao lado de irmãs em HD. Não são unidades que o dono "não
reconhece": são a mesma unidade em outra forma, e o pacote de referência traz a imagem original (e, quando
existe, o HD masculino/zumbi já no jogo) para o Gemini redesenhar no mesmo estilo.

Mesmo formato de linha de `nova-bateria.md`; `utils/westnorth/sprite_reference_pack.py OUT docs/westnorth/sprites/lote-4.md`
gera o pacote de referências.

## 1. Gênero — 27 variações femininas (prioridade 1)

Unidades com `gender=male,female` cujo `.cfg` troca a imagem na versão feminina. A masculina está em HD; a
feminina ainda usa a arte original. O sprite HD masculino fica no pacote de referência
(`<tipo>_HD_masculino.png`): a feminina tem de ser **a mesma unidade** (mesmas roupas, armas, cores e
pose), com corpo e rosto femininos.

### Genero

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Dark Adept (feminino) | `units/undead-necromancers/adept+female.png` | gerar |
| Dark Sorcerer (feminino) | `units/undead-necromancers/dark-sorcerer+female.png` | gerar |
| Necromancer (feminino) | `units/undead-necromancers/necromancer+female.png` | gerar |
| White Mage (feminino) | `units/human-magi/white-mage+female.png` | gerar |
| Arch Mage (feminino) | `units/human-magi/arch-mage+female.png` | gerar |
| Silver Mage (feminino) | `units/human-magi/silver-mage+female.png` | gerar |
| Red Mage (feminino) | `units/human-magi/red-mage+female.png` | gerar |
| White Cleric / Mage of Light (feminino) | `units/human-magi/white-cleric+female.png` | gerar |
| Mage (feminino) | `units/human-magi/mage+female.png` | gerar |
| Great Mage (feminino) | `units/human-magi/great-mage+female.png` | gerar |
| Outlaw (feminino) | `units/human-outlaws/outlaw+female.png` | gerar |
| Fugitive (feminino) | `units/human-outlaws/fugitive+female.png` | gerar |
| Thief (feminino) | `units/human-outlaws/thief+female.png` | gerar |
| Rogue (feminino) | `units/human-outlaws/rogue+female.png` | gerar |
| Footpad (feminino) | `units/human-outlaws/footpad+female.png` | gerar |
| Assassin (feminino) | `units/human-outlaws/assassin+female.png` | gerar |
| Elvish Avenger (feminino) | `units/elves-wood/avenger+female.png` | gerar |
| Elvish Sharpshooter (feminino) | `units/elves-wood/sharpshooter+female.png` | gerar |
| Elvish Ranger (feminino) | `units/elves-wood/ranger+female.png` | gerar |
| Elvish Archer (feminino) | `units/elves-wood/archer+female.png` | gerar |
| Elvish Marksman (feminino) | `units/elves-wood/marksman+female.png` | gerar |
| Shackled Mage (HttT, feminino) | `units/shackled-mage+female.png` | gerar |
| Elvish Civilian (HttT, feminino) | `units/elvish-civilian/elf+fem.png` | gerar |
| Arcane Enforcer (feminino) | `units/rogue-mage/arcane-enforcer+female.png` | gerar |
| Shadow Mage (feminino) | `units/rogue-mage/shadow-mage+female.png` | gerar |
| Rogue Mage (feminino) | `units/rogue-mage/rogue-mage+female.png` | gerar |
| Shadow Lord (feminino) | `units/rogue-mage/shadow-lord+female.png` | gerar |

## 2. Corpos — Soulless e Walking Corpse (prioridade 2)

O Walking Corpse e o Soulless (e a praga dos Dark Adepts) assumem o corpo da unidade morta: 22 corpos
diferentes mais o morcego. O corpo humano do Walking Corpse já é HD; o do **Soulless não** (a imagem sai de
uma macro e a varredura anterior não via). Os 44 corpos de animal/outra raça ainda usam a arte original.
Âncora de estilo: `_ancora_zumbi_hd.png` (o Walking Corpse HD que já está no jogo). O morcego zumbi hoje mostra o
Walking Corpse andando (D121 já devolveu a arte original até chegar o sprite).

### Corpos

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Soulless — corpo base | `units/undead/soulless.png` | gerar |
| Soulless — corpo anão | `units/undead/soulless-dwarf.png` | gerar |
| Soulless — corpo draconato | `units/undead/soulless-drake.png` | gerar |
| Soulless — corpo goblin | `units/undead/soulless-goblin.png` | gerar |
| Soulless — corpo troll | `units/undead/soulless-troll.png` | gerar |
| Soulless — corpo lobo | `units/undead/soulless-wolf.png` | gerar |
| Soulless — corpo cavalo | `units/undead/soulless-horse.png` | gerar |
| Soulless — corpo cavaleiro montado | `units/undead/soulless-mounted.png` | gerar |
| Soulless — corpo lagarto | `units/undead/soulless-saurian.png` | gerar |
| Soulless — corpo grifo | `units/undead/soulless-gryphon.png` | gerar |
| Soulless — corpo peixe | `units/undead/soulless-fish.png` | gerar |
| Soulless — corpo tritão/nadador | `units/undead/soulless-swimmer.png` | gerar |
| Soulless — corpo serpente marinha | `units/undead/soulless-serpent.png` | gerar |
| Soulless — corpo rato | `units/undead/soulless-rat.png` | gerar |
| Soulless — corpo aranha | `units/undead/soulless-spider.png` | gerar |
| Soulless — corpo inseto | `units/undead/soulless-bug.png` | gerar |
| Soulless — corpo formiga | `units/undead/soulless-ant.png` | gerar |
| Soulless — corpo felino | `units/undead/soulless-cat.png` | gerar |
| Soulless — corpo javali | `units/undead/soulless-boar.png` | gerar |
| Soulless — corpo wose | `units/undead/soulless-wose.png` | gerar |
| Soulless — corpo escorpião | `units/undead/soulless-scorpion.png` | gerar |
| Soulless — corpo montaria bestial | `units/undead/soulless-beastrider.png` | gerar |
| Soulless — corpo falcão | `units/undead/soulless-falcon.png` | gerar |
| Walking Corpse — corpo anão | `units/undead/zombie-dwarf.png` | gerar |
| Walking Corpse — corpo draconato | `units/undead/zombie-drake.png` | gerar |
| Walking Corpse — corpo goblin | `units/undead/zombie-goblin.png` | gerar |
| Walking Corpse — corpo troll | `units/undead/zombie-troll.png` | gerar |
| Walking Corpse — corpo lobo | `units/undead/zombie-wolf.png` | gerar |
| Walking Corpse — corpo cavalo | `units/undead/zombie-horse.png` | gerar |
| Walking Corpse — corpo cavaleiro montado | `units/undead/zombie-mounted.png` | gerar |
| Walking Corpse — corpo lagarto | `units/undead/zombie-saurian.png` | gerar |
| Walking Corpse — corpo grifo | `units/undead/zombie-gryphon.png` | gerar |
| Walking Corpse — corpo peixe | `units/undead/zombie-fish.png` | gerar |
| Walking Corpse — corpo tritão/nadador | `units/undead/zombie-swimmer.png` | gerar |
| Walking Corpse — corpo serpente marinha | `units/undead/zombie-serpent.png` | gerar |
| Walking Corpse — corpo rato | `units/undead/zombie-rat.png` | gerar |
| Walking Corpse — corpo aranha | `units/undead/zombie-spider.png` | gerar |
| Walking Corpse — corpo inseto | `units/undead/zombie-bug.png` | gerar |
| Walking Corpse — corpo formiga | `units/undead/zombie-ant.png` | gerar |
| Walking Corpse — corpo felino | `units/undead/zombie-cat.png` | gerar |
| Walking Corpse — corpo javali | `units/undead/zombie-boar.png` | gerar |
| Walking Corpse — corpo wose | `units/undead/zombie-wose.png` | gerar |
| Walking Corpse — corpo escorpião | `units/undead/zombie-scorpion.png` | gerar |
| Walking Corpse — corpo montaria bestial | `units/undead/zombie-beastrider.png` | gerar |
| Walking Corpse — corpo falcão | `units/undead/zombie-falcon.png` | gerar |
| Walking Corpse — corpo morcego | `units/undead/zombie-bat-se-3.png` | gerar |

## 3. Avulsos (prioridade 3)

### Avulsos

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Silverback (TDG) | `units/silverback/silverback.png` | gerar |
| Sand Scuttler | `units/monsters/scorpion/sand-scuttler.png` | gerar |
| Great Wolf (variação vermelha) | `units/monsters/wolf-great+red.png` | gerar |
| Corrupted Quenoth Elf (derrotado, o Garak ao fim da UtBS 03) | `units/quenoth/corrupted-elf-defeated.png` | gerar |
| Novice Orcish Shaman (SotBE) | `units/novice-orcish-shaman.png` | gerar |
| Elder Orcish Shaman (SotBE) | `units/elder-orcish-shaman.png` | gerar |

Quando o Gemini entregar, o agente liga cada um pelo caminho: as variações femininas e as demais entram no
integrador por nome de arquivo (`EXTRA_BY_NAME`/alias), como as da Nova Bateria.
