# Integração dos sprites HD (M6) — 2026-12-04 (D111)

Integra no jogo os pacotes finais do Gemini (`M6_Divida_Upstream_HD` no Drive) e substitui as
versões antigas pelas corrigidas na revisão de qualidade (D109).

## O que entrou

- **154 pacotes finais** (116 de P1–P3 + 38 de P4). Os 205 zips de sprites da pasta menos os **51
  obsoletos** da lista de exclusão do `PROMPT_BUILDER_INTEGRACAO_M6_HD.md` dão exatamente 154
  (os 3 zips de terreno da `14_Terrenos_Texturas` ficam de fora).
- Extraídos na ordem **v1 → v2 → v3** (107 + 44 + 3), então cada correção sobrescreve o bloco
  antigo; os `p4_ei_bloco3/4-v2` sobrescrevem `undead-bloco1/2` (Skeleton Rider, Bone Knight,
  Death Squire). Foram 144 arquivos sobrescritos na extração.
- Resultado no repositório (`data/westnorth/images/units/hd` e `portraits/hd`):
  **27 unidades substituídas** pelas versões corrigidas (162 quadros), **113 unidades novas**
  (678 quadros) e 5 retratos novos. O total passou a **429 unidades** com arte HD e 5.983
  redirecionamentos em `data/westnorth/image-redirects.txt` (antes: 316 e 5.147).
- Só o 1× vai para o repositório (D96). `validation_report.json`, `preview_*.png` e
  `catalogo_*.png` não foram copiados.

## Como foi conferido

- Todos os 5.983 alvos dos redirecionamentos existem em `data/westnorth/images`, e todos os
  caminhos do upstream que eles substituem existem em `data/core/images` ou na pasta de imagens
  da campanha.
- `utils/westnorth/validate_sprites.py data/westnorth/images/units/hd`: 2.574 imagens, 429
  unidades, **0 erros** e 0 avisos. Um quadro (`saurians/spearthrower/spearthrower-attack-2.png`,
  34 pixels quase-magenta fora da paleta) precisou do `--fix` do próprio validador.
- **Não** foi feito o build desktop nem `run_boost_tests` nesta sessão (o contêiner não tem
  SDL3 nem build). A mudança é só dados e um script de utilitário; o CI do desktop confere.

## Mudanças no integrador (`utils/westnorth/integrate_upstream_sprites.py`)

O prompt do Drive citava `downloads/integrate_westnorth_sprites.py` com `--source-dir`; esse
arquivo não existe. O integrador do repositório é este, e o uso é
`integrate_upstream_sprites.py PASTA_EXTRAIDA [--dry-run]`. Ele só conhecia o `data/core`, então
as unidades de campanha (P4) ficavam sem par. Agora ele:

1. procura as imagens também em `data/campaigns/*/images` e os `unit_type` também em
   `data/campaigns/*/units`;
2. aceita pacotes com os quadros soltos em `units/` (sem subpasta) e resolve o nome repetido numa
   pasta pai e numa filha pela pasta exata;
3. para a unidade que nenhum `unit_type` lê (definida em cenário, ou com o nome montado por
   macro), liga os quadros do upstream pelo nome do arquivo (`attack-N`, `defend-N`, `death`);
   se a pasta do pacote não é a do upstream, usa o arquivo de mesmo nome que exista numa única
   pasta;
4. mantém a extensão do retrato original (`.webp` no core, `.png` em algumas campanhas).

O `validate_content.py` (job `checks` do CI) também aceitava só `data/core/images` como "imagem do
upstream" nos redirecionamentos; agora aceita também `data/campaigns/*/images`.

## Ainda sem par (75 unidades e 8 retratos)

Pacotes entregues, mas sem arquivo do upstream com esse nome. Precisam da **tabela de caminhos**
(D94/D109: unidade de campanha → imagem que o jogo usa) ou de um apelido no integrador. Os
quadros ficam nos zips do Drive; nada foi copiado para o repositório.

Unidades: `caged-slave`, `caravan`, `cave-goblin`, `cave-wyrm`, `cave-wyrmlet`, `fishing-boat`, `garard-tdg`, `gerrick2`, `gerrick3`, `gray-bogeyman`, `human-deoran-mirror`, `konrad-captain`, `lionel`, `mari2`, `mari3`, `mech-statue`, `methor`, `necro-sacrifice`, `npc-arand`, `npc-garard`, `npc-townsfolk`, `outlaw-princess`, `outlaw-queen`, `pirate-flagship`, `pirate-skiff`, `skele-sacrifice`, `snow-imp`, `sota-ancient-lich`, `sota-corpse`, `sota-dark-adept`, `sota-dark-sorcerer`, `sota-lich`, `sota-necromancer`, `sota-noble`, `sota-soulless`, `stymphalian`, `thea`, `trow-lich-lord`, `trow-warrior-king`, `vampire-lady`, `wyrm`, `dacyn/dacyn-L1`, `dwarves/annalist`, `dwarves/loremaster`, `dwarves/masked-dragonguard`, `dwarves/masked-fighter`, `dwarves/masked-guardsman`, `dwarves/masked-lord`, `dwarves/masked-sentinel`, `dwarves/masked-stalwart`, `dwarves/masked-steelclad`, `dwarves/masked-thunderer`, `dwarves/masked-thunderguard`, `dwarves/witness`, `eldred/eldred`, `elves-desert/garak`, `humans/elyssa`, `monsters/alien-body`, `monsters/alien-minion`, `monsters/alien-spire`, `monsters/darawf`, `monsters/great-stone-golem`, `monsters/stone-golem`, `orcs/sea-orc`, `other/dark-assassin-cloaked`, `quenoth/zhul`, `saurians/beast-saurian`, `saurians/wild-saurian`, `shadow-mage/rogue-mage`, `shadow-mage/shadow-lord`, `shadow-mage/shadow-mage`, `undead-skeletal/death-squire`, `undead/ethereal-shadow`, `undead/iliah-malal`, `undead/terror`.

Retratos: `drakes/flare.png`, `dunefolk/burner.png`, `dunefolk/rider.png`, `dunefolk/skirmisher.png`, `dunefolk/soldier.png`, `dunefolk/swordsman.png`, `monsters/skeletal-dragon.png`, `orcs/shaman.png`.

## Como refazer

```sh
# 1. staging só com os 154 zips finais (nada da lista de exclusão), sem os zips de terreno
# 2. extrair em ordem v1 -> v2 -> v3 para uma pasta, ficando só data/westnorth/override/images/**
python3 utils/westnorth/integrate_upstream_sprites.py PASTA --dry-run
python3 utils/westnorth/integrate_upstream_sprites.py PASTA
python3 utils/westnorth/validate_sprites.py data/westnorth/images/units/hd
```

O integrador apaga e refaz `units/hd` e `portraits/hd`, então a pasta precisa ter **todos** os
pacotes, não só os corrigidos.
