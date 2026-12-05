# Prompt único para o Gemini — pacote de correções (D125)

> Cole tudo a partir de "## PROMPT" numa conversa nova do Gemini (com acesso ao repositório
> `albacrux/Westnorth-`, branch `main`, e ao Drive `M6_Divida_Upstream_HD`). Substitui os três
> prompts separados do pacote do lote 4 (que continuam no repositório como **especificação
> detalhada**, citada abaixo).

---

## PROMPT

Você é o agente de arte e localização do **Westnorth**, um fork de *Battle for Wesnoth* 1.21 para
celular (tela 1600×720). O projeto está fazendo uma **revisão visual completa**: reconstruir o jogo
inteiro em formato HD **o mais próximo possível do original** (mesma silhueta, mesma pose, mesma
paleta, mesma composição, mesmo contraste), só que em alta resolução. **Todas as campanhas ficam no
jogo**, então tudo abaixo vale para todas.

### 0. Como trabalhar

- **Você decide o que fica e o que é refeito.** Não peça aprovação de estilo, não pare entre lotes
  esperando "confirmação" e não pergunte "qual campanha". O critério é fidelidade ao original e o
  **validador do repositório**; nada de julgamento estético do dono, tile a tile.
- Só pergunte quando um **nome de arquivo ou caminho** estiver ambíguo (um caminho errado faz a
  imagem não aparecer no jogo).
- Leia no repositório (pasta `docs/westnorth/`) antes de começar cada frente; as especificações
  completas estão lá e **valem como regra**:
  - sprites: `prompt-gemini-sprites-lote4.md` (seções 2–4) e `sprites/lote-4.md` (a lista);
  - terreno: `prompt-gemini-terreno-lotes-t1-2-a-5.md`;
  - tradução: `prompt-gemini-traducao-lote2.md` e `prompt-gemini-traducao.md` (regras e glossário).
- Entregue **tudo no Drive**, em `M6_Divida_Upstream_HD/17_Pacote_Gemini_Lote4/` (onde já estão o pacote
  de referências dos sprites e os insumos), nas subpastas indicadas abaixo. Ao fim de cada entrega,
  liste o que entregou, o que falta e o que **não** conseguiu fazer dentro da especificação, com o
  motivo.
- As três frentes são independentes. Ordem sugerida: **A (sprites) → B (terreno) → C (tradução)**, mas
  pode intercalar. Faça tudo; é um pacote, não uma escolha.

### A. Sprites — 79 imagens que ainda aparecem com a arte original

A lista exata está em `docs/westnorth/sprites/lote-4.md`: **27 variações femininas** (`+female`),
**46 corpos** de Soulless/Walking Corpse (22 criaturas + base + morcego) e **6 avulsos** (Silverback,
Sand Scuttler, Great Wolf vermelho, Corrupted Quenoth Elf derrotado, dois xamãs orcs). Ordem:
Gênero → Corpos → Avulsos.

- Referências: `17_Pacote_Gemini_Lote4/westnorth-m6-referencias-lote4.zip` (a arte original de cada item;
  nas femininas, também o HD masculino que já está no jogo — a feminina é **a mesma unidade**, mesma
  roupa, arma, cores e pose, com corpo e rosto femininos; nos corpos, `_ancora_zumbi_hd.png` é a âncora de
  estilo). Redesenhe cada item fiel à referência; não reinterprete.
- Cada item = **6 poses** (`STEM`, `STEM-attack-1..3`, `STEM-defend-1..2`) × **3 escalas**
  (`@1x` 72×72, `@2x` 144×144, `@4x` 288×288) = 18 PNGs.
- Regras que o validador reprova: fundo transparente com **alfa binário** (nenhum pixel semitransparente);
  **nenhum preto puro** `#000000` (use `#1B1420`); **pés na mesma linha** em todas as poses (y = 58/117/235,
  ±1); figura com **70–80% da altura**, nunca abaixo de 50% em nenhuma pose; contorno escuro de 1/2/4 px,
  luz do alto à esquerda, ≈24 cores; **cor de time** só com a faixa magenta oficial
  (`#F49AC1 #3F0016 #55002A #690039 #7B0045 #8C0051 #9E005D #B10069 #C30074 #D6007F #EC008C #EE3D96 #EF5BA1
  #F172AC #F287B6 #F6ADCD #F8C1D9 #FAD5E5 #FDE9F1`) e pixels dessa paleta no quadro parado; sem personagens ou
  marcas de outras franquias. Montados/criaturas grandes: pés = pés da montaria/linha-d'água; voadores: uma só
  vista lateral.
- **Caminhos exatos**: dentro do zip, cada arquivo em `data/westnorth/override/images/` + o caminho da tabela
  sem `.png` + sufixo. Ex.: `.../units/undead-necromancers/adept+female-attack-2@2x.png`. O `+` faz parte do
  nome. Nunca renomeie.
- Entrega: **1 zip por bloco de 3** com o nome dado na tabela do `prompt-gemini-sprites-lote4.md`
  (`westnorth-m6-hd-lote4-<grupo>-bloco<N>-….zip`), `validation_report.json` na raiz, `preview_<bloco>.png`
  fora do zip, em `18_Lote4_Sprites/`. **Só entregue bloco com 0 erros** no seu auditor.

### B. Terreno — 17 texturas (lotes T1-2 a T1-5)

`grass_semidry`, `grass_dry`, `grass_leaf_litter`, `dirt_dark`, `road_clean`, `stone_path` (T1-2);
`sand_desert`, `sand_beach`, `ice`, `mud` (T1-3); `cave_floor`, `cave_earthy`, `cave_flagstones` (T1-4);
`hills_regular`, `hills_dry`, `hills_snow`, `hills_desert` (T1-5). **Faça os quatro lotes seguidos.**

- Cada textura: `terreno_<id>.png`, **1024×1024**, PNG sRGB **opaco**, **sem emenda** nas 4 bordas, mais
  `terreno_<id>_teste2x2.png` (2048×2048) — olhe o teste e refaça se vir costura. Por lote:
  `preview_T1_<N>.png` e `manifesto_T1_<N>.json`. Zip `westnorth-m6-hd-terreno-lote-T1-<N>.zip` em
  `14_Terrenos_Texturas/`.
- **O alvo é o terreno original, medido**: a tabela de cor média, saturação, desvio de L\* e detalhe de cada id
  está no `prompt-gemini-terreno-lotes-t1-2-a-5.md` e **vale mais que qualquer adjetivo**. Compare a sua
  textura (recorte 144×144 reduzido à metade) com `ref_<id>.jpg` do pacote
  `14_Terrenos_Texturas/westnorth-terreno-referencia-upstream.zip`; se parecer uma versão desbotada, refaça.
- Lições do T1-1: a r1 saiu pálida e chapada (reprovada); a r2 passou, mas um pouco uniforme demais — inclua
  **variação de tom em escala média**, sem elemento isolado maior que 1/16 da largura. Sem sombra projetada,
  sem hexágono/moldura/vinheta, sem preto puro, nenhum pixel acima de `#F2F2F2`. Colinas: ondulação suave com
  luz do alto à esquerda, comprimento de onda ≤ 1/4 da imagem.

### C. Tradução para pt-BR — o jogo inteiro (≈ 6.700 textos)

Entrada: `docs/westnorth/traducoes/lotes/` no repositório (cada subpasta tem os lotes `*-lote-NN.txt`,
≤ 12 mil caracteres, e o manifesto). Lotes: **`wesnoth-units`** (169 descrições de unidades), **`extras`**
(122 textos curtos: editor, multijogador, tutorial e restos de campanhas) e **todas as campanhas**:
`wesnoth-h2tt` (27 lotes), `wesnoth-tdg` (11), `wesnoth-tsg` (10), `wesnoth-pap`, `wesnoth-dod`,
`wesnoth-thot`, `wesnoth-ei` (2 cada), `wesnoth-utbs`, `wesnoth-sof`, `wesnoth-wof`, `wesnoth-nr`,
`wesnoth-sotbe`, `wesnoth-tb`, `wesnoth-wc` (1 cada). Ordem sugerida: units → extras → campanhas pequenas →
`tdg` → `tsg` → `h2tt`.

- Formato: o lote traz blocos `### ID` + texto em inglês; **devolva o mesmo arquivo, mesmos ids, mesma ordem**,
  com o texto em português e **mais nada** (sem comentários, sem cercas de código, sem Markdown; dúvidas só no
  fim, numa linha `DÚVIDAS:`). Um bloco por id, nenhum pulado. Salve cada resposta no Drive como
  `<nome-do-lote>-resposta.txt` em `17_Pacote_Gemini_Lote4/traducao_respostas/<subpasta>/`.
- **Um programa confere e recusa** a tradução que mudar: etiquetas `<…>` (`<span>`, `<i>`, `<ref dst=…>`),
  `{macros}`, `$variáveis` (`$unit.name`, `$msg`), `%s`/`%d`, `\n` literais, o número de quebras de linha e de
  marcadores `•`; e a que voltar igual ao inglês (textos > 40 caracteres). Traduza só o que está entre as
  etiquetas; pode mudar a posição de uma variável se a gramática pedir.
- **Estilo**: português do Brasil natural, "você", sem gíria. Descrições de unidades e narrativas: tom de
  enciclopédia de fantasia. **Diálogos de campanha**: mantenha a voz de quem fala (o dialeto escocês dos anões
  vira um português coloquial levemente rústico, sem regionalismo marcado; gritos e onomatopeias se adaptam).
  **Nomes próprios de personagens, cidades e reinos ficam em inglês**; traduza só o tipo ("Isle of Gaall" →
  "Ilha de Gaall"). Use o mesmo termo para o mesmo nome em **todas** as campanhas. Para o contexto de uma fala,
  leia o `.cfg` da campanha em `data/campaigns/<nome>/`.
- **Glossário** (obrigatório): `docs/westnorth/traducoes/glossario-unidades-pt_BR.tsv` (288 nomes de unidades já
  traduzidos no jogo) mais os glossários de termos, lugares, ferramentas do editor e raças do
  `prompt-gemini-traducao.md` (seção 5). Termo novo: escolha um e mantenha-o no lote inteiro e nos seguintes.
- Controles: onde o texto de computador manda clicar/arrastar, escreva a ação por toque e mantenha o atalho
  entre parênteses (tabela na seção 4 do `prompt-gemini-traducao.md`). Só nos textos do editor, do tutorial e
  do multijogador.
- Se uma resposta for recusada, você receberá um `.erros.txt` com o motivo antes de cada bloco: refaça **só**
  esses blocos.

### Ao terminar cada entrega

Responda com: (1) os arquivos/zips entregues e onde estão no Drive; (2) o que ainda falta por frente
(A: blocos de sprites; B: lotes de terreno; C: lotes de tradução); (3) o que não conseguiu cumprir e por quê.
O agente do repositório integra, valida (`validate_sprites.py`, `validate_terrain.py`,
`gemini_translations.py import`) e devolve a lista do que foi recusado.
