# Prompt do Gemini — terreno, Fase 2b (pinheiros nevados, árvores grandes e mortas)

Cópia do `00_PROMPT.txt` da pasta `M6_Divida_Upstream_HD/21_Terreno_Fase2b_Props` do Drive (https://drive.google.com/drive/folders/1J3IjqO0wvJHVUQzBFH5saTIcdaLI2YcB). A referência (`referencia-neve-e-grandes.png`) fica só no Drive; para regerar: ampliar 2× as imagens `great-tree*`, `great-oak-tree-dead*`, `snow-forest*` e `mixed-winter-snow*` de `data/core/images/terrain/forest` sobre `grass/green.png` (neve: `frozen/snow.png`).

```text
PROMPT — Westnorth: terreno, Fase 2b (coníferas nevadas, árvores grandes e árvores mortas grandes)

VOCÊ NÃO PRECISA ACESSAR O GITHUB. Tudo está nesta pasta do Google Drive:
  M6_Divida_Upstream_HD / 21_Terreno_Fase2b_Props
Suas entregas vão para a subpasta "entregas" (arquivos .zip, nomes na seção 6).

CONTEXTO
Westnorth é um fork do jogo "The Battle for Wesnoth" para celular (tela 1600×720). A Fase 2 (39 props de árvores, vegetação baixa
e pedras) foi validada (0 erros) e INTEGRADA: as florestas de verão, outono, inverno (galhos nus), neve de folhosas, mistas e
pinheiros já saem dos seus props. Ficaram de fora do jogo, por falta de arte, as imagens abaixo — é isto que esta fase pede:
  - florestas de neve (snow-forest, mixed-winter-snow): faltam PINHEIROS NEVADOS e a MISTA NEVADA;
  - as "árvores grandes" (great-tree): no jogo são coníferas/árvores altas e estreitas, NÃO largas como a arvore_grande_1 da Fase 2;
  - as árvores mortas grandes (great-tree-dead, great-oak-tree-dead).
O script do Westnorth espalha os props e desenha a sombra; você entrega só o objeto em fundo transparente.

ARQUIVOS DESTA PASTA
- 00_PROMPT.txt (este texto)
- referencia-neve-e-grandes.png: as imagens atuais do jogo, ampliadas 2× (linha de cima: great-tree 1/2/3, great-tree nevada, great-tree
  morta 1/2, great-oak-tree morta 1/2; linha de baixo: snow-forest 1/2/esparsa e mixed-winter-snow 1/2/esparsa). É a referência de
  ESTILO, ESCALA e CONTRASTE: o dono quer o MESMO padrão visual, só mais nítido e com mais detalhe.
- Os props da Fase 2 já integrados (pasta 20_Terreno_Fase2_Props/entregas) mostram o estilo a manter (contorno escuro suave, luz
  de cima à esquerda, paleta não pálida).

ESPECIFICAÇÃO TÉCNICA (igual à Fase 2, com os canvas abaixo)
1. PNG RGBA, 8 bits, sRGB, fundo 100% transparente (alfa real). PROIBIDO chroma-key; sem halo, sem pixels soltos, sem
   semitransparência fantasma. Folhas/agulhas isoladas só se forem parte da árvore e coladas nela.
2. Três tamanhos do mesmo desenho: @1x, @2x, @4x. Canvas:
     pinheiro_neve_*, mista_neve_*: 72×72, 144×144, 288×288 (como na Fase 2; a árvore ocupa ~50 px de altura @1x)
     conifera_grande_*, conifera_grande_neve_*, arvore_morta_grande_*: 72×172, 144×344, 288×688 (largura × altura; é o tamanho
     das great-tree do jogo; a árvore ocupa ~58 px de largura × ~105 px de altura @1x)
   O prop não pode tocar a borda (margem mínima 2 px @1x, 4 px @2x, 8 px @4x).
3. A BASE do tronco fica na linha y = 85% da altura do canvas nos props 72×72 e em y = 67,5% da altura (116 px @1x, 232 @2x, 464
   @4x) nos props 72×172 (é onde o jogo ancora as great-tree), centrada na horizontal.
4. Luz de cima à esquerda. SEM sombra projetada no chão. Contorno escuro suave 1 px @1x (2 @2x, 4 @4x).
5. Paleta do upstream, nada pálido: neve = copa branco-azulada com sombras azuis frias e o verde escuro do pinheiro aparecendo
   por baixo; conífera grande = verde-amarelado claro com troncos claros (como na referência); árvore morta = tronco cinza-bege
   com poucos galhos secos.
6. Cada variação da mesma família com silhueta claramente diferente (altura, largura, inclinação), mesmo estilo e paleta.
7. Nada de texto, marca d'água, grade ou régua.

LOTE P2-3 — 14 props × 3 tamanhos = 42 PNGs
  pinheiro_neve_1..4          (4)  pinheiros cônicos carregados de neve; alturas diferentes
  mista_neve_1..2             (2)  um pinheiro nevado e uma folhosa com neve juntos
  conifera_grande_1..3        (3)  árvore grande e alta, copa em camadas verde-amarelada, tronco claro (great-tree do jogo)
  conifera_grande_neve_1..2   (2)  a mesma árvore grande coberta de neve (great-tree-snowy)
  arvore_morta_grande_1..2    (2)  tronco morto grosso e alto, poucos galhos (great-tree-dead)
  arvore_morta_grande_3       (1)  carvalho morto largo com buraco no tronco, galhos retorcidos (great-oak-tree-dead)

NOMES DE ARQUIVO (exatos; o script lê estes nomes)
  prop_<familia>_<n>@1x.png, prop_<familia>_<n>@2x.png, prop_<familia>_<n>@4x.png
  Exemplo: prop_conifera_grande_2@2x.png. Em minúsculas, sem acento, com "_".

ENTREGA (zips de até ~25 PNGs)
  westnorth-m6-hd-props-lote-P2-3-p1.zip, ...-p2.zip    (14 props × 3 = 42 PNGs: 21 por zip, famílias inteiras no mesmo zip)
  Dentro de cada zip: os PNGs, mais manifesto_P2_3.json (para cada arquivo: canvas, caixa do conteúdo opaco x/y/w/h, linha da
  base) e preview_P2_3.png (folha de contato sobre a grama/neve, escala 2×).

ANTES DE ENVIAR, CONFIRA (o validador roda e devolve o que falhar)
  [ ] alfa real, 3 tamanhos por prop, canvas exatamente nos tamanhos da seção 2
  [ ] zero pixel opaco encostado na borda; zero fragmento solto fora do prop
  [ ] base na linha certa (y = 85% nos 72×72; 67,5% nos 72×172), ±1 px @1x
  [ ] sem halo verde/magenta nas bordas (olhe ampliado 4×)
  [ ] variações da mesma família com silhuetas diferentes
  [ ] cor média e contraste próximos aos da referência

NOTA DE LEITURA: a lista de "Próximos passos" do Builder (Fase 3: água, castelos, aldeias, pontes, montanhas) só será pedida
depois que esta fase estiver integrada; não gere nada disso agora.

SE TIVER DÚVIDA: pergunte. Não renomeie arquivos nem mude os tamanhos do canvas.
```

## Depois da entrega (agente)

1. Validar com `validate_props.py` (os canvas 72×172 entram como família nova na tabela `BIG`/tamanhos do validador).
2. `gen_props.py`: regras para `snow-forest*` (pinheiro_neve), `mixed-winter-snow*` (mista_neve + pinheiro_neve) e `great-tree*` (um prop por imagem, na âncora do upstream: base em y = 116).
