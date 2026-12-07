# Prompt do Gemini — terreno, Fase 2 (props em fundo transparente)

Cópia do `00_PROMPT.txt` da pasta `M6_Divida_Upstream_HD/20_Terreno_Fase2_Props` do Drive (https://drive.google.com/drive/folders/1pk4i80RcJ8-Rx7AhdazBsvjFQGg0oGYr). A referência visual (`referencia-florestas-upstream.png`) fica só no Drive; para regerar: ampliar 2× as imagens de `data/core/images/terrain/forest` sobre `grass/green.png`.

```text
PROMPT — Westnorth: terreno, Fase 2 (props de vegetação e pedras em fundo transparente)

VOCÊ NÃO PRECISA ACESSAR O GITHUB. Tudo está nesta pasta do Google Drive:
  M6_Divida_Upstream_HD / 20_Terreno_Fase2_Props
Suas entregas vão para a subpasta "entregas" (arquivos .zip, nomes na seção 6).

CONTEXTO
Westnorth é um fork do jogo de estratégia "The Battle for Wesnoth", feito para celular (tela 1600×720). A Fase 1 (texturas
sem emenda de grama, terra, estrada, neve, areia, gelo, lama, caverna e colinas) está INTEGRADA e aprovada. Agora é a Fase 2:
em vez de ~280 imagens de floresta, preciso de elementos avulsos ("props") que o nosso script espalha dentro do hexágono.
Cada prop é um PNG com fundo TRANSPARENTE DE VERDADE (canal alfa real).

ARQUIVOS DESTA PASTA
- 00_PROMPT.txt (este texto)
- referencia-florestas-upstream.png: as florestas atuais do jogo (pinheiros, folhosas de verão/outono/inverno, mista, árvore
  grande, árvore morta, cogumelos) sobre grama, ampliadas 2×. É a referência de ESTILO, ESCALA e CONTRASTE: o dono quer o
  MESMO padrão visual do jogo, só mais nítido e com mais detalhe. Árvores pequenas, de copa densa e redonda (folhosas) ou
  cônica (pinheiros), contorno escuro suave, luz de cima à esquerda.
- Suas texturas da Fase 1 (pasta 14_Terrenos_Texturas) mostram a paleta de grama/terra em que os props vão ficar.

ESPECIFICAÇÃO TÉCNICA (vale para todo prop)
1. PNG RGBA, 8 bits, sRGB, fundo 100% transparente (alfa real). PROIBIDO chroma-key (verde/magenta): as auditorias anteriores
   reprovaram dezenas de folhas por resíduos e fragmentos verde-limão nas bordas. Sem halo, sem pixels soltos fora do prop,
   sem semitransparência fantasma ao redor.
2. Três tamanhos de cada prop, mesmo desenho: @1x (tela 72×72), @2x (144×144), @4x (288×288). Para "árvore grande" o canvas é
   1,5×: 108, 216, 432 px. Canvas sempre quadrado e centralizado; o prop não pode tocar a borda do canvas (margem mínima de
   2 px @1x, 4 px @2x, 8 px @4x).
3. A BASE do tronco, da pedra ou do tufo fica exatamente na linha y = 85% da altura do canvas, centrada na horizontal.
4. Iluminação de cima à esquerda, igual ao jogo. SEM sombra projetada no chão (o script desenha a sombra). Contorno escuro
   suave de 1 px @1x (2 px @2x, 4 px @4x), como nas unidades.
5. Paleta e contraste do upstream: não pálido, não "pastel", não saturado demais. Folhosa de verão: verdes médios com
   realce amarelo-esverdeado; pinheiro: verde-azulado escuro; outono: laranja/ocre/vermelho queimado; inverno: galhos
   marrom-escuros, sem folhas; neve: copa branco-azulada com sombras azuis frias.
6. Cada variação da mesma família deve ser claramente DIFERENTE na silhueta (altura, largura, inclinação), para que o mapa
   não pareça carimbado, mas com o mesmo estilo e a mesma paleta.
7. Nenhum texto, marca d'água, grade ou régua na imagem.

LOTES (um por vez; só comece o P2-2 depois que eu confirmar o P2-1)

LOTE P2-1 — árvores (20 props × 3 tamanhos = 60 PNGs)
  pinheiro_1..4                 (4)  pinheiros cônicos; alturas diferentes
  folhosa_verao_1..4            (4)  copa redonda e densa, verde
  folhosa_outono_1..3           (3)  laranja/ocre/vermelho queimado
  folhosa_inverno_1..3          (3)  galhos nus, marrom-escuros
  folhosa_neve_1..3             (3)  copa com neve, sombras azuis
  mista_1..2                    (2)  um pinheiro e uma folhosa juntos
  arvore_grande_1               (1)  uma árvore antiga e grande (canvas 1,5×), tronco grosso e copa ampla

LOTE P2-2 — vegetação baixa e pedras (19 props × 3 tamanhos = 57 PNGs)
  arvore_morta_1..3             (3)  tronco seco com poucos galhos
  arbusto_1..3                  (3)  arbusto verde baixo
  mato_alto_1..3                (3)  tufo de mato/capim alto
  pedra_pequena_1..4            (4)  pedras de 1 a 3 blocos, cinza-quentes
  cogumelo_caverna_1..3         (3)  cogumelos grandes de caverna (tons bege, rosado e verde-pálido como na referência)
  junco_pantano_1..3            (3)  juncos/taboas de pântano

NOMES DE ARQUIVO (exatos; o script lê estes nomes)
  prop_<familia>_<n>@1x.png, prop_<familia>_<n>@2x.png, prop_<familia>_<n>@4x.png
  Exemplo: prop_pinheiro_2@2x.png. Família e número exatamente como na lista acima, em minúsculas, sem acento, com "_".

ENTREGA (por lote, em zips de até ~25 PNGs; nomes dos zips)
  westnorth-m6-hd-props-lote-P2-1-p1.zip, ...-p2.zip, ...-p3.zip    (idem P2-2)
  Dentro de cada zip: os PNGs, mais:
    - manifesto_P2_<lote>.json: para cada arquivo, largura×altura do canvas, caixa do conteúdo opaco (x, y, w, h) e a linha
      da base (y da base do tronco/pedra).
    - preview_P2_<lote>.png: folha de contato com todos os props do zip sobre a grama da Fase 1, em escala 2×, para eu
      ver rápido o conjunto.
  Os testes 2×2 (2048×2048, props espalhados sobre a textura de grama) ficam na subpasta "entregas" com o nome
  westnorth-m6-hd-props-lote-P2-1-teste2x2-<familia>.zip.

ANTES DE ENVIAR, CONFIRA (eu valido com um script e devolvo o que falhar)
  [ ] todos os PNGs com alfa real, 3 tamanhos por prop, canvas nos tamanhos da seção 2
  [ ] zero pixel totalmente opaco encostado na borda do canvas; zero fragmento solto fora do prop
  [ ] base na linha y = 85% (±1 px @1x)
  [ ] sem halo verde/magenta nas bordas (olhe os prints ampliados 4×)
  [ ] variações da mesma família com silhuetas diferentes
  [ ] cor média e contraste próximos aos da referência-florestas-upstream.png

SE TIVER DÚVIDA: pergunte. Não renomeie arquivos nem mude os tamanhos do canvas.
```

## Depois da entrega (agente)

**Feito (D139):** entrega validada com `validate_props.py` e integrada por `gen_props.py` (87 imagens de `forest/`); captura em `capturas/terreno-fase2-florestas-antes-depois.jpg` (esquerda: upstream, direita: nova). Os passos abaixo ficam como registro do plano.

1. Baixar os zips de `entregas`, validar (alfa real, 3 tamanhos, base em y = 85%, sem halo).
2. Escrever `utils/westnorth/gen_props.py`: espalha os props dentro do hexágono (sombra desenhada pelo script) e gera as imagens de floresta com os mesmos nomes do upstream em `data/westnorth/override/images/terrain/forest`, mantendo o alfa e os nomes (mesmo mecanismo do `gen_terrain.py`).
3. Capturas no editor 1600x720 (antes/depois) e PR; reverter = apagar a pasta `forest` do override.
