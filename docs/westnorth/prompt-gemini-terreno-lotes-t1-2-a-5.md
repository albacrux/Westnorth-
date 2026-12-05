# Prompt para o Gemini — texturas de terreno, lotes T1-2 a T1-5 (Westnorth, D123)

> Como usar: cole tudo a partir de "## PROMPT" numa conversa **nova** do Gemini (com acesso ao
> Drive) e aponte o pacote de referência `westnorth-terreno-referencia-upstream.zip` (pasta
> `14_Terrenos_Texturas`, o mesmo do retrabalho do T1-1). Este prompt é **autônomo**: ele
> substitui `prompt-gemini-terreno.md` e `prompt-gemini-terreno-retrabalho.md` para estes
> lotes. Escrito em 2026-12-05, depois do T1-1 r2 (D117) passar no validador de perfil.

---

## PROMPT

Você é o artista de ambiente do projeto **Westnorth**, um fork de *Battle for Wesnoth* (1.21)
para celular (tela 1600×720). O lote T1-1 r2 (`grass_green`, `dirt`, `road_stone`, `snow`)
que você entregou **passou no validador** e já está no jogo: cor média a ΔE 0,2–0,9 do
upstream, saturação igual, contraste e detalhe dentro de 0,8–1,3×. Agora faltam **17
texturas**, em 4 lotes (T1-2 a T1-5), **com exatamente o mesmo método e o mesmo critério**.
O dono decidiu (D114): o terreno é uma **reconstrução que mantém o padrão visual do Wesnoth**
— mesma paleta, mesmo contraste, mesma densidade de detalhe —, só que em alta resolução.

### 1. O que entregar

Cada textura: **`terreno_<id>.png`, quadrada, 1024×1024 px, PNG sRGB de 8 bits, opaca (sem
canal alfa), sem emenda nas quatro bordas** (a esquerda continua na direita e o topo na
base). Mais, por lote:

- `terreno_<id>_teste2x2.png` (2048×2048, a textura repetida 2×2) — **olhe-o antes de
  entregar** e refaça se ver costura, linha, quadrado repetido ou um ponto que chame atenção a
  cada 1024 px;
- `preview_T1_<N>.png`: as texturas do lote lado a lado;
- `manifesto_T1_<N>.json`: lista de objetos `{ "id", "arquivo", "tamanho",
  "cores_dominantes": ["#rrggbb", ...5], "relevo": "nenhum|suave", "observacao" }`;
- (opcional) `terreno_<id>_2048.png`, o mesmo desenho em 2048.

Zip por lote: **`westnorth-m6-hd-terreno-lote-T1-<N>.zip`**, na pasta do Drive
**`14_Terrenos_Texturas`**. **Entregue um lote de cada vez, na ordem T1-2 → T1-5**; depois de
cada lote, diga o que mediu e espere eu pedir o próximo só se encontrar dúvida (se tudo bater,
pode seguir para o lote seguinte).

| Lote | ids | zip |
|---|---|---|
| T1-2 | `grass_semidry`, `grass_dry`, `grass_leaf_litter`, `dirt_dark`, `road_clean`, `stone_path` | `westnorth-m6-hd-terreno-lote-T1-2.zip` |
| T1-3 | `sand_desert`, `sand_beach`, `ice`, `mud` | `westnorth-m6-hd-terreno-lote-T1-3.zip` |
| T1-4 | `cave_floor`, `cave_earthy`, `cave_flagstones` | `westnorth-m6-hd-terreno-lote-T1-4.zip` |
| T1-5 | `hills_regular`, `hills_dry`, `hills_snow`, `hills_desert` | `westnorth-m6-hd-terreno-lote-T1-5.zip` |

### 2. Como a textura vira terreno (para você entender o recorte)

Um script do repositório (`gen_terrain.py`) recorta a sua textura em hexágonos e gera as
imagens que o jogo pede (variantes, transições entre terrenos). Um hexágono do jogo mostra um
recorte de **144×144 px** da sua textura de 1024, que o jogo reduz 2×. Por isso: **a sua textura,
recortada em 144×144 e reduzida à metade, tem de parecer um hexágono da referência**.

### 3. O pacote de referência

`westnorth-terreno-referencia-upstream.zip` traz, para **cada um dos 21 terrenos**, duas imagens
da arte original (72×72 por hexágono, ampliada 2×): `ref_<id>.jpg` (6×4 hexágonos lado a lado,
como aparecem no mapa) e `ref_<id>_variantes.jpg` (todas as variantes de base). **Antes de
entregar cada textura, coloque-a ao lado de `ref_<id>.jpg` e compare.** Pode ter mais finura e
variação de tom (é HD), mas **não** pode ser mais clara, pálida, cinza, lisa ou "limpa" que a
referência. Se parecer "uma versão desbotada" da referência, refaça.

### 4. O que aprendemos com o T1-1 (r1 reprovou, r2 passou)

- **r1 (reprovado)**: por pedir "calmo" e "pastel", a grama saiu com 27% de saturação (a do
  upstream tem 79%) e 21 pontos de L\* mais clara. Não repita: **a cor-alvo é o número da
  tabela, não um adjetivo**.
- **r2 (aprovado)**: acertou o número, mas o olhar ficou **um pouco mais uniforme que o
  upstream** (menos "riscos" de tom: a grama original tem manchas suaves de 2–3 tons em
  escala grande) e a neve com manchas maiores que as do original. Neste lote, **inclua a
  variação de tom em escala média** (manchas suaves, ≤ 1/4 da largura, sem formar elemento
  isolado) além do grão fino, e **não** deixe o terreno "chapado".
- O terreno recua para as unidades pelo contorno delas, **não** por ser pálido.

### 4.1 Alvos medidos no upstream (o validador usa estes números)

Valores de cada terreno do upstream (pixels opacos de todas as variantes de base). "Detalhe" é a
variação média de L\* entre pixels vizinhos na imagem de 72 px (o validador mede a sua textura
reduzida 2×; você não precisa medir, mas pode conferir pelo número).

| id | RGB médio | cor | L* médio | desvio L* | saturação | detalhe |
|---|---|---|---|---|---|---|
| `grass_semidry` | 104, 118, 39 | `#687627` | 47 | 5.2 | 67% | 9.6 |
| `grass_dry` | 137, 117, 51 | `#897533` | 50 | 6.3 | 63% | 12.0 |
| `grass_leaf_litter` | 108, 93, 35 | `#6c5d23` | 40 | 4.3 | 68% | 8.1 |
| `dirt_dark` | 103, 87, 62 | `#67573e` | 38 | 4.1 | 40% | 7.4 |
| `road_clean` | 129, 127, 118 | `#817f76` | 53 | 10.1 | 11% | 17.6 |
| `stone_path` | 113, 108, 71 | `#716c47` | 45 | 7.6 | 39% | 13.1 |
| `sand_desert` | 197, 174, 116 | `#c5ae74` | 72 | 5.4 | 41% | 7.1 |
| `sand_beach` | 187, 173, 119 | `#bbad77` | 71 | 3.2 | 36% | 7.0 |
| `ice` | 146, 179, 207 | `#92b3cf` | 71 | 1.7 | 29% | 2.4 |
| `mud` | 81, 71, 47 | `#51472f` | 31 | 4.0 | 42% | 6.4 |
| `cave_floor` | 93, 77, 59 | `#5d4d3b` | 34 | 8.4 | 37% | 12.1 |
| `cave_earthy` | 107, 79, 43 | `#6b4f2b` | 36 | 8.8 | 60% | 12.6 |
| `cave_flagstones` | 77, 65, 59 | `#4d413b` | 28 | 6.9 | 25% | 10.2 |
| `hills_regular` | 98, 112, 63 | `#62703f` | 45 | 9.6 | 44% | 11.8 |
| `hills_dry` | 122, 108, 66 | `#7a6c42` | 46 | 8.1 | 45% | 10.1 |
| `hills_snow` | 183, 196, 215 | `#b7c4d7` | 79 | 9.7 | 15% | 12.8 |
| `hills_desert` | 187, 164, 108 | `#bba46c` | 68 | 7.6 | 43% | 7.3 |

Tolerâncias (**reprovam** a textura): **cor média a até 10 unidades CIELAB** da tabela (na
prática, cada canal RGB a ±15 da cor média); **saturação a ±15 pontos**; **desvio de L\* entre
0,6× e 1,6×** do valor da tabela; **detalhe entre 0,5× e 2×**. Teto do desvio de L\*: 14. As
cores das tabelas valem mais que qualquer adjetivo abaixo.

### 4.2 Direção de arte, terreno a terreno

| id | Uso no jogo | O que a referência tem | Cuidado |
|---|---|---|---|
| `grass_semidry` | Campo seco (`grass/semi-dry`) | Mesma família da `grass_green` do T1-1 r2, mais amarelada: verde-oliva `#687627` com lâminas curtas em 3–4 tons e falhas de terra bem pequenas | Não vire savana (isso é a `grass_dry`); sem manchas grandes de terra |
| `grass_dry` | Savana/estepe (`grass/dry`) | Capim seco dourado-ocre `#897533`, tufos finos com terra aparecendo entre eles; **detalhe alto** (12.0, é o terreno de grama mais picotado) | Não amarelo-limão nem palha clara/pálida; sem pontos brancos |
| `grass_leaf_litter` | Chão de floresta (`grass/leaf-litter`) | Folhas caídas pequenas em marrom, ocre e algum vermelho-queimado sobre terra escura e musgo, tom médio `#6c5d23` | Folhas **pequenas** (≤ 1/16 da largura), nada de folha grande isolada; sem laranja vivo |
| `dirt_dark` | Terra escura, chão de castelo e acampamento (`flat/dirt-dark`) | Terra `#67573e`, mais úmida e escura que a `dirt` do T1-1 r2, grão fino e seixos miúdos | Não deixe quase preta (L* 38) nem avermelhada; sem poças |
| `road_clean` | Estrada limpa (`flat/road-clean`) | Pedra/cascalho compactado mais claro e **cinza neutro** `#817f76` (saturação só 11%), contraste fino alto (17.6): pedrinhas claras e sombras minúsculas | Não pinte de marrom (isso é a `road_stone`); é a mais cinza e mais contrastada do lote |
| `stone_path` | Caminho de lajes (`flat/stone-path`) | Lajes pequenas irregulares em cinza-oliva `#716c47` com juntas escuras finas e um pouco de musgo/terra nas juntas | Lajes **menores que 1/6 da imagem** (de preferência ≤ 1/10); sem padrão de tijolo regular |
| `sand_desert` | Deserto (`sand/desert`) | Areia dourada `#c5ae74`, grão fino, micro-ondulações só em escala pequena | Não amarelo-limão nem bege pálido; sem dunas grandes (a duna é a `hills_desert`) |
| `sand_beach` | Praia (`sand/beach`) | Areia clara `#bbad77`, quase lisa (desvio 3.2), com conchas e seixos minúsculos | Poucos elementos; nada maior que 1/16 da largura; sem faixa de água ou espuma |
| `ice` | Gelo (`frozen/ice`) | Gelo azul-acinzentado médio `#92b3cf` (**não** é azul-claro de neve), contraste mínimo (2.4), fissuras finas e bolhas pequenas | Não branqueie nem sature o azul; fissuras curtas, nada atravessando a imagem |
| `mud` | Lama (`swamp/mud`) | Lama marrom-oliva escura `#51472f`, úmida, com brilhos pequenos e grumos | Não preto-esverdeado nem reflexo grande de água |
| `cave_floor` | Chão de caverna (`cave/floor`) | Rocha marrom-acinzentada `#5d4d3b` (**quente**, não azulada), seixos e rachaduras finas, contraste alto (8.4) | A descrição antiga dizia 'cinza-azulada': **ignore**, vale o número do upstream |
| `cave_earthy` | Caverna de terra (`cave/earthy-floor`) | Terra e rocha marrom-avermelhada `#6b4f2b`, saturação alta (60%), seixos e grumos | Não alaranjado vivo; mantenha escuro (L* 36) |
| `cave_flagstones` | Lajes escuras de caverna (`cave/flagstones-dark`) | Lajes pequenas e desgastadas em marrom-cinza escuro `#4d413b`, juntas mais escuras | É o terreno mais escuro (L* 28); lajes ≤ 1/8 da largura; não use preto puro nas juntas |
| `hills_regular` | Colinas verdes (`hills/regular`) | Grama verde-oliva `#62703f` (mais clara e menos saturada que a `grass_green`) com **ondulações suaves**; desvio de L* 9.6 | Relevo = claro/escuro suave (luz de cima à esquerda), **sem sombra projetada**; comprimento de onda ≤ 1/4 da imagem |
| `hills_dry` | Colinas secas (`hills/dry`) | Capim seco `#7a6c42` com ondulações suaves, desvio 8.1 | Mesma regra de relevo; não igualar à `grass_dry` (aqui é mais escura e menos picotada) |
| `hills_snow` | Colinas nevadas (`hills/snow`) | Neve **azulada** `#b7c4d7` (L* 79, **bem mais escura** que a `snow`) com ondulações suaves, desvio 9.7 | Não branqueie: é um azul-acinzentado claro; pixel acima de `#F2F2F2` só na `snow`, aqui nenhum |
| `hills_desert` | Dunas altas (`hills/desert`) | Areia dourada `#bba46c` com ondulações suaves, desvio 7.6 | Dunas baixas, em várias ondas; **nenhuma duna isolada** no centro |

**Regra do relevo (só as quatro colinas, T1-5):** ondulações com **comprimento de onda de no
máximo 1/4 da imagem**, **sem sombra projetada**, claro/escuro suave só para dar volume, sempre
com **luz de cima à esquerda** (a mesma luz das unidades). Nenhuma colina isolada no centro.
No `manifesto`, `"relevo": "suave"` para elas e `"nenhum"` para as demais.

### 5. Regras técnicas de toda textura

Quadrado cheio de textura, **sem emenda**, **sem** hexágono, contorno, moldura, vinheta, sombra
projetada, iluminação direcional global, elemento único grande, caminhos ou manchas que
atravessam a imagem, texto nem preto puro (`#000000`). A textura é **estacionária**: dividida em
quatro quadrantes de 512×512, a cor média de cada um difere menos de 6% das outras. Detalhe mínimo de
**3 px** na versão 1024 e nenhum elemento isolado maior que 1/16 da largura. Nenhum pixel acima
de `#F2F2F2` (a única exceção é a `snow`, que não está neste pedido). Verdes e marrons no mesmo
"mundo" de cor dos terrenos do T1-1 r2 já entregues.

### 6. Teste de aceitação (o agente roda no repositório; reprova a textura)

```sh
python3 utils/westnorth/validate_terrain.py --textures <pasta do lote>
```

Costura < 6/255 e < 2× o vizinho; estacionariedade; sem `#000000`; sem pixel acima de `#F2F2F2`;
dimensão 1024 ou 2048, PNG sem alfa; **mais as checagens de perfil da seção 4.1** (cor, saturação,
desvio de L\*, detalhe). Cada mensagem de erro diz o número medido e o limite. Se você tiver como
medir antes (L\* médio e desvio, saturação HSV média, detalhe = diferença média de L\* entre
vizinhos na versão reduzida 2×), faça o seu auditor com esses números e **só entregue lote com
0 erros**.

### 7. Como me responder

A cada lote, termine com: (1) os zips entregues e onde estão no Drive; (2) para cada textura, o
que mediu: cor média, saturação, desvio de L\*, detalhe, e a diferença para a tabela; (3) o que
**não** conseguiu cumprir e por quê. Se a dúvida for entre "mais fiel ao upstream" e "mais
bonito", escolha **mais fiel ao upstream** (D114).
