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
  (678 quadros) e 5 retratos novos. Depois da verificação (seção abaixo) o total é **463 unidades** com arte HD e 6.243
  redirecionamentos em `data/westnorth/image-redirects.txt` (antes da M6: 316 e 5.147).
- Só o 1× vai para o repositório (D96). `validation_report.json`, `preview_*.png` e
  `catalogo_*.png` não foram copiados.

## Como foi conferido

- Todos os 6.243 alvos dos redirecionamentos existem em `data/westnorth/images`, e todos os
  caminhos do upstream que eles substituem existem em `data/core/images` ou na pasta de imagens
  da campanha.
- `utils/westnorth/validate_sprites.py data/westnorth/images/units/hd`: 2.778 imagens, 463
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

## Verificação independente (2026-12-04, segunda passada)

Feita sem reaproveitar o código do integrador: monta o vencedor de cada caminho nos 154 zips
(v1 → v2 → v3) e compara com o repositório.

| Conferência | Resultado |
|---|---|
| Quadros 1× vencedores nos pacotes | 3.042, de 507 unidades |
| Idênticos (SHA-1) a um arquivo de `units/hd` | todos, exceto 1 (`spearthrower-attack-2`, o `--fix` do validador) e as unidades sem par abaixo |
| Retratos | 162 vencedores; alfa idêntico; RGB com erro médio 2,3/255 (o integrador grava WebP q92, não lossless; o comentário do cabeçalho estava errado e foi corrigido) |
| Unidades com ao menos um quadro ligado a um redirecionamento | **455 de 507**; em todas elas o quadro de repouso é alvo de redirecionamento |
| Unidades do pacote que **nenhum** redirecionamento usa | 52 (lista na seção 2 de `nova-bateria.md`) |

Dos **58 reprovados da auditoria**, os 24 de P1–P3 e 26 dos 34 de P4 estão no jogo com a versão corrigida.
Os 8 restantes: 4 desenham arte do core (`sota-dark-adept`, `skele-sacrifice`, `human-deoran-mirror`,
`ethereal-shadow`, já em HD), `wose-sapling` tem a versão P1–P3 no lugar, e **3 não entraram**
(`necro-sacrifice`, `outlaw-princess`, `humans/elyssa`) e vão para a nova bateria.

### Falhas achadas e corrigidas nesta passada

1. **Death Squire corrigido perdia para o antigo.** O pacote `p4_ei_bloco4-v2` chama a unidade
   `death-squire` e o `undead-bloco2` chama `deathsquire`; os dois iam para o mesmo arquivo e o antigo
   (que ordena depois) vencia em silêncio. Agora `SUPERSEDED` pula o nome antigo, e o integrador **avisa
   de colisões de cópia** (`COPY CONFLICT`) e de redirecionamento (`CONFLICT`). As 18 colisões restantes
   são pares intencionais: o pacote solto da P4 (`elder-mage`, `nagas/guardian`, `wose-sapling`) perde para o
   da pasta certa.
2. **34 unidades de campanha sem par** passaram a casar por apelido (`ALIASES`): Stymphalian, Pirate Skiff e
   Flagship, Snow Imp, Mari2/3, Gerrick2/3, Wild e Beast Saurian, Death Squire, Dawarf (`darawf`), Alien
   Spire/Body/Minion, Witness/Annalist/Loremaster, Rogue/Shadow Mage e Shadow Lord, Sea Orc, Vampire Lady,
   Lich Lord da TRoW e outras. Foi preciso incluir `data/internal` (Dwarvish Witness e Rogue Mage) como
   fonte de imagens e de `unit_type`.
3. O `validate_content.py` também passa a aceitar `data/internal/*/images` nos redirecionamentos.

## O que ainda não está no jogo

Ver **`nova-bateria.md`**: (1) os 3 reprovados sem versão corrigida no jogo, (2) os que ficam sem efeito de
propósito e (3) a varredura de todos os `[unit_type]` do jogo que ainda desenham a arte original
(90 com imagem conhecida: 28 só precisam de caminho, 62 precisam de geração; mais 137 cuja imagem é
montada por macro e só se confere no jogo).

Unidades de pacote sem par (40, depois dos apelidos): `caged-slave`, `dacyn/dacyn-L1`, `dwarves/masked-*` (8),
`eldred/eldred`, `elves-desert/garak`, `fishing-boat`, `garard-tdg`, `human-deoran-mirror`, `humans/elyssa`,
`konrad-captain`, `lionel`, `mech-statue`, `methor`, `monsters/great-stone-golem`, `monsters/stone-golem`,
`necro-sacrifice`, `npc-townsfolk`, `outlaw-princess`, `outlaw-queen`, `quenoth/zhul`, `skele-sacrifice`,
`sota-corpse`, `sota-dark-adept`, `sota-dark-sorcerer`, `sota-lich`, `sota-necromancer`, `sota-soulless`,
`thea`, `trow-warrior-king`, `undead/ethereal-shadow`, `undead/iliah-malal`, `undead/terror`.
Retratos sem par (8): `drakes/flare`, `dunefolk/burner|rider|skirmisher|soldier|swordsman`,
`monsters/skeletal-dragon`, `orcs/shaman`.

## Como refazer

`integrate_upstream_sprites.py PASTA_EXTRAIDA` regrava `units/hd`, `portraits/hd` e a tabela do zero, então
a pasta extraída precisa ter **todos** os pacotes (v1 → v2 → v3 → Nova Bateria, D119). Depois: `validate_sprites.py --fix
data/westnorth/images/units/hd` e `validate_content.py` (**com o diretório**: sem ele o validador só confere 12 unidades de amostra e o `spearthrower-attack-2` volta a reprovar no CI, o que aconteceu na D115). O integrador mostra `UNMATCHED`, `CONFLICT` e
`COPY CONFLICT`: olhar os três antes de commitar.

Itens fora de `units/` (cenário e itens, ex. `scenery/boat`, `items/cage`) não passam pelo integrador: o pacote tem a mesma imagem 72×72 do upstream e vai direto para `data/westnorth/override/images/<pasta>/`. Imagens-base desenhadas com `~CROP` de um quadro maior (Owaec) usam `PADDED_BASES` no integrador (cópia com margem em `units/hd-padded`).
