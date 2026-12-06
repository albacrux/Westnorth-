# Lote 4 de sprites (D123) — variações que a integração HD deixou com a arte original

Criado em 2026-12-05, depois de a Nova Bateria (D119) ser ligada. A varredura que comparou **toda
imagem que os `.cfg` pedem** com a tabela de redirecionamentos (D121/D122) achou três grupos de unidades
que **aparecem no jogo com a arte original**, ao lado de irmãs em HD. Não são unidades que o dono "não
reconhece": são a mesma unidade em outra forma, e o pacote de referência traz a imagem original (e, quando
existe, o HD masculino/zumbi já no jogo) para o Gemini redesenhar no mesmo estilo.

Mesmo formato de linha de `nova-bateria.md`; `utils/westnorth/sprite_reference_pack.py OUT docs/westnorth/sprites/lote-4.md`
gera o pacote de referências.

**Em 2026-12-06 o Gemini entregou os 79 stems (1.422 PNGs, 27 blocos, 0 erros no QA dele) e a D129 os ligou: todas as linhas abaixo estão ligadas.**

## 1. Gênero — 27 variações femininas (prioridade 1)

Unidades com `gender=male,female` cujo `.cfg` troca a imagem na versão feminina. A masculina está em HD; a
feminina ainda usa a arte original. O sprite HD masculino fica no pacote de referência
(`<tipo>_HD_masculino.png`): a feminina tem de ser **a mesma unidade** (mesmas roupas, armas, cores e
pose), com corpo e rosto femininos.

### Genero

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Dark Adept (feminino) | `units/undead-necromancers/adept+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Dark Sorcerer (feminino) | `units/undead-necromancers/dark-sorcerer+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Necromancer (feminino) | `units/undead-necromancers/necromancer+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| White Mage (feminino) | `units/human-magi/white-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Arch Mage (feminino) | `units/human-magi/arch-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Silver Mage (feminino) | `units/human-magi/silver-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Red Mage (feminino) | `units/human-magi/red-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| White Cleric / Mage of Light (feminino) | `units/human-magi/white-cleric+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Mage (feminino) | `units/human-magi/mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Great Mage (feminino) | `units/human-magi/great-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Outlaw (feminino) | `units/human-outlaws/outlaw+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Fugitive (feminino) | `units/human-outlaws/fugitive+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Thief (feminino) | `units/human-outlaws/thief+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Rogue (feminino) | `units/human-outlaws/rogue+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Footpad (feminino) | `units/human-outlaws/footpad+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Assassin (feminino) | `units/human-outlaws/assassin+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elvish Avenger (feminino) | `units/elves-wood/avenger+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elvish Sharpshooter (feminino) | `units/elves-wood/sharpshooter+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elvish Ranger (feminino) | `units/elves-wood/ranger+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elvish Archer (feminino) | `units/elves-wood/archer+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elvish Marksman (feminino) | `units/elves-wood/marksman+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Shackled Mage (HttT, feminino) | `units/shackled-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elvish Civilian (HttT, feminino) | `units/elvish-civilian/elf+fem.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Arcane Enforcer (feminino) | `units/rogue-mage/arcane-enforcer+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Shadow Mage (feminino) | `units/rogue-mage/shadow-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Rogue Mage (feminino) | `units/rogue-mage/rogue-mage+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Shadow Lord (feminino) | `units/rogue-mage/shadow-lord+female.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |

## 2. Corpos — Soulless e Walking Corpse (prioridade 2)

O Walking Corpse e o Soulless (e a praga dos Dark Adepts) assumem o corpo da unidade morta: 22 corpos
diferentes mais o morcego. O corpo humano do Walking Corpse já é HD; o do **Soulless não** (a imagem sai de
uma macro e a varredura anterior não via). Os 44 corpos de animal/outra raça ainda usam a arte original.
Âncora de estilo: `_ancora_zumbi_hd.png` (o Walking Corpse HD que já está no jogo). O morcego zumbi hoje mostra o
Walking Corpse andando (D121 já devolveu a arte original até chegar o sprite).

### Corpos

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Soulless — corpo base | `units/undead/soulless.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo anão | `units/undead/soulless-dwarf.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo draconato | `units/undead/soulless-drake.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo goblin | `units/undead/soulless-goblin.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo troll | `units/undead/soulless-troll.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo lobo | `units/undead/soulless-wolf.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo cavalo | `units/undead/soulless-horse.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo cavaleiro montado | `units/undead/soulless-mounted.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo lagarto | `units/undead/soulless-saurian.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo grifo | `units/undead/soulless-gryphon.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo peixe | `units/undead/soulless-fish.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo tritão/nadador | `units/undead/soulless-swimmer.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo serpente marinha | `units/undead/soulless-serpent.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo rato | `units/undead/soulless-rat.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo aranha | `units/undead/soulless-spider.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo inseto | `units/undead/soulless-bug.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo formiga | `units/undead/soulless-ant.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo felino | `units/undead/soulless-cat.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo javali | `units/undead/soulless-boar.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo wose | `units/undead/soulless-wose.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo escorpião | `units/undead/soulless-scorpion.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo montaria bestial | `units/undead/soulless-beastrider.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Soulless — corpo falcão | `units/undead/soulless-falcon.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo anão | `units/undead/zombie-dwarf.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo draconato | `units/undead/zombie-drake.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo goblin | `units/undead/zombie-goblin.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo troll | `units/undead/zombie-troll.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo lobo | `units/undead/zombie-wolf.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo cavalo | `units/undead/zombie-horse.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo cavaleiro montado | `units/undead/zombie-mounted.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo lagarto | `units/undead/zombie-saurian.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo grifo | `units/undead/zombie-gryphon.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo peixe | `units/undead/zombie-fish.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo tritão/nadador | `units/undead/zombie-swimmer.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo serpente marinha | `units/undead/zombie-serpent.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo rato | `units/undead/zombie-rat.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo aranha | `units/undead/zombie-spider.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo inseto | `units/undead/zombie-bug.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo formiga | `units/undead/zombie-ant.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo felino | `units/undead/zombie-cat.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo javali | `units/undead/zombie-boar.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo wose | `units/undead/zombie-wose.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo escorpião | `units/undead/zombie-scorpion.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo montaria bestial | `units/undead/zombie-beastrider.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo falcão | `units/undead/zombie-falcon.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Walking Corpse — corpo morcego | `units/undead/zombie-bat-se-3.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |

## 3. Avulsos (prioridade 3)

### Avulsos

| Tipo | Imagem do jogo | Ação |
|---|---|---|
| Silverback (TDG) | `units/silverback/silverback.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Sand Scuttler | `units/monsters/scorpion/sand-scuttler.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Great Wolf (variação vermelha) | `units/monsters/wolf-great+red.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Corrupted Quenoth Elf (derrotado, o Garak ao fim da UtBS 03) | `units/quenoth/corrupted-elf-defeated.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Novice Orcish Shaman (SotBE) | `units/novice-orcish-shaman.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |
| Elder Orcish Shaman (SotBE) | `units/elder-orcish-shaman.png` | **ligado (D129)** — Gemini entregou (`18_Lote4_Sprites`) |

Quando o Gemini entregar, o agente liga cada um pelo caminho: as variações femininas e as demais entram no
integrador por nome de arquivo (`EXTRA_BY_NAME`/alias), como as da Nova Bateria.
