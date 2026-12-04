# Prompt para o Gemini — texturas de terreno sem emenda (Westnorth)

> Como usar: cole tudo a partir de "## PROMPT" numa conversa nova do Gemini (com acesso ao
> Drive). Peça **um lote de cada vez** (a seção 6 diz a ordem). A análise abaixo explica por
> que o pedido é diferente do que foi feito nos blocos 13 e 19; o Gemini não precisa dela.
> **Atenção (D114): o contraste baixo e o "mais calmo" deste documento foram a causa do visual
> pálido do lote T1-1. A seção 4 (itens 3 e 5) e a seção 5 (contraste) estão SUBSTITUÍDAS por
> `prompt-gemini-terreno-retrabalho.md`, que usa o perfil medido do upstream como alvo.**
> Escrito em 2026-12-04 (D108). Os números de aceite da seção 5 são limites iniciais:
> se o primeiro lote mostrar que estão apertados ou frouxos, ajustar aqui e no validador.

---

## Análise (para o dono e para o agente)

### Por que os terrenos dos blocos 13 e 19 não entraram (D69)

A captura `capturas/m6-terreno-emendas.jpg` mostra o resultado (em cima o upstream, embaixo
as tiles do Drive): cada hexágono aparece com **borda e sombra próprias** e o mapa vira um
mosaico. Há três causas, todas de geometria e não de estilo:

1. **A tile do Drive já vem "pronta"**: hexágono de 288×288 com contorno, vinheta e sombra
   assadas na imagem. O jogo coloca hexágonos lado a lado; qualquer borda desenhada vira
   uma linha visível.
2. **Faltam as transições.** O Wesnoth não desenha só a base: para cada tipo de terreno ele
   usa ~40 imagens de máscara (`<tipo>-abrupt|medium|long-<n|ne|se|s|sw|nw>` e as
   combinações `-n-ne`, `-n-ne-se`, … até os seis lados) que fazem a grama "escorrer" para
   dentro do hex vizinho. Em `data/core/images/terrain/grass` são 165 arquivos; em
   `flat` 275; `cave` 158; `sand` 120; `hills` 106. Pedir isso a uma IA, arquivo a arquivo,
   nunca vai ficar consistente (uma máscara errada vira buraco ou linha no mapa).
3. **Variantes**: cada base tem de 1 a 11 variações aleatórias (`green.png`, `green2.png` …,
   macro `NEW:BASE` em `data/core/terrain-graphics/new-macros.cfg`). Uma tile única repete
   o mesmo desenho em todo o mapa.

### A solução: separar arte e geometria

- **O Gemini entrega só a arte**: uma **textura quadrada sem emenda** por tipo de terreno
  (sem hexágono, sem borda, sem sombra). Para madeira, pedra e vegetação avulsa, **props
  em fundo transparente** (fase 2).
- **Um script do repositório faz a geometria** (`utils/westnorth/gen_terrain.py`, a escrever
  quando chegar o primeiro lote — o "gerador de terreno" da D105 nunca chegou ao repositório,
  ver D108): para cada imagem que o upstream usa naquele terreno, o script pega um
  recorte da textura e usa o **canal alfa da própria imagem do upstream** (a silhueta do
  hex de 3888 px² nas bases; as máscaras suaves nas transições). Resultado: **os mesmos
  nomes de arquivo do upstream**, então nenhuma regra de `terrain-graphics` muda. Os
  arquivos entram em `data/westnorth/override/images/terrain/<família>/` (mecanismo da D68,
  reversível apagando o arquivo).
- Vantagens: o Gemini faz ~20 imagens em vez de ~900; as variantes saem de recortes
  diferentes da mesma textura; trocar a cor ou o contraste de um terreno depois não exige
  regerar arte.
- Custo no celular: os terrenos do upstream que serão substituídos somam ~7 MB (grass 1,5 +
  flat 2,9 + sand 1,2 + frozen 0,4 + cave 1,2 + hills 0,5 + swamp 0,6). A versão nova, em 72×72,
  fica na mesma ordem; como o patch do Android é cumulativo (D96), é um download único de
  ~7 MB a mais.
- **Suposição validada em 2026-12-04 (D113)** com o lote T1-1 (grama, terra, estrada, neve): o
  alfa do upstream + um recorte da textura **não deixa emenda visível** entre hexágonos do mesmo
  terreno nem nas transições (simulação com a geometria real em
  `capturas/m6-terreno-t1-1-simulacao.jpg`; a validação no jogo, nos temas default e celes, é
  do dono no A06). O **olhar**, porém, saiu errado: a grama nova é bem mais pálida e calma que a do
  upstream, porque o prompt pedia isso; o dono quer o mesmo padrão visual do jogo, então o T1-1
  será refeito (D114, `prompt-gemini-terreno-retrabalho.md`).

### Tamanho de referência (medido no upstream)

- Hex plano-de-cima de **72×72 px** (1×), área opaca **3888 px²**: na linha y=0 ocupa x 18–53;
  em y=35–36, x 0–71. Passo horizontal entre colunas 54 px, vertical 72 px.
- Máscara `abrupt`: faixa de ~11 px na borda; `medium` e `long`: até 38 px, com degradê.
- O motor desenha só o 1× (D96); no A06 o zoom inicial é 108 (1,5×). Pedimos a textura em
  alta resolução para o 2×/4× futuros (`plano-sprites.md`, etapa 2).

### Fora desta rodada (e por quê)

- **Água** (profunda, costa, vau, pântano): é animada (15 quadros no upstream) e o gerador
  precisa de uma regra própria de animação. Fase 3.
- **Montanhas e colinas com relevo**: as montanhas do upstream são imagens grandes que
  invadem os hexes vizinhos (`basic_range*`); precisam de análise própria. Aqui as colinas
  entram só como "chão com relevo suave" (as quatro colinas).
- **Castelos, muros, portões**: montados por partes. Depois.
- **Aldeias**: já feitas (D68).

---

## PROMPT

Você é o artista de ambiente do projeto **Westnorth**, um fork de *Battle for Wesnoth* (1.21)
feito para jogar em celular (tela 1600×720). Você já entregou, no Drive, os sprites HD de
todas as unidades e os blocos 13 e 19 de terreno (tiles hexagonais). **As tiles hexagonais não
puderam ser usadas**: cada uma veio com borda e sombra próprias e o mapa virou um mosaico, e
o jogo precisa de mais ou menos 40 imagens de transição por terreno que ninguém consegue
desenhar à mão de forma consistente. Por isso mudamos o pedido: **você entrega só a textura
do chão, sem formato, sem borda e sem sombra**; um script nosso recorta a textura em
hexágonos e gera todas as transições. Você **não** precisa se preocupar com hexágonos.

### 1. O que entregar (fase 1)

Para cada linha da tabela da seção 3, **uma textura quadrada de 1024×1024 px**, PNG sRGB de
8 bits, **opaca** (sem canal alfa), **sem emenda nas quatro bordas** (a borda esquerda
continua na direita e a de cima continua na de baixo). Se conseguir, entregue também uma
versão de 2048×2048 com o mesmo desenho (`_2048`); a de 1024 é a obrigatória.

Para cada textura entregue também um **teste de repetição**: a mesma imagem repetida em
**2×2** (resultado de 2048×2048, `_teste2x2.png`). Antes de entregar, **olhe o teste e
refaça** a textura se ver costura, linha, quadrado repetido ou um ponto que "chama atenção"
a cada 1024 px.

### 2. O que NÃO fazer (foi o que quebrou os blocos 13 e 19)

- Nada de **formato de hexágono**, losango, círculo ou cantos recortados: a imagem é um
  quadrado cheio de textura até a última linha de pixels.
- Nada de **contorno, borda, moldura, vinheta, degradê de canto** ou escurecimento nas bordas.
- Nada de **sombra projetada** (árvores, pedras, relevo com sombra longa): sombra vira
  listra repetida no mapa.
- Nada de **iluminação direcional global** (um lado da imagem mais claro que o outro).
- Nada de **elemento único e grande** (uma pedra enorme, um tronco, uma poça): se aparece
  uma vez a cada 1024 px, o jogador vê o padrão. Detalhes pequenos e **espalhados de modo
  uniforme** são ótimos.
- Nada de **caminhos, rios, manchas de cor que atravessam a imagem**: a textura tem de ser
  **estacionária** (qualquer pedaço dela parece com qualquer outro pedaço).
- Nada de **texto, marca d'água, grade, régua**.
- Nada de **preto puro** (#000000) nem **branco puro** (exceto a neve, até #F5F8FF).
- Nada de granulado artificial de IA (ruído de "tela suja") nem aspecto fotográfico.
- Não reaproveite as tiles hexagonais antigas recortando o miolo: elas não têm emenda.

### 3. Lista de texturas (fase 1)

A coluna "uso no jogo" é só para você entender o papel; o nome do arquivo é o da coluna
`id`. As descrições são direção de arte, não camisa de força: mantenha a **paleta e o estilo
que você já usou nas tiles dos blocos 13/19 e no `preview_ambiente_completo_hd.png`** (pintura
digital estilizada, limpa, não fotográfica), mas **mais calmo que as unidades**: o terreno tem
de recuar para as unidades, que têm contorno e cores mais saturados, aparecerem.

| id | Uso no jogo (imagem do upstream que será substituída) | Direção de arte |
|---|---|---|
| `grass_green` | Campo aberto, o terreno mais comum (`grass/green`) | Relva viva do norte, lâminas curtas em 3–4 tons de verde (azulado nas sombras, amarelado nas pontas), raras florzinhas minúsculas, tudo bem espalhado |
| `grass_semidry` | Campo seco (`grass/semi-dry`) | Mesma relva, mais amarelada, com falhas de terra bem pequenas |
| `grass_dry` | Savana/estepe (`grass/dry`) | Capim seco dourado-ocre, terra aparecendo entre os tufos |
| `grass_leaf_litter` | Chão de floresta (`grass/leaf-litter`) | Folhas caídas marrons, ocres e avermelhadas sobre terra escura e musgo |
| `dirt` | Terra batida (`flat/dirt`) | Terra marrom média, torrões e seixos pequenos |
| `dirt_dark` | Terra escura, chão de castelo e acampamento (`flat/dirt-dark`) | Terra marrom-escura, mais úmida, seixos miúdos |
| `road_stone` | Estrada (`flat/road`) | Cascalho e pedra compactada, cinza-amarronzado, com rodeiras **sem direção** (não desenhe uma estrada: desenhe o material) |
| `road_clean` | Estrada limpa (`flat/road-clean`) | Igual, mais uniforme e mais clara |
| `stone_path` | Caminho de lajes (`flat/stone-path`) | Lajes irregulares pequenas, cinza, com juntas escuras finas; as lajes são **menores que 1/6 da imagem** |
| `sand_desert` | Deserto (`sand/desert`) | Areia dourada, pequenas ondulações com **relevo só de micro-escala** |
| `sand_beach` | Praia (`sand/beach`) | Areia clara, conchas e seixos minúsculos |
| `snow` | Neve (`frozen/snow`) | Neve branco-azulada, ondulações suaves, pontinhos de brilho |
| `ice` | Gelo (`frozen/ice`) | Gelo azul-claro com fissuras finas e bolhas pequenas |
| `mud` | Lama (`swamp/mud`) | Lama marrom-esverdeada úmida, brilhos pequenos |
| `cave_floor` | Chão de caverna (`cave/floor`) | Rocha cinza-azulada, seixos e rachaduras finas |
| `cave_earthy` | Caverna de terra (`cave/earthy-floor`) | Terra e rocha marrom-avermelhada |
| `cave_flagstones` | Lajes escuras de caverna (`cave/flagstones-dark`) | Lajes escuras pequenas, desgastadas |
| `hills_regular` | Colinas verdes (`hills/regular`) | Grama de `grass_green` com **ondulações suaves** (relevo baixo, luz de cima à esquerda) |
| `hills_dry` | Colinas secas (`hills/dry`) | Capim seco com ondulações suaves |
| `hills_snow` | Colinas nevadas (`hills/snow`) | Neve com ondulações suaves |
| `hills_desert` | Dunas altas (`hills/desert`) | Areia com ondulações suaves |

Regra do relevo (as quatro colinas): as ondulações têm **comprimento de onda de no
máximo 1/4 da imagem**, **sem sombra projetada**, com claro/escuro suave só para dar volume,
sempre com **luz de cima à esquerda** (a mesma luz das unidades). Nenhuma colina isolada
no centro.

### 4. Regras técnicas de cada textura

1. **Sem emenda**: borda esquerda = continuação da direita; topo = continuação da base.
2. **Estacionária**: dividida em 4 quadrantes de 512×512, a cor média de cada quadrante
   difere menos de 6% das outras; sem gradiente de claridade de um lado ao outro.
3. **Contraste baixo**: o desvio-padrão da luminância (L*) da imagem inteira é **≤ 8**
   (escala 0–100); a faixa total de luminância (percentis 1–99) cabe em **18 pontos de L***.
   Exceção: as quatro colinas e as dunas podem chegar a 12 de desvio-padrão. Neve: faixa
   de 12 pontos.
4. **Escala do detalhe**: o menor detalhe visível tem ≥ **4 px na versão 1024** (nada de
   grão de 1 px) e o maior elemento isolado tem ≤ **1/16 da largura** (64 px). Pense que
   um hexágono do jogo mostra um recorte de **144×144 px** dessa textura.
5. **Cor**: paleta curta (≈ 5–7 tons principais por textura, com variação suave entre eles),
   sem preto puro, sem pixel saturado fora de lugar. Verdes de grama no mesmo "mundo" de
   cor que os fundos de campanha das unidades que você já fez.
6. **Contorno nenhum**: a imagem inteira é chão. Sem moldura, sem recorte.

### 5. Teste de aceitação (rodamos no repositório; reprova a textura)

- Costura: diferença média absoluta entre a primeira e a última coluna (e linha) menor
  que **6/255** por canal, e menor que **2×** a diferença média entre colunas vizinhas.
- Estacionariedade e contraste conforme a seção 4, itens 2 e 3.
- Pixels `#000000` ou acima de `#F2F2F2` (fora a neve): zero.
- Dimensão exata 1024×1024 (ou 2048×2048), PNG, sem alfa.
Se a textura reprovar, o script **tenta consertar a costura** (mistura das bordas por
deslocamento), mas isso apaga detalhe; **faça certo na origem**.

### 6. Entrega e ordem

Salve na pasta do Drive **`14_Terrenos_Texturas`** (já criada, ao lado das pastas
`00` a `13` de `M6_Divida_Upstream_HD`). Um zip por lote, no padrão
`westnorth-m6-hd-terreno-lote-T1-<N>.zip`, com:

- `terreno_<id>.png` (1024) e, se houver, `terreno_<id>_2048.png`;
- `terreno_<id>_teste2x2.png` (2048×2048, a textura repetida 2×2);
- uma folha de prévia `preview_T1_<N>.png` com as texturas do lote lado a lado;
- `manifesto_T1_<N>.json`: lista de objetos
  `{ "id", "arquivo", "tamanho", "cores_dominantes": ["#rrggbb", ...5], "relevo": "nenhum|suave", "observacao" }`.

Ordem dos lotes (cada um é independente; **pare e espere minha confirmação depois do
lote 1**, porque ele valida o método inteiro):

| Lote | ids |
|---|---|
| T1-1 (validação) | `grass_green`, `dirt`, `road_stone`, `snow` |
| T1-2 | `grass_semidry`, `grass_dry`, `grass_leaf_litter`, `dirt_dark`, `road_clean`, `stone_path` |
| T1-3 | `sand_desert`, `sand_beach`, `ice`, `mud` |
| T1-4 | `cave_floor`, `cave_earthy`, `cave_flagstones` |
| T1-5 | `hills_regular`, `hills_dry`, `hills_snow`, `hills_desert` |

### 7. Fase 2 (só depois de eu confirmar a fase 1): props em fundo transparente

Para florestas e vegetação, em vez de ~280 imagens de floresta, preciso de **elementos
avulsos** que nosso script espalha dentro do hexágono. Cada prop é um PNG **com fundo
transparente de verdade** (canal alfa real, **proibido chroma-key**: a auditoria P1–P4
reprovou dezenas de folhas por resíduos e fragmentos, muitos de verde-limão), em 3 tamanhos como nos sprites
(`@1x` 72, `@2x` 144, `@4x` 288 de largura máxima), **base do tronco/da pedra na linha
y = 85% da altura**, iluminação de cima à esquerda, sem sombra projetada (o script põe a
sombra), contorno suave escuro de 1 px (2 px @2x, 4 px @4x) como nas unidades.

Lista da fase 2 (pedirei por lote; **não gere ainda**): pinheiro (4 variações), árvore
caducifólia de verão (4), de outono (3), de inverno sem folhas (3), de neve (3), árvore
mista (2), árvore grande, árvore morta (3), arbustos (3), tufos de mato alto (3), pedras
pequenas (4), cogumelos grandes de caverna (3), juncos de pântano (3).

### 8. Fase 3 (aviso, não gere ainda)

Água (profunda, costa, vau, pântano), castelos e muros, montanhas e relevo grande. Cada um
terá pedido próprio depois de analisarmos como o jogo os monta.

### 9. Se tiver dúvida

Não invente: pergunte. Em especial, **não mude a pasta, os nomes dos arquivos nem o
tamanho 1024×1024**: o script lê exatamente esses nomes.

---

## Apêndice — como o script usa a textura (para o agente que escrever `gen_terrain.py`)

Tabela de ligação (código de terreno → imagem do upstream que é substituída), tirada de
`data/core/terrain-graphics.cfg` (macros `NEW:BASE`):

| Textura | Códigos | Pasta e nome-base no upstream |
|---|---|---|
| `grass_green` | Gg | `grass/green` (+ `green2`…`green8`, `green-<transição>`) |
| `grass_semidry` / `grass_dry` / `grass_leaf_litter` | Gs / Gd / Gll | `grass/semi-dry`, `grass/dry`, `grass/leaf-litter` |
| `dirt` / `dirt_dark` | Re (e castelos `Ce*`) / Rb, Co* | `flat/dirt`, `flat/dirt-dark` |
| `road_stone` / `road_clean` / `stone_path` | Rr, Ch / Rrc / Rp, Chr | `flat/road`, `flat/road-clean`, `flat/stone-path` |
| `sand_desert` / `sand_beach` | Dd / Ds | `sand/desert`, `sand/beach` |
| `snow` / `ice` | Aa / Ai | `frozen/snow`, `frozen/ice` (+ `ice2`…`ice6`) |
| `mud` | Sm | `swamp/mud` |
| `cave_floor` / `cave_earthy` / `cave_flagstones` | Uu / Uue / Urb | `cave/floor`, `cave/earthy-floor`, `cave/flagstones-dark` |
| `hills_regular` / `hills_dry` / `hills_snow` / `hills_desert` | Hh, Mm / Hhd, Md / Ha, Ms / Hd, Mdd | `hills/regular`, `hills/dry`, `hills/snow`, `hills/desert` |

Algoritmo:

1. Para cada arquivo `F` do upstream cuja pasta e nome-base batem (base, variantes numeradas
   e transições `-abrupt|medium|long-*` e combinações), gerar `F` novo no mesmo caminho
   relativo em `data/westnorth/override/images/terrain/…`.
2. **Alfa = alfa de `F` no upstream, sem alterar.** RGB = recorte 72×72 da textura (reduzida
   de 1024 por área, ou recorte 144×144 do original reduzido por filtro de caixa).
3. Variante *k* da base: janela da textura em posição pseudoaleatória fixa por semente
   (`hash(stem, k)`), com espelhamento opcional. **As transições de um nome-base usam a
   janela da variante 1** (a faixa de uma transição então continua a base vizinha de
   variante 1 e as outras variantes escondem a emenda por serem granulares).
4. Preservar sem tocar: `*-symbol.png` (ícones do editor), `*-tile.png` (minimapa; regerar
   a 72×72 reduzido do recorte médio), `crater`, `shore-*` (praias ligam a água: fase 3).
5. Validar com `utils/westnorth/validate_terrain.py` (a escrever): alfa idêntico ao upstream
   (hash do canal), área opaca das bases = 3888, nenhuma imagem sem nome correspondente no
   upstream, costura dentro do limite da seção 5.
6. Teste visual: `utils/westnorth/screenshot.sh` com um cenário que tenha todos os tipos
   lado a lado, nos temas default e celes, comparando com a captura do upstream
   (`capturas/m6-terreno-emendas.jpg` é o "antes" do problema).
